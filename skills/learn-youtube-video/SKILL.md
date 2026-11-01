---
name: learn-youtube-video
description: Use when Wasim shares a YouTube link and asks to learn, watch, summarize or teach back the video. It pulls the transcript for free in the browser, gives him a quick TL;DR and saves notes to his Fetch knowledge base on GitHub.
---

# Fetch: learn a YouTube video

Wasim sends videos he doesn't want to sit through. Learn the video, give him the gist, and save it so he can ask about it later. A normal run is transcript → TL;DR → notes → push, and takes about 1–2 minutes. Don't run evals unless he asks.

**Never save files on his computer.** He has no space for them.

## Dead routes: don't try them
- **WebFetch, the cloud workspace shell, and transcript websites:** YouTube blocks cloud servers.
- **The desktop shell (device_bash):** it goes through the same network allowlist, so YouTube returns 403.
- **YouTube's caption API** (`captionTracks` baseUrl): it returns an empty body.
- **Apify and other paid services:** only if he asks.

## 1. Get the transcript: one browser call
Use the built-in browser (`Claude_Browser__*`; it's the preferred browser) or Claude in Chrome. Load that browser's skill and tools first.

1. Open the video with `preview_start`.
2. Run the script below with `javascript_tool`, replacing `VIDEO_ID`. It is also in the repo at `tools/extract-transcript.js`.

   The script waits for the player, pauses the video, opens the transcript, keeps only the **first** transcript list (YouTube renders two copies), strips "uh"/"um", and adds one timestamp per minute. It returns metadata plus the full text in about 4 seconds.
```
const VID='VIDEO_ID';
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const until=async(fn,ms=20000)=>{const t0=Date.now();while(Date.now()-t0<ms){const v=fn();if(v)return v;await sleep(300);}return null;};
await until(()=>document.querySelector('#movie_player')?.getPlayerResponse?.()?.videoDetails?.videoId===VID);
const pause=()=>document.querySelector('video')?.pause(); pause(); setTimeout(pause,1500); setTimeout(pause,4000);
const pr=document.querySelector('#movie_player').getPlayerResponse(); const vd=pr.videoDetails||{}; const mf=pr.microformat?.playerMicroformatRenderer||{};
(await until(()=>document.querySelector('#description-inline-expander #expand')))?.click();
const btn=await until(()=>[...document.querySelectorAll('button')].find(b=>/show transcript/i.test(b.innerText||b.getAttribute('aria-label')||'')&&b.getBoundingClientRect().width>0));
btn?.click();
const list=await until(()=>{const l=document.querySelector('ytd-transcript-segment-list-renderer');return l&&l.querySelectorAll('ytd-transcript-segment-renderer').length?l:null;});
if(!list){({error:'no transcript',title:vd.title,foundButton:!!btn})}else{
const segs=[...list.querySelectorAll('ytd-transcript-segment-renderer')].map(s=>[s.querySelector('.segment-timestamp')?.innerText.trim()||'',(s.querySelector('.segment-text')?.innerText||'').replace(/\b(uh|um)\b,?\s*/gi,'').replace(/\s+/g,' ').trim()]);
const toSec=ts=>ts.split(':').reduce((a,v)=>a*60+(+v),0);
let out='',last=-60; for(const [ts,tx] of segs){const t=toSec(ts); if(t-last>=60){out+=`\n[${ts}] `;last=t;} out+=tx+' ';}
out=out.trim();
({meta:{title:vd.title,channel:vd.author,seconds:+vd.lengthSeconds,published:mf.publishDate},words:out.split(/\s+/).length,text:out}) }
```
3. Close your tab with `tabs_close`.

**If it fails:**
- `no transcript`: the video has no captions. Ask him to upload the audio or video file.
- Neither browser is reachable: ask him to open this chat in the Claude desktop app with the computer awake, or to paste the transcript (description → Show transcript → copy).

## 2. TL;DR in chat
Read the whole transcript, then reply with 5–8 phone-readable bullets:
- what the video is about, in one line
- the key ideas
- anything to take with a pinch of salt

End with the link to the full notes.

## 3. Save notes
1. Get push access: call `mcp__claude-code-remote__add_repo` (owner `WasimKhan034`, repo `fetch`, access `push`). If `fetch` isn't found, use the old name, `video-knowledge`. Clone with `--depth 1`, or reuse a clone you already have.
2. Write `notes/<slug>.md` once, in your own words, without pasting the transcript:
   - **Header:** title, channel, length and published date (from the page), URL, date learned.
   - **The point:** one or two sentences.
   - **Key ideas:** each with its `[m:ss]` timestamp, so every claim traces back to the moment it was said.
   - **Numbers, tools and names** mentioned.
   - **Pinch of salt:** opinions, sales pitches, unverified claims, and anything shown on screen that the transcript misses.
3. Add a row to the Videos table in `INDEX.md`: date learned, video link and channel, topic, one-line takeaway, notes link.
4. Playbooks:
   - If the topic already has one, add only what's new with a small edit.
   - When a topic gets its second video, create a short playbook (under ~700 words) that combines them, and list it in `INDEX.md`.
5. Commit and push to `main`.
6. **New topic?** If the topic isn't in the video-knowledge skill's description, read that skill's SKILL.md and propose an improvement that adds it.

**Accuracy rules:**
- Keep the speaker's hedges ("can", "probably").
- Anchor timestamps to where the content actually is.
- Fix ASR errors ("cloud" or "clot" usually means Claude, and names get mangled).

**If repo access fails:** send the notes as a file in chat and say why.

## Only if he asks
Quality checks and report cards: follow `evals/README.md` in the repo.

## Finish
Give the TL;DR, the notes link, and the line "Ask me about it anytime."
