---
name: learn-youtube-video
description: Use when the user shares a YouTube link and asks to learn, watch, summarize or teach back the video. It pulls the transcript for free in the browser, teaches it back and saves the lessons to his Fetch GitHub repo.
---

# Fetch: learn a YouTube video

The goal: get the full transcript for free, teach it back, and save the lessons to Wasim's repo `WasimKhan034/fetch`, so later chats can use them through the video-knowledge skill.

**Never save files on the user's computer.** He has no space for them.

## Dead routes: don't try them
- **WebFetch, the cloud workspace shell, and transcript websites:** YouTube blocks cloud servers.
- **The desktop shell (device_bash):** it goes through the same network allowlist, so YouTube returns 403.
- **YouTube's caption API** (`captionTracks` baseUrl): it returns an empty body.
- **Apify and other paid services:** only if the user asks.

## 1. Get the transcript: one browser call
Use the built-in browser (`Claude_Browser__*`; it's the preferred browser) or Claude in Chrome. Load that browser's skill and tools first.

1. Open the video with `preview_start`.
2. Run the repo's `tools/extract-transcript.js` with `javascript_tool`, replacing `VIDEO_ID`. It is copied below so this skill works without the repo.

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
- `no transcript`: the video has no captions. Ask the user to upload the audio or video file.
- Neither browser is reachable: ask the user to open this chat in the Claude desktop app with the computer awake, or to paste the transcript (description → Show transcript → copy).

## 2. Teach it back
Read the whole transcript before writing, and write in your own words.

**Sections:** The point · Walkthrough (in order, with timestamps) · Frameworks/steps/numbers · Do this next · Pinch of salt · Check yourself (5 questions).

**Accuracy rules** (these came from the blind eval):
- Label the title, date and channel as coming from the page, not the transcript.
- Keep the speaker's hedges. "Can", "probably" and "fine either way" must not become rules in the action items.
- Anchor every timestamp to where the content actually is. Check any claim about the video's structure or where something came from against the transcript.
- Fix ASR errors: "cloud" or "clot" usually means Claude, and names get mangled. Flag anything shown on screen that the transcript can't capture.

In chat, give a phone-readable tight version.

## 3. Save to Fetch
1. Get push access: call `mcp__claude-code-remote__add_repo` (owner `WasimKhan034`, repo `fetch`, access `push`). If `fetch` isn't found, use the repo's old name, `video-knowledge`. Clone it with `--depth 1`.
2. Write `notes/<slug>.md` once, with the full teach-back. Never retype content to move it.
3. Merge the lessons into the matching `playbooks/<topic>.md` with **small edits**: add or adjust only the lines this video changes, and add a Sources line. Create a new playbook only for a new topic. Keep each playbook under ~700 words.
4. Update `INDEX.md` and append a row to `metrics/ingestion.csv` (tool calls, in-page seconds, words).
5. Commit and push to `main`, then send the notes to the user with SendUserFile.
6. **If the video opened a new topic:** read the video-knowledge skill's SKILL.md and propose an improvement that adds the topic to its description, its playbook map and its quick recall. Also update `skills/` in the repo.

**If repo access fails:** relay the reason, send the notes as a file in chat, and stop.

Raw transcripts never go in the repo.

## 4. Evals (only when the user asks)
- **Ingestion check** (did the notes capture the video?): run a two-phase blind grader subagent on the sonnet model.
  - Phase 1: it pulls the transcript itself and writes an answer key.
  - Phase 2: continue it with SendMessage and have it grade the notes.
  - Save the result to `evals/<date>-<slug>.md`.
- **Report card** (do answers get better?): follow `evals/README.md`. Run the question bank with plain vs Fetch answerers (one agent per arm per run) and a blind judge on a different model, then score with `evals/harness/`. Save the result to `evals/report-cards/<date>.md`.

## 5. Finish
Give the tight teach-back, the notes file, a one-line confirmation of what was pushed, and one offer.
