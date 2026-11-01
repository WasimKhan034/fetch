---
name: video-knowledge
description: Use when Wasim asks about AI consulting, AI automation agencies, forward-deployed engineering (FDE), client discovery or scoping, deploying or evaluating AI for a business, Snowflake or Cortex AI SQL, or other topics in his Fetch knowledge repo.
---

# Fetch: recall

Fetch is Wasim's GitHub repo (`WasimKhan034/fetch`) of distilled lessons from videos he had Claude learn. Use it to give sharper, more concrete answers on these topics.

## 1. Read the fewest files that answer the question
1. If the topic is obvious, go straight to its playbook:
   - AI consulting, agencies, FDE, discovery, scoping, deployment, evals → `playbooks/ai-consulting-fde.md`
   - Snowflake, Cortex AI SQL, LLMs in SQL, unstructured-data analytics → `playbooks/snowflake-cortex-ai-sql.md`
   - Anything else in the description → read `INDEX.md` first.
2. Fetch a single file like this (the repo is public):
```
gh api repos/WasimKhan034/fetch/contents/<path> -H "Accept: application/vnd.github.raw"
```
   If that fails, call `mcp__claude-code-remote__add_repo` (owner `WasimKhan034`, repo `fetch`, access `read`) and retry once. If `fetch` isn't found, use the repo's old name, `video-knowledge`.
3. Open `notes/<video>.md` only for detail: timestamps, exact numbers, or the full walkthrough.

## 2. Answer
- Lead with the playbook's frameworks, applied to the question.
- Say where each framework comes from (e.g. "Nick Saraev's RACE method").
- Mix in general knowledge and keep the playbook's caveats.
- Never present a creator's revenue claims as fact.

## 3. If the repo can't be reached
Answer from the quick recall below, and mention in one line that the full playbook couldn't be loaded.

## Quick recall
**AI consulting and FDE** (from Nick Saraev, Oct 2026). Six steps:
1. Find the bottleneck. Theory of Constraints plus RACE: Reach, Acquire, Convert, Expand. Ask for a number at each stage; the worst relative conversion is the bottleneck.
2. Goal factoring: break the goal down into concrete actions.
3. Build with Claude and connectors, in a safe state, with human QA.
4. Deploy as skills and routines the client owns.
5. Evals: run about 10 times, score each out of 10, average.
6. Weekly team sync: turn the top performer's logs into shared skills.

Only take growth bottlenecks, improve processes that already work, and insist the metric is measured.

**Snowflake Cortex AI SQL** (bootcamp, Nov 2025):
- AI_TRANSCRIBE, AI_TRANSLATE, AI_SENTIMENT, AI_CLASSIFY, AI_EXTRACT, AI_PARSE_DOCUMENT (LAYOUT mode), AI_COMPLETE and AI_FILTER all run inside SQL.
- Patterns: a call-center pipeline (transcribe → translate → sentiment → classify → summarize) and an LLM-as-judge that returns JSON.
- Normalize sentiment scales before comparing them with self-reports.
- Check current syntax in docs.snowflake.com.

## Upkeep
The learn-youtube-video skill adds new videos. When it adds a new topic, it also updates this skill's description, the topic → playbook map and the quick recall.
