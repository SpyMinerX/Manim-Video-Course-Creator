'use strict';
// ---------- menu bar: File, Edit, View, Help ----------
// The window of the app is the web view of the system (app/window.py) and answers as window.pywebview; in a browser it is missing.
const appWindow = () => window.pywebview?.api, MAC = /Mac/.test(navigator.platform), REPO = 'https://github.com/SpyMinerX/Manim-Video-Course-Creator';
const keyName = k => MAC ? k.replace('Ctrl+', '⌘').replace('Shift+', '⇧') : k;
const press = id => () => $(id).click(), busy = () => live || stop.busy;
async function switchTo(open) { if (!C || await closeCourse()) await open(); } // another course: first ask about the open one
const fullscreen = () => appWindow() ? appWindow().fullscreen() : document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();
async function useBrowser(on) { // the way out if something does not work in the window, for example a microphone
  if (on && !await mayClose()) return; await post('/api/window', { browser: on }); if (on) appWindow()?.quit(); else toast('The app opens in its own window from the next start on.');
}
const recent = () => [...courses].sort((a, b) => (store('used.' + b.id) || 0) - (store('used.' + a.id) || 0)).filter(c => c.id !== C?.id).slice(0, 5);
const tick = (text, id, can = true) => [text, () => { const e = $(id); e.checked = !e.checked; e.onchange?.(); }, '', can && !$(id).disabled, $(id).checked, { title: $(id).title }];
const choice = (id, list, can = true) => list.map(([text, v]) => [text, () => { $(id).value = v; $(id).onchange(); }, '', can && !$(id).disabled, $(id).value === v, { title: $(id).title }]);
const slide = (text, id, d) => [text, () => { const e = $(id); e.value = +e.value + d; e.oninput(); }, '', d > 0 ? +$(id).value < +$(id).max : +$(id).value > +$(id).min, null, { stay: true }];
// [text, action, key, can be used, has a tick, { title, stay: the menu stays open }]; null: line; a plain text: heading
const MENU = {
  File: () => [['New course …', () => switchTo(newCourse)], ['Open …', () => switchTo(openFile), 'Ctrl+O'],
    ...(recent().length ? [null, 'On this computer', ...recent().map(c => [c.title, () => switchTo(() => openCourse(c.id))])] : []), null,
    ['Save', () => saveFile(), 'Ctrl+S', !!C], ['Save as …', () => saveFile(true), 'Ctrl+Shift+S', !!C], null, ['Close course', closeCourse, '', !!C], ...(appWindow() ? [['Exit', askQuit]] : [])],
  Edit: () => [['Undo', () => tab === 'cut' ? undo() : document.execCommand('undo'), 'Ctrl+Z', tab === 'write' && !!W || tab === 'cut' && steps.length > 0], ['Discard changes in this scene', press('w-revert'), '', tab === 'write' && !!W?.dirty], null,
    ...[['Add scene', 'w-add'], ['Duplicate scene', 'w-copy'], ['Move scene up', 'w-up'], ['Move scene down', 'w-down'], ['Delete scene', 'w-delete']].map(([t, id]) => [t, press(id), '', tab === 'write' && !!W && !$(id).disabled]), null, ['New episode …', press('newepisode'), '', !!C], ['Edit episode …', press('editepisode'), '', !!C]],
  View: () => [...['Write', 'Record', 'Cut', 'Render'].map((t, i) => [t, () => showTab(t.toLowerCase()), 'Ctrl+' + (i + 1), !!C, !!C && tab === t.toLowerCase()]), null, 'Teleprompter',
    ...choice('place', [['Text under the video', 'under'], ['Text next to the video', 'next']]), slide('Larger text', 'size', 4), slide('Smaller text', 'size', -4), slide('Larger video', 'video', 5), slide('Smaller video', 'video', -5), tick('Mirror text', 'mirror'), null, ['Full screen', fullscreen, 'F11']],
  Settings: () => [['Course settings …', courseSettings, '', !!C], null, 'Microphone', ...($('device').options.length ? choice('device', [...$('device').options].map(o => [o.textContent, o.value])) : [['Look for microphones', async () => { showTab.mic = true; await initMic(); openMenu('Settings'); }]]), null, 'Channel', ...choice('channel', [...$('channel').options].map(o => [o.textContent, o.value])), null,
    'While recording', tick('Go to the next line when I have read it', 'auto', !!C), tick('Play the video', 'playclip'), null, 'Clean up the recording', ...choice('clean', [['Full', 'full'], ['Gentle', 'gentle'], ['Off (original)', 'off']]), tick('Fill pauses with room sound', 'tone'), null, 'Finished videos', tick('Same loudness in all scenes', 'lufs'), null,
    ...(up?.current ? [['Download updates automatically', () => setAuto(!up.auto), '', true, up.auto]] : []), appWindow() ? ['Use the browser instead of this window', () => useBrowser(true)] : features.browser ? ['Use an app window again', () => useBrowser(false)] : null],
  Help: () => [['Instructions', () => open(REPO + '#readme')], ['Copy guide for an AI agent', copyGuide], ['Report a problem', () => open(REPO + '/issues')], ...(up?.current ? [null, ['Check for updates', checkUpdates], null, 'Version ' + up.current] : [])],
};
let menu = null; // name of the open one
const heads = () => [...$('menubar').children], usable = () => [...$('menubar').querySelectorAll('[role^=menuitem]:not(:disabled)')].filter(b => b.closest('.menu'));
function closeMenu(focus) { const h = heads().find(h => h.dataset.menu === menu); menu = null; $('menubar').querySelectorAll('.menu').forEach(m => m.remove()); $('menubar').querySelectorAll('[aria-expanded]').forEach(b => b.setAttribute('aria-expanded', false)); if (focus) h?.firstChild.focus(); }
function openMenu(name, first) {
  closeMenu(); menu = name; const h = heads().find(h => h.dataset.menu === name), items = MENU[name]().filter((x, i, all) => x || all[i + 1] && i && all[i - 1]); h.firstChild.setAttribute('aria-expanded', true);
  h.append(el('div', { className: 'menu', role: 'menu' }, ...items.map(x => !x ? el('hr') : typeof x === 'string' ? el('p', { textContent: x }) : el('button', { type: 'button', role: x[4] == null ? 'menuitem' : 'menuitemcheckbox', ariaChecked: x[4] == null ? null : String(x[4]), disabled: x[3] === false || !!busy(), tabIndex: -1, title: x[5]?.title || '', onclick: guard(async () => { if (!x[5]?.stay) closeMenu(); await x[1](); if (x[5]?.stay) { openMenu(name); usable().find(b => b.firstChild.textContent === x[0])?.focus(); } }) }, el('span', { textContent: x[0] }), el('kbd', { textContent: x[2] ? keyName(x[2]) : '' })))));
  if (first) usable()[0]?.focus();
}
$('menubar').append(...Object.keys(MENU).map((name, i) => { const b = el('button', { type: 'button', role: 'menuitem', textContent: name, tabIndex: i ? -1 : 0, onclick: e => menu === name ? closeMenu() : openMenu(name, !e.detail), onpointerenter: () => menu && menu !== name && openMenu(name) }); b.setAttribute('aria-haspopup', 'menu'); b.setAttribute('aria-expanded', false); const d = el('div', {}, b); d.dataset.menu = name; return d; }));
$('menubar').onkeydown = e => {
  const names = Object.keys(MENU), at = e.target.closest('[data-menu]')?.dataset.menu, list = usable(), i = list.indexOf(e.target), side = d => { const n = names[(names.indexOf(at) + d + names.length) % names.length]; if (menu) openMenu(n, true); else heads().find(h => h.dataset.menu === n).firstChild.focus(); };
  const f = { ArrowRight: () => side(1), ArrowLeft: () => side(-1), ArrowDown: () => menu ? list[(i + 1) % list.length]?.focus() : openMenu(at, true), ArrowUp: () => list.at(i <= 0 ? -1 : i - 1)?.focus(), Escape: () => closeMenu(true), Tab: () => closeMenu(), Home: () => list[0]?.focus(), End: () => list.at(-1)?.focus() }[e.key];
  e.stopPropagation(); if (f) { if (e.key !== 'Tab') e.preventDefault(); f(); } // the letters and arrows must not reach the teleprompter
};
addEventListener('pointerdown', e => { if (menu && !e.target.closest('#menubar')) closeMenu(); });
addEventListener('keydown', e => { // keys of the menu, everywhere
  if (e.key === 'F11' && appWindow()) { e.preventDefault(); return fullscreen(); }
  if (!(e.ctrlKey || e.metaKey) || e.altKey || document.querySelector('dialog[open]')) return; const k = e.key.toLowerCase(), f = k === 's' ? C && (() => saveFile(e.shiftKey)) : k === 'o' ? () => switchTo(openFile) : C && /^[1-4]$/.test(k) ? () => showTab(['write', 'record', 'cut', 'render'][k - 1]) : null;
  if (k === 's' || k === 'o' || f) e.preventDefault(); if (f && !busy() && !e.repeat) guard(f)();
}, true);
async function copyGuide() { await navigator.clipboard.writeText(await (await fetch('/guide.md')).text()); toast('Guide copied. Paste it into your agent and add your script.'); }
$('startguide').onclick = guard(copyGuide);

// ---------- closing the window ----------
async function askQuit() { // from File > Exit and from the X of the window
  appWindow()?.heard(); if (askQuit.open) return; askQuit.open = true;
  try {
    if (busy() || record.busy) return toast('Stop the recording first.', true); if (saving) return toast('The file is still being saved.', true);
    if (!await mayClose()) return; if (working().length && !await askUser('Videos are still being rendered', 'Rendering goes on when the window is closed. Open the app again to see how far it is.', [['Close the window', 'close', 'primary'], ['Cancel', null]])) return;
    appWindow()?.quit();
  } catch (e) { toast(e.message, true); if (await askUser('Something could not be saved', e.message, [['Stay here', null, 'primary'], ['Close anyway', 'close']])) appWindow()?.quit(); } finally { askQuit.open = false; }
}
new MutationObserver(() => appWindow()?.title(document.title)).observe(document.querySelector('title'), { childList: true });
