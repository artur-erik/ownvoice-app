"""Plot the Level A response against the research target (Pörschmann 2000 Fig. 10, sum − AC).

    .venv/Scripts/python -m ownvoice.plot docs/response.png
"""
from __future__ import annotations

import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .filters import Settings, load_defaults, response_db


def plot_response(path: str, settings: Settings | None = None, fs: float = 48000.0):
    d = load_defaults()
    f = np.geomspace(100, 10000, 400)
    fig, ax = plt.subplots(figsize=(7, 4), dpi=120)
    ax.semilogx(f, response_db(f, fs, Settings()), label="Level A default (fitted)", lw=2)
    if settings and settings != Settings():
        ax.semilogx(f, response_db(f, fs, settings), label="with your slider settings", lw=1.5, ls="--")
    for amt in (-6, +3):
        ax.semilogx(f, response_db(f, fs, Settings(bc_amount_db=amt)), lw=0.8, color="grey",
                    label=f"BC amount {amt:+d} dB" if amt < 0 else f"BC amount {amt:+d} dB")
    ax.semilogx(d["fit_points_hz"], d["target_db"], "ko", ms=4,
                label="target: Pörschmann 2000 Fig. 10 (sum − AC), figure reading")
    ax.set_xlabel("Frequency [Hz]"); ax.set_ylabel("Gain re recording [dB]")
    ax.set_title(f"OwnVoice Level A v0.1 (fit RMS {d['fit_rms_db']} dB)")
    ax.grid(True, which="both", alpha=0.3); ax.legend(fontsize=7)
    fig.tight_layout(); fig.savefig(path); plt.close(fig)


if __name__ == "__main__":
    plot_response(sys.argv[1] if len(sys.argv) > 1 else "response.png")
