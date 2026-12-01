"""Rerunnable title/abstract pre-screen for subtopic 2 (own-voice perceptual simulation). Single AI screener.
Stage 1: regex for candidate relevance; candidates are then judged by hand-coded decisions in DECISIONS."""
import csv, re, sys, random
sys.stdout.reconfigure(encoding="utf-8")
p = sys.argv[1]
rows = list(csv.DictReader(open(p, encoding="utf-8-sig")))
OV = re.compile(r"own[- ]voice|self[- ]voice|one'?s own voice|recorded voice|hear(ing)? (them|our|one)sel|autophon|self[- ]produced speech|voice as (they|we) hear|own speech", re.I)
SIM = re.compile(r"filter|equali[sz]|simulat|transfer function|reverse correlation|bone[- ]conduct|timbre|pitch|spectral|transform|recogni|natural|prefer|perceiv|perception", re.I)
cands = []
for i, r in enumerate(rows):
    t = r["title"] + " " + r["abstract"]
    if OV.search(t) and SIM.search(t):
        cands.append(i)
print(len(rows), "records;", len(cands), "regex candidates")
for i in cands:
    r = rows[i]
    print(i, r["year"], (r["doi"] or r["s2_id"] or r["arxiv_id"])[:45], "|", r["title"][:120], "|", r["found_in"][:40])

# ---- Stage 2: decisions by title/abstract (single AI screener, 2026-11-26) ----
INCLUDE = {1:"autophonic vs extraphonic timbre (pre-2000 snowball)",10:"quality of hearing own voice",13:"own voice perception vs skull vibration",
 17:"must-find; review self-produced speech perception",26:"AC-to-BC transfer estimated from singing voice",42:"simulating own singing voice",
 148:"must-find Won ICMPC",157:"must-find Vurma",158:"loudness-based analysis own voice",224:"must-find Kimura",275:"thesis self-voice perception & BC",
 304:"recorded->own voice conversion via BC simulation",309:"AC->BC speech conversion DNN",338:"own voice synthesis BC mic",377:"BC/AC mixing ratio for own-voice perception",
 392:"BC filtered recordings and self-other discrimination",464:"mimicking own perceived voice, subjective evaluation",474:"self-relevance naturalness",
 476:"multiple body-conduction TFs own voice perception",486:"reverse correlation own voice (OSF)",488:"own-voice pitch perception",512:"F0 of own voice",
 528:"accuracy of self-estimation of own voice",591:"SELFIX",608:"reverse correlation self-voice brighter/clearer",624:"why people hate recorded voice",
 491:"cloned vs recorded self voice",595:"self-recognition and attractiveness (opposite)",504:"preprint of 595",116:"self-enhancement own recorded voice (opposite)",254:"own voice more attractive (opposite)"}
if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[2] == "--show":
    for i in sorted(INCLUDE):
        r = rows[i]
        print("\n##", i, r["year"], r["doi"] or r["s2_id"], "|", r["title"], "|", r["authors"][:80], "|", r["source"], "| OA:", r["open_access_flag"], r["oa_url"][:80], r["license"], "| in:", r["found_in"])
        print(r["abstract"][:900])
    # novelty per round: relevant found only in round-2 query files
    r1 = sum(1 for i in INCLUDE if "r2" not in rows[i]["found_in"] or "r1" in rows[i]["found_in"])
    only2 = [i for i in INCLUDE if "r1" not in rows[i]["found_in"] and "opposite" not in rows[i]["found_in"]]
    print("\nincluded", len(INCLUDE), "; only in round-2 queries:", only2)

# ---- Stage 3: decisions file + seeded 10 % audit sample of exclusions (single AI screener) ----
if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[2] == "--write":
    out = []
    for i, r in enumerate(rows):
        d = dict(r)
        if i in INCLUDE:
            d.update(read_level="abstract", decision="include", reason=INCLUDE[i])
        elif i in cands:
            d.update(read_level="title_abstract", decision="exclude", reason="regex hit but not own-voice simulation/perception of a recording")
        else:
            d.update(read_level="title_only", decision="exclude", reason="no own-voice + simulation/perception terms in title/abstract")
        out.append(d)
    keys = list(rows[0].keys())
    with open("screening/st2-pool-screened.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys); w.writeheader(); w.writerows(out)
    exc = [d for d in out if d["decision"] == "exclude"]
    random.seed(20261126)
    samp = random.sample(exc, max(1, round(0.1 * len(exc))))
    with open("screening/st2-audit-sample-10pct.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys); w.writeheader(); w.writerows(samp)
    print("included", len(INCLUDE), "excluded", len(exc), "audit sample", len(samp))
