"""Level B: pitch and vocal-tract-length (formant) changes.
Default method: PSOLA via Praat "Change gender" (natural for small shifts). Option: WORLD vocoder (analysis → modify → resynthesis),
which the owner heard as "electrical" in listening test 2 (2026-12-01).

Model:
    f0'(t)  = f0(t) · 2^(pitch_st / 12)                                   (1)  pitch shift in semitones
    sp'(f)  = sp(f / vtl)  (frequency axis of the spectral envelope warped) (2)  vtl > 1 → formants up ("shorter tract")
    ap'     = ap (aperiodicity unchanged)
Slider ranges follow SELFIX (Orepić et al. 2026, 10.21437/interspeech.2026-1395, Table 1): pitch shown ±2.0 st,
VTL ratio 0.90–1.10. Group result there (males): pitch −0.74 st, VTL 1.01 (confirmed quotes in the research report).
Defaults are neutral (0 st, 1.00): Level B changes nothing unless you move a slider.
"""
from __future__ import annotations

import numpy as np
import pyworld as pw

PITCH_RANGE = (-2.0, 2.0)
VTL_RANGE = (0.90, 1.10)


def warp_envelope(sp: np.ndarray, vtl: float) -> np.ndarray:
    """Eq. (2) per frame by linear interpolation on the frequency-bin axis."""
    if abs(vtl - 1.0) < 1e-9:
        return sp
    n = sp.shape[1]
    bins = np.arange(n)
    src = bins / vtl
    out = np.empty_like(sp)
    for i in range(sp.shape[0]):
        out[i] = np.interp(src, bins, sp[i], right=sp[i, -1])
    return out


def _psola(x: np.ndarray, fs: int, pitch_st: float, vtl: float, f0_floor: float, f0_ceil: float) -> np.ndarray:
    """Praat "Change gender" (PSOLA + resampling): shifts pitch by re-spacing the real waveform periods and
    formants by the formant-shift ratio (= vtl). Far fewer artefacts than vocoder resynthesis for small shifts."""
    import parselmouth
    from parselmouth.praat import call
    snd = parselmouth.Sound(np.ascontiguousarray(x), sampling_frequency=fs)
    pitch = call(snd, "To Pitch", 0.0, f0_floor, f0_ceil)
    med = call(pitch, "Get quantile", 0, 0, 0.5, "Hertz")
    if not np.isfinite(med) or med <= 0:
        med = 0.0
    new_med = med * 2 ** (pitch_st / 12) if med else 0.0
    out = call(snd, "Change gender", f0_floor, f0_ceil, float(vtl), float(new_med), 1.0, 1.0)
    y = out.values[0]
    return y[: len(x)] if len(y) >= len(x) else np.pad(y, (0, len(x) - len(y)))


def transform(x: np.ndarray, fs: int, pitch_st: float = 0.0, vtl: float = 1.0,
              f0_floor: float = 60.0, f0_ceil: float = 700.0, method: str = "psola") -> np.ndarray:
    """Apply Level B to mono or multichannel audio (channels are processed separately).
    method "psola" (default, Praat Change gender) or "world" (vocoder; can sound buzzy/"electrical")."""
    if not PITCH_RANGE[0] <= pitch_st <= PITCH_RANGE[1] or not VTL_RANGE[0] <= vtl <= VTL_RANGE[1]:
        raise ValueError(f"pitch_st in {PITCH_RANGE}, vtl in {VTL_RANGE}")
    x = np.asarray(x, dtype=np.float64)
    if pitch_st == 0.0 and vtl == 1.0:
        return x.copy()
    if x.ndim == 2:
        return np.stack([transform(x[:, c], fs, pitch_st, vtl, f0_floor, f0_ceil, method) for c in range(x.shape[1])],
                        axis=1)
    x = np.ascontiguousarray(x)
    if method == "psola":
        return _psola(x, fs, pitch_st, vtl, f0_floor, f0_ceil)
    f0, t = pw.harvest(x, fs, f0_floor=f0_floor, f0_ceil=f0_ceil)
    sp = pw.cheaptrick(x, f0, t, fs)
    ap = pw.d4c(x, f0, t, fs)
    y = pw.synthesize(np.ascontiguousarray(f0 * 2 ** (pitch_st / 12)), np.ascontiguousarray(warp_envelope(sp, vtl)),
                      ap, fs)
    return y[: len(x)] if len(y) >= len(x) else np.pad(y, (0, len(x) - len(y)))


def median_f0(x: np.ndarray, fs: int) -> float:
    f0, _ = pw.harvest(np.ascontiguousarray(np.asarray(x, dtype=np.float64)), fs, f0_floor=60.0, f0_ceil=700.0)
    v = f0[f0 > 0]
    return float(np.median(v)) if v.size else 0.0
