# Evals

Fetch is measured at two levels.

## 1. Ingestion: did the notes capture the video?
A blind grader pulls the transcript itself and writes an answer key (MUST and NICE points, exact facts, traps) **before** it sees the notes. It then grades the notes for coverage, fact accuracy and errors. Results are in `YYYY-MM-DD-*.md`.

## 2. Impact: do answers actually get better? (the report card)
The same questions go to two contestants:
- **Plain:** Claude from its own knowledge, with no skills, files or web.
- **Fetch:** Claude as normal, free to load the video-knowledge skill and the playbooks.

A judge on a *different* model sees each pair shuffled as X/Y. It scores both answers out of 10 and picks a winner, following [`harness/judge-rubric.md`](harness/judge-rubric.md): ignore length, don't reward naming a source, and penalize fabrication. Each question runs 3 times because model outputs vary.

[`questions.json`](questions.json) holds 11 questions:

| Type | What it checks | Count |
|---|---|---|
| Recall | Is the knowledge retrieved at all? | 2 |
| Application | Does it improve real advice? | 2 |
| Transfer | Do lessons carry over to nearby topics (FDE interviews)? | 1 |
| Trap | Does it keep caveats instead of repeating a creator's claims? | 2 |
| Original | New, harder questions that need judgment, not lookup | 3 |
| Control | An off-topic question; Fetch should **not** load | 1 |

### Run it
1. Create `runs/YYYY-MM-DD/` and copy `questions.json` into it. The copy is a snapshot of the bank used for that run.
2. Answer agents write `runs/YYYY-MM-DD/answers/{plain,fetch}_r{1,2,3}.json` (`[{id, answer, used}]`).
3. Run `python3 evals/harness/blind.py evals/runs/YYYY-MM-DD`. It writes `pairs.json` (for the judge) and `key.json`. Move `key.json` and `answers/` out of the judge's reach until judging is done.
4. The judge reads only the rubric and `pairs.json`, then writes `judgments.json` (`[{pair_id, X_score, Y_score, winner, note}]`).
5. Run `python3 evals/harness/score.py evals/runs/YYYY-MM-DD`. It writes `report.md` and `report.json`.
6. Save the write-up to `report-cards/YYYY-MM-DD.md`.

Every run's raw data stays in `runs/`, so anyone can re-run `score.py` and get the same numbers.

**Cost:** about 7 agents per run (6 answerers and 1 judge). Run it after a topic changes or monthly, not after every video.

### Known limits
- Answers that name a source ("Saraev's RACE") can hint which side used Fetch. The rubric tells the judge to ignore source naming, but the leak can't be fully removed.
- The questions were written by the same system that built the playbooks. Add questions written by people.
- n is small (30 scored pairs), so read the results as directional.
