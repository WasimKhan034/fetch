# Case study: building Fetch

## The problem
An LLM doesn't learn between chats. Its weights never change, and every new conversation starts blank. The goal was to "train" Claude on YouTube videos, so that a later question about AI consulting gets a better answer than it would without them. Nothing was to be stored on the user's laptop.

## Design
- **Memory as files, not weights.** Each video becomes a full teach-back note plus a merge into a short topic playbook. Everything lives in this git repo, so it's versioned, diffable and free to store.
- **Progressive disclosure, following the open [Agent Skills](https://agentskills.io) pattern.** An agent always sees only a one-line skill description (~50 words). When a question matches, it reads one playbook (~700 words). It opens a full note only when it needs detail. Unrelated questions cost almost nothing extra.
- **Distil, don't retrieve.** Raw transcripts are thrown away. The playbook holds the reusable judgment (frameworks, caveats, traps), which a vector search over transcript chunks wouldn't surface.
- **Evals at two levels.**
  1. *Ingestion:* did the notes capture the video? A blind grader builds its own answer key from the transcript first.
  2. *Impact:* do answers get better? This is the report card: plain Claude vs Claude + Fetch, judged blind.

## What broke, and what changed
| Failure | Cause | Fix |
|---|---|---|
| ~30 tool calls before the first transcript | YouTube blocks cloud IPs, and the desktop shell shares the same network allowlist (HTTP 403). WebFetch and Apify were dead ends too. | A one-call in-page browser script (`tools/extract-transcript.js`). The second video took 1 call and 3.7 s. Dead routes are listed in the skill so they're never retried. |
| YouTube's caption API returned empty bodies | The timedtext endpoint now needs a proof-of-origin token | Read the rendered transcript panel instead |
| Transcript came back at 2× the expected size | YouTube renders two copies of the transcript panel | Read only the first list. This halved the tokens. |
| Notes couldn't be saved to Notion | The free workspace hit its block limit | Moved storage to GitHub |
| Notes saved to the laptop were unwanted | The user had no disk space | Deleted them; the repo is now the only store |
| Summaries "upgraded" hedges into rules ("can build 20–30" → "build 20–30") | The summarizer drops the speaker's uncertainty | Added accuracy rules: keep hedges, anchor timestamps, label metadata as coming from the page |
| The grader cost more than learning itself (~131k tokens, 4 min) | A fresh agent has large fixed overhead | Evals run on demand, using a cheaper judge model; one agent per arm, not one per question |

## Results
- **Ingestion eval:** 12/12 and 11/11 must-know points; 19/19 stated facts correct. See [evals/2026-11-01-first-run.md](../evals/2026-11-01-first-run.md).
- **Impact eval:** see the report card in [evals/report-cards/](../evals/report-cards/).
