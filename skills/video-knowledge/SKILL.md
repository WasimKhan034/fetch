---
name: video-knowledge
description: Use when Wasim asks what he knows or has learned about something, mentions "my videos", "that video" or "my notes", or asks about a topic he has had Claude learn from YouTube (currently AI consulting and automation agencies, forward-deployed engineering, and Snowflake / Cortex AI SQL).
---

# Fetch: recall

Fetch is Wasim's personal knowledge base of YouTube videos he had Claude learn so he didn't have to watch them. It lives in the GitHub repo `WasimKhan034/fetch`. When he asks about something he may have learned, answer from it.

## 1. Find what he's learned
1. Read `INDEX.md`. It's short, and lists every video with its topic and a one-line takeaway. The repo is public, so one request reads it with no setup:
```
curl -s https://raw.githubusercontent.com/WasimKhan034/fetch/main/INDEX.md
```
   Read other files the same way, by swapping in their path. If curl fails, clone instead: `git clone --depth 1 https://github.com/WasimKhan034/fetch`.
2. Open only what the question needs:
   - the topic's playbook, if one exists (it combines several videos)
   - or the video's notes in `notes/`
3. If nothing in the index matches, say so in one line ("Nothing in your videos on this yet") and answer normally.

## 2. Answer
- Answer from what he learned, and say which video each point came from. When it helps, add the timestamp as a link (`youtu.be/<id>?t=<seconds>`).
- For "what do I know about X?", give a short summary across every matching video.
- Keep the notes' caveats, and never present a creator's claims as fact.
- Add general knowledge where it helps, and label it as such.

## 3. If the repo can't be reached
Say so in one line, then answer from the quick recall below or from general knowledge.

## Quick recall (fallback only)
- **AI consulting** (Nick Saraev, Oct 2026):
  - Find the client's bottleneck with numbers at each RACE stage (Reach, Acquire, Convert, Expand) before building anything.
  - Then break the goal into actions, build with human QA, and hand it over as skills the client owns.
  - Test by running ~10 times and scoring each run, and hold a weekly team sync.
- **Snowflake Cortex AI SQL** (Nov 2025):
  - AI functions (transcribe, translate, sentiment, classify, extract, parse document, complete, filter) run LLM work inside plain SQL.
  - Check the current syntax in Snowflake's docs.

## Upkeep
The learn-youtube-video skill adds videos and keeps `INDEX.md` current. When a video brings in a new topic, it proposes adding that topic to this skill's description.
