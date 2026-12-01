"""Fit the default BC branch (f0, Q, g_fit) to Pörschmann 2000 Fig. 10: target = sum − AC (dB).

Run:  .venv/Scripts/python -m ownvoice.fit      (writes ownvoice/default_params.json)
Source data: research/figures/porschmann2000_fig10.csv (figure reading by Claude; status kept in the output).
Grid search over f0, Q, g (no optimiser needed, fully reproducible).
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

import numpy as np

from .filters import PARAMS_FILE, Settings, response_db

FIG10 = Path(__file__).resolve().parents[2] / "research" / "figures" / "porschmann2000_fig10.csv"
FS = 48000.0


def load_target(path: Path = FIG10):
    curves: dict[str, list[tuple[float, float]]] = {}
    with path.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            curves.setdefault(r["curve"], []).append((float(r["x"]), float(r["y"])))
    s = sorted(curves["sum_BC_AC"]); a = sorted(curves["AC"])
    fs_, ys = np.array(s).T
    fa, ya = np.array(a).T
    lo, hi = max(fs_.min(), fa.min()), min(fs_.max(), fa.max())
    f = np.array([x for x in fs_ if lo <= x <= hi])
    tgt = np.interp(np.log(f), np.log(fs_), ys) - np.interp(np.log(f), np.log(fa), ya)
    return f, tgt


def fit():
    f, tgt = load_target()
    best = None
    for n in (1, 2):
     for f0 in np.geomspace(600, 1600, 41):
      for q in np.linspace(0.15, 2.0, 38):
        for g in np.linspace(0.5, 4.0, 36):
                d = {"bc_f0_hz": f0, "bc_q": q, "g_fit": g, "bc_sections": n, "shelf_fc_hz": 2000.0}
                err = response_db(f, FS, Settings(), d) - tgt
                rms = float(np.sqrt(np.mean(err ** 2)))
                if best is None or rms < best[0]:
                    best = (rms, d, err)
    rms, d, err = best
    out = {
        **{k: round(float(v), 4) for k, v in d.items()},
        "fit_rms_db": round(rms, 3), "fit_max_abs_db": round(float(np.max(np.abs(err))), 3),
        "fit_points_hz": [round(float(x), 1) for x in f], "target_db": [round(float(x), 2) for x in tgt],
        "provenance": {
            "target": "Pörschmann 2000 (Acustica 86, Scopus EID 2-s2.0-0041110551), Fig. 10, sum minus AC",
            "data_file": "research/figures/porschmann2000_fig10.csv",
            "status": "figure reading by Claude; AI-checked by a second independent reading where noted in research/figures/check2/",
            "decisions": "in-phase summation (report, Summation rule); BC band-pass (report, BC filter type); stapedius stage omitted (Q6 not found)",
            "fitted_by": "ownvoice/fit.py grid search",
        },
    }
    PARAMS_FILE.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    return out


if __name__ == "__main__":
    o = fit()
    print({k: o[k] for k in ("bc_f0_hz", "bc_q", "g_fit", "bc_sections", "fit_rms_db", "fit_max_abs_db")})
