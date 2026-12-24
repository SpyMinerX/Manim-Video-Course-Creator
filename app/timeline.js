'use strict';
// ---------- times by hand: drag lines, parts of the picture and the end of a scene ----------
const seconds = t => t.toFixed(1) + ' s';
function dragging(e, { move, end }) { // follows the pointer until it is released; redrawing the page in between is fine
  if (e.button) return; const x0 = e.clientX; let moved = false; e.preventDefault(); e.currentTarget.focus?.();
  const go = e => { if (!moved && Math.abs(e.clientX - x0) < 4) return; moved = true; move(e.clientX - x0, e.shiftKey); }, up = () => { removeEventListener('pointermove', go); removeEventListener('pointerup', up); removeEventListener('pointercancel', up); document.body.classList.remove('dragging'); end(moved); };
  addEventListener('pointermove', go); addEventListener('pointerup', up); addEventListener('pointercancel', up); document.body.classList.add('dragging');
}
const arrows = f => e => { const d = { ArrowLeft: -.1, ArrowRight: .1 }[e.key]; if (!d) return; e.preventDefault(); e.stopPropagation(); f(d, e.shiftKey); };
const snapTo = (t, targets, perPixel) => { const near = targets.filter(x => Math.abs(x - t) < 8 * perPixel).sort((a, b) => Math.abs(a - t) - Math.abs(b - t))[0]; return near === undefined ? [t, false] : [near, true]; };

// ---------- the timeline of the Write step ----------
// Lanes: spoken lines and the parts of the picture. Times of the picture are fractions of the scene, as in the course file.
const AUTO = { steps: ['items'], cards: ['cards'], flow: ['boxes'], derivation: ['lines'], formula: ['terms', .25] }; // when parts without a time appear, see Builtin.show
const gapsOf = w => w.lines.map(l => w.own.get(l.text) ?? l.pause);
const planW = w => planOf(w.lines, gapsOf(w), w.duration, w.wait);
function parts(w) { // [{ at, auto, text, set(at), clear }]
  if (typeof w.visual === 'string') return (w.cues || []).map((c, i) => ({ at: c.at, text: c.text || `Step ${i + 1}`, set: at => setCue(w, i, at) }));
  const v = w.visual, out = [], add = (o, k, text, auto) => (o[k] != null || auto != null) && out.push({ at: o[k] ?? auto, auto: o[k] == null, text, set: at => { o[k] = at; }, clear: () => { delete o[k]; } });
  const label = o => o.text || o.title || o.math || o.label || o.expr || o.id || (o.from ? `${o.from} → ${o.to}` : 'Part');
  for (const [k, d] of Object.entries(features.schema[v.type]?.fields || {})) {
    if (d.kind === 'at') add(v, k, NAMES[k], .55); if (d.kind !== 'list' || !Array.isArray(v[k]) || d.of.kind !== 'item' && !d.of.fields?.at) continue; const n = v[k].length, [name, from = .06] = AUTO[v.type] || [];
    v[k].forEach((x, i) => { const auto = name === k ? from + (.82 - from) * i / Math.max(1, n - 1) : null;
      if (typeof x === 'string') { if (auto != null) out.push({ at: auto, auto: true, text: x, set: at => { v[k][i] = { text: x, at }; } }); } else add(x, 'at', label(x), auto); });
  }
  return out;
}
function setCue(w, i, at) { // changes one number in the code and nothing else
  const c = w.cues[i], text = String(at), d = text.length - (c.to - c.from); w.source = w.source.slice(0, c.from) + text + w.source.slice(c.to); c.at = at; c.to += d; for (const x of w.cues) if (x !== c && x.from > c.from) { x.from += d; x.to += d; }
}
async function findCues(w = W) { if (typeof w.visual !== 'string') { w.cues = null; return drawTime(); } const source = w.source, r = await post(`/api/${w.course}/cues`, { source }); if (W === w && w.source === source) { w.cues = r; drawTime(); } }
const laterCues = () => { clearTimeout(laterCues.t); laterCues.t = setTimeout(guard(findCues), 500); };

const snapshot = w => ({ gaps: gapsOf(w), wait: w.wait ?? .3, duration: w.duration, plan: planW(w), at: parts(w).map(p => p.at) });
function retime(w, was, gaps, duration, stay = 0) { // new pauses or length: everything in the picture moves along with the line it belongs to. Up to the second stay the picture keeps its time
  w.lines.forEach((l, i) => { if (i < w.lines.length - 1) w.own.set(l.text, gaps[i]); }); w.duration = duration; const knots = (plan, end) => [0, ...plan.flatMap(l => [l.start, l.end]), end], a = knots(was.plan, was.duration), b = knots(planW(w), duration);
  parts(w).forEach((p, i) => { const t = was.at[i] * was.duration; if (!p.auto) p.set(round3((t < stay ? Math.min(t, planW(w)[1]?.start ?? duration) : DSP.warp(t, a, b)) / duration)); });
}
const round3 = x => Math.round(Math.max(0, Math.min(1, x)) * 1000) / 1000;
function moveSpoken(w, was, i, d, all) { // line i starts d seconds later. The first line takes the others along unless Shift is held, so that their pauses stay
  if (!i) all = !all;
  const gaps = [was.wait, ...was.gaps.slice(0, -1)], next = DSP.moveLine(gaps, i, d, all), sum = g => g.reduce((t, x) => t + x, 0), more = sum(next) - sum(gaps), free = Math.max(0, was.duration - .3 - was.plan.at(-1).end), duration = Math.max(10, Math.round(was.duration + (more > 0 ? Math.max(0, more - free) : more)));
  if (duration !== was.duration) $('w-auto').checked = false; if (!i) w.wait = next[0]; retime(w, was, [...next.slice(1), 0], duration, i ? 0 : was.plan[1]?.start ?? Infinity); // the first line waits for the picture, so the picture stays
}
function setLength(w, was, duration) { $('w-auto').checked = false; retime(w, was, was.gaps, duration); }
function afterDrag(form = true) { changed(); $('w-duration').value = W.duration; if (form) drawForm(); guard(timing)(); }

let hold = 0; // seconds shown, fixed while something is dragged
function drawTime() {
  const w = W, box = $('w-time'); if (!w?.lines.length || tab !== 'write') { box.classList.add('none'); return; } box.classList.remove('none');
  const plan = planW(w), total = Math.max(hold, w.duration * 1.04, plan.at(-1).end + .3), pct = t => t / total * 100 + '%', width = () => $('w-spoken').clientWidth, list = parts(w); drawTime.total = total;
  const focus = document.activeElement?.dataset?.time;
  $('w-spoken').replaceChildren(...plan.map((r, i) => {
    const b = el('button', { type: 'button', textContent: `${i + 1} · ${w.lines[i].text}`, title: `Line ${i + 1}, ${seconds(r.start)} to ${seconds(r.end)}\n${w.lines[i].text}` + (i ? '\nDrag it, or use the arrow keys. With Shift everything after it moves too.' : '\nDrag it to the right to let the animation go first, or use the arrow keys. The lines after it move too, with Shift only this one.') }); b.dataset.time = 'l' + i; b.style.left = pct(r.start); b.style.width = pct(r.end - r.start);
    b.onpointerdown = e => { const was = snapshot(w), marks = was.at.map(a => a * was.duration); hold = total; dragging(e, { move: (dx, all) => { const [t] = snapTo(r.start + dx / width() * total, marks, total / width()); moveSpoken(w, was, i, t - r.start, all); drawTime(); }, end: moved => { hold = 0; if (moved) afterDrag(); } }); }; b.onkeydown = arrows((d, all) => { moveSpoken(w, snapshot(w), i, d, all); drawTime(); afterDrag(); });
    return b;
  }));
  const rows = [], row = at => { let k = rows.findIndex(x => at - x > .075); if (k < 0) k = rows.length < 3 ? rows.push(0) - 1 : rows.indexOf(Math.min(...rows)); rows[k] = at; return k; }; // labels that are close together go below each other
  $('w-parts').replaceChildren(...list.map((p, i) => { const t = p.at * w.duration, on = plan.findIndex(l => Math.abs(l.start - t) < .15);
    const b = el('button', { type: 'button', className: p.auto ? 'auto' : on >= 0 ? 'on' : '', textContent: p.text, title: `${p.text}\nAppears at ${seconds(t)}` + (on >= 0 ? `, with line ${on + 1}` : '') + (p.auto ? ' (automatic)' : '') + '\nDrag it, or use the arrow keys.' + (p.clear && !p.auto ? ' Delete: automatic again.' : '') }); b.dataset.time = 'p' + i; b.style.left = pct(t); b.style.setProperty('--row', row(p.at));
    const low = Math.max(0, ...list.slice(0, i).map(x => x.at).filter(x => x <= p.at)), high = Math.min(1, ...list.slice(i + 1).map(x => x.at).filter(x => x >= p.at)), put = (t, end) => { p.set(round3(Math.max(low, Math.min(high, t / w.duration)))); end(); };
    b.onpointerdown = e => { hold = total; dragging(e, { move: dx => { const [x] = snapTo(t + dx / width() * total, plan.map(l => l.start), total / width()); put(x, drawTime); }, end: moved => { hold = 0; if (moved) afterDrag(); } }); }; b.onkeydown = e => { if (['Delete', 'Backspace'].includes(e.key) && p.clear && !p.auto) { e.preventDefault(); p.clear(); return afterDrag(); } arrows(d => put(t + d, () => afterDrag()))(e); };
    return b; })); $('w-parts').style.setProperty('--rows', Math.max(1, rows.length)); $('w-partsnote').hidden = !!list.length;
  $('w-ruler').replaceChildren(...ticks(total, pct)); const end = $('w-end'); end.style.left = `calc(${$('w-spoken').offsetLeft}px + (100% - ${$('w-spoken').offsetLeft + 20}px) * ${w.duration / total})`; end.lastChild.textContent = `${w.duration} s`; end.dataset.time = 'e';
  end.onpointerdown = e => { const was = snapshot(w); hold = total * 1.1; dragging(e, { move: dx => { setLength(w, was, Math.max(10, Math.round(was.duration + dx / width() * total))); drawTime(); }, end: moved => { hold = 0; if (moved) afterDrag(); } }); };
  end.onkeydown = arrows(d => { setLength(w, snapshot(w), Math.max(10, w.duration + Math.sign(d))); drawTime(); afterDrag(); });
  $('w-pauses').hidden = !w.own.size && w.wait == null; if (focus) box.querySelector(`[data-time=${focus}]`)?.focus();
}
$('w-pauses').onclick = () => { W.own.clear(); delete W.wait; drawTime(); changed(); };
$('w-ruler').onclick = e => { const v = $('w-video'); if (v.hidden) return toast('Make a preview video first, then a click here jumps to that moment.'); const r = $('w-ruler').getBoundingClientRect(); v.currentTime = Math.min(v.duration || 0, (e.clientX - r.left) / r.width * drawTime.total); };
function drawTimeHead() { const v = $('w-video'), h = $('w-head'), on = tab === 'write' && W && !v.hidden && v.currentTime > 0 && drawTime.total; h.hidden = !on; if (on) h.style.transform = `translateX(${$('w-spoken').offsetLeft + v.currentTime / drawTime.total * $('w-spoken').clientWidth}px)`; }

// ---------- the timeline of the Cut step: move a recorded line to its place ----------
const used = () => P.cut.map((c, i) => i).filter(i => P.cut[i].pieces.length);
const cutGaps = u => [leadOf(), ...u.slice(0, -1).map(gapOf)];
function setGaps(u, gaps) { P.lead = gaps[0]; u.slice(0, -1).forEach((i, k) => P.cut[i].gap = gaps[k + 1]); }
function movable(b, i) {
  const u = used(), k = u.indexOf(i); b.title += '\nDrag it to its place, or use the arrow keys. With Shift everything after it moves too.'; b.dataset.time = 'c' + i;
  b.onpointerdown = e => {
    const before = cutGaps(u), from = cutLines()[i].start, w = $('actual').clientWidth, s = span; let first = true;
    dragging(e, { move: (dx, all) => { if (first) { first = false; stopPlay(); remember(i); sel = { line: i, piece: 0 }; cursor = pick = null; } const [t, on] = snapTo(from + dx / w * s, [planLines()[i].start], s / w); drawScale.drag = { span: s, line: i, on }; setGaps(u, DSP.moveLine(before, k, t - from, all)); drawScale(); }, end: moved => { drawScale.drag = null; if (moved) { touch(); guard(drawEdit)(); } } });
  };
  b.onkeydown = arrows((d, all) => { stopPlay(); remember(i); sel = { line: i, piece: 0 }; setGaps(u, DSP.moveLine(cutGaps(u), k, d, all)); touch(); guard(drawEdit)().then(() => $('actual').querySelector(`[data-time=c${i}]`)?.focus()); });
}
async function toPlan(all) { // recorded lines to their planned start; lines that are too long push the next ones back
  const u = used(), plan = planLines(), now = cutLines(), gaps = []; let end = 0; stopPlay(); remember();
  for (const i of u) { const start = Math.max(end + (gaps.length ? .1 : 0), all || i === sel.line ? plan[i].start : now[i].start); gaps.push(Math.round((start - end) * 100) / 100); end = start + now[i].end - now[i].start; }
  setGaps(u, gaps); touch(); await drawEdit(); toast(all ? 'All lines are at their planned time, as far as there is room.' : `Line ${sel.line + 1} is at its planned time.`, false, ['Undo', guard(undo)]);
}
