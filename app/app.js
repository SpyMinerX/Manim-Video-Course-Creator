'use strict';
const $ = id => document.getElementById(id), { RATE } = DSP;
const el = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
const store = (k, v) => v === undefined ? localStorage.getItem('rec.' + k) : localStorage.setItem('rec.' + k, v);
const clock = t => `${Math.floor(t / 60)}:${(t % 60).toFixed(1).padStart(4, '0')}`;
let courses = [], C = null;                 // courses on this computer, the open one (null on the start page)
let scenes = [], S = null, P = null;      // scene from the server, editable project (takes, cut, pauses)
let ctx, stream, source, node, live = null; // audio input; live = running recording
let sel = { line: 0, piece: 0 }, cursor = null, playing = null, dirty = false;
const buffers = new Map();

const url = (kind, id, course = S.course) => `/api/${course}/${kind}/${id}`;
async function api(path, opt) {
  const r = await fetch(path, opt), body = await r.json();
  if (r.status === 404 && path === '/api/courses') throw new Error('The program is older than this page. Close it and start it again.');
  if (!r.ok) throw Object.assign(new Error(body.error || r.statusText), { status: r.status, body });
  return body;
}
function toast(text, bad, action) { // action: [label, function]
  const t = $('toast'), b = t.querySelector('button'); t.querySelector('span').textContent = text; t.className = bad ? 'bad' : ''; t.hidden = false;
  b.hidden = !action; if (action) { b.textContent = action[0]; b.onclick = () => { t.hidden = true; action[1](); }; }
  clearTimeout(toast.t); toast.t = setTimeout(() => t.hidden = true, action || bad ? 10000 : 3500);
}
const guard = f => async (...a) => { try { return await f(...a); } catch (e) { console.error(e); toast(e.message, true); } };

// ---------- microphone ----------
async function audio() {
  if (!ctx) { ctx = new AudioContext({ sampleRate: RATE, latencyHint: 'interactive' }); await ctx.audioWorklet.addModule('/worklet.js'); }
  if (ctx.state === 'suspended') ctx.resume();
  return ctx;
}
async function listDevices() {
  const all = (await navigator.mediaDevices.enumerateDevices()).filter(d => d.kind === 'audioinput' && !['default', 'communications'].includes(d.deviceId));
  $('device').replaceChildren(...all.map(d => el('option', { value: d.deviceId, textContent: d.label || 'Microphone' })));
  return all;
}
async function openMic(id) {
  if (live) return;
  await audio(); stream?.getTracks().forEach(t => t.stop()); source?.disconnect(); node?.disconnect(); stream = null;
  // All browser "voice call" processing off, otherwise it pumps and filters the condenser signal.
  const want = { channelCount: { ideal: 2 }, sampleRate: { ideal: RATE }, echoCancellation: false, noiseSuppression: false, autoGainControl: false };
  if (id) want.deviceId = { exact: id };
  stream = await navigator.mediaDevices.getUserMedia({ audio: want });
  source = ctx.createMediaStreamSource(stream);
  node = new AudioWorkletNode(ctx, 'capture', { numberOfOutputs: 0, channelCount: 2, channelCountMode: 'explicit', channelInterpretation: 'discrete' });
  node.port.onmessage = e => onBlock(e.data); source.connect(node);
  const track = stream.getAudioTracks()[0];
  track.onended = () => { $('micnote').textContent = 'Microphone disconnected.'; if (live) stop(); };
  return track.getSettings().deviceId;
}
const initMic = guard(async () => {
  try {
    let id = await openMic(); // permission first: device names are hidden before that
    const all = await listDevices(), pick = all.find(d => d.deviceId === store('device')) || all.find(d => /focusrite|scarlett|clarett/i.test(d.label))
      || all.find(d => d.deviceId === id || d.groupId === stream.getAudioTracks()[0].getSettings().groupId) || all[0];
    if (pick && pick.deviceId !== id) id = await openMic(pick.deviceId);
    $('device').value = id; micName();
  } catch (e) { $('micnote').textContent = e.name === 'NotAllowedError' ? appWindow() ? 'Microphone access is blocked. Allow it for this app in the privacy settings of your computer, then open the app again.' : 'Microphone access is blocked. Allow it in the address bar, then reload.' : 'No microphone: ' + e.message; }
});
const level = [{ peak: 0, hold: 0, at: 0, clip: 0 }, { peak: 0, hold: 0, at: 0, clip: 0 }]; let quietSince = null;
function onBlock([a, b]) {
  const now = performance.now();
  [a, b].forEach((x, c) => { let p = 0; for (const v of x) p = Math.max(p, Math.abs(v)); const l = level[c]; l.peak = Math.max(p, l.peak * .8); if (p > l.hold || now - l.at > 1500) { l.hold = p; l.at = now; } if (p >= .99) l.clip = now; });
  if (live) {
    const ch = live.channel, mono = ch === 'mix' ? a.map((v, i) => (v + b[i]) / 2) : ch === '1' ? b : a;
    live.blocks.push(mono); live.samples += mono.length;
  }
}
function drawMeters() {
  const ch = $('channel').value, now = performance.now();
  document.querySelectorAll('.meter').forEach((m, c) => {
    const l = level[c], d = DSP.db(l.peak), h = DSP.db(l.hold), bar = m.querySelector('b'); m.classList.toggle('on', ch === 'mix' || ch === String(c));
    bar.style.width = Math.max(0, (d + 60) / 60 * 100) + '%'; const clip = now - l.clip < 2000; bar.className = clip ? 'clip' : h > -6 ? 'hot' : '';
    m.querySelector('output').textContent = clip ? 'CLIP' : h < -90 ? '–' : h.toFixed(0) + ' dB'; if (live && (ch === String(c) || ch === 'mix' && !c)) { const e = $('level'); e.querySelector('b').style.width = bar.style.width; e.querySelector('b').className = bar.className; e.lastElementChild.textContent = clip ? 'Too loud' : ''; }
  });
  if (ctx?.state === 'suspended') $('micnote').textContent = 'Click anywhere to start the level meter.'; // browser autoplay rule
  else if (stream && ch === 'mix') $('micnote').textContent = '';
  else if (stream) {
    const mine = DSP.db(level[+ch].hold), other = DSP.db(level[1 - ch].hold), wrong = mine < -55 && other > -40;
    quietSince = wrong ? quietSince ?? now : null;
    $('micnote').textContent = wrong && now - quietSince > 700 ? `Signal is on Input ${2 - ch}, but Input ${+ch + 1} is selected.` : now - level[+ch].clip < 2000 ? 'Too loud: turn the gain down.' : '';
  }
}

// ---------- scenes and project ----------
async function loadScenes(first) {
  scenes = await api(`/api/${C.id}/scenes`); checkFile();
  if (first) {
    const eps = [...new Map(scenes.map(s => [s.episode, s])).values()];
    $('episode').replaceChildren(...eps.map(s => el('option', { value: s.episode, textContent: `${s.episode} · ${s.episodeTitle}` })));
    const want = scenes.find(s => s.id === store('scene.' + C.id)) || scenes.find(s => s.id.endsWith('_01')) || scenes[0];
    $('episode').value = want.episode; await openScene(want.id);
  } else drawScenes();
}
const ICONS = { mic: 'M8 1a2.2 2.2 0 0 0-2.2 2.2v4a2.2 2.2 0 0 0 4.4 0v-4A2.2 2.2 0 0 0 8 1zM3.8 7.2a4.2 4.2 0 0 0 8.4 0M8 11.4V15M5.5 15h5', film: 'M1.5 3h13v10h-13zM6.5 5.8v4.4l3.8-2.2z' };
function mark2(name, state, what) { // small symbol: outline = missing, green = there, yellow with a dot = outdated
  const e = el('span', { className: 'mark ' + state, title: `${what}: ${{ none: 'missing', ok: 'done', old: 'the scene changed since' }[state]}` }); e.setAttribute('role', 'img'); e.setAttribute('aria-label', e.title);
  e.innerHTML = `<svg viewBox="0 0 16 16" width="16" height="16"><path d="${ICONS[name]}"/></svg>`; return e;
}
function drawScenes() {
  $('scenes').replaceChildren(...scenes.filter(s => s.episode === $('episode').value).map(s => {
    const b = el('button', { onclick: guard(() => openScene(s.id)) }, el('span', { textContent: s.title }), el('span', { className: 'marks' }, mark2('mic', s.voice, 'Voice-over'), mark2('film', s.clip, 'Video')),
      el('small', { textContent: `${s.id} · ${s.duration} s` + (s.takes ? ` · ${s.takes} take${s.takes > 1 ? 's' : ''}` : '') }));
    b.setAttribute('aria-current', S?.course === C.id && S.id === s.id); return el('li', {}, b);
  }));
}
async function openScene(id) {
  if (live || stop.busy) return toast(live ? 'Stop the recording first.' : 'The last take is still being processed.', true);
  if (S && !S.stale && tab === 'write' && !await leaveWrite()) return;
  stopPlay(); await save(); const s = await api(url('scene', id, C.id)); S = s; store('scene.' + C.id, id); buffers.clear();
  const old = s.project || {};
  P = { takes: old.takes || [], cut: [], start: 0, lead: old.lead, wait: old.wait }; // wait: silence before the first line in the plan, lead: in the cut when it was moved there
  P.takes = P.takes.filter(t => s.files.includes(t.file));
  for (const f of s.files) if (!P.takes.some(t => t.file === f)) P.takes.push({ file: f, marks: [] }); // audio saved, but the page closed before the marks were
  // Lines are matched by their text, so takes survive edits elsewhere in the script.
  const texts = s.segments.map(g => g.text);
  s.segments.forEach((g, i) => {
    const o = (old.cut || []).find((c, j) => c.text === g.text && (j === i || old.cut[i]?.text !== g.text));
    P.cut[i] = { text: g.text, pieces: (o?.pieces || []).filter(p => s.files.includes(p.file)) };
    if (o?.pause != null) P.cut[i].pause = o.pause; if (o?.gap != null) P.cut[i].gap = o.gap;
    if (o?.manual && P.cut[i].pieces.length) P.cut[i].manual = true;
  });
  const lost = P.takes.some(t => t.marks.some(m => !texts.includes(m.text)));
  sel = { line: 0, piece: 0 }; cursor = pick = null; steps = []; lastTake(null);
  $('title').textContent = s.title; $('animation').textContent = s.animation; $('target').textContent = clock(s.duration);
  $('meta').textContent = `Scene ${s.id} · target ${s.duration} s` + (lost ? ' · the text changed, some recorded lines no longer match it' : s.voiceState === 'old' ? ' · the saved voice-over still has the old text' : '');
  drawClip();
  drawScript(); setLine(0); progress(0); drawScenes(); await showTab(tab);
}
function drawClip() {
  const v = $('clip'), s = S; v.hidden = !s.clip; $('noclip').hidden = !!s.clip; $('clipold').hidden = !s.clipOld;
  if (s.clip) v.src = url('clip', s.id) + '?v=' + s.clip; else v.removeAttribute('src'); $('noclipnote').textContent = s.animation;
}
const waitOf = () => P.wait ?? .3, leadOf = () => P.lead ?? waitOf();
const pauseOf = i => P.cut[i].pause ?? S.segments[i].pause, gapOf = i => P.cut[i].gap ?? pauseOf(i); // pause in the plan, and in the cut when it was moved there
function touch() { dirty = true; clearTimeout(touch.t); touch.t = setTimeout(guard(save), 400); }
async function save() {
  clearTimeout(touch.t); if (!dirty || !S) return; dirty = false;
  try { await api(url('project', S.id), { method: 'PUT', body: JSON.stringify({ takes: P.takes, cut: P.cut, lead: P.lead, wait: P.wait }) }); checkFile(); } catch (e) { dirty = true; throw e; }
}
addEventListener('beforeunload', e => { if (live || dirty || W?.dirty || C && !file.saved && !appWindow()) { guard(save)(); e.preventDefault(); } });

// ---------- teleprompter ----------
function drawScript() {
  const kids = [], stepper = (cls, text, step) => { const label = el('span'), show = () => label.textContent = text(), go = d => { step(d); show(); touch(); drawScale(); drawPace(0); }; show(); return el('div', { className: 'pause ' + cls }, el('span', { className: 'track' }, el('b')), label, el('button', { textContent: '−', title: 'Shorter pause', onclick: () => go(-.2) }), el('button', { textContent: '+', title: 'Longer pause', onclick: () => go(.2) })); };
  kids.push(stepper('wait', () => `Start after ${waitOf().toFixed(1)} s`, d => { P.wait = Math.max(0, Math.round((waitOf() + d) * 10) / 10); }));
  S.segments.forEach((g, i) => {
    const p = el('p', { className: 'line', onclick: () => live || setLine(i) }, el('span', { className: 'pace' }, el('i', {}, el('b')), el('span')));
    g.text.split(/([,;:–]\s)/).forEach(t => /^[,;:–]\s$/.test(t) ? p.append(t[0], el('span', { className: 'breath', textContent: t[0] === ',' ? '’ ' : '| ' })) : p.append(t));
    kids.push(p);
    if (i < S.segments.length - 1) kids.push(stepper(g.kind, () => `${g.kind === 'think' ? 'Long pause' : g.kind === 'paragraph' ? 'Break' : 'Pause'} ${pauseOf(i).toFixed(1)} s`, d => { P.cut[i].pause = Math.max(0, Math.round((pauseOf(i) + d) * 10) / 10); }));
  });
  $('script').replaceChildren(...kids); fitText();
}
// The line that is read must be visible as a whole: smaller text if a line is too long for the space under or next to the video
function fitText() {
  const box = $('prompter'), room = box.clientHeight - 34; if (tab !== 'record' || !S || room < 60) return; let size = +$('size').value; const set = () => document.body.style.setProperty('--size', size + 'px'), longest = () => Math.max(...[...$('script').querySelectorAll('.line')].map(l => l.offsetHeight - (l.querySelector('.pace').offsetHeight || 0)));
  set(); while (size > 20 && longest() > room) { size -= 2; set(); } const l = $('script').querySelector('.line.now'); if (l) box.scrollTop = P.start || live ? l.offsetTop - 6 : 0;
}
new ResizeObserver(() => fitText()).observe($('prompter'));
function setLine(i) {
  P.start = i; const lines = $('script').querySelectorAll('.line');
  lines.forEach((l, k) => l.className = 'line' + (k === i ? ' now' : k < i ? ' past' : ''));
  $('script').querySelectorAll('.pause .track b').forEach(b => b.style.width = 0);
  const box = $('prompter'), l = lines[i]; if (l) box.scrollTo({ top: i || live ? l.offsetTop - 6 : 0, behavior: 'smooth' });
  if (!live) hint(); drawScale(); drawPace(0);
}
const key = k => `<kbd>${k}</kbd>`;
function hint() { $('hint').innerHTML = live ? (live.ear ? 'Moves on by itself. ' : '') + `${key('Space')} next line, ${key('↑')} redo line, ${key('Esc')} stop` + (live.ear?.heard ? '<br>Heard: ' + live.ear.heard.replace(/[<&]/g, '') : '') : `${key('Space')} records from line ${P.start + 1}. Click a line to start there.`; }
function progress(t) { $('elapsed').textContent = clock(t); $('time').classList.toggle('over', t > S.duration); }

// ---------- time scale: how long each line should take, and how long it took ----------
// Plan: estimated reading times stretched so that lines and pauses fill the scene, because the animation is timed to that.
function planOf(lines, gaps, duration, wait = .3) { // wait: time before the first line, for example until the animation has shown something
  const n = lines.length, speech = lines.reduce((t, g) => t + g.speech, 0), pauses = gaps.reduce((t, p, i) => t + (i < n - 1 ? p : 0), 0);
  const f = Math.max(.75, Math.min(1.35, (duration - .3 - wait - pauses) / speech)); let t = wait;
  return lines.map((g, i) => { const r = { start: t, end: t + g.speech * f }; t = r.end + gaps[i]; return r; });
}
const planLines = () => planOf(S.segments, S.segments.map((_, i) => pauseOf(i)), S.duration, waitOf());
const pieceTime = c => c.pieces.reduce((t, p) => t + p.end - p.start, 0) - .01 * Math.max(0, c.pieces.length - 1);
function cutLines() { let t = leadOf(); return P.cut.map((c, i) => { if (!c.pieces.length) return null; const r = { start: t, end: t + pieceTime(c) }; t = r.end + gapOf(i); return r; }); }
const pace = (took, plan) => took > plan * 1.15 + .2 ? 'long' : took < plan * .8 - .2 ? 'short' : '';
const ticks = (span, pct) => { const step = [1, 2, 5, 10, 15, 30].find(s => span / s <= 14) || 60; return Array.from({ length: Math.ceil(span / step) }, (_, i) => { const e = el('span', { textContent: i * step + (i ? '' : ' s') }); e.style.left = pct(i * step); return e; }); };
const sceneNow = () => live.offset + now() - live.zero; // position in the video while recording
let span = 1;
function drawScale() {
  if (!S) return; const plan = planLines(), done = live?.armed ? live.done : live ? [] : cutLines(), end = Math.max(0, ...done.filter(Boolean).map(d => d.end)), here = tab === 'cut' ? sel.line : P.start;
  const drag = drawScale.drag; span = Math.max(S.duration, plan.at(-1).end + .3, end + .3, drag?.span || 0); const pct = t => t / span * 100 + '%';
  const block = (r, i, cls, text, title) => { const b = el('button', { className: cls, textContent: text, title, onclick: guard(async () => { if (live) return; if (tab === 'cut') { sel = { line: i, piece: 0 }; cursor = null; stopPlay(); await drawEdit(); $('row' + i).scrollIntoView({ block: 'nearest' }); } else setLine(i); }) }); b.style.left = pct(r.start); b.style.width = pct(r.end - r.start); return b; };
  const len = r => (r.end - r.start).toFixed(1) + ' s', limit = el('span', { className: 'end', title: 'End of the video' }); limit.style.left = pct(S.duration);
  $('plan').replaceChildren(...plan.map((r, i) => block(r, i, i === here ? 'now' : '', `${i + 1} · ${len(r)}`, `Line ${i + 1}: about ${len(r)}`)), ...(span > S.duration + .05 ? [limit] : []));
  $('actual').replaceChildren(...done.map((r, i) => { if (!r) return null; const b = block(r, i, pace(r.end - r.start, plan[i].end - plan[i].start) + (tab === 'cut' ? ' move' : '') + (tab === 'cut' && i === sel.line ? ' now' : '') + (drag?.line === i && drag.on ? ' snap' : ''), `${i + 1} · ${len(r)}`, `Line ${i + 1}: ${len(r)}, planned ${len(plan[i])}. Starts at ${r.start.toFixed(1)} s, planned ${plan[i].start.toFixed(1)} s`); if (tab === 'cut') movable(b, i); return b; }).filter(Boolean));
  $('actualname').textContent = live ? 'Take' : 'Cut';
  $('ruler').replaceChildren(...ticks(span, pct));
}
function drawPace(t) { // bar under the current line: fills at the planned speed
  const r = planLines()[P.start], e = $('script').querySelector('.line.now .pace'); if (!e) return; const d = r.end - r.start;
  const early = !!live?.armed && !live.line && t < -.05; e.parentElement.classList.toggle('early', early); // the picture goes first: not yet
  e.querySelector('b').style.width = Math.max(0, Math.min(100, t / d * 100)) + '%'; e.classList.toggle('long', t > d * 1.15 + .2); e.lastChild.textContent = early ? `Wait ${(-t).toFixed(1)} s` : (live?.armed ? Math.max(0, t).toFixed(1) + ' / ' : 'about ') + d.toFixed(1) + ' s';
}
function drawDelay() { // compared with the video: the lines read so far, and the current one once it is overdue
  const e = $('pace'); if (!live?.armed) { e.textContent = ''; return; }
  const plan = planLines(), last = live.done[live.line - 1], d = Math.max(last ? last.end - plan[live.line - 1].end : -Infinity, sceneNow() - plan[live.line].end), known = last || d > 0;
  e.className = d > .7 ? 'long' : d < -.7 ? 'short' : ''; e.textContent = !known ? '' : Math.abs(d) <= .7 ? 'On time' : `${Math.abs(d).toFixed(1)} s ${d > 0 ? 'behind' : 'ahead'}`;
}
function drawScaleHead() {
  const t = live?.armed ? sceneNow() : playing?.base != null ? playing.base + Math.max(0, ctx.currentTime - playing.t0 - (ctx.outputLatency || 0)) : null, e = $('scalehead'); e.hidden = t == null;
  if (t != null) { const p = $('plan'); e.style.transform = `translateX(${p.offsetLeft + Math.min(1, t / span) * p.clientWidth}px)`; }
}
function showFrame(t) { const v = $('clip'); if (S.clip && !live) v.currentTime = Math.max(0, Math.min(t, S.duration - .1)); }
function playClip(t) { const v = $('clip'); if (S.clip && t < S.duration) { v.currentTime = Math.max(0, t); v.play().catch(() => { }); } }

// ---------- recording ----------
const PRE = 1; // seconds recorded before the first line, used as room sound
const record = guard(async () => {
  if (record.busy || (live && !stop.busy)) return; if (!stream?.active) return toast('No microphone is open.', true);
  record.busy = true; pauseJobs(true);
  try {
    if (stop.busy) { toast('Recording starts as soon as the last take is processed.'); await stop.busy.catch(() => { }); if (record.cancel) return; }
    stopPlay(); await audio(); await showTab('record'); document.body.classList.add('recording'); $('count').hidden = false; lastTake(null);
    const line = P.start; setLine(line);
    for (const n of [3, 2, 1]) {
      $('count').textContent = n;
      if (n === 1) live = { blocks: [], samples: 0, channel: $('channel').value, line, first: line, marks: [], since: PRE, pauseAt: null, armed: false, ear: $('auto').checked && listens() ? newEar() : null };
      await new Promise(r => setTimeout(r, 1000));
      if (record.cancel) { live = null; return; }
    }
    live.armed = true; live.since = now(); live.zero = live.since; live.done = []; live.offset = live.lineAt = line ? planLines()[line].start : 0; if (!line && waitOf() > .35) live.lineAt = waitOf(); drawScale();
    if ($('playclip').checked) playClip(live.offset);
    $('rec').textContent = 'Stop'; $('redo').disabled = $('discard').disabled = false; $('discard').textContent = 'Discard take'; hint();
  } finally { record.busy = record.cancel = false; $('count').hidden = true; if (!live) { document.body.classList.remove('recording'); pauseJobs(false); } }
});
const now = () => live.samples / RATE;
function mark(t = now()) { if (t - live.since > .15) live.marks.push({ text: S.segments[live.line].text, start: live.since, end: t }); live.since = t; }
function next(at) { // at: end of the line according to speech recognition
  if (!live?.armed) return; mark(at);
  if (live.line === S.segments.length - 1) { live.auto = at != null; return stop(true); }
  const t = live.offset + (at ?? now()) - live.zero; live.done[live.line] = { start: Math.min(live.lineAt, t - .1), end: t }; live.lineAt = t + pauseOf(live.line);
  live.pauseAt = { t: at ?? now(), line: live.line }; setLine(++live.line);
}
function redo() { if (!live?.armed) return; mark(); live.pauseAt = null; live.offset -= sceneNow() - live.lineAt; if ($('playclip').checked) playClip(live.lineAt); // the video goes back to the start of the line
  setLine(live.line); }
// ---------- speech recognition: moves on when the line has been read ----------
let features = { listen: false, clean: false };
const newEar = () => ({ session: Math.random().toString(36).slice(2), sent: 0, rest: new Float32Array(0), heard: '', busy: null });
function pcm16k(ear) { // recorded blocks not sent yet, 48 -> 16 kHz
  const fresh = live.blocks.slice(ear.sent); ear.sent = live.blocks.length;
  const x = new Float32Array(ear.rest.length + fresh.reduce((n, b) => n + b.length, 0)); x.set(ear.rest); let o = ear.rest.length; for (const b of fresh) { x.set(b, o); o += b.length; }
  const n = Math.floor(x.length / 3), y = new Int16Array(n); for (let i = 0; i < n; i++) y[i] = Math.max(-1, Math.min(1, (x[3 * i] + x[3 * i + 1] + x[3 * i + 2]) / 3)) * 32767;
  ear.rest = x.slice(3 * n); return y;
}
async function listen(end = false) { // one request at a time, in order; a failure only switches the automatic off
  const rec = live, ear = rec?.ear; if (!ear) return null;
  const y = pcm16k(ear); if (!y.length && !end) return null;
  const { line, since } = rec, body = y.length ? y : new Int16Array(16);
  try {
    const r = await api(`${url('listen', S.id)}?session=${ear.session}&line=${line}&since=${since.toFixed(3)}` + (end ? '&end=1' : ''), { method: 'POST', body });
    if (end) return r.words;
    ear.heard = r.heard; if (live === rec && rec.armed && rec.line === line && rec.since === since) { hint(); if (r.done) next(Math.min(r.end, now())); }
  } catch (e) { rec.ear = null; toast(`Line detection stopped (${e.message}). Go on with Space, the recording continues.`, true); }
  return null;
}
setInterval(() => { const ear = live?.armed && live.ear; if (ear && !ear.busy) ear.busy = listen().finally(() => ear.busy = null); }, 180);

const stop = guard(async done => {
  if (record.busy && !live?.armed) { record.cancel = true; return; }
  if (!live || stop.busy) return;
  const rec = live, tail = done === true ? 350 : 0; rec.armed = false; if (!done) { const n = rec.marks.length; mark(); if (rec.marks.length > n) rec.marks.at(-1).partial = true; }
  stop.busy = finish(rec, done, tail); try { await stop.busy; } finally { stop.busy = null; }
});
async function finish(rec, done, tail) {
  await new Promise(r => setTimeout(r, tail)); await rec.ear?.busy; const words = await listen(true); live = null; pauseJobs(false);
  document.body.classList.remove('recording'); $('clip').pause(); drawScale(); drawPace(0); drawDelay(); $('rec').textContent = 'Record'; $('redo').disabled = $('discard').disabled = true; hint();
  const x = new Float32Array(rec.samples); let o = 0; for (const b of rec.blocks) { x.set(b, o); o += b.length; }
  if (rec.auto) rec.marks.at(-1).end = x.length / RATE; // the live end of the last word is an estimate, silence is trimmed below
  const wav = DSP.encodeWav(x); let file;
  try { ({ file } = await api(url('take', S.id), { method: 'POST', body: wav })); }
  catch (e) { // never lose a take
    el('a', { href: URL.createObjectURL(new Blob([wav], { type: 'audio/wav' })), download: `${S.id}_unsaved_take.wav` }).click();
    throw new Error(`Could not save the take (${e.message}). It was downloaded instead.`);
  }
  buffers.set(file + '|off', x); if ($('clean').value !== 'off' && done !== 'discard') toast('Cleaning up the take …');
  const marks = DSP.refineMarks(done === 'discard' ? x : await samples(file), rec.marks, words).map(m => ({ ...m, id: Math.random().toString(36).slice(2, 8) }));
  const before = JSON.stringify(P.cut), take = { file, marks, seconds: x.length / RATE }; P.takes.push(take); steps = [];
  S.segments.forEach((g, i) => { // the newest version is preselected unless the line was edited by hand
    const m = marks.filter(m => m.text === g.text).at(-1); if (m && !P.cut[i].manual && !(m.partial && P.cut[i].pieces.length)) P.cut[i].pieces = [piece(file, m)];
  });
  dirty = true; await save();
  if (done === 'discard') { P.cut = JSON.parse(before); await removeTake(take); setLine(rec.first); return; }
  setLine(Math.min(P.start, S.segments.length - 1)); hint();
  toast(marks.length ? `Take ${+file.slice(5, 8)} saved, ${marks.length} line${marks.length > 1 ? 's' : ''}.` + (samples.failed ? ' Clean up failed, using the original.' : '') : `Take ${+file.slice(5, 8)} saved, but no speech was found in it. Check the input level.`, !marks.length);
  lastTake(take); await loadScenes(); if (done === true && P.cut.every(c => c.pieces.length)) { setLine(0); await showTab('cut'); }
}
let last = null; // the take just recorded, can be deleted right here
function lastTake(t) { last = t; if (live?.armed) return; $('discard').disabled = !t; $('discard').textContent = t ? `Delete take ${+t.file.slice(5, 8)}` : 'Discard take'; }

// ---------- cutting ----------
const piece = (file, m) => ({ file, mark: m.id, start: m.start, end: m.end });
const versions = i => P.takes.flatMap(t => { const ms = t.marks.filter(m => m.text === S.segments[i].text); return ms.map((m, k) => ({ file: t.file, m, name: `Take ${+t.file.slice(5, 8)}` + (ms.length > 1 ? String.fromCharCode(97 + k) : '') })); });
async function samples(file) {
  const mode = $('clean').value, key = file + '|' + mode, scene = S; samples.failed = false;
  const load = async q => { const r = await fetch(url('take', scene.id, scene.course) + `/${file}${q}`); if (!r.ok) throw new Error((await r.json()).error || `${file} cannot be read`); return (await (await audio()).decodeAudioData(await r.arrayBuffer())).getChannelData(0); };
  if (buffers.has(key)) return buffers.get(key);
  let x;
  if (mode !== 'off') try { x = await load('?clean=' + mode); } catch (e) { console.error(e); samples.failed = true; $('clean').value = 'off'; toast(e.message + ' The original is used.', true); return samples(file).finally(() => samples.failed = true); }
  else x = await load('');
  if (S === scene) buffers.set(key, x); return x;
}
async function cutAudio() {
  const used = S.segments.map((g, i) => i).filter(i => P.cut[i].pieces.length); if (!used.length) throw new Error('Nothing recorded yet.');
  const lines = []; for (const i of used) lines.push({ pause: gapOf(i), pieces: await Promise.all(P.cut[i].pieces.map(async p => ({ ...p, ref: p, x: await samples(p.file) }))) });
  const tone = $('tone').checked ? DSP.roomTone(lines[0].pieces[0].x) : null;
  return { ...DSP.renderCut(lines, { tone, lead: leadOf() }), used };
}
const cutLength = () => (cutLines().filter(Boolean).at(-1)?.end || 0) + .3;
async function drawEdit() {
  const plan = planLines(), took = cutLines(); drawScale(); if (!playing && drawEdit.at !== S.course + S.id + sel.line) { drawEdit.at = S.course + S.id + sel.line; showFrame((took[sel.line] || plan[sel.line]).start + .5); }
  $('lines').replaceChildren(...S.segments.map((g, i) => {
    const c = P.cut[i], chips = versions(i).map(v => {
      const b = el('button', { textContent: v.name, className: c.pieces.some(p => p.mark === v.m.id) ? 'used' : '', title: 'Use this version and play it', onclick: guard(async () => { choose(i, v); await drawEdit(); await playPiece(); }) }); return b;
    });
    if (!chips.length) chips.push(el('button', { textContent: 'Record this line', className: 'missing', onclick: () => { showTab('record'); setLine(i); } }));
    return el('div', { className: 'row' + (i === sel.line ? ' sel' : ''), id: 'row' + i }, el('span', { className: 'muted', textContent: i + 1 }),
      el('p', { textContent: g.text, onclick: guard(async () => { sel = { line: i, piece: 0 }; cursor = null; await drawEdit(); }) }), el('span', { className: 'took ' + (took[i] ? pace(took[i].end - took[i].start, plan[i].end - plan[i].start) : ''), title: 'Length in the cut / planned', textContent: (took[i] ? (took[i].end - took[i].start).toFixed(1) : '–') + ' / ' + (plan[i].end - plan[i].start).toFixed(1) + ' s' }), el('div', { className: 'chips' }, ...chips));
  }));
  const len = cutLength(), missing = P.cut.filter(c => !c.pieces.length).length, any = missing < P.cut.length, info = $('cutinfo');
  info.classList.toggle('over', any && len > S.duration + .2);
  info.textContent = !any ? 'No lines recorded yet.' : `Cut ${len.toFixed(1)} s of ${S.duration} s` + (len > S.duration + .2 ? ': the last picture will be held. Shorten pauses or raise Duration.' : '') + (missing ? ` · ${missing} line${missing > 1 ? 's' : ''} missing` : '');
  $('play').disabled = $('export').disabled = !any;
  $('takes').replaceChildren(...P.takes.map(t => el('li', {}, el('span', { textContent: `Take ${+t.file.slice(5, 8)}` + (t.seconds ? ` · ${t.seconds.toFixed(0)} s` : '') + (t.marks.length ? '' : ' · no lines') }),
    el('button', { textContent: 'Play', onclick: guard(async () => play(await samples(t.file), { file: t.file })) }), el('button', { textContent: 'Delete', className: 'delete', onclick: guard(() => removeTake(t)) }))));
  drawBar(); await drawWave();
}
// ---------- cut out a selection, undo ----------
let pick = null, steps = []; // pick: marked range { file, mark, a, b } in seconds of the recording
const same = (p, q) => p.file === q.file && p.mark === q.mark;
const picked = () => { const p = P.cut[sel.line]?.pieces[sel.piece]; return pick && p && same(pick, p) && pick.b - pick.a > .01 ? pick : null; };
function remember(i = sel.line) { steps.push({ i, cut: JSON.stringify(P.cut), lead: P.lead }); if (steps.length > 100) steps.shift(); }
async function undo() {
  const h = steps.pop(); if (!h) return toast('Nothing to undo.');
  stopPlay(); P.cut = JSON.parse(h.cut); P.lead = h.lead; sel = { line: h.i, piece: 0 }; cursor = pick = null; touch(); await drawEdit();
}
async function cutPick() {
  const k = picked(); if (!k) return; const c = P.cut[sel.line];
  const pieces = c.pieces.flatMap(p => same(p, k) ? DSP.cutOut([p], k.a, k.b) : [p]), gone = c.pieces.reduce((t, p) => t + p.end - p.start, 0) - pieces.reduce((t, p) => t + p.end - p.start, 0);
  if (!pieces.length) return toast('That is the whole line. Use “Delete version” to remove it.', true);
  if (gone < .001) return toast('That part is not in the cut.');
  stopPlay(); remember(); c.pieces = pieces; c.manual = true; sel.piece = Math.max(0, pieces.findLastIndex(p => same(p, k) && p.start < k.a + .001)); cursor = pick = null; touch(); await drawEdit();
  toast(`Cut out ${gone.toFixed(2)} s.`, false, ['Undo', guard(undo)]);
}
async function playPick() { const k = picked(); if (!k) return; const cut = DSP.renderCut([{ pieces: [{ start: k.a, end: k.b, ref: P.cut[sel.line].pieces[sel.piece], x: await samples(k.file) }], pause: 0 }], { lead: .05, tail: .1 }); await play(cut.audio, { parts: cut.parts }); }

function choose(i, v) { // same line: replace the selected piece, otherwise the whole line
  const c = P.cut[i]; if (sel.line !== i) sel = { line: i, piece: 0 };
  remember(i); if (c.pieces.length) c.pieces[sel.piece] = piece(v.file, v.m); else c.pieces = [piece(v.file, v.m)];
  c.manual = true; cursor = null; touch();
}
async function removeTake(t) {
  stopPlay(); const { id, course } = S, cut = JSON.stringify(P.cut), { deleted } = await api(url('take', id) + '/' + t.file, { method: 'DELETE' });
  steps = []; P.takes = P.takes.filter(x => x !== t); if (last === t) lastTake(null);
  P.cut.forEach((c, i) => { const had = c.pieces.length; c.pieces = c.pieces.filter(p => p.file !== t.file); if (had && !c.pieces.length) { c.manual = false; const v = versions(i).at(-1); if (v) c.pieces = [piece(v.file, v.m)]; } });
  sel.piece = 0; dirty = true; await save(); await loadScenes(); if (tab === 'cut') await drawEdit();
  toast(`Take ${+t.file.slice(5, 8)} deleted.`, false, ['Undo', guard(async () => {
    if (S.id !== id || S.course !== course) return toast('Open the scene of that take first.', true);
    await api(url('restore', id) + '/' + deleted, { method: 'POST' }); P.takes.push(t); P.takes.sort((a, b) => a.file < b.file ? -1 : 1); P.cut = JSON.parse(cut);
    dirty = true; await save(); await loadScenes(); if (tab === 'cut') await drawEdit(); toast('Take is back.');
  })]);
}
async function removeVersion(p) { // one reading of one line; the rest of the take stays
  steps = []; const i = sel.line, c = P.cut[i]; for (const t of P.takes) if (t.file === p.file) t.marks = t.marks.filter(m => m.id !== p.mark);
  c.pieces = c.pieces.filter(q => q.mark !== p.mark); if (!c.pieces.length) { c.manual = false; const v = versions(i).at(-1); if (v) c.pieces = [piece(v.file, v.m)]; }
  sel.piece = 0; cursor = null; touch(); await drawEdit();
}
function drawBar() {
  const c = P.cut[sel.line], bar = $('editbar'); if (!c?.pieces.length) return bar.replaceChildren(el('span', { className: 'muted', textContent: `Line ${sel.line + 1} has no recording.` }));
  const act = (textContent, title, f, disabled = false, manual = true) => el('button', { textContent, title, disabled, onclick: guard(async () => { remember(); f(); if (manual) c.manual = true; touch(); await drawEdit(); }) });
  const parts = c.pieces.map((p, k) => { const b = el('button', { textContent: `Part ${k + 1} (take ${+p.file.slice(5, 8)})`, onclick: guard(async () => { sel.piece = k; cursor = null; await drawEdit(); }) }); b.setAttribute('aria-pressed', k === sel.piece); return b; });
  const p = c.pieces[sel.piece], gap = sel.line < P.cut.length - 1;
  bar.replaceChildren(el('strong', { textContent: `Line ${sel.line + 1}` }), ...(parts.length > 1 ? parts : []), el('span', { className: 'sep' }), el('button', { textContent: 'Play line', onclick: guard(playPiece) }),
    el('button', { textContent: 'Play selection', disabled: !picked(), onclick: guard(playPick) }), el('button', { textContent: 'Cut out selection', className: 'delete', title: 'Delete key', disabled: !picked(), onclick: guard(cutPick) }),
    el('span', { className: 'sep' }), act('Split', 'Split at the cursor. Then pick another take for one of the parts.', () => { c.pieces.splice(sel.piece, 1, { ...p, end: cursor }, { ...p, start: cursor }); sel.piece++; cursor = null; }, !(cursor > p.start + .05 && cursor < p.end - .05)),
    el('button', { textContent: 'Delete version', className: 'delete', title: 'Delete this reading of the line, the rest of the take stays', onclick: guard(() => removeVersion(p)) }),
    ...(parts.length > 1 ? [act('Remove part', '', () => { c.pieces.splice(sel.piece, 1); sel.piece = 0; })] : []),
    ...(gap ? [el('span', { className: 'sep' }), el('span', { className: 'muted', textContent: `Pause after: ${gapOf(sel.line).toFixed(1)} s` }), act('−', 'Shorter pause', () => { c.gap = Math.max(0, +(gapOf(sel.line) - .1).toFixed(1)); }, false, false), act('+', 'Longer pause', () => { c.gap = +(gapOf(sel.line) + .1).toFixed(1); }, false, false)] : []),
    el('span', { className: 'sep' }), el('button', { textContent: 'Line to its planned time', title: 'Move this line to where the plan has it', onclick: guard(() => toPlan(false)) }), el('button', { textContent: 'All lines', title: 'Move every line to where the plan has it', onclick: guard(() => toPlan(true)) }));
}
let view = null;
async function drawWave() {
  const cv = $('wave'), w = cv.width = cv.clientWidth * devicePixelRatio, h = cv.height = 120 * devicePixelRatio, g = cv.getContext('2d'), p = P.cut[sel.line]?.pieces[sel.piece];
  g.clearRect(0, 0, w, h); view = null; if (!p) return;
  const x = await samples(p.file); if (p !== P.cut[sel.line]?.pieces[sel.piece]) return;
  const m = P.takes.find(t => t.file === p.file)?.marks.find(m => m.id === p.mark) || p, kin = P.cut[sel.line].pieces.filter(q => same(p, q)), a = Math.max(0, Math.min(m.start, ...kin.map(q => q.start)) - 1), b = Math.min(x.length / RATE, Math.max(m.end, ...kin.map(q => q.end)) + 1);
  view = { a, b, p, kin, len: x.length / RATE }; const at = t => (t - a) / (b - a) * w, n = (b - a) * RATE / w;
  let top = .05; const cols = []; for (let i = 0; i < w; i++) { let v = 0; for (let k = Math.floor(a * RATE + i * n), e = k + n; k < e; k++) v = Math.max(v, Math.abs(x[k] || 0)); cols.push(v); top = Math.max(top, v); }
  cols.forEach((v, i) => { const t = a + i / w * (b - a); g.fillStyle = kin.some(q => t >= q.start && t <= q.end) ? '#58B8E8' : '#344958'; const y = Math.max(1, v / top * h * .46); g.fillRect(i, h / 2 - y, 1, 2 * y); });
  const k = picked(); if (k) { g.fillStyle = 'rgba(233,132,145,.35)'; g.fillRect(at(k.a), 0, Math.max(2, at(k.b) - at(k.a)), h); }
  g.fillStyle = '#FFCF66'; for (const t of [p.start, p.end]) g.fillRect(at(t) - 2, 0, 4, h);
  if (cursor != null) { g.fillStyle = '#E9F0F5'; g.fillRect(at(cursor), 0, 2, h); }
}
$('wave').onpointerdown = e => {
  if (!view) return; const cv = $('wave'), { a, b, p, len } = view, box = cv.getBoundingClientRect(), at = e => a + (e.clientX - box.left) / box.width * (b - a), near = t => Math.abs((t - a) / (b - a) * box.width - (e.clientX - box.left)) < 9;
  const edge = near(p.start) ? 'start' : near(p.end) ? 'end' : null;
  cv.setPointerCapture(e.pointerId);
  if (!edge) { // click: cursor, drag: selection
    const from = Math.max(a, Math.min(b, at(e))), x0 = e.clientX; pick = null;
    cv.onpointermove = e => { if (!pick && Math.abs(e.clientX - x0) < 4) return; const t = Math.max(a, Math.min(b, at(e))); pick = { file: p.file, mark: p.mark, a: Math.min(from, t), b: Math.max(from, t) }; cursor = null; drawTrim(); };
    cv.onpointerup = cv.onpointercancel = () => {
      cv.onpointermove = cv.onpointerup = cv.onpointercancel = null;
      if (!pick) { cursor = from; const q = view?.kin.find(q => from >= q.start && from <= q.end); if (q) sel.piece = P.cut[sel.line].pieces.indexOf(q); }
      drawBar(); guard(drawWave)();
    };
    return;
  }
  remember();
  cv.onpointermove = e => { const t = at(e); p[edge] = edge === 'start' ? Math.max(0, Math.min(t, p.end - .05)) : Math.min(len, Math.max(t, p.start + .05)); view && drawTrim(); };
  cv.onpointerup = () => { cv.onpointermove = cv.onpointerup = null; P.cut[sel.line].manual = true; touch(); guard(drawEdit)(); };
};
let trimFrame; function drawTrim() { cancelAnimationFrame(trimFrame); trimFrame = requestAnimationFrame(() => drawWave()); }

// ---------- playback ----------
async function play(x, { lines, used, parts, file, follow, base } = {}) {
  stopPlay(); await audio(); const b = ctx.createBuffer(1, x.length, RATE); b.copyToChannel(x, 0);
  const src = ctx.createBufferSource(); src.buffer = b; src.connect(ctx.destination); src.start(); playing = { src, t0: ctx.currentTime, lines, used, parts, file, follow, base }; if (base != null) playClip(base); $('play').textContent = 'Stop';
  src.onended = () => { if (playing?.src === src) stopPlay(); };
}
// What is heard right now: { piece, t } with t = seconds in the recording, or { file, t } when a whole take is played
function heardNow() {
  const t = ctx.currentTime - playing.t0 - (ctx.outputLatency || 0); if (playing.file) return { file: playing.file, t: Math.max(0, t) };
  const k = playing.parts?.findIndex(q => t >= q.at && t < q.at + q.end - q.start), q = playing.parts?.[k]; return q ? { piece: q.piece.ref, t: q.start + t - q.at } : null;
}
const visible = h => h && view && (h.piece ? same(h.piece, view.p) : h.file === view.p.file) && h.t >= view.a && h.t <= view.b;
function drawPlayhead() {
  let h = playing && tab === 'cut' ? heardNow() : null;
  if (h?.piece && playing.follow && h.piece !== P.cut[sel.line]?.pieces[sel.piece]) { // "Play cut": the waveform goes along
    const i = P.cut.findIndex(c => c.pieces.includes(h.piece));
    if (i >= 0) { sel = { line: i, piece: P.cut[i].pieces.indexOf(h.piece) }; cursor = null; guard(drawEdit)(); $('row' + i).scrollIntoView({ block: 'nearest' }); }
  }
  const on = visible(h), e = $('playhead'); e.hidden = !on; if (on) e.style.transform = `translateX(${(h.t - view.a) / (view.b - view.a) * $('wave').clientWidth}px)`;
}
function stopHere() { // stopped by hand: the cursor stays where the sound was
  const h = playing && heardNow(); stopPlay(); if (visible(h)) { cursor = h.t; drawBar(); guard(drawWave)(); }
}
function stopPlay() { const p = playing; if (p) $('clip').pause(); playing = null; if (p) { p.src.onended = null; try { p.src.stop(); } catch { } } $('play').textContent = 'Play cut'; document.querySelectorAll('.row.playing').forEach(r => r.classList.remove('playing')); }
async function playPiece() { const c = P.cut[sel.line]; if (!c.pieces.length) return; const pieces = await Promise.all(c.pieces.map(async p => ({ ...p, ref: p, x: await samples(p.file) }))), cut = DSP.renderCut([{ pieces, pause: 0 }], { lead: .05, tail: .1 }); await play(cut.audio, { parts: cut.parts, follow: true, base: Math.max(0, cutLines()[sel.line].start - .05) }); }
$('play').onclick = guard(async () => { if (playing) return stopHere(); const c = await cutAudio(); await play(c.audio, { ...c, follow: true, base: 0 }); });
for (const id of ['lines', 'wavebox']) $(id).addEventListener('pointerdown', () => { if (playing) playing.follow = false; }, true); // the user is working on something
$('export').onclick = guard(async () => {
  const missing = P.cut.map((c, i) => c.pieces.length ? 0 : i + 1).filter(Boolean);
  if (missing.length && !confirm(`Line ${missing.join(', ')} ${missing.length > 1 ? 'are' : 'is'} not recorded yet. Save anyway?`)) return;
  const wav = DSP.encodeWav((await cutAudio()).audio), send = q => api(url('export', S.id) + q, { method: 'POST', body: wav }); let r;
  try { r = await send(''); } catch (e) { if (e.status !== 409 || !confirm(e.message + ' Replace it? The old file is kept in the takes folder.')) { if (e.status === 409) return; throw e; } r = await send('?overwrite=1'); }
  toast('Saved ' + r.file); await loadScenes();
});

// ---------- courses ----------
const listens = () => features.listen === true && C.language === 'de'; // the speech model only knows German
async function openCourse(id) {
  if (live || stop.busy) return toast('Stop the recording first.', true); if (C && !await leaveWrite()) return; W = null;
  stopPlay(); await save(); C = courses.find(c => c.id === id); store('used.' + id, Date.now()); sessionStorage.setItem('course', id); document.body.classList.remove('start'); $('start').hidden = true; outline = await api(`/api/${C.id}/outline`);
  $('coursetitle').textContent = C.title; file = { name: C.file && C.file.split(/[\\/]/).at(-1), path: C.file, saved: true }; drawFile(); document.title = C.title + ' · Video Course Creator';
  for (const x of ['animation', 'script', 'lines']) $(x).lang = C.language;
  $('auto').disabled = !listens(); $('auto').checked = listens() && store('auto') !== '0'; 
  $('auto').title = listens() ? '' : features.listen !== true ? 'Needs speech recognition. ' + features.listen : 'Only works for German. Press Space after each line.';
  await loadScenes(true);
}
function report(title, note, list, log) {
  const d = $('report'); d.querySelector('h1').textContent = title; d.querySelector('p').textContent = note; d.querySelector('ul').replaceChildren(...list.map(t => el('li', { textContent: t }))); d.querySelector('pre').hidden = !log; d.querySelector('pre').textContent = log || '';
  $('copyreport').onclick = guard(async () => { await navigator.clipboard.writeText(title + '\n' + list.map(t => '- ' + t).join('\n') + (log ? '\n\n' + log : '')); toast('Copied.'); }); d.showModal();
}
$('closereport').onclick = () => $('report').close();

// ---------- controls ----------
let tab = 'write';
async function showTab(t) {
  if (live && t !== 'record') return; if (tab === 'write' && t !== 'write' && !await leaveWrite()) return;
  if (S?.stale && t !== 'write') { tab = t; return openScene(S.id); }
  tab = t; store('tab', t); if (t !== 'cut') stopPlay(); if (t !== 'write') stopPreview(); $('work').dataset.mode = t;
  document.querySelectorAll('[data-for]').forEach(e => e.hidden = !e.dataset.for.split(' ').includes(t));
  for (const x of ['write', 'record', 'cut', 'render']) $('tab-' + x).setAttribute('aria-selected', x === t);
  if (!S) return; if (t === 'record' && !stream && !showTab.mic) { showTab.mic = true; initMic(); }
  if (t === 'cut') { drawEdit.at = null; await drawEdit(); } else if (t === 'record') setLine(P.start); else if (t === 'write') drawWrite(); else await drawMake();
}
$('tab-write').onclick = guard(() => showTab('write')); $('tab-render').onclick = guard(() => showTab('render'));
$('tab-record').onclick = guard(() => showTab('record')); $('tab-cut').onclick = guard(() => showTab('cut'));
$('rec').onclick = () => { $('rec').blur(); live || record.busy ? stop() : record(); }; $('redo').onclick = () => { $('redo').blur(); redo(); };
$('discard').onclick = guard(async () => { $('discard').blur(); if (live) await stop('discard'); else if (last && !stop.busy) await removeTake(last); });
$('episode').onchange = guard(async () => { if (live) { $('episode').value = S.episode; return; } if (!await leaveWrite()) { $('episode').value = S.episode; return; } if (tab === 'render') { drawScenes(); return; } await openScene(scenes.find(s => s.episode === $('episode').value).id); });
const micName = () => { $('micpick').textContent = `${$('device').selectedOptions[0]?.textContent || 'No microphone'} · ${$('channel').selectedOptions[0].textContent}`; };
$('device').onchange = guard(async () => { if (live) return; const id = $('device').value; await openMic(id); store('device', id); micName(); });
$('channel').value = store('channel') || '0'; $('channel').onchange = () => { store('channel', $('channel').value); micName(); }; $('micpick').onclick = () => openMenu('Settings', true);
$('size').value = store('size') || 46; $('size').oninput = () => { store('size', $('size').value); fitText(); };
$('place').value = store('place') || 'under'; $('video').value = store('video') || 55; // the text is under or next to the video, and how much room the video gets
const place = () => { const w = $('work'), v = +$('video').value; w.dataset.place = $('place').value; w.style.setProperty('--video', `minmax(0,${v}fr)`); w.style.setProperty('--text', `minmax(0,${100 - v}fr)`); store('place', $('place').value); store('video', v); fitText(); }; $('place').onchange = $('video').oninput = place; place();
$('mirror').checked = store('mirror') === '1'; const mirror = () => { document.body.classList.toggle('mirror', $('mirror').checked); store('mirror', $('mirror').checked ? '1' : '0'); }; $('mirror').onchange = mirror; mirror();
$('auto').onchange = () => store('auto', $('auto').checked ? '1' : '0');
$('clean').value = store('clean') || 'full'; $('clean').onchange = guard(async () => { store('clean', $('clean').value); if (tab !== 'cut' || !S) return; stopPlay(); if ($('clean').value !== 'off' && P.takes.length) toast('Cleaning up …'); await drawEdit(); });
$('tone').checked = store('tone') !== '0'; $('tone').onchange = () => store('tone', $('tone').checked ? '1' : '0');
navigator.mediaDevices?.addEventListener('devicechange', guard(async () => { if (live) return; const keep = $('device').value, all = await listDevices(); if (all.some(d => d.deviceId === keep)) $('device').value = keep; else await initMic(); micName(); }));
addEventListener('keydown', e => {
  if (document.querySelector('dialog[open]') || !S) return;
  if (tab === 'write' || tab === 'render') return;
  const running = live || record.busy; if (e.repeat && running) { if ([' ', 'ArrowUp', 'ArrowDown'].includes(e.key)) e.preventDefault(); return; }
  if (!running && /^(SELECT|INPUT|TEXTAREA|BUTTON|SUMMARY)$/.test(e.target.tagName)) return;
  if (tab === 'cut') {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'z') { e.preventDefault(); return guard(undo)(); }
    if (['Delete', 'Backspace'].includes(e.key) && picked()) { e.preventDefault(); return guard(cutPick)(); }
    if (e.key === 'Escape' && pick) { pick = null; drawBar(); return guard(drawWave)(); }
    if (e.key === ' ') { e.preventDefault(); $('play').click(); } return; }
  const f = { ' ': () => running ? next() : record(), ArrowRight: next, ArrowUp: () => running ? redo() : setLine(Math.max(0, P.start - 1)), ArrowDown: () => running ? next() : setLine(Math.min(S.segments.length - 1, P.start + 1)), Escape: () => running && stop() }[e.key];
  if (f) { e.preventDefault(); f(); }
});
for (const type of ['pointerdown', 'keydown']) addEventListener(type, () => { if (ctx?.state === 'suspended') ctx.resume(); }, true);
// Space belongs to the prompter: controls used with the mouse give the focus back (keyboard users keep it).
const keysOn = () => tab === 'record' || tab === 'cut';
addEventListener('click', e => { if (e.detail > 0 && keysOn() && !e.target.closest('dialog')) e.target.closest('button, summary, input')?.blur(); });
addEventListener('change', e => { if (keysOn() && !e.target.closest('dialog')) e.target.blur(); });
addEventListener('resize', () => tab === 'cut' && drawWave());
(function frame() {
  drawMeters(); if (!S) return requestAnimationFrame(frame);
  drawPlayhead(); drawScaleHead(); drawTimeHead();
  if (live?.armed) {
    progress(sceneNow()); drawPace(sceneNow() - live.lineAt); drawDelay(); const p = live.pauseAt;
    if (p) { const f = (now() - p.t) / Math.max(.1, pauseOf(p.line)), b = $('script').querySelectorAll('.pause:not(.wait) .track b')[p.line]; if (b) b.style.width = Math.min(100, f * 100) + '%'; if (f >= 1) live.pauseAt = null; }
  }
  if (playing?.lines) { const t = ctx.currentTime - playing.t0, k = playing.lines.findIndex(l => t >= l.start && t < l.end); document.querySelectorAll('.row').forEach((r, i) => r.classList.toggle('playing', k >= 0 && playing.used[k] === i)); }
  requestAnimationFrame(frame);
})();
addEventListener('DOMContentLoaded', guard(async () => { // all scripts are there
  features = await api('/api/features'); tab = ['record', 'cut', 'render'].includes(store('tab')) ? store('tab') : 'write'; document.querySelectorAll('[data-for]').forEach(e => e.hidden = true);
  if (features.clean !== true) { $('clean').value = 'off'; $('clean').disabled = true; $('clean').title = features.clean; }
  courses = await api('/api/courses'); const again = sessionStorage.getItem('course'); // only after a reload of the page, never at the start of the program
  if (courses.some(c => c.id === again)) await openCourse(again); else await showStart(); poll(); }));
