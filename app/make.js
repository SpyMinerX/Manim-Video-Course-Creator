'use strict';
// ---------- step 4: render. Overview of all videos and the queue ----------
let jobs = [], status4 = null; const open4 = new Set();
$('quality').value = store('quality') || 'final'; $('quality').onchange = guard(async () => { store('quality', $('quality').value); await drawMake(); });
$('lufs').checked = store('lufs') !== '0'; $('lufs').onchange = () => store('lufs', $('lufs').checked ? '1' : '0');
const working = () => jobs.filter(j => ['waiting', 'running'].includes(j.state)), minutes = s => s < 90 ? `${Math.max(5, Math.round(s / 5) * 5)} s` : `${Math.round(s / 60)} min`;
function pauseJobs(on) { if (on || working().length) fetch('/api/jobs/pause' + (on ? '?on=1' : ''), { method: 'POST', body: '{}' }).catch(() => { }); } // recording needs the computer for itself

async function startJob(body) {
  if (!await leaveWrite()) return; const r = await trusted(() => api(`/api/${C.id}/render`, { method: 'POST', body: JSON.stringify({ quality: $('quality').value, lufs: $('lufs').checked ? -16 : null, encoder: 'auto', ...body }) })); if (!r) return;
  await poll.now(); return r.job;
}
const quick = guard(async () => { if (live) return; await startJob({ scenes: [S.id], quality: 'preview' }); toast('Rendering a draft of this scene. You can go on working.'); });
$('quick').onclick = $('requick').onclick = quick; $('jobchip').onclick = guard(() => C && showTab('render'));
$('makeall').onclick = guard(() => startJob({ episodes: outline.chapters.flatMap(c => c.episodes.map(e => e.id)) }));

const word = { none: 'missing', old: 'outdated', ok: 'done' };
function tally(list, key) { const n = list.length, ok = list.filter(s => status4.scenes[s.id]?.[key] === 'ok').length, old = list.filter(s => status4.scenes[s.id]?.[key] === 'old').length; return { text: `${ok} of ${n}` + (old ? `, ${old} outdated` : ''), state: ok === n ? 'ok' : old ? 'old' : 'none' }; }
async function drawMake() {
  const c = C, q = $('quality').value, st = await api(`/api/${c.id}/status?q=${q}`); if (C !== c || $('quality').value !== q) return; status4 = st;
  $('eplist').replaceChildren(...outline.chapters.flatMap(ch => [el('h2', { textContent: `${ch.id} · ${ch.title}` }), ...ch.episodes.map(e => {
    const list = scenes.filter(s => s.episode === e.id), v = st.videos[e.id] || { state: 'none' }, clips = tally(list, 'clip'), voice = tally(list, 'voice'), total = list.reduce((t, s) => t + s.duration, 0), shown = open4.has(e.id), busy = working().some(j => j.course === C.id && j.videos.some(x => x.id === e.id && x.state !== 'done'));
    const toggle = button(shown ? '▾' : '▸', `Scenes of episode ${e.id}`, () => { shown ? open4.delete(e.id) : open4.add(e.id); guard(drawMake)(); }, { className: 'link fold' }); toggle.setAttribute('aria-expanded', shown);
    const cell = (name, t, what) => el('span', { className: 'cell' }, mark2(name, t.state, what), ` ${what} ${t.text}`);
    return el('div', { className: 'episode' }, toggle, el('div', {}, el('strong', { textContent: `${e.id} · ${e.title}` }), el('p', { className: 'muted', textContent: `${list.length} scenes · ${clock(total).slice(0, -2)} min` })), cell('mic', voice, 'Voice'), cell('film', clips, 'Scenes'), el('span', { className: 'cell video ' + v.state, textContent: { none: 'No video yet', old: 'Video is outdated', ok: 'Video is ready' }[v.state] }),
      el('div', { className: 'tools' }, ...(v.state !== 'none' ? [button('Play', `Play the video of episode ${e.id}`, () => watch(e, q, v)), button('Show file', 'Show the video in its folder', guard(() => api(`/api/${C.id}/show`, { method: 'POST', body: JSON.stringify({ quality: q, episode: e.id }) })))] : []), button(busy ? 'In progress' : v.state === 'none' ? 'Make video' : v.state === 'old' ? 'Update video' : 'Make again', `Make the video of episode ${e.id}`, guard(() => startJob({ episodes: [e.id] })), { disabled: busy })),
      ...(shown ? [el('ul', {}, ...list.map(s => { const x = st.scenes[s.id] || {}; return el('li', {}, mark2('mic', x.voice || 'none', 'Voice-over'), mark2('film', x.clip || 'none', 'Scene'), el('button', { className: 'link', textContent: `${s.id} · ${s.title}`, title: 'Open in Write', onclick: guard(async () => { await showTab('write'); $('episode').value = s.episode; await openScene(s.id); }) }), el('span', { className: 'muted', textContent: `voice ${word[x.voice]}, scene ${word[x.clip]}` }), button('Render again', `Render scene ${s.id} again`, guard(() => startJob({ scenes: [s.id], force: true })))); }))] : []));
  })]));
}
function watch(e, q, v) { const video = el('video', { src: `/api/${C.id}/video/${q}/${e.id}?v=${v.time}`, controls: true, autoplay: true, className: 'watch' }); ask(`${e.id} · ${e.title}`, [video], 'Close', async () => { }).then(() => { video.pause(); video.removeAttribute('src'); }); $('ask').querySelector('.cancel').hidden = true; $('ask').addEventListener('close', () => $('ask').querySelector('.cancel').hidden = false, { once: true }); }

function progress4(j) { const all = j.scenes.reduce((t, s) => t + s.seconds, 0) + j.videos.length * 15, done = j.scenes.reduce((t, s) => t + (s.state === 'waiting' ? 0 : s.state === 'running' ? s.seconds * .3 : s.seconds), 0) + j.videos.filter(v => !['waiting', 'running'].includes(v.state)).length * 15; return done / Math.max(1, all); }
function describe(j) { const n = j.scenes.length, done = j.scenes.filter(s => !['waiting', 'running'].includes(s.state)).length, v = j.videos.find(v => v.state === 'running'); return j.state === 'waiting' ? 'Waiting' : j.paused ? 'Paused while you record' : v ? `Putting video ${v.id} together` : `Scene ${Math.min(n, done + 1)} of ${n}`; }
function drawJobs() {
  const on = working(), first = on.at(-1), chip = $('jobchip'); chip.hidden = !first; if (first) { chip.querySelector('i b').style.width = progress4(first) * 100 + '%'; chip.querySelector('span').textContent = describe(first) + (first.left ? ` · about ${minutes(first.left)} left` : ''); }
  const box = $('job'), shown = on.length ? on : jobs.slice(0, 1).filter(j => !drawJobs.closed.has(j.id)); box.hidden = !shown.length;
  box.replaceChildren(...shown.toReversed().map(j => {
    const bad = [...j.scenes, ...j.videos].filter(x => x.state === 'error'), busy = on.includes(j), bar = el('i', { className: 'bar' }, el('b')); bar.firstChild.style.width = (busy ? progress4(j) * 100 : 100) + '%'; const made = j.videos.filter(v => v.state === 'done').length;
    return el('div', { className: 'job ' + j.state }, el('strong', { textContent: busy ? describe(j) : { done: made ? `${made} video${made > 1 ? 's' : ''} finished` : 'Finished', stopped: 'Stopped', error: `Finished with ${bad.length} problem${bad.length > 1 ? 's' : ''}` }[j.state] }), el('span', { className: 'muted', textContent: `${j.courseTitle} · ${$('quality').querySelector(`[value=${j.quality}]`).textContent}` + (busy && j.left ? ` · about ${minutes(j.left)} left` : '') }), bar, busy ? button('Stop', 'Stop rendering', guard(async () => { await api(`/api/jobs/${j.id}/stop`, { method: 'POST', body: '{}' }); await poll.now(); })) : button('Close', 'Close this message', () => { drawJobs.closed.add(j.id); drawJobs(); }),
      ...(bad.length ? [el('ul', {}, ...bad.map(x => el('li', {}, el('strong', { textContent: x.id + ' ' }), x.error + ' ', ...(x.title ? [button('Show details', 'Show details', guard(async () => report(`Scene ${x.id} could not be rendered`, x.error, [], (await api(`/api/${j.course}/log/${j.quality}/${x.id}`)).log)), { className: 'link' })] : [])))) ] : []));
  }));
}
drawJobs.closed = new Set();
async function refreshClip() { // a new clip of the open scene is there; do not touch a running recording
  if (live || !S || S.stale) return; const id = S.id, course = S.course, s = await api(url('scene', id)); if (!S || S.id !== id || S.course !== course || live) return; S.clip = s.clip; S.clipOld = s.clipOld; drawClip(); if (tab === 'write' && !W?.dirty && $('w-img').hidden && $('w-video').paused) showPreview();
}
async function poll() { await poll.now().catch(() => { }); clearTimeout(poll.t); poll.t = setTimeout(poll, working().length ? 1000 : 8000); }
poll.now = async () => {
  const key = list => list.map(j => j.id + j.state + j.scenes.map(s => s.state[0]).join('') + j.videos.map(v => v.state[0]).join('')).join(), ends = list => list.map(j => j.scenes.filter(s => s.state === 'done').length + '.' + j.videos.map(v => v.state).join() + j.state).join(), before = jobs, was = working().length; jobs = await api('/api/jobs'); drawJobs();
  if (poll.t && working().length && !was) { clearTimeout(poll.t); poll.t = setTimeout(poll, 1000); }
  if (ends(before) !== ends(jobs) && C && before.length + jobs.length) { if (!live) await loadScenes(); if (tab === 'render') await drawMake(); if (S && jobs.some(j => j.course === S.course && j.scenes.some(s => s.id === S.id && s.state === 'done'))) await refreshClip(); }
};
addEventListener('pagehide', () => navigator.sendBeacon('/api/bye', 'x'));
