"""Record round-2 subtopic-3 screening after the fact (lead, 2026-11-26).
The subagent did not write per-record decisions. Records whose DOI is used in the st3 notes are 'include';
all others are 'not selected' with the reason 'not recorded by the screener' (no reasons invented).
Writes results/st3-pool-r2-screened.csv and a seeded 10 % sample of the not-selected records for the owner's audit."""
import csv, random, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
notes = "".join(Path(p).read_text(encoding="utf-8") for p in
                ["notes/own-voice-round-2/st3-stapedius.md", "notes/own-voice-round-2/st3-gap-round.md"]).lower()
rows = list(csv.DictReader(open("results/st3-pool-r2.csv", encoding="utf-8-sig")))
for r in rows:
    doi = (r["doi"] or "").lower()
    if doi and doi in notes:
        r["decision"], r["reason"] = "include", "used in st3 notes"
    else:
        r["decision"], r["reason"] = "not selected", "not recorded by the screener"
with open("results/st3-pool-r2-screened.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
ns = [r for r in rows if r["decision"] == "not selected"]
random.seed(20261126)
sample = random.sample(ns, max(1, round(len(ns) * 0.1)))
with open("screening/st3-audit-sample-10pct.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["doi", "title", "year", "source", "decision", "reason", "owner_check"])
    w.writeheader()
    for r in sample:
        w.writerow({k: r.get(k, "") for k in ["doi", "title", "year", "source", "decision", "reason"]} | {"owner_check": ""})
print(f"{len(rows)} records: {len(rows)-len(ns)} include, {len(ns)} not selected; audit sample {len(sample)} (seed 20261126)")
