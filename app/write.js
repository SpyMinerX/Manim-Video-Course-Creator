'use strict';
// ---------- step 1: write. The editor for text and animation of a scene ----------
let W = null, outline = null; // scene in the editor: { id, course, base, title, voice, animation, duration, visual, source, dirty }
const TYPES = { title: 'Title', steps: 'Points, one after the other', cards: 'Cards to compare', flow: 'Flow chart', formula: 'Formula and its symbols', derivation: 'Calculation, step by step', plot: 'Graph', table: 'Table', diagram: 'Diagram with boxes', quiz: 'Question and answer', teaser: 'End screen' };
const START = { title: {}, steps: { items: ['First point', 'Second point'] }, cards: { cards: [{ title: 'One', lines: ['Text'] }, { title: 'Two', lines: ['Text'] }] }, flow: { boxes: ['Start', 'Middle', 'End'] }, formula: { math: 'a^2 + b^2 = c^2', terms: [{ math: 'c', text: 'longest side' }] }, derivation: { lines: [{ math: 'x + 2 = 5' }, { math: 'x = 3', note: 'result' }] },
  plot: { x: [0, 10, 1], y: [0, 10, 2], curves: [{ expr: 'x' }] }, table: { headers: ['A', 'B'], rows: [['1', '2']] }, diagram: { nodes: [{ id: 'a', x: -3, y: 0, text: 'Start' }, { id: 'b', x: 3, y: 0, text: 'End' }], edges: [{ from: 'a', to: 'b' }] }, quiz: { question: 'What happens?', answer: ['The answer'] }, teaser: { next: 'Next: …' } };
const NAMES = { title: 'Title', subtitle: 'Line below', author: 'Author', items: 'Points', cards: 'Cards', lines: 'Lines', boxes: 'Boxes', math: 'Formula (LaTeX)', terms: 'Symbols', text: 'Text', note: 'Note', x: 'x', y: 'y', curves: 'Curves', expr: 'Function of x', label: 'Label', xlabel: 'Name of the x axis', ylabel: 'Name of the y axis', points: 'Marked points', nodes: 'Boxes', edges: 'Arrows', id: 'Short name', from: 'From', to: 'To', question: 'Question', answer: 'Answer', answer_at: 'Answer appears', next: 'Text above the frame', color: 'Colour', at: 'Appears' };
const ONE = { items: 'point', cards: 'card', lines: 'line', boxes: 'box', terms: 'symbol', curves: 'curve', points: 'point', nodes: 'box', edges: 'arrow', answer: 'line' };
const COLOURS = ['blue', 'yellow', 'green', 'pink', 'white', 'muted'];
const clone = x => JSON.parse(JSON.stringify(x));

function drawWrite() {
  const e = S.editor, s = e.scene; if (W?.dirty && W.id === s.id && W.course === S.course) return;
  W = { id: s.id, course: S.course, base: e.base, title: s.title, voice: s.voice, animation: s.animation, duration: s.duration, visual: clone(s.visual), source: e.source, file: e.file, dirty: false, lines: [], drafts: {}, cues: null, wait: P.wait, own: new Map(P.cut.filter(c => c.pause != null).map(c => [c.text, c.pause])) }; // own: pauses set by hand
  $('w-title').value = W.title; $('w-voice').value = W.voice; $('w-notes').value = W.animation; $('w-duration').value = W.duration; $('w-auto').checked = false; W.first = true;
  $('w-type').replaceChildren(...Object.entries(TYPES).map(([value, textContent]) => el('option', { value, textContent })), el('option', { value: 'own', textContent: 'Own animation (Python)' }));
  $('w-type').value = typeof W.visual === 'string' ? 'own' : W.visual.type; for (const x of ['title', 'voice', 'notes']) $('w-' + x).lang = C.language;
  problem(null); drawForm(); const key = S.course + W.id; if (drawWrite.shown !== key) { drawWrite.shown = key; showPreview(); $('w-state').textContent = ''; } dirtyMark(); guard(timing)(); guard(findCues)();
  const here = scenes.filter(x => x.episode === S.episode), i = here.findIndex(x => x.id === s.id); $('w-up').disabled = i <= 0; $('w-down').disabled = i >= here.length - 1;
}
function dirtyMark(on = W.dirty) { W.dirty = on; $('w-revert').disabled = !on; $('w-dirty').textContent = on ? 'Changed, not saved yet' : `Scene ${W.id}`; drawFile(); }
function changed() { dirtyMark(true); if (!previewing && $('w-none').hidden) $('w-state').textContent = 'Older version. Press a preview button to see the changes.'; }
function problem(list) { const p = $('w-error'); p.hidden = !list; p.replaceChildren(...(list || []).flatMap((t, i) => i ? [el('br'), t] : [t])); if (list) p.scrollIntoView({ block: 'nearest' }); }

// Length of the text, and the lines that parts of the picture can appear with
const extra = w => Math.max(0, Math.round((w.wait ?? .3) - .3)); // the wait before the first line makes the scene longer
async function timing() {
  const w = W, auto = $('w-auto').checked, r = await api(`/api/${w.course}/estimate`, { method: 'POST', body: JSON.stringify({ voice: w.voice, animation: w.animation, duration: auto ? null : w.duration }) }); if (W !== w) return;
  r.seconds += extra(w); if (w.first) { w.first = false; $('w-auto').checked = w.duration === r.seconds; } const now = $('w-auto').checked;
  if (now) { w.duration = r.seconds; $('w-duration').value = r.seconds; } $('w-duration').disabled = now;
  const words = w.voice.split(/\s+/).filter(Boolean).length, n = r.lines.length, over = !now && r.seconds > w.duration * 1.15;
  $('w-count').textContent = `${n} line${n === 1 ? '' : 's'} · ${words} words · about ${r.seconds} s to read` + (over ? `, longer than the ${w.duration} s of the scene` : ''); $('w-count').classList.toggle('over', over);
  w.lines = r.lines; drawTime(); document.querySelectorAll('#w-form select.at').forEach(e => e.fill());
}
const later = () => { clearTimeout(later.t); later.t = setTimeout(guard(timing), 350); };

// ---------- forms, built from the same description the checker uses ----------
const button = (textContent, title, onclick, props = {}) => { const b = el('button', { type: 'button', textContent, title, onclick, ...props }); b.setAttribute('aria-label', title); return b; };
function input(o, k, kind, required) {
  const v = o[k], number = kind === 'number', e = el('input', { value: v ?? '', type: number ? 'number' : 'text', step: 'any', className: kind === 'math' || kind === 'expr' ? 'code' : '', spellcheck: kind === 'text' });
  e.oninput = () => { const t = number ? (e.value === '' ? undefined : +e.value) : e.value; if (t === undefined || (t === '' && !required)) delete o[k]; else o[k] = t; changed(); }; if (!required) e.placeholder = 'optional'; return e;
}
function colour(o) { const e = el('select', { className: 'colour', title: 'Colour' }, el('option', { value: '', textContent: 'Auto colour' }), ...COLOURS.map(c => el('option', { value: c, textContent: c === 'muted' ? 'Grey' : c[0].toUpperCase() + c.slice(1) }))); e.value = o.color || ''; const show = () => e.dataset.c = e.value; show(); e.onchange = () => { if (e.value) o.color = e.value; else delete o.color; show(); changed(); }; return e; }
function appears(o, k = 'at') { // time as "with line n", because that is what it should match
  const e = el('select', { className: 'at', title: 'When it appears' });
  e.fill = () => { const v = o[k]; W.lines.length && planW(W).forEach((l, i) => W.lines[i].at = round3(l.start / W.duration)); const near = v == null ? -1 : W.lines.findIndex(l => Math.abs(l.at - v) < .012); e.replaceChildren(el('option', { value: '', textContent: 'Automatic' }), ...W.lines.map((l, i) => el('option', { value: l.at, textContent: `With line ${i + 1}`, title: l.text })), ...(v != null && near < 0 ? [el('option', { value: v, textContent: `At ${Math.round(v * 100)} %` })] : [])); e.value = v == null ? '' : near >= 0 ? W.lines[near].at : v; };
  e.fill(); e.onchange = () => { if (e.value === '') delete o[k]; else o[k] = +e.value; changed(); drawTime(); }; return e;
}
function itemRow(list, i) { // "text" or { text | math, color, at }; simple texts stay simple
  const v = list[i], o = typeof v === 'string' ? { text: v } : { ...v }, put = () => { list[i] = Object.keys(o).length === 1 && 'text' in o ? o.text : o; };
  const proxy = new Proxy(o, { set: (t, k, x) => { t[k] = x; put(); return true; }, deleteProperty: (t, k) => { delete t[k]; put(); return true; } });
  const kind = el('select', { title: 'Text or formula' }, el('option', { value: 'text', textContent: 'Text' }), el('option', { value: 'math', textContent: 'Formula' })); kind.value = 'math' in o ? 'math' : 'text';
  kind.onchange = () => { const t = o.text ?? o.math; delete o.text; delete o.math; o[kind.value] = t; put(); changed(); drawForm(); };
  const text = input(proxy, kind.value, kind.value, true); text.setAttribute('aria-label', kind.value === 'math' ? 'Formula in LaTeX' : 'Text'); return [kind, text, colour(proxy), appears(proxy)];
}
function listOf(o, k, d) {
  const list = o[k] || [], n = list.length, simple = d.of.kind === 'item';
  const rows = list.map((v, i) => { const tools = el('span', { className: 'rowtools' }, button('↑', 'Move up', () => { list.splice(i - 1, 0, list.splice(i, 1)[0]); changed(); drawForm(); }, { disabled: !i }), button('✕', `Remove ${ONE[k]}`, () => { list.splice(i, 1); if (!list.length && !d.required) delete o[k]; changed(); drawForm(); }, { disabled: n <= (d.required ? d.min : 0) }));
    return el('div', { className: simple ? 'item' : 'part' }, ...(simple ? itemRow(list, i) : fields(v, d.of)), tools); });
  const add = button('Add ' + ONE[k], 'Add ' + ONE[k], () => { const list = o[k] ||= [], fresh = clone(simple ? 'Text' : (START[W.visual.type][k] || [])[0] || (k === 'points' ? { x: 1, y: 1 } : k === 'terms' ? { math: 'x', text: 'meaning' } : {})); if (k === 'nodes') Object.assign(fresh, { id: 'box' + (list.length + 1), x: 0, y: 0, text: 'Text' }); delete fresh.at; list.push(fresh); changed(); drawForm(); }, { disabled: n >= d.max, className: 'add' });
  return el('fieldset', {}, el('legend', { textContent: NAMES[k] || k }), ...rows, add);
}
function either(o) { // a box holds a text or a formula, never both
  const k = 'math' in o ? 'math' : 'text', kind = el('select', { title: 'Text or formula' }, el('option', { value: 'text', textContent: 'Text' }), el('option', { value: 'math', textContent: 'Formula' })); kind.value = k;
  kind.onchange = () => { const t = o[k]; delete o[k]; o[kind.value] = t || ''; changed(); drawForm(); }; const text = input(o, k, k, true); text.setAttribute('aria-label', NAMES[k]); return el('label', { className: 'either' }, kind, text);
}
function fields(o, d) {
  const both = d.fields.text && d.fields.math && !d.fields.math.required && !d.fields.text.required;
  return Object.entries(d.fields).filter(([k]) => !(both && k === 'math')).map(([k, f]) => {
    if (both && k === 'text') return either(o);
    if (f.kind === 'list') return listOf(o, k, f); if (f.kind === 'color') return colour(o);
    if (f.kind === 'at') return el('label', {}, NAMES[k] + ' ', appears(o, k));
    if (f.kind === 'range') return el('fieldset', { className: 'range' }, el('legend', { textContent: `${k} axis` }), ...['from', 'to', 'step'].map((t, i) => el('label', {}, t + ' ', input(o[k], i, 'number', true))));
    if ((k === 'from' || k === 'to') && W.visual.nodes) { const e = el('select', {}, ...W.visual.nodes.map(n => el('option', { value: n.id, textContent: n.text || n.math || n.id }))); e.value = o[k]; e.onchange = () => { o[k] = e.value; changed(); }; return el('label', {}, NAMES[k] + ' ', e); }
    return el('label', { className: f.kind === 'number' ? 'short' : '' }, NAMES[k] + ' ', input(o, k, f.kind, f.required));
  });
}
function table(v) {
  const cell = (row, j, what) => { const e = input(row, j, 'text', true); e.setAttribute('aria-label', what); return el('td', {}, e); }, n = v.headers.length;
  const grid = el('table', {}, el('tr', { className: 'headers' }, ...v.headers.map((_, j) => cell(v.headers, j, `Heading ${j + 1}`)), el('td')), ...v.rows.map((r, i) => el('tr', {}, ...r.map((_, j) => cell(r, j, `Row ${i + 1}, column ${j + 1}`)), el('td', {}, button('✕', 'Remove row', () => { v.rows.splice(i, 1); changed(); drawForm(); }, { disabled: v.rows.length < 2 })))));
  return [grid, el('div', { className: 'tools' }, button('Add row', 'Add row', () => { v.rows.push(Array(n).fill('')); changed(); drawForm(); }, { disabled: v.rows.length > 6 }), button('Add column', 'Add column', () => { v.headers.push('Title'); v.rows.forEach(r => r.push('')); changed(); drawForm(); }, { disabled: n > 5 }), button('Remove last column', 'Remove last column', () => { v.headers.pop(); v.rows.forEach(r => r.pop()); changed(); drawForm(); }, { disabled: n < 2 }))];
}
function drawForm() {
  drawTime();
  const v = W.visual, f = $('w-form'); if (typeof v === 'string') return f.replaceChildren(...own());
  f.replaceChildren(...(v.type === 'table' ? table(v) : fields(v, features.schema[v.type]))); if (v.type === 'diagram') f.prepend(el('p', { className: 'muted', textContent: 'Position of a box: x from −5.5 (left) to 5.5 (right), y from −2.6 (bottom) to 2.3 (top).' }));
}
$('w-type').onchange = () => {
  const t = $('w-type').value; W.drafts[typeof W.visual === 'string' ? 'own' : W.visual.type] = [W.visual, W.source]; const back = W.drafts[t]; // changing the kind back brings the old content back
  if (back) [W.visual, W.source] = back; else if (t === 'own') { W.visual = S.editor.newName; W.source = S.editor.newMethod; } else { W.visual = { type: t, ...clone(START[t]) }; W.source = null; }
  changed(); drawForm(); guard(findCues)();
};

// ---------- own animations ----------
function codeBox(value, oninput) {
  const e = el('textarea', { className: 'code', value, spellcheck: false, wrap: 'off' }); e.oninput = () => oninput(e.value);
  e.onkeydown = k => { // Tab indents, Enter keeps the indentation; Escape first lets keyboard users leave the field with Tab
    if (k.key === 'Escape') { e.free = true; return; } if (k.key === 'Tab' && !e.free && !k.shiftKey) { k.preventDefault(); document.execCommand('insertText', false, '    '); } if (k.key === 'Enter' && !k.ctrlKey) { k.preventDefault(); const line = e.value.slice(0, e.selectionStart).split('\n').at(-1), pad = line.match(/^ */)[0] + (/:\s*$/.test(line) ? '    ' : ''); document.execCommand('insertText', false, '\n' + pad); } if (k.key !== 'Tab') e.free = false;
  }; return e;
}
function own() {
  const all = S.editor.used, n = all[W.visual] || 0, others = n - (S.editor.scene.visual === W.visual ? 1 : 0), name = el('select', {}, ...Object.keys(all).map(k => el('option', { value: k, textContent: k + (all[k] ? '' : ' (not used)') })), ...(S.editor.newName in all ? [] : [el('option', { value: S.editor.newName, textContent: 'New animation for this scene' })])); name.value = W.visual;
  name.onchange = guard(async () => { const k = name.value; W.visual = k; W.source = k in all ? (await api(`/api/${W.course}/method/${k}`)).source : S.editor.newMethod; changed(); drawForm(); await findCues(); });
  const code = codeBox(W.source || '', t => { W.source = t; changed(); laterCues(); }); code.rows = 16; code.setAttribute('aria-label', 'Python code of the animation');
  return [el('label', {}, 'Which one ', name), ...(others > 0 ? [el('p', { className: 'note', textContent: `${others} other scene${others > 1 ? 's use' : ' uses'} this animation too. Changes to the code show up there as well.` })] : []), code,
    el('div', { className: 'tools' }, ...(W.file && W.visual === S.editor.scene.visual ? [button(`Open the whole file ${W.file} …`, 'Edit the whole file', guard(() => editFile(W.file)))] : []), el('span', { className: 'muted', textContent: 'Manim code. The guide for AI agents (menu “More”) lists all commands.' }))];
}
async function editFile(name) {
  if (!await leaveWrite()) return; const { text } = await api(`/api/${C.id}/python/${name}`); let now = text; const box = codeBox(text, t => now = t); box.rows = 26; box.setAttribute('aria-label', name);
  const closed = ask(name, [box], 'Save file', async () => { await change('file', { name, text: now, base: text }); await reopen(); toast(`${name} saved.`); });
  const i = Math.max(0, text.indexOf(`def v_${W.visual}(`)), line = text.slice(0, i).split('\n').length - 1; box.setSelectionRange(i, i); box.scrollTop = Math.max(0, line - 2) * parseFloat(getComputedStyle(box).lineHeight); await closed;
}

// ---------- saving ----------
const draft = () => ({ base: W.base, scene: { title: W.title, voice: W.voice, animation: W.animation, visual: W.visual, duration: $('w-auto').checked && !extra(W) ? null : W.duration }, source: typeof W.visual === 'string' ? W.source : null });
async function saveWrite() {
  const w = W; if (!w?.dirty) return true; clearTimeout(later.t);
  try { S.editor = await api(`/api/${w.course}/save/${w.id}`, { method: 'POST', body: JSON.stringify(draft()) }); }
  catch (e) { if (e.body?.problems) { problem(e.body.problems.map(t => t.replace(`Scene ${w.id}: `, ''))); return false; } if (e.body?.conflict) { if (confirm(e.message + ' Load the other version and lose your changes here?')) { w.dirty = false; await reopen(); } return false; } throw e; }
  P.wait = w.wait; for (const c of P.cut) c.pause = w.own.get(c.text); for (const [text, pause] of w.own) if (!P.cut.some(c => c.text === text)) P.cut.push({ text, pieces: [], pause }); // lines are matched by their text when the scene is opened again
  dirty = true; await save(); W.dirty = false; S.stale = true; drawWrite(); await loadScenes(); return true;
}
async function leaveWrite() { if (!W?.dirty) return true; const ok = await saveWrite(); if (!ok) toast('This scene has problems. Correct them, or press “Discard changes”.', true); return ok; }
async function reopen(id = S.id) { S.stale = true; if (W) W.dirty = false; W = null; outline = await api(`/api/${C.id}/outline`); await loadScenes(); await openScene(scenes.some(s => s.id === id) ? id : scenes[0].id); }
async function change(op, body = {}) { return (await api(`/api/${C.id}/change/${op}`, { method: 'POST', body: JSON.stringify(body) })).open; }
$('w-revert').onclick = () => { W.dirty = false; W = null; drawWrite(); };
$('w-title').oninput = () => { W.title = $('w-title').value; changed(); };
$('w-voice').oninput = () => { W.voice = $('w-voice').value; changed(); later(); };
$('w-notes').oninput = () => { W.animation = $('w-notes').value; changed(); later(); };
$('w-auto').onchange = () => { changed(); guard(timing)(); };
$('w-duration').oninput = () => { W.duration = Math.round(+$('w-duration').value); changed(); later(); };

// ---------- scenes, episodes, course ----------
const sceneOp = (op, extra = {}) => guard(async () => { if (!await leaveWrite()) return; await reopen(await change(op, { id: S.id, ...extra })); });
$('w-add').onclick = guard(async () => { await sceneOp('add_scene')(); $('w-title').select(); }); $('w-copy').onclick = sceneOp('copy_scene'); $('w-up').onclick = sceneOp('move_scene', { by: -1 }); $('w-down').onclick = sceneOp('move_scene', { by: 1 });
const undoable = (text, back) => toast(text, false, ['Undo', guard(async () => { await change('undo'); await reopen(back); toast('It is back.'); })]);
$('w-delete').onclick = guard(async () => { const { id, title } = S; if (W.dirty && !confirm('Delete this scene with its unsaved changes?')) return; W.dirty = false; await reopen(await change('delete_scene', { id })); undoable(`“${title}” deleted. Recordings are kept on the disk.`, id); });

function field(label, name, value = '', props = {}, options) { const e = options ? el('select', { name, ...props }, ...options.map(([v, t]) => el('option', { value: v, textContent: t }))) : el(props.rows ? 'textarea' : 'input', { name, ...props }); e.value = value ?? ''; return el('label', {}, label + ' ', e); }
function ask(title, content, ok, action, remove) { // dialog with fields; stays open while there are problems
  const d = $('ask'), form = d.querySelector('form'), del = d.querySelector('.delete'); d.querySelector('h1').textContent = title; d.querySelector('.fields').replaceChildren(...content, el('p', { className: 'problem', hidden: true })); d.querySelector('.ok').textContent = ok; del.hidden = !remove;
  const bad = e => { const p = d.querySelector('.problem'); p.textContent = e.body?.problems?.join('\n') || e.message; p.hidden = false; }; if (remove) { del.textContent = remove[0]; del.onclick = async () => { try { await remove[1](); d.close(); } catch (e) { bad(e); } }; }
  return new Promise(done => { d.querySelector('.cancel').onclick = () => d.close(); d.onclose = () => done(); form.onsubmit = async e => { e.preventDefault(); d.querySelector('.ok').disabled = true; try { await action(Object.fromEntries(new FormData(form))); d.close(); } catch (x) { console.error(x); bad(x); } finally { d.querySelector('.ok').disabled = false; } }; d.showModal(); });
}
const LANGUAGES = [['en', 'English'], ['de', 'German'], ['fr', 'French'], ['es', 'Spanish'], ['it', 'Italian'], ['pt', 'Portuguese'], ['nl', 'Dutch'], ['pl', 'Polish'], ['tr', 'Turkish']];
$('newcourse').onclick = guard(newCourse);
async function newCourse() {
  await ask('New course', [field('Course title', 'title', '', { required: true, maxLength: 120 }), field('First episode', 'episode', '', { placeholder: 'First episode' }), field('Language', 'language', navigator.language.slice(0, 2) === 'de' ? 'de' : 'en', {}, LANGUAGES), field('Author', 'author', '', { placeholder: 'optional' })], 'Create course', async v => { const c = await api('/api/new', { method: 'POST', body: JSON.stringify(v) }); courses = await api('/api/courses'); tab = 'write'; await openCourse(c.id); toast('Course created. Start with the text of the first scene.'); });
}
$('newepisode').onclick = guard(async () => {
  if (!await leaveWrite()) return; const now = outline.chapters.find(c => c.episodes.some(e => e.id === $('episode').value)), chapter = field('Chapter', 'chapter', now?.id, {}, [...outline.chapters.map(c => [c.id, `${c.id} · ${c.title}`]), ['', 'New chapter …']]), fresh = field('Title of the new chapter', 'chapterTitle'); const show = () => { fresh.hidden = chapter.lastChild.value !== ''; fresh.lastChild.required = !fresh.hidden; }; chapter.lastChild.onchange = show; show();
  await ask('New episode', [field('Title', 'title', '', { required: true, maxLength: 120 }), chapter, fresh], 'Add episode', async v => { const id = await change('add_episode', v); tab = 'write'; await reload(id); });
});
async function reload(id) { S.stale = true; W = null; outline = await api(`/api/${C.id}/outline`); if (id) store('scene.' + C.id, id); await loadScenes(true); }
$('editepisode').onclick = guard(async () => {
  if (!await leaveWrite()) return; const id = $('episode').value, ch = outline.chapters.find(c => c.episodes.some(e => e.id === id)), e = ch.episodes.find(e => e.id === id);
  await ask(`Episode ${id}`, [field('Title', 'title', e.title, { required: true, maxLength: 120 }), field('Sources and notes, not shown', 'note', e.note, { rows: 3 }), field(`Title of chapter ${ch.id}`, 'chapter', ch.title, { required: true })], 'Save', async v => { await change('edit_episode', { id, title: v.title, note: v.note }); if (v.chapter !== ch.title) await change('edit_chapter', { id: ch.id, title: v.chapter }); await reload(); },
    ['Delete episode', async () => { const back = S.id; await reload(await change('delete_episode', { id })); toast(`“${e.title}” deleted. Recordings are kept on the disk.`, false, ['Undo', guard(async () => { await change('undo'); await reload(back); toast('It is back.'); })]); }]);
});
async function courseSettings() {
  if (!await leaveWrite()) return; const m = outline.meta, l = m.links || [], lang = LANGUAGES.some(x => x[0] === m.language) ? LANGUAGES : [...LANGUAGES, [m.language, m.language]];
  await ask('Course settings', [field('Title', 'title', m.title, { required: true }), field('Author', 'author', m.author), field('Line below the title', 'tagline', m.tagline), field('Short label in the footer', 'footer', m.footer, { maxLength: 20 }), field('Language', 'language', m.language, {}, lang), field('Your reading speed in words per minute', 'wpm', m.wpm, { type: 'number', min: 60, max: 260, required: true }),
    field('Intro, played before every other episode', 'intro', m.intro || '', {}, [['', 'None'], ...scenes.map(s => [s.id, `${s.id} · ${s.title}`])]), ...[0, 1].flatMap(i => [field(`End screen, link ${i + 1}: name`, 'n' + i, l[i]?.[0]), field(`End screen, link ${i + 1}: address`, 'a' + i, l[i]?.[1])])], 'Save',
    async v => { const links = [0, 1].filter(i => v['n' + i].trim() && v['a' + i].trim()).map(i => [v['n' + i].trim(), v['a' + i].trim()]); await change('settings', { ...Object.fromEntries(['title', 'author', 'tagline', 'footer', 'language'].map(k => [k, v[k]])), wpm: +v.wpm, intro: v.intro || null, links }); courses = await api('/api/courses'); S.stale = true; W = null; await openCourse(C.id); });
}

// ---------- preview ----------
async function trusted(f) { // code from a loaded file runs only after a question
  try { return await f(); } catch (e) { if (!e.body?.trust) throw e; if (!confirm('This course file contains its own Python code. Previewing or rendering runs it on this computer. Do you trust where the file comes from?')) return null; await api(`/api/${C.id}/trust`, { method: 'POST', body: '{}' }); return f(); }
}
function showPreview(u) {
  const video = u?.endsWith('.mp4'), i = $('w-img'), v = $('w-video'), clip = !u && S.clip && !S.clipOld; i.hidden = !u || video; v.hidden = !(video || clip); $('w-none').hidden = !!(u || clip); if (u && !video) i.src = u; if (video) { v.src = u; v.play().catch(() => { }); } else if (clip) v.src = url('clip', S.id) + '?v=' + S.clip; else { v.pause(); v.removeAttribute('src'); }
}
let previewing = null;
function stopPreview() { $('w-video').pause(); if (previewing) api('/api/preview/stop', { method: 'POST', body: '{}' }).catch(() => { }); }
async function preview(still) {
  const w = W, me = previewing = {}, t0 = Date.now(), tick = setInterval(() => { if (previewing === me) $('w-state').textContent = `Drawing … ${Math.round((Date.now() - t0) / 1000)} s`; }, 500); $('w-stop').hidden = false; $('w-state').textContent = 'Drawing …'; problem(null);
  try { const r = await trusted(() => api(`/api/${w.course}/preview/${w.id}`, { method: 'POST', body: JSON.stringify({ ...draft(), still }) })); if (previewing === me) $('w-state').textContent = !r || r.stopped ? '' : still ? 'Last moment of the scene' : ''; if (r?.url && W === w && previewing === me) showPreview(r.url); }
  catch (e) { if (previewing === me) $('w-state').textContent = ''; if (W !== w) return; if (e.body?.problems) problem(e.body.problems.map(t => t.replace(`Scene ${w.id}: `, ''))); else { problem([e.message + ' ']); if (e.body?.log) $('w-error').append(button('Show details', 'Show details', () => report('The animation could not be drawn', e.message, [], e.body.log), { className: 'link' })); } }
  finally { clearInterval(tick); if (previewing === me) { previewing = null; $('w-stop').hidden = true; } }
}
$('w-still').onclick = guard(() => preview(true)); $('w-clip').onclick = guard(() => preview(false)); $('w-stop').onclick = stopPreview;
