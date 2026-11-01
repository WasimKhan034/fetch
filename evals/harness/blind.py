"""Pair plain vs Fetch answers per run and question, shuffle them into X/Y, and write
pairs.json (what the judge sees) and key.json (which side is Fetch; never shown to the judge)."""
import json, random, re, sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
questions = {q["id"]: q for q in json.loads((root / "questions.json").read_text())}
rng = random.Random(20261101)
pairs, key = [], {}

def load(arm, run):
    data = json.loads((root / "answers" / f"{arm}_r{run}.json").read_text())
    return {a["id"]: a for a in data}

def clean(text):
    # Drop any trailing self-report lines so the judge can't see tool use.
    return re.sub(r"\n*\s*(Used|Tools used|Sources used)\s*:.*$", "", text, flags=re.I | re.S).strip()

runs = sorted({int(p.stem.split("_r")[1]) for p in (root / "answers").glob("plain_r*.json")})
for run in runs:
    plain, fetch = load("plain", run), load("fetch", run)
    for qid, q in questions.items():
        if qid not in plain or qid not in fetch:
            continue
        pid = f"r{run}-{qid}"
        fetch_is_x = rng.random() < 0.5
        x, y = (fetch[qid], plain[qid]) if fetch_is_x else (plain[qid], fetch[qid])
        pairs.append({"pair_id": pid, "qid": qid, "question": q["question"], "must_hit": q["must_hit"],
                      "X": clean(x["answer"]), "Y": clean(y["answer"])})
        key[pid] = {"fetch_side": "X" if fetch_is_x else "Y", "fetch_used": fetch[qid].get("used", ""),
                    "plain_used": plain[qid].get("used", ""), "qid": qid, "run": run}

rng.shuffle(pairs)
(root / "pairs.json").write_text(json.dumps(pairs, indent=1))
(root / "key.json").write_text(json.dumps(key, indent=1))
print(f"{len(pairs)} pairs from runs {runs}")
