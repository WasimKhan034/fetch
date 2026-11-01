"""Unblind the judge's verdicts and build the report card (markdown + JSON)."""
import json, sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
questions = {q["id"]: q for q in json.loads((root / "questions.json").read_text())}
key = json.loads((root / "key.json").read_text())
verdicts = json.loads((root / "judgments.json").read_text())

rows = []
for v in verdicts:
    k = key[v["pair_id"]]
    f, p = k["fetch_side"], ("Y" if k["fetch_side"] == "X" else "X")
    winner = {"tie": "tie", f: "fetch", p: "plain"}[v["winner"]]
    used = (k["fetch_used"] or "").lower()
    loaded = any(s in used for s in ("video-knowledge", "fetch", "playbook", "index.md"))
    rows.append({"qid": k["qid"], "run": k["run"], "type": questions[k["qid"]]["type"],
                 "fetch": v[f"{f}_score"], "plain": v[f"{p}_score"], "winner": winner,
                 "fetch_loaded": loaded, "note": v.get("note", "")})

def summary(rs):
    n = len(rs)
    return {"n": n, "fetch_avg": round(mean(r["fetch"] for r in rs), 1), "plain_avg": round(mean(r["plain"] for r in rs), 1),
            "fetch_wins": sum(r["winner"] == "fetch" for r in rs), "plain_wins": sum(r["winner"] == "plain" for r in rs),
            "ties": sum(r["winner"] == "tie" for r in rs)}

scored = [r for r in rows if r["type"] != "control"]
overall = summary(scored)
by_type = defaultdict(list); by_q = defaultdict(list)
for r in scored:
    by_type[r["type"]].append(r); by_q[r["qid"]].append(r)
control = [r for r in rows if r["type"] == "control"]
trigger = sum(r["fetch_loaded"] for r in scored)

out = {"overall": overall, "by_type": {t: summary(rs) for t, rs in by_type.items()},
       "by_question": {q: summary(rs) for q, rs in sorted(by_q.items())},
       "trigger_rate": f"{trigger}/{len(scored)}",
       "control_loaded_fetch": f"{sum(r['fetch_loaded'] for r in control)}/{len(control)}",
       "rows": rows}
(root / "report.json").write_text(json.dumps(out, indent=1))

pct = lambda a, b: f"{round(100 * a / b)}%" if b else "n/a"
md = ["| | Plain Claude | Claude + Fetch |", "|---|---|---|",
      f"| Avg score (/10) | {overall['plain_avg']} | **{overall['fetch_avg']}** |",
      f"| Head-to-head wins | {overall['plain_wins']} ({pct(overall['plain_wins'], overall['n'])}) | **{overall['fetch_wins']} ({pct(overall['fetch_wins'], overall['n'])})** |",
      f"| Ties | {overall['ties']} | |",
      f"| Fetch loaded when relevant | n/a | {trigger}/{len(scored)} |",
      f"| Fetch loaded on the control (should be 0) | n/a | {out['control_loaded_fetch']} |", "",
      "| Question type | n | Plain avg | Fetch avg | Fetch wins |", "|---|---|---|---|---|"]
for t, s in out["by_type"].items():
    md.append(f"| {t} | {s['n']} | {s['plain_avg']} | {s['fetch_avg']} | {s['fetch_wins']}/{s['n']} |")
md += ["", "| Question | Plain avg | Fetch avg | Fetch wins |", "|---|---|---|---|"]
for q, s in out["by_question"].items():
    md.append(f"| {q} ({questions[q]['type']}) | {s['plain_avg']} | {s['fetch_avg']} | {s['fetch_wins']}/{s['n']} |")
(root / "report.md").write_text("\n".join(md) + "\n")
print("\n".join(md))
