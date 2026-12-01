import json

import numpy as np
import soundfile as sf

from ownvoice.tune import render, save_choice, summary
from ownvoice.__main__ import main

FS = 48000


def _voice_like(path):
    t = np.arange(FS) / FS
    x = sum(0.2 / k * np.sin(2 * np.pi * 120 * k * t) for k in range(1, 30))  # harmonic "voice"
    sf.write(path, x, FS)


def test_render_blind_grid_and_level_match(tmp_path):
    rec = tmp_path / "me.wav"; _voice_like(rec)
    out = render(rec, tmp_path / "listening", seed=1)
    man = json.loads((out / "manifest.json").read_text())
    key = json.loads((out / "settings_key.json").read_text())
    assert len(man) == 19 and sum(k["original"] for k in key) == 1
    assert all("bc_amount_db" not in m for m in man)            # settings hidden from the page
    rms = [np.sqrt(np.mean(sf.read(out / m["file"])[0] ** 2)) for m in man]
    assert max(rms) / min(rms) < 1.05                            # level-matched within 0.4 dB


def test_summary_median_and_settings_roundtrip(tmp_path):
    rec = tmp_path / "me.wav"; _voice_like(rec)
    out = render(rec, tmp_path / "listening", seed=2)
    key = json.loads((out / "settings_key.json").read_text())
    want = next(k for k in key if k.get("strength") == 2.0 and k.get("warmth_db") == 6.0 and k["brightness_db"] == -4.0)
    for r in (1, 2, 3):
        save_choice(out, {"id": want["id"], "round": r})
    s = summary(out)
    assert s["strength"] == 2.0 and s["warmth_db"] == 6.0 and s["brightness_db"] == -4.0 and s["picks"] == 3
    main([str(rec), "-o", str(tmp_path / "o.wav"), "--settings", str(out / "my_settings.json")])
    assert (tmp_path / "o.wav").exists()


def test_stage_b_grid_and_summary(tmp_path):
    rec = tmp_path / "me.wav"; _voice_like(rec)
    out = render(rec, tmp_path / "listening", seed=3, stage_b_from={"strength": 2.0, "warmth_db": 6.0, "brightness_db": 0.0})
    key = json.loads((out / "settings_key.json").read_text())
    assert len(key) == 10 and out.name.endswith("_stageB")
    want = next(k for k in key if k.get("pitch_st") == -0.5 and k.get("vtl") == 1.02)
    save_choice(out, {"id": want["id"], "round": 1})
    s = summary(out)
    assert s["pitch_st"] == -0.5 and s["vtl"] == 1.02 and s["strength"] == 2.0 and s["warmth_db"] == 6.0
    main([str(rec), "-o", str(tmp_path / "o2.wav"), "--settings", str(out / "my_settings.json")])
    assert (tmp_path / "o2.wav").exists()
