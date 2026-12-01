"""Simple mode: a research-based preset chosen from the recording itself, plus one "effect" amount.

Values and their status (evidence in research/reports/own-voice-round-2.md and notes/own-voice-round-2/st2-perception.md):
- strength 1.0: Pörschmann 2000 Fig. 10 fit (figure reading, AI-checked).
- warmth +6.68 dB (600 Hz low shelf): SELFIX group mean, Orepić et al. 2026, 10.21437/interspeech.2026-1395, p. 3509 (confirmed quote).
- lower voice: pitch −0.74 st, VTL 1.01 (SELFIX males, confirmed quote).
- higher voice: pitch −0.28 st (SELFIX females, a trend, p = .083), VTL 1.00 (no female VTL effect reported).
- higher voice BC peak +207 Hz: inference from Suzuki et al. 2026 (preprint, 10.31234/osf.io/3xkb2_v1): female reverse-correlation
  filter had the male shape shifted "by 207 Hz toward the higher frequencies".
- voice-range boundary 165 Hz median F0: engineering choice (between typical male and female speaking pitch), not a study value.
The "effect" amount k (0 … 2) scales every change from neutral: strength·k, warmth·k, pitch·k, (VTL−1)·k.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .filters import Settings, load_defaults

BOUNDARY_HZ = 165.0
PRESETS = {
    "lower":  {"strength": 1.0, "warmth_db": 6.68, "brightness_db": 0.0, "pitch_st": -0.74, "vtl": 1.01, "bc_f0_shift_hz": 0.0},
    "higher": {"strength": 1.0, "warmth_db": 6.68, "brightness_db": 0.0, "pitch_st": -0.28, "vtl": 1.00, "bc_f0_shift_hz": 207.0},
}


@dataclass
class Preset:
    settings: Settings
    pitch_st: float
    vtl: float


def median_f0(x: np.ndarray, fs: int) -> float:
    import parselmouth
    from parselmouth.praat import call
    x = np.asarray(x, dtype=np.float64)
    if x.ndim == 2:
        x = x.mean(axis=1)
    pitch = call(parselmouth.Sound(np.ascontiguousarray(x), sampling_frequency=fs), "To Pitch", 0.0, 60.0, 600.0)
    m = call(pitch, "Get quantile", 0, 0, 0.5, "Hertz")
    return float(m) if np.isfinite(m) else 0.0


def voice_range(f0_median: float) -> str:
    return "higher" if f0_median >= BOUNDARY_HZ else "lower"


def make(voice: str, amount: float = 1.0) -> Preset:
    p = PRESETS[voice]
    k = min(max(amount, 0.0), 2.0)
    f0 = load_defaults()["bc_f0_hz"] + p["bc_f0_shift_hz"]
    s = Settings(0.0, p["brightness_db"] * k, f0, None, strength=p["strength"] * k, warmth_db=p["warmth_db"] * k)
    return Preset(s, pitch_st=p["pitch_st"] * k, vtl=1.0 + (p["vtl"] - 1.0) * k)
