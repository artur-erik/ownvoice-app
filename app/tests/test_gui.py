import io

import numpy as np
import pytest
import soundfile as sf

from ownvoice import gui

FS = 16000


def test_render_requires_upload_then_works():
    gui.STATE.clear()
    with pytest.raises(ValueError):
        gui.render_from_query({})
    t = np.arange(FS) / FS
    x = sum(0.3 / k * np.sin(2 * np.pi * 120 * k * t) for k in range(1, 20))
    gui.STATE.update(x=x, fs=FS, original=b"")
    wav = gui.render_from_query({"st": "2", "wa": "6", "br": "-3", "pitch": "-0.7", "vtl": "1.01"})
    y, fs = sf.read(io.BytesIO(wav))
    assert fs == FS and len(y) == len(x) and np.max(np.abs(y)) <= 1.0
    gui.render_from_query({"pitch": "9"})          # out-of-range pitch is clamped, not an error


def test_simple_mode_uses_detected_preset():
    from ownvoice import presets
    t = np.arange(FS) / FS
    x = sum(0.3 / k * np.sin(2 * np.pi * 110 * k * t) for k in range(1, 20))
    f0 = presets.median_f0(x, FS)
    assert 100 < f0 < 120 and presets.voice_range(f0) == "lower"
    gui.STATE.clear(); gui.STATE.update(x=x, fs=FS, original=b"", f0=f0, voice="lower")
    p = gui.current_preset(1.0)
    assert p["pitch_st"] == -0.74 and abs(p["warmth_db"] - 6.68) < 1e-9
    y, fs = sf.read(io.BytesIO(gui.render_from_query({"mode": "simple", "amount": "1"})))
    assert len(y) == len(x)
    assert presets.make("higher", 0.0).pitch_st == 0.0 and presets.make("higher", 2.0).pitch_st == -0.56
