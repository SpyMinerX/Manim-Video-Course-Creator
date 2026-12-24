// Pure audio functions (no DOM), shared by the page and tests/test_recorder.py (run with Node).
globalThis.DSP = (() => {
  const RATE = 48000, FADE = 0.01, db = x => 20 * Math.log10(Math.max(x, 1e-6));

  function encodeWav(x) { // mono, 24 bit
    const v = new DataView(new ArrayBuffer(44 + x.length * 3)), s = (o, t) => [...t].forEach((c, i) => v.setUint8(o + i, c.charCodeAt(0)));
    s(0, 'RIFF'); v.setUint32(4, 36 + x.length * 3, true); s(8, 'WAVEfmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true);
    v.setUint32(24, RATE, true); v.setUint32(28, RATE * 3, true); v.setUint16(32, 3, true); v.setUint16(34, 24, true); s(36, 'data'); v.setUint32(40, x.length * 3, true);
    for (let i = 0, o = 44; i < x.length; i++, o += 3) {
      const n = Math.round(Math.max(-1, Math.min(1, x[i])) * 8388607);
      v.setUint8(o, n & 255); v.setUint8(o + 1, (n >> 8) & 255); v.setUint8(o + 2, (n >> 16) & 255);
    }
    return v.buffer;
  }

  // Loudness per 10 ms frame in dB
  function envelope(x) {
    const n = RATE / 100, e = new Float32Array(Math.ceil(x.length / n));
    for (let f = 0; f < e.length; f++) {
      let sum = 0; const end = Math.min(x.length, (f + 1) * n);
      for (let i = f * n; i < end; i++) sum += x[i] * x[i];
      e[f] = Math.max(-80, db(Math.sqrt(sum / (end - f * n))));
    }
    return e;
  }

  // Centre of the quietest 120 ms within +-0.7 s of a key press, limited to (lo, hi)
  function snap(env, t, lo, hi) {
    const a = Math.max(0, Math.round(Math.max(lo, t - .7) * 100)), b = Math.min(env.length, Math.round(Math.min(hi, t + .7) * 100)), w = 12;
    let best = Infinity, at = t;
    for (let f = a; f + w <= b; f++) {
      let sum = 0; for (let i = f; i < f + w; i++) sum += env[i];
      const cost = sum / w + Math.abs((f + w / 2) / 100 - t) * 4; // prefer pauses close to the key press
      if (cost < best) { best = cost; at = (f + w / 2) / 100; }
    }
    return at;
  }

  function threshold(env) {
    const s = Float32Array.from(env).sort(), floor = s[Math.floor(s.length * .1)], speech = s[Math.floor(s.length * .95)];
    return Math.max(-60, floor + .3 * (speech - floor));
  }

  // Marks [{start,end}] from key presses or speech recognition -> boundaries in the pauses, silence trimmed off, lines without
  // speech dropped. words: [{start,end}] as recognised, or null without recognition. They tell speech from other sounds.
  function refineMarks(x, marks, words = null) {
    const env = envelope(x), thr = threshold(env), out = marks.map(m => ({ ...m }));
    const mid = w => (w.start + w.end) / 2;
    for (let i = 1; i < out.length; i++) {
      const t = marks[i].start, before = (words || []).filter(w => mid(w) < t).at(-1), after = (words || []).find(w => mid(w) >= t);
      const lo = Math.max(out[i - 1].start + .15, before ? before.end - .05 : 0), hi = Math.min(marks[i].end, after ? after.start + .05 : Infinity);
      out[i].start = out[i - 1].end = hi - lo > .14 ? snap(env, Math.min(hi, Math.max(lo, t)), lo, hi) : hi > lo ? (lo + hi) / 2 : t;
    }
    return out.map(m => {
      const said = (words || []).filter(w => mid(w) >= m.start && mid(w) < m.end);
      const f0 = Math.round(Math.max(m.start, said.length ? said[0].start - .3 : 0) * 100), f1 = Math.min(env.length, Math.round(Math.min(m.end, said.length ? said.at(-1).end + .4 : Infinity) * 100));
      if (words && !said.length && env.slice(f0, f1).filter(e => e > thr).length < 40) return null; // a click or a bump
      // Speech = at least 100 ms of sound within 200 ms, looking into the line. Key clicks next to the microphone are shorter.
      const loud = (f, dir) => { let n = 0; if (env[f] > thr) for (let k = 0; k < 20; k++) { const j = f + k * dir; if (j >= f0 && j < f1 && env[j] > thr) n++; } return n >= 10; };
      let a = f0, b = f1 - 1;
      while (a < f1 && !loud(a, 1)) a++;
      if (a >= f1) return null;
      while (b > a && !loud(b, -1)) b--;
      if (said.length) { // stop at the first 100 ms of quiet outside the words: what follows is a click, not speech
        const quiet = (f, dir) => { for (let k = 0; k < 10; k++) if (env[f + k * dir] > thr) return false; return true; };
        for (let f = Math.round((said.at(-1).end - .03) * 100); f < b; f++) if (quiet(f, 1)) { b = f; break; }
        for (let f = Math.round((said[0].start + .03) * 100); f > a; f--) if (quiet(f, -1)) { a = f; break; }
      }
      return { ...m, start: Math.max(m.start, a / 100 - .1), end: Math.min(m.end, (b + 1) / 100 + .18) };
    }).filter(Boolean);
  }

  // Quietest 0.4 s of a take, used to fill pauses: pure digital silence between lines sounds like a dropout
  function roomTone(x) {
    const env = envelope(x), w = 40; if (env.length < w + 1) return null;
    let sum = 0, best = Infinity, at = 0;
    for (let f = 0; f < env.length - 1; f++) { sum += env[f]; if (f >= w) sum -= env[f - w]; if (f >= w - 1 && sum < best) { best = sum; at = f - w + 1; } }
    const tone = x.slice(at * 480, (at + w) * 480);
    return best / w < -40 ? tone : null; // no quiet spot found: rather silence than looped speech
  }
  function addTone(out, tone, a, b) { // short overlapping grains from random positions, so the loop is not audible
    if (!tone) return;
    const g = 9600, h = g / 2;
    for (let p = a - h; p < b; p += h) {
      const o = Math.floor(Math.random() * (tone.length - g));
      for (let i = Math.max(0, a - p); i < g && p + i < b; i++) {
        const edge = Math.min(1, (p + i - a) / 480, (b - p - i) / 480);
        out[p + i] += tone[o + i] * Math.sin(Math.PI * i / g) * edge;
      }
    }
  }

  // lines: [{pieces:[{x,start,end}], pause}] -> {audio, lines:[{start,end}], parts:[{piece,at,start,end}]}: which piece is heard when. Pieces of one line are joined with a crossfade.
  function renderCut(lines, { lead = .3, tail = .3, tone = null } = {}) {
    const n = t => Math.round(t * RATE), f = n(FADE), place = [], times = [], parts = []; let pos = n(lead), gaps = [[0, pos]];
    lines.forEach((l, k) => {
      const from = pos;
      l.pieces.forEach((p, i) => {
        const a = Math.max(0, n(p.start)), b = Math.min(p.x.length, n(p.end)); if (b - a < 2 * f) return;
        if (i && pos > from) pos -= f;
        parts.push({ piece: p, at: pos / RATE, start: a / RATE, end: b / RATE }); place.push([p.x, a, b, pos]); pos += b - a;
      });
      times.push({ start: from / RATE, end: pos / RATE });
      const q = pos + n(k === lines.length - 1 ? tail : l.pause); gaps.push([pos, q]); pos = q;
    });
    const audio = new Float32Array(pos);
    for (const [x, a, b, at] of place) for (let i = 0; i < b - a; i++) audio[at + i] += x[a + i] * Math.min(1, i / f, (b - a - i) / f);
    if (tone) for (const [a, b] of gaps) addTone(audio, tone, Math.max(0, a - f), Math.min(pos, b + f));
    return { audio, lines: times, parts };
  }
  // Takes the range a..b (seconds) out of pieces [{start,end}] of one recording; leftovers under 50 ms are dropped
  const cutOut = (pieces, a, b) => pieces.flatMap(p => b <= p.start || a >= p.end ? [p] : [{ ...p, end: Math.min(p.end, a) }, { ...p, start: Math.max(p.start, b) }].filter(q => q.end - q.start >= .05));
  // gaps[i]: seconds before line i. Moves line i by d; the lines after it keep their place as long as there is room, or all move along.
  const moveLine = (gaps, i, d, all = false) => { const g = [...gaps]; d = Math.max(d, -g[i]); g[i] += d; if (!all && i + 1 < g.length) g[i + 1] = Math.max(0, g[i + 1] - d); return g.map(v => Math.round(v * 100) / 100); };
  // Time t on the scale with the marks a -> the same place on the scale with the marks b (both rising)
  const warp = (t, a, b) => { let k = 1; while (k < a.length - 1 && t >= a[k]) k++; const l = a[k] - a[k - 1]; return l > 0 ? b[k - 1] + (t - a[k - 1]) / l * (b[k] - b[k - 1]) : b[k - 1]; };
  return { moveLine, warp, cutOut, RATE, db, encodeWav, envelope, refineMarks, roomTone, renderCut };
})();
