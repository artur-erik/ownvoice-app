"""Command line: make a recording sound like your own voice as you hear it while talking (Level A, v0.1).

    .venv/Scripts/python -m ownvoice input.wav -o output.wav [--bc-amount-db 0] [--brightness-db 0] [--settings my_settings.json]
                                               [--pitch-st ST] [--vtl RATIO]   (Level B, WORLD vocoder)
                                               [--bc-f0 HZ] [--bc-q Q] [--plot response.png]

Sliders (Level A): --strength (0 … 2; share of the research own-voice effect), --warmth-db (-10 … +10, 600 Hz low shelf),
--brightness-db (-9 … +6, 2 kHz high shelf).
Defaults come from ownvoice/default_params.json (fitted to Pörschmann 2000 Fig. 10; see its provenance).
Input: a close-mic recording (WAV/FLAC/OGG). Output: same rate and channels, peak-limited to -1 dBFS.
"""
from __future__ import annotations

import argparse
import sys

import numpy as np
import soundfile as sf

from .filters import Settings, process, response_db, resolve


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("-o", "--output", required=True)
    ap.add_argument("--strength", type=float, default=1.0, help="own-voice strength 0 … 2 (1 = research default, Pörschmann)")
    ap.add_argument("--warmth-db", type=float, default=0.0, help="low shelf at 600 Hz, -10 … +10 dB (SELFIX users: +6.7 on average)")
    ap.add_argument("--bc-amount-db", type=float, default=0.0, help=argparse.SUPPRESS)
    ap.add_argument("--brightness-db", type=float, default=0.0)
    ap.add_argument("--bc-f0", type=float, default=None)
    ap.add_argument("--bc-q", type=float, default=None)
    ap.add_argument("--pitch-st", type=float, default=0.0, help="Level B: pitch shift in semitones (-2 … +2)")
    ap.add_argument("--vtl", type=float, default=1.0, help="Level B: vocal-tract-length ratio (0.90 … 1.10; >1 = formants up)")
    ap.add_argument("--method", choices=["psola", "world"], default="psola", help="Level B method (default psola)")
    ap.add_argument("--plot", help="also save the filter response as a PNG")
    ap.add_argument("--settings", help="my_settings.json from the listening test (ownvoice.tune --summary); slider values given on the command line win")
    a = ap.parse_args(argv)
    if a.settings:
        import json
        ms = json.loads(open(a.settings, encoding="utf-8").read())
        if a.bc_amount_db == 0.0 and "bc_amount_db" in ms:
            a.bc_amount_db = float(ms["bc_amount_db"])
        if a.brightness_db == 0.0 and "brightness_db" in ms:
            a.brightness_db = float(ms["brightness_db"])
        if a.strength == 1.0 and "strength" in ms:
            a.strength = float(ms["strength"])
        if a.warmth_db == 0.0 and "warmth_db" in ms:
            a.warmth_db = float(ms["warmth_db"])
        if a.pitch_st == 0.0 and "pitch_st" in ms:
            a.pitch_st = float(ms["pitch_st"])
        if a.vtl == 1.0 and "vtl" in ms:
            a.vtl = float(ms["vtl"])
    if not 0 <= a.strength <= 2 or not -10 <= a.warmth_db <= 10 or not -9 <= a.brightness_db <= 6:
        sys.exit("slider out of range: --strength 0…2, --warmth-db -10…+10, --brightness-db -9…+6")
    s = Settings(a.bc_amount_db, a.brightness_db, a.bc_f0, a.bc_q, a.strength, a.warmth_db)
    x, fs = sf.read(a.input, always_2d=False)
    if a.pitch_st != 0.0 or a.vtl != 1.0:
        from .levelb import transform
        x = transform(x, fs, a.pitch_st, a.vtl, method=a.method)
    y = process(x, fs, s)
    sf.write(a.output, y, fs)
    p = resolve(s)
    print(f"wrote {a.output}: fs={fs} Hz, f0={p['f0']:.0f} Hz, Q={p['q']:.2f}, g_bc={p['g_bc']:.2f}, "
          f"brightness={p['brightness_db']:+.1f} dB")
    if a.plot:
        from .plot import plot_response
        plot_response(a.plot, s)
        print(f"plot: {a.plot}")


if __name__ == "__main__":
    main()
