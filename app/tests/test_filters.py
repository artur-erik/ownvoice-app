import numpy as np
import soundfile as sf

from ownvoice.filters import Settings, load_defaults, process, response_db
from ownvoice.__main__ import main

FS = 48000.0


def test_default_matches_research_target():
    d = load_defaults()
    f, tgt = np.array(d["fit_points_hz"]), np.array(d["target_db"])
    err = response_db(f, FS, Settings()) - tgt
    assert np.sqrt(np.mean(err ** 2)) < 1.0          # fit RMS < 1 dB
    assert np.max(np.abs(err[(f >= 400) & (f <= 5000)])) < 2.5


def test_peak_near_1khz_and_in_phase_sum():
    f = np.geomspace(100, 10000, 2000)
    r = response_db(f, FS, Settings())
    assert 700 < f[np.argmax(r)] < 1500                # BC peak in the 0.7–1.5 kHz region
    assert 6.5 < r.max() < 9.0                         # in-phase peak = 20 log10(1 + g)


def test_sliders_move_the_response():
    f = np.array([1000.0, 6000.0])
    base = response_db(f, FS, Settings())
    more_bc = response_db(f, FS, Settings(bc_amount_db=+6))
    brighter = response_db(f, FS, Settings(brightness_db=+6))
    assert more_bc[0] > base[0] + 2
    assert brighter[1] > base[1] + 4 and abs(brighter[0] - base[0]) < 3


def test_process_no_clipping_and_shape(tmp_path):
    t = np.arange(int(FS)) / FS
    x = 0.9 * np.sin(2 * np.pi * 1000 * t)
    y = process(x, FS)
    assert y.shape == x.shape and np.max(np.abs(y)) <= 10 ** (-1 / 20) + 1e-9
    st = np.stack([x, x], axis=1)
    assert process(st, FS).shape == st.shape


def test_cli_roundtrip(tmp_path):
    t = np.arange(int(FS / 2)) / FS
    x = 0.1 * np.sin(2 * np.pi * 440 * t)
    src, dst = tmp_path / "in.wav", tmp_path / "out.wav"
    sf.write(src, x, int(FS))
    main([str(src), "-o", str(dst), "--bc-amount-db", "-3"])
    y, fs = sf.read(dst)
    assert fs == FS and len(y) == len(x)


def test_strength_scales_peak_in_db_and_warmth_shelf():
    f = np.array([200.0, 1000.0])
    p1 = response_db(f, FS, Settings())[1]
    assert abs(response_db(f, FS, Settings(strength=2.0))[1] - 2 * p1) < 0.2
    assert abs(response_db(f, FS, Settings(strength=0.0))[1]) < 0.01
    w = response_db(f, FS, Settings(warmth_db=6.0))[0] - response_db(f, FS, Settings())[0]
    assert 4.5 < w < 6.5
