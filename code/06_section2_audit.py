"""Section 2 descriptive audit; no recoding, no LLM calls.
Run: python 06_section2_audit.py /path/to/unzipped/replication /path/to/plenary_index.csv
Outputs JSON to stdout. Counts apply to archived rows, not independent arguments.
"""
import csv, json, sys
from pathlib import Path
from collections import Counter
base = Path(sys.argv[1])
plenary = Path(sys.argv[2])
def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))
rows = read(base / "ipcc_full_coded_v1.csv")
positions = read(base / "ipcc_full_priority_positions_v1.csv")
overlap = read(base / "ipcc_overlap_audit_v1.csv")
enb = read(plenary)
ids = {r["Record ID"] for r in rows}
assert len(rows) == len(ids) == 405
assert all(p["Record ID"] in ids for p in positions)
assert len(positions) == 172
umbrella = {r["Record ID"] for r in overlap if r["Role"] == "Umbrella"}
def summarize(rs, ps):
    n = len(rs)
    allowed = {r["Record ID"] for r in rs}
    ps = [p for p in ps if p["Record ID"] in allowed]
    counts = {j:sum(int(r[j]) for r in rs) for j in rs[0] if j.startswith("J:")}
    def priority_count(lst): return len({p["Record ID"] for p in lst})
    return dict(n=n, topics=Counter(r["Primary topic"] for r in rs),
                justification_counts=counts,
                justification_percent={k:round(v/n*100,1) for k,v in counts.items()},
                priority_comments=priority_count(ps),
                priority_comments_percent=round(priority_count(ps)/n*100,1),
                priority_comments_excluding_P09=priority_count([p for p in ps if p["Priority"]!="P09"]),
                priority_comments_excluding_P09_percent=round(priority_count([p for p in ps if p["Priority"]!="P09"])/n*100,1),
                assignments=len(ps), priority_by_direction={k:dict(Counter(p["Direction"] for p in ps if p["Priority"]==k)) for k in sorted({p["Priority"] for p in ps})},
                responses=Counter(r["Response code"] for r in rs),
                author_reported_change=Counter(r["Author-reported change"] for r in rs))
out = {}
for actor in sorted({r["Actor"] for r in rows}):
    subset = [r for r in rows if r["Actor"]==actor]
    out[actor] = dict(all=summarize(subset,positions),
                      exclude_known_umbrella=summarize([r for r in subset if r["Record ID"] not in umbrella],positions),
                      by_source={s:summarize([r for r in subset if r["Source ID"]==s], positions) for s in sorted({r["Source ID"] for r in subset})})
out["overall"] = summarize(rows,positions)
out["known_umbrella_excluded"] = sorted(umbrella)
out["plenary_index"] = {}
for session in sorted({r["Session"] for r in enb}):
    rs = [r for r in enb if r["Session"]==session]
    out["plenary_index"][session] = dict(indexed_rows=len(rs), all_episode_labels=len({r["Episode ID"] for r in rs}), priority_rows=sum(bool(r["Priority codes / direction"]) for r in rs), roles=Counter(r["Role"] for r in rs))
print(json.dumps(out, indent=2))
