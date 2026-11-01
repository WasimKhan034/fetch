// One-shot YouTube transcript extractor.
// Run in the video's tab with the browser's javascript tool (built-in browser or Claude in Chrome).
// Replace VIDEO_ID. Returns { meta, words, text }. Text keeps one timestamp per minute
// and drops "uh"/"um". Uses only the FIRST transcript list, because YouTube renders two copies.
const VID = 'VIDEO_ID';
const sleep = ms => new Promise(r => setTimeout(r, ms));
const until = async (fn, ms = 20000) => { const t0 = Date.now(); while (Date.now() - t0 < ms) { const v = fn(); if (v) return v; await sleep(300); } return null; };
await until(() => document.querySelector('#movie_player')?.getPlayerResponse?.()?.videoDetails?.videoId === VID);
const pause = () => document.querySelector('video')?.pause(); pause(); setTimeout(pause, 1500); setTimeout(pause, 4000);
const pr = document.querySelector('#movie_player').getPlayerResponse();
const vd = pr.videoDetails || {}; const mf = pr.microformat?.playerMicroformatRenderer || {};
(await until(() => document.querySelector('#description-inline-expander #expand')))?.click();
const btn = await until(() => [...document.querySelectorAll('button')].find(b => /show transcript/i.test(b.innerText || b.getAttribute('aria-label') || '') && b.getBoundingClientRect().width > 0));
btn?.click();
const list = await until(() => { const l = document.querySelector('ytd-transcript-segment-list-renderer'); return l && l.querySelectorAll('ytd-transcript-segment-renderer').length ? l : null; });
if (!list) { ({ error: 'no transcript', title: vd.title, foundButton: !!btn }) } else {
  const segs = [...list.querySelectorAll('ytd-transcript-segment-renderer')].map(s => [
    s.querySelector('.segment-timestamp')?.innerText.trim() || '',
    (s.querySelector('.segment-text')?.innerText || '').replace(/\b(uh|um)\b,?\s*/gi, '').replace(/\s+/g, ' ').trim()
  ]);
  const toSec = ts => ts.split(':').reduce((a, v) => a * 60 + (+v), 0);
  let out = '', last = -60;
  for (const [ts, tx] of segs) { const t = toSec(ts); if (t - last >= 60) { out += `\n[${ts}] `; last = t; } out += tx + ' '; }
  out = out.trim();
  ({ meta: { title: vd.title, channel: vd.author, seconds: +vd.lengthSeconds, published: mf.publishDate }, words: out.split(/\s+/).length, text: out })
}
