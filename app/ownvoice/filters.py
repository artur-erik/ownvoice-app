"""Level A own-voice filter: recording -> as the speaker hears it.

Model (research/reports/own-voice-round-2.md, parameter table A):
    y = shelf( x + g_bc * BP(x) )                                   (1)
    BP: band-pass for the bone-conducted (BC) branch, 1 or 2 cascaded 2nd-order sections (chosen by the fit),
        centre f0, quality Q; 0 dB and 0° phase at f0, so the branches add in phase there (decision Q-a).
    g_bc: BC amount (linear) = 10**(bc_amount_db/20) * g_fit.
    shelf: high shelf at 2 kHz, gain = brightness_db (slider, default 0 dB).
Net gain re the air-conducted (AC) path alone:
    G(f) = 20*log10|1 + g_bc * BP(f)| + shelf(f)                     (2)
Defaults f0, Q, g_fit are fitted by `fit.py` to Pörschmann 2000 Fig. 10 (sum - AC), a figure reading.
Pure numpy + scipy.signal.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from pathlib import Path

import numpy as np
from scipy import signal

PARAMS_FILE = Path(__file__).with_name("default_params.json")


@dataclass
class Settings:
    bc_amount_db: float = 0.0     # slider 1: BC amount relative to the fitted default, dB (range -12 … +6)
    brightness_db: float = 0.0    # slider 2: high shelf at 2 kHz, dB (range -9 … +6)
    bc_f0_hz: float | None = None # advanced: BC centre frequency; None = fitted default
    bc_q: float | None = None     # advanced: BC quality factor; None = fitted default
    strength: float = 1.0         # slider: own-voice strength, share of the research effect in dB (0 … 2.0; 1 = Pörschmann)
    warmth_db: float = 0.0        # slider: low shelf at 600 Hz, dB (-10 … +10; SELFIX group mean +6.68 dB)


def load_defaults() -> dict:
    return json.loads(PARAMS_FILE.read_text(encoding="utf-8"))


def _bandpass_sos(fs: float, f0: float, q: float, sections: int = 2) -> np.ndarray:
    """RBJ constant-0-dB-peak band-pass biquad, cascaded `sections` times (1: ±6 dB/oct, 2: ±12 dB/oct)."""
    w0 = 2 * np.pi * f0 / fs
    alpha = np.sin(w0) / (2 * q)
    b = np.array([alpha, 0.0, -alpha])
    a = np.array([1 + alpha, -2 * np.cos(w0), 1 - alpha])
    sec = np.concatenate([b / a[0], a / a[0]])
    return np.vstack([sec] * sections)


def _lowshelf_sos(fs: float, fc: float, gain_db: float, s: float = 1.0) -> np.ndarray:
    """RBJ low shelf, shelf slope s = 1."""
    A = 10 ** (gain_db / 40)
    w0 = 2 * np.pi * fc / fs
    alpha = np.sin(w0) / 2 * np.sqrt((A + 1 / A) * (1 / s - 1) + 2)
    cw = np.cos(w0)
    b0 = A * ((A + 1) - (A - 1) * cw + 2 * np.sqrt(A) * alpha)
    b1 = 2 * A * ((A - 1) - (A + 1) * cw)
    b2 = A * ((A + 1) - (A - 1) * cw - 2 * np.sqrt(A) * alpha)
    a0 = (A + 1) + (A - 1) * cw + 2 * np.sqrt(A) * alpha
    a1 = -2 * ((A - 1) + (A + 1) * cw)
    a2 = (A + 1) + (A - 1) * cw - 2 * np.sqrt(A) * alpha
    return np.array([[b0 / a0, b1 / a0, b2 / a0, 1.0, a1 / a0, a2 / a0]])


def _highshelf_sos(fs: float, fc: float, gain_db: float, s: float = 1.0) -> np.ndarray:
    """RBJ high shelf, shelf slope s = 1."""
    A = 10 ** (gain_db / 40)
    w0 = 2 * np.pi * fc / fs
    alpha = np.sin(w0) / 2 * np.sqrt((A + 1 / A) * (1 / s - 1) + 2)
    cw = np.cos(w0)
    b0 = A * ((A + 1) + (A - 1) * cw + 2 * np.sqrt(A) * alpha)
    b1 = -2 * A * ((A - 1) + (A + 1) * cw)
    b2 = A * ((A + 1) + (A - 1) * cw - 2 * np.sqrt(A) * alpha)
    a0 = (A + 1) - (A - 1) * cw + 2 * np.sqrt(A) * alpha
    a1 = 2 * ((A - 1) - (A + 1) * cw)
    a2 = (A + 1) - (A - 1) * cw - 2 * np.sqrt(A) * alpha
    return np.array([[b0 / a0, b1 / a0, b2 / a0, 1.0, a1 / a0, a2 / a0]])


def resolve(settings: Settings, defaults: dict | None = None) -> dict:
    d = defaults or load_defaults()
    f0 = settings.bc_f0_hz or d["bc_f0_hz"]
    q = settings.bc_q or d["bc_q"]
    # strength scales the in-phase peak in dB: 20·log10(1+g_s) = strength · 20·log10(1+g_fit)   (3)
    g = ((1 + d["g_fit"]) ** max(settings.strength, 0.0) - 1) * 10 ** (settings.bc_amount_db / 20)
    return {"f0": f0, "q": q, "g_bc": g, "sections": int(d.get("bc_sections", 2)), "shelf_fc": d["shelf_fc_hz"],
            "brightness_db": settings.brightness_db, "warmth_db": settings.warmth_db, "low_fc": 600.0}


def response_db(freqs: np.ndarray, fs: float, settings: Settings, defaults: dict | None = None) -> np.ndarray:
    """Eq. (2): net gain in dB at the given frequencies."""
    p = resolve(settings, defaults)
    w = 2 * np.pi * np.asarray(freqs) / fs
    _, hbp = signal.sosfreqz(_bandpass_sos(fs, p["f0"], p["q"], p["sections"]), worN=w)
    _, hsh = signal.sosfreqz(_highshelf_sos(fs, p["shelf_fc"], p["brightness_db"]), worN=w)
    _, hls = signal.sosfreqz(_lowshelf_sos(fs, p["low_fc"], p["warmth_db"]), worN=w)
    return 20 * np.log10(np.abs((1 + p["g_bc"] * hbp) * hsh * hls))


def process(x: np.ndarray, fs: float, settings: Settings | None = None, defaults: dict | None = None) -> np.ndarray:
    """Apply eq. (1) to audio x (samples, or samples × channels). Output is peak-limited to −1 dBFS if needed."""
    settings = settings or Settings()
    p = resolve(settings, defaults)
    x = np.asarray(x, dtype=np.float64)
    bp = signal.sosfilt(_bandpass_sos(fs, p["f0"], p["q"], p["sections"]), x, axis=0)
    y = x + p["g_bc"] * bp
    y = signal.sosfilt(_highshelf_sos(fs, p["shelf_fc"], p["brightness_db"]), y, axis=0)
    if p["warmth_db"]:
        y = signal.sosfilt(_lowshelf_sos(fs, p["low_fc"], p["warmth_db"]), y, axis=0)
    peak = np.max(np.abs(y)) if y.size else 0.0
    limit = 10 ** (-1 / 20)
    if peak > limit:
        y *= limit / peak
    return y


def settings_dict(settings: Settings) -> dict:
    return asdict(settings)
