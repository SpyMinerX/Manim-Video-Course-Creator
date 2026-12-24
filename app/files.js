'use strict';
// ---------- course files: start page, open, save, close ----------
let file = { name: null }, saving = false; // the .course file of the open course: { name, path, full, saved }
const post = (path, body = {}) => api(path, { method: 'POST', body: JSON.stringify(body) });
function askUser(title, text, options) { // options: [label, value, class]. Resolves with the value, null if cancelled
  return new Promise(done => {
    const d = el('dialog', { className: 'choose' }), pickOne = v => { d.close(); d.remove(); done(v); }; d.oncancel = e => { e.preventDefault(); pickOne(null); };
    d.append(el('h1', { textContent: title }), ...[].concat(text).map(t => el('p', { textContent: t })), el('div', { className: 'choices' }, ...options.map(([label, value, className = '']) => el('button', { textContent: label, className, onclick: () => pickOne(value) }))));
    document.body.append(d); d.showModal(); d.querySelector('.primary')?.focus();
  });
}

// ---------- start page ----------
async function showStart() {
  courses = await api('/api/courses'); const used = id => +(store('used.' + id) || 0), list = [...courses].sort((a, b) => used(b.id) - used(a.id));
  document.body.classList.add('start'); $('start').hidden = false; document.title = 'Video Course Creator'; for (const e of document.querySelectorAll('[data-for]')) e.hidden = true;
  $('here').hidden = !list.length; $('courselist').replaceChildren(...list.map(c => el('li', {}, el('button', { onclick: guard(() => openCourse(c.id)) }, el('strong', { textContent: c.title }),
    el('span', { className: 'muted', textContent: `${c.episodes} episode${c.episodes === 1 ? '' : 's'}` + (used(c.id) ? ` · last opened ${new Date(used(c.id)).toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' })}` : '') }), el('span', { className: 'muted path', textContent: c.file || 'Not saved as a file yet' })))));
}
async function answer(r, again) { // after a file was read: ask, report, open. again(how) reads it once more
  if (r.ask) {
    const how = await askUser(`“${r.title}” is already on this computer`, ['The file has different scripts or animations than the version you worked on here.', 'Your recordings stay in both cases.'],
      [['Open my version', 'mine', 'primary'], ['Take the version from the file', 'file'], ['Cancel', null]]); return how && again(how);
  }
  courses = await api('/api/courses'); await openCourse(r.id); if (r.warnings.length) report('Opened, with notes', 'You can go on working. Give this list to the agent if it wrote the file.', r.warnings);
}
const problems = async f => { try { return await f(); } catch (e) { if (!e.body?.problems) throw e; report('This file has problems', 'Nothing was changed. Give this list to the agent that wrote the file.', e.body.problems); } };
async function openFile(body = {}) {
  $('open').disabled = true;
  try { await problems(async () => { const r = await post('/api/open', body); if (r.nodialog) return $('file').click(); if (!r.cancelled) await answer(r, how => openFile({ again: r.again, how })); }); } finally { $('open').disabled = false; }
}
async function loadCourse(blob, how) { // a file that the browser hands over (dropped, or the example): only its content is known, not where it is
  if (blob.size > 5e7) toast('Opening …', false, ['Hide', () => { }]);
  await problems(async () => answer(await api('/api/courses' + (how ? '?how=' + how : ''), { method: 'POST', body: blob }), how => loadCourse(blob, how)));
}
$('open').onclick = guard(() => openFile()); $('file').onchange = guard(async () => { const f = $('file').files[0]; $('file').value = ''; if (f) await loadCourse(f); });
$('example').onclick = guard(async () => loadCourse(await (await fetch('/example.course')).blob()));
for (const type of ['dragover', 'dragleave', 'drop']) addEventListener(type, e => {
  if (!e.dataTransfer?.types.includes('Files')) return; e.preventDefault(); const on = !C && type === 'dragover'; $('start').classList.toggle('drop', on); if (type === 'dragover') e.dataTransfer.dropEffect = C ? 'none' : 'copy';
  if (type === 'drop' && !C && e.dataTransfer.files[0]) guard(loadCourse)(e.dataTransfer.files[0]);
});

// ---------- save, close ----------
function drawFile() {
  $('filename').textContent = file.name || 'Not saved as a file yet'; $('filename').title = file.path || ''; const open = !file.saved || W?.dirty;
  $('filestate').textContent = saving ? 'Saving …' : open ? (file.name ? 'Not in the file yet' : '') : 'Saved'; $('filestate').className = open ? 'open' : 'muted'; $('save').disabled = saving;
}
function checkFile(wait = 900) { clearTimeout(checkFile.t); checkFile.t = setTimeout(async () => { const c = C; if (!c || live) return; try { const f = await api(`/api/${c.id}/file-state`); if (C === c && !saving) { file = f; drawFile(); } } catch { } }, wait); }
const KINDS = [['Everything, with recordings and videos', true, 'primary'], ['Only scripts and animations', false], ['Cancel', null]];
async function saveFile(as = false, body = {}) { // true if the course is in its file afterwards
  if (!C || saving) return false; if (live || stop.busy) { toast('Stop the recording first.', true); return false; }
  if (!await leaveWrite()) return false; await save(); const c = C; let r;
  saving = true; drawFile(); try { r = await post(`/api/${c.id}/save-file`, { as, ...body }); } finally { saving = false; drawFile(); }
  if (r.choose) { const full = await askUser('What should the file contain?', [...(r.gone ? [`The folder of the last file is not there any more: ${r.gone}`] : []), 'With everything in it you can move the course to another computer or keep it as a backup. Without recordings and videos the file stays small.'], KINDS); return full === null ? false : saveFile(true, { full }); }
  if (r.changed) { const ok = await askUser(`“${r.changed}” was changed by another program`, 'It is not the file that this course was opened from or saved to any more.', [['Save under another name …', 'as', 'primary'], ['Replace it', 'force'], ['Cancel', null]]); return ok ? saveFile(ok === 'as', ok === 'as' ? {} : { force: true }) : false; }
  if (r.nodialog) { await download(c, body.full); return true; } if (r.cancelled) return false;
  file = r; drawFile(); toast(`Saved ${r.name}` + (r.full ? `, with ${r.count} recording${r.count === 1 ? '' : 's'} and videos.` : '. Recordings and videos stay on this computer.')); return true;
}
async function download(c, full) { // no dialog available: hand the file to the browser
  if (!full) { const a = el('a', { href: `/api/${c.id}/file`, download: c.id + '.course' }); return a.click(); }
  const r = await api(`/api/${c.id}/full`, { method: 'POST', body: '{}' }); el('a', { href: `/api/${c.id}/full/${r.file}`, download: c.id + '-full.course' }).click(); toast('The download has started.');
}
// Before the course is closed: true if nothing is open that the user still wants to save
async function mayClose() {
  if (!C) return true; if (!await leaveWrite()) return false; await save(); const f = await api(`/api/${C.id}/file-state`); if (f.saved) return true;
  const how = await askUser(f.name ? `Save the changes in “${f.name}”?` : `“${C.title}” is not saved as a file yet`, [f.name ? 'The file does not have your last changes yet.' : 'With a file you have a copy that you can move to another computer.', 'Your work is kept on this computer in any case.'],
    [[f.name ? 'Save' : 'Save as …', 'save', 'primary'], ...(f.name ? [['Save as …', 'as']] : []), ['Close without saving', 'close'], ['Cancel', null]]);
  return how === 'close' || !!how && saveFile(how === 'as');
}
async function closeCourse() { // true if no course is open any more
  if (live || stop.busy || record.busy) return toast('Stop the recording first.', true); if (saving) return toast('The file is still being saved.', true); if (!C || !await mayClose()) return;
  stopPlay(); stopPreview(); stream?.getTracks().forEach(t => t.stop()); source?.disconnect(); node?.disconnect(); stream = source = node = null; showTab.mic = false;
  for (const v of [$('clip'), $('w-video')]) { v.pause(); v.removeAttribute('src'); v.load(); } clearTimeout(checkFile.t); clearTimeout(later.t); buffers.clear(); drawWrite.shown = null;
  C = S = P = W = outline = null; scenes = []; file = { name: null }; sessionStorage.removeItem('course'); await showStart(); return true;
}
$('save').onclick = guard(() => saveFile()); $('close').onclick = guard(closeCourse);
