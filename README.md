# Fetch 🐕

**A self-training knowledge layer for AI agents.** Send it a YouTube video, and Fetch turns it into eval-checked playbooks that Claude loads on its own whenever a later question needs them. Agents don't learn between chats; Fetch gives them a notebook they read before answering.

| Report card #1 | Plain Claude | Claude + Fetch |
|---|---|---|
| Answer quality (blind-judged, /10) | 7.3 | **8.6** |
| Head-to-head (30 pairs) | 0 wins | **25 wins, 5 ties** |
| Loads when relevant / stays off when not | n/a | **30/30 / 3/3** |

Full results, methodology and limits: [evals/report-cards/2026-11-01.md](evals/report-cards/2026-11-01.md).

## How it works
```mermaid
flowchart LR
    A[YouTube link] -->|one in-page browser call, ~4 s| B[Transcript]
    B --> C[Teach-back notes]
    C -->|blind grader| D{Ingestion eval}
    C -->|small edits| E[Topic playbook]
    E --> F[(GitHub: Fetch)]
    G[Later question] --> H{Matches a topic?}
    H -->|no, ~50 words of overhead| I[Normal answer]
    H -->|yes| J[Load 1 playbook, ~700 words]
    F --> J --> K[Sharper answer]
```
- **Learn.** Send a link and say "learn this." The [`learn-youtube-video`](skills/learn-youtube-video/SKILL.md) skill pulls the transcript with [one browser call](tools/extract-transcript.js), replies with a short TL;DR, saves notes in [`notes/`](notes/) with every key idea timestamped, and adds a row to [INDEX.md](INDEX.md). It takes about 1–2 minutes.
- **Recall.** Ask "what do I know about…?" or anything about a topic you've learned. The [`video-knowledge`](skills/video-knowledge/SKILL.md) skill checks the index and reads only the notes or playbook it needs, even in a brand-new chat.
- **Prove it.** Two levels of [evals](evals/):
  - *Ingestion:* did the notes capture the video? A blind grader builds its own answer key first.
  - *Impact:* do answers improve? The report card compares plain Claude with Claude + Fetch, blind-judged by a different model.

## Design choices
- **Distil, don't retrieve.** Raw transcripts are discarded. Playbooks keep the reusable judgment: frameworks, caveats and traps. Chunk search over transcripts wouldn't surface that.
- **Progressive disclosure.** This follows the open [Agent Skills](https://agentskills.io) format: always-visible one-line descriptions, a playbook loaded on demand, and notes only when needed. Off-topic questions cost almost nothing.
- **Git as memory.** Everything is versioned and diffable. If a new video makes answers worse, it gets reverted. Nothing is stored on the user's machine.
- **Honest numbers.** Every eval's raw data is in [`evals/runs/`](evals/runs/), and `score.py` reproduces the report card from it.

## What's in the knowledge base
See [INDEX.md](INDEX.md). It currently covers AI consulting and FDE (Nick Saraev) and Snowflake Cortex AI SQL.

## Repo map
| Path | What |
|---|---|
| `skills/` | The two agent skills (SKILL.md format) |
| `tools/extract-transcript.js` | One-call YouTube transcript extractor |
| `playbooks/` | Distilled guidance per topic. Agents read these. |
| `notes/` | Full teach-back per video |
| `evals/` | Question bank, harness (blind/score), judge rubric, report cards, raw runs |
| `metrics/ingestion.csv` | Per-video cost and latency |
| `docs/case-study.md` | Design, failures and fixes |

## Results so far
- **Ingestion:** 23/23 must-know points and 19/19 stated facts captured across 2 videos ([eval](evals/2026-11-01-first-run.md)).
- **Impact:** answers rose from 7.3 to 8.6/10, with 25 head-to-head wins, 5 ties and 0 losses ([report card](evals/report-cards/2026-11-01.md)).
- **Latency:** getting a transcript dropped from ~30 tool calls to 1 call (3.7 s), shown in [metrics](metrics/ingestion.csv).
- **Cost of recall:** about +3.1k tokens per covered question in report card #1. The current skill skips the index and the notes to cut this.

## Roadmap
- [ ] **Correction loop:** "that's wrong" gets written into the playbook.
- [ ] **Contradiction and staleness flags** when videos disagree or age.
- [ ] **Weekly quiz** for the human, built from each note's "Check yourself" questions.
- [ ] **More sources:** articles, PDFs and podcasts.
- [ ] **An MCP server** so any agent can search Fetch.
- [ ] **Human-written questions** in the report card, plus a strict length cap.

See [docs/case-study.md](docs/case-study.md) for what broke while building this and how it was fixed.
