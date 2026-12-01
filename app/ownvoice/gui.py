"""OwnVoice app (local page): load a recording, move four sliders, listen, save.

    .venv/Scripts/python -m ownvoice.gui            # opens http://127.0.0.1:8770 in your browser (this computer only)

The page uploads the recording to this local server only; nothing leaves the computer.
Processing = Level B (pitch, VTL; PSOLA by default, WORLD optional) then Level A (BC band-pass + brightness), same code as the CLI.
"""
from __future__ import annotations

import argparse
import http.server
import io
import json
import threading
import webbrowser
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import numpy as np
import soundfile as sf

from . import presets
from .filters import Settings, process
from .levelb import PITCH_RANGE, VTL_RANGE, transform

STATE: dict = {}
SERVER: dict = {}
PAGE = (Path(__file__).with_name("page.html")).read_text(encoding="utf-8")


def _wav_bytes(y: np.ndarray, fs: int) -> bytes:
    b = io.BytesIO()
    sf.write(b, y, fs, format="WAV", subtype="PCM_16")
    return b.getvalue()


def current_preset(amount: float = 1.0) -> dict:
    pr = presets.make(STATE["voice"], amount)
    s = pr.settings
    return {"strength": s.strength, "warmth_db": s.warmth_db, "brightness_db": s.brightness_db,
            "pitch_st": pr.pitch_st, "vtl": pr.vtl, "voice": STATE["voice"], "f0": STATE["f0"]}


def render_from_query(q: dict) -> bytes:
    if "x" not in STATE:
        raise ValueError("Load a recording first.")
    x, fs = STATE["x"], STATE["fs"]
    voice = STATE.get("voice", "lower")
    if q.get("mode", "advanced") == "simple":
        pr = presets.make(voice, float(q.get("amount", 1.0)))
        s, pitch, vtl, method = pr.settings, pr.pitch_st, pr.vtl, "psola"
    else:
        st, wa, br = float(q.get("st", 1.0)), float(q.get("wa", 0)), float(q.get("br", 0))
        st = min(max(st, 0.0), 2.0); wa = min(max(wa, -10.0), 10.0); br = min(max(br, -9.0), 6.0)
        pitch, vtl = float(q.get("pitch", 0)), float(q.get("vtl", 1))
        method = q.get("method", "psola") if q.get("method") in ("psola", "world") else "psola"
        s = Settings(0.0, br, presets.make(voice).settings.bc_f0_hz, None, strength=st, warmth_db=wa)
    pitch = min(max(pitch, PITCH_RANGE[0]), PITCH_RANGE[1]); vtl = min(max(vtl, VTL_RANGE[0]), VTL_RANGE[1])
    xb = transform(x, fs, pitch, vtl, method=method) if (pitch != 0.0 or vtl != 1.0) else x
    y = process(xb, fs, s)
    STATE["processed"] = _wav_bytes(y, fs)
    return STATE["processed"]


class ExclusiveServer(http.server.ThreadingHTTPServer):
    """No SO_REUSEADDR: on Windows it lets a second copy bind the same port, so 'already running' would go unnoticed."""
    allow_reuse_address = False
    daemon_threads = True


class Handler(http.server.BaseHTTPRequestHandler):
    def _send(self, code: int, body: bytes, ctype: str):
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/":
            self._send(200, PAGE.encode("utf-8"), "text/html; charset=utf-8")
        elif u.path == "/original.wav" and "original" in STATE:
            self._send(200, STATE["original"], "audio/wav")
        elif u.path == "/processed.wav" and "processed" in STATE:
            self._send(200, STATE["processed"], "audio/wav")
        elif u.path == "/preset" and "voice" in STATE:
            amt = float(parse_qs(u.query).get("amount", ["1"])[0])
            self._send(200, json.dumps(current_preset(amt)).encode("utf-8"), "application/json")
        elif u.path == "/render":
            try:
                render_from_query({k: v[0] for k, v in parse_qs(u.query).items()})
                self._send(200, b"ok", "text/plain")
            except Exception as e:  # report to the page
                self._send(400, str(e).encode("utf-8"), "text/plain; charset=utf-8")
        else:
            self._send(404, b"not found", "text/plain")

    def do_POST(self):
        if urlparse(self.path).path == "/quit":
            self._send(200, b"bye", "text/plain")
            threading.Thread(target=SERVER["srv"].shutdown, daemon=True).start()
            return
        if urlparse(self.path).path != "/upload":
            self._send(404, b"not found", "text/plain"); return
        data = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        try:
            x, fs = sf.read(io.BytesIO(data), always_2d=False)
        except Exception as e:
            self._send(400, f"cannot read audio: {e}".encode("utf-8"), "text/plain"); return
        f0 = presets.median_f0(x, fs)
        STATE.clear(); STATE.update(x=x, fs=fs, original=_wav_bytes(x, fs), f0=f0, voice=presets.voice_range(f0))
        self._send(200, json.dumps(current_preset(1.0)).encode("utf-8"), "application/json")

    def log_message(self, *a):
        pass


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", type=int, default=8770)
    ap.add_argument("--no-open", action="store_true")
    a = ap.parse_args(argv)
    url = f"http://127.0.0.1:{a.port}/"
    try:
        srv = ExclusiveServer(("127.0.0.1", a.port), Handler)
    except OSError:  # already running: just open the page
        print(f"OwnVoice is already running at {url}")
        if not a.no_open:
            webbrowser.open(url)
        return
    SERVER["srv"] = srv
    print(f"OwnVoice running at {url}  (close with the Quit button on the page, or Ctrl+C here)")
    if not a.no_open:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
