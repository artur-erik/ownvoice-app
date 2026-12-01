import numpy as np
import pytest

from ownvoice.levelb import median_f0, transform, warp_envelope

FS = 16000


def _voice(f0=120.0, dur=1.0):
    t = np.arange(int(FS * dur)) / FS
    return sum(0.3 / k * np.sin(2 * np.pi * f0 * k * t) for k in range(1, 25))


def _centroid(x):
    s = np.abs(np.fft.rfft(x)); f = np.fft.rfftfreq(len(x), 1 / FS)
    return float((f * s).sum() / s.sum())


def test_neutral_is_identity():
    x = _voice()
    assert np.array_equal(transform(x, FS), x)


def test_pitch_shift_matches_semitones():
    x = _voice()
    y = transform(x, FS, pitch_st=2.0)
    ratio = median_f0(y, FS) / median_f0(x, FS)
    assert abs(12 * np.log2(ratio) - 2.0) < 0.3


def test_vtl_moves_spectrum_and_keeps_pitch():
    x = _voice()
    up, down = transform(x, FS, vtl=1.1), transform(x, FS, vtl=0.9)
    assert _centroid(up) > _centroid(down)
    assert abs(median_f0(up, FS) - median_f0(x, FS)) < 5


def test_warp_envelope_shifts_peak():
    sp = np.zeros((1, 513)); sp[0, 100] = 1.0
    assert np.argmax(warp_envelope(sp, 1.1)[0]) == 110


def test_range_guard():
    with pytest.raises(ValueError):
        transform(_voice(), FS, pitch_st=5.0)


def test_world_option_still_works():
    x = _voice()
    y = transform(x, FS, pitch_st=2.0, method="world")
    assert abs(12 * np.log2(median_f0(y, FS) / median_f0(x, FS)) - 2.0) < 0.3
