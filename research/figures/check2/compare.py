"""Compare the first figure reading (figures/*.csv) with the independent second reading (figures/check2/*.csv).
Differences in dB at the second reader's frequencies, by log-frequency interpolation of the first reading
(only inside the first reading's range). Writes check2/comparison.md. Rerun: python -I check2/compare.py"""
import csv, math, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
H = Path(__file__).resolve().parent
PAIRS = [("porschmann2000_fig2.csv", "mean", "porschmann2000_fig2.csv", "mean"),
         ("porschmann2000_fig7.csv", "mean", "porschmann2000_fig7.csv", "mean"),
         ("porschmann2000_fig10.csv", "sum_BC_AC", "porschmann2000_fig10.csv", "sum"),
         ("porschmann2000_fig10.csv", "AC", "porschmann2000_fig10.csv", "ac"),
         ("porschmann2000_fig10.csv", "BC", "porschmann2000_fig10.csv", "bc"),
         ("won2014_fig4.11_top.csv", "f1_const", "won2014_fig4.11top.csv", "f1prime"),
         ("won2014_fig5.2.csv", "upper_envelope", "won2014_fig5.2.csv", "upper"),
         ("won2014_fig5.2.csv", "lower_envelope", "won2014_fig5.2.csv", "lower")]
def load(p, c):
    return sorted((float(r["x"]), float(r["y"])) for r in csv.DictReader(open(p, encoding="utf-8-sig")) if r["curve"] == c)
def interp(pts, x):
    lx = math.log(x)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            t = (lx - math.log(x0)) / (math.log(x1) - math.log(x0)) if x1 > x0 else 0
            return y0 + t * (y1 - y0)
    return None
out = ["# First vs independent second figure reading (AI-checked, not owner-checked)", "",
       "| Figure / curve | points | mean abs diff (dB) | max abs diff (dB) at Hz | verdict |", "|---|---|---|---|---|"]
for f1, c1, f2, c2 in PAIRS:
    a, b = load(H.parent / f1, c1), load(H / f2, c2)
    d = [(x, y - interp(a, x)) for x, y in b if interp(a, x) is not None]
    if not d:
        out.append(f"| {f1} {c1} | 0 | – | – | no overlap |"); continue
    mad = sum(abs(v) for _, v in d) / len(d); mx = max(d, key=lambda t: abs(t[1]))
    verdict = "agree (≤ 1 dB mean)" if mad <= 1 else "DISAGREE: check"
    out.append(f"| {f1.replace('.csv','')} / {c1} | {len(d)} | {mad:.2f} | {mx[1]:+.2f} at {mx[0]:.0f} | {verdict} |")
(H / "comparison.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
