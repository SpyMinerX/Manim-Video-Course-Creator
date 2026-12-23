// Updates of the installed app: a button in the header when a new version is ready. Running from source shows nothing.
const U = { none: '', available: v => `Update ${v}: download`, downloading: (v, p) => `Update ${v}: ${Math.floor(p * 100)} %`, ready: v => `Update ${v}: install and restart`, error: v => `Update ${v}: try again` };
let up = null;
function drawUpdate(u) {
  const was = up?.state; up = u; const b = $('updatechip'), text = U[u.state]; $('updates').hidden = !u.current; b.hidden = !text; if (!u.current) return;
  $('version').textContent = 'Version ' + u.current; $('autoupdate').checked = u.auto;
  if (text) { b.textContent = u.mac && u.state === 'ready' ? `Update ${u.version}: open` : text(u.version, u.progress); b.disabled = u.state === 'downloading'; b.title = u.error || ''; }
  if (u.state === 'error' && was !== 'error') toast(u.error, true);
  clearTimeout(drawUpdate.t); drawUpdate.t = setTimeout(pollUpdate, u.state === 'downloading' ? 1000 : was === undefined ? 5000 : 60000);
}
const pollUpdate = () => api('/api/update').then(drawUpdate).catch(() => { });
const step = (name, q = '') => api('/api/update/' + name + q, { method: 'POST', body: 'x' });
$('checkupdate').onclick = guard(async () => {
  $('checkupdate').disabled = true; try { const u = await step('check'); drawUpdate(u); setTimeout(pollUpdate, 500); toast(u.state === 'none' ? 'You have the newest version.' : `Version ${u.version} is available.`); } finally { $('checkupdate').disabled = false; }
});
$('autoupdate').onchange = guard(async () => { drawUpdate(await step('auto', $('autoupdate').checked ? '?on=1' : '')); });
$('updatechip').onclick = guard(async () => {
  if (up.state !== 'ready') { await step('download'); return setTimeout(pollUpdate, 300); }
  if (live || stop.busy) return toast('Stop the recording first.', true); if (tab === 'write' && !await leaveWrite()) return; await save();
  drawUpdate(await step('install'));
  if (up.mac) return toast('Drag the app to Applications and replace the old one, then start it again. Close this window before.', false, ['OK', () => { }]);
  const d = el('dialog', { oncancel: e => e.preventDefault() }, el('h1', { textContent: 'Installing the update …' }), el('p', { textContent: 'The new version opens by itself in about a minute. You can close this window.' })); document.body.append(d); d.showModal(); clearTimeout(poll.t); clearTimeout(drawUpdate.t);
  window.close();
});
pollUpdate();
