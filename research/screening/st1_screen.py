"""Round-2 subtopic 1 screening (single AI screener, title/abstract stage). Rerunnable:
python -I screening/st1_screen.py  -> results/st1-pool-r3-screened.csv + screening/st1-audit-sample-10pct.csv"""
import csv, random, sys
sys.stdout.reconfigure(encoding="utf-8")
KEEP = ["structure of the middle ear and the hearing of one", "voice timbre in autophonic production",
 "air conducted and body conducted sound produced by own voice", "influences of bone conduction and air conduction",
 "relation between own voice perception and skull vibrations", "toward a better understanding of the perception of self-produced speech",
 "estimating transfer function from air to bone conduction", "a model of own-voice perception with hearing aid usage", "a model of own‐voice perception",
 "bone conducted sound transmission for communication systems", "transformation of live versus recorded speech",
 "a model of the occlusion effect with bone-conducted stimulation", "estimating the transfer function from air conduction recording",
 "bone conduction hearing in human communication", "differences in bone and air conduction transmission",
 "spectral differences between live and replayed speech", "hearing one's own voice during phoneme vocalization",
 "subjective quantification of earplug occlusion effect using external acoustical excitation", "a model for prediction of own voice alteration",
 "simulation of frequency characteristics of bone conduction by own speech", "analysis of spectral and transmission characteristics of bone-conducted speech",
 "comparison of different excitations to assess the objective occlusion effect", "occlusion or the bing effect during speech production",
 "simulation of body-conducted speech", "acoustic simulation of body-conducted speech", "towards a practical methodology for assessment of the objective occlusion",
 "own voice transfer characteristics", "towards mimicking speakers' own perceived voice", "multiple body-conduction transfer functions",
 "own-voice-generated objective occlusion effect", "discomfort induced by earplugs when hearing our own voice",
 "personalized voice reconstruction via 3d craniofacial", "device to control and manipulate occlusion effects for own voice",
 "sensing bone-conducted speech with earbuds", "self-masking effects from live and recorded vowels", "factors contributing to bone conduction: the outer ear"]
rows = list(csv.DictReader(open("results/st1-pool-r3.csv", encoding="utf-8-sig")))
kept, excl = [], []
for r in rows:
    t = r["title"].lower().replace("’", "'")
    if any(k.replace("’", "'") in t for k in KEEP):
        r.update(read_level="abstract_only" if r.get("abstract") else "title_only", decision="include",
                 reason="own-voice AC/BC transfer, own-voice occlusion or own-voice transfer model (subtopic 1)"); kept.append(r)
    else:
        r.update(read_level="title_only", decision="exclude",
                 reason="not own-voice AC/BC transfer data (hearing-aid fitting/vents, OE cancellation DSP, BC stimulation only, clinical, psychology, other)"); excl.append(r)
with open("results/st1-pool-r3-screened.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
random.seed(20261126); s = random.sample(excl, max(1, round(0.1 * len(excl))))
with open("screening/st1-audit-sample-10pct.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["doi", "title", "year", "reason", "owner_verdict"]); w.writeheader()
    for r in s: w.writerow({"doi": r["doi"], "title": r["title"], "year": r["year"], "reason": r["reason"], "owner_verdict": ""})
print("pool", len(rows), "kept", len(kept), "excluded", len(excl), "audit", len(s))
for r in kept: print(" ", r["year"], r["doi"] or r.get("scopus_eid") or r.get("openalex_id") or r.get("s2_id"), "|", r["title"][:90])
