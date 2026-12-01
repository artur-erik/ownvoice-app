"""Listening test: find the Level A settings that sound most like your own voice.

    .venv/Scripts/python -m ownvoice.tune my_recording.wav            # render variants + open the page
    .venv/Scripts/python -m ownvoice.tune --summary listening/my_recording   # picks -> my_settings.json

1. Renders the recording on a grid (BC amount × brightness) plus the unprocessed original, in a random,
   blind order (labels A, B, C …; the settings are hidden in manifest.json).
2. Serves a local page on http://127.0.0.1:<port> (this computer only). You play the versions and pick the one
   closest to how you hear yourself while talking; each pick is saved to choices.json. Repeat a few rounds
   (the order is reshuffled per round) — consistent picks are more trustworthy.
3. --summary takes the median of your picks and writes my_settings.json, which the main command can use:
   python -m ownvoice in.wav -o out.wav --settings listening/<name>/my_settings.json
Standard library + numpy/soundfile only.
"""
from __future__ import annotations

import argparse
import http.server
import json
import random
import statistics
import threading
import webbrowser
from datetime import datetime
from pathlib import Path

import numpy as np
import soundfile as sf

from .filters import Settings, process

STRENGTH_GRID = (0.5, 1.0, 2.0)     # share of the research effect (dB-scaled)
WARMTH_GRID = (0.0, 6.0)            # 600 Hz low shelf, dB (SELFIX mean +6.68)
BC_GRID = (-6.0, -3.0, 0.0, 3.0)    # (v0.1 grid, kept for old settings files)
PITCH_GRID = (-1.0, -0.5, 0.0)     # stage B, semitones (SELFIX males: -0.74 st)
VTL_GRID = (0.98, 1.0, 1.02)       # stage B, vocal-tract-length ratio (SELFIX males: 1.01)
BRIGHT_GRID = (-4.0, 0.0, 3.0)
PAGE = """<!doctype html><html lang="en"><meta charset="utf-8"><title>OwnVoice listening test</title>
<style>:root{color-scheme:light}body{font:15px system-ui,sans-serif;max-width:780px;margin:2em auto;padding:0 1em;color:#222;background:#fff}
.v{display:flex;align-items:center;gap:1em;padding:.4em;border-bottom:1px solid #eee}.v b{width:2em}
button{font:inherit;padding:.3em .9em;cursor:pointer}#msg{margin:1em 0;font-weight:600}</style>
<h1>Which version sounds most like your own voice?</h1>
<p>Play each version (headphones help). Best method: say a sentence out loud, then immediately play a version; use headphones. Pick the one closest to how you hear yourself <i>while you talk</i>.
Versions are in random order; their settings are hidden. Round <span id="round">1</span>.</p>
<div id="list"></div><div id="msg"></div>
<p><button onclick="next()">Next round (new order)</button></p>
<script>
let items=[],round=1;
async function load(){items=await (await fetch('manifest.json')).json();show();}
function shuffle(a){for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
function show(){const L=document.getElementById('list');L.innerHTML='';
 shuffle(items.slice()).forEach((it,k)=>{const d=document.createElement('div');d.className='v';
  d.innerHTML=`<b>${String.fromCharCode(65+k)}</b><audio controls preload="none" src="${it.file}"></audio>
  <button>This one</button>`;d.querySelector('button').onclick=()=>pick(it.id);L.appendChild(d);});
 document.getElementById('round').textContent=round;}
async function pick(id){const r=await fetch('choice',{method:'POST',headers:{'Content-Type':'application/json'},
 body:JSON.stringify({id,round})});document.getElementById('msg').textContent=r.ok?
 `Saved (round ${round}). Click "Next round" to repeat with a new order, or close this page.`:'Could not save.';}
function next(){round++;document.getElementById('msg').textContent='';show();}
load();
</script></html>"""


def render(recording: str | Path, out_root: str | Path = "listening", seed: int | None = None,
           stage_b_from: dict | None = None) -> Path:
    """Stage A (default): BC amount × brightness grid. Stage B (stage_b_from = my_settings.json of stage A):
    those Level A settings kept, pitch × VTL grid."""
    rec = Path(recording)
    x, fs = sf.read(rec, always_2d=False)
    out = Path(out_root) / (rec.stem + ("_stageB" if stage_b_from else ""))
    (out / "audio").mkdir(parents=True, exist_ok=True)
    if stage_b_from:
        a0 = {"bc_amount_db": float(stage_b_from.get("bc_amount_db", 0.0)),
              "brightness_db": float(stage_b_from.get("brightness_db", 0.0)),
              "strength": float(stage_b_from.get("strength", 1.0)), "warmth_db": float(stage_b_from.get("warmth_db", 0.0))}
        variants = [{"bc_amount_db": None, "brightness_db": None}] + \
                   [{**a0, "pitch_st": p, "vtl": v} for p in PITCH_GRID for v in VTL_GRID]
    else:
        variants = [{"bc_amount_db": None, "brightness_db": None}] + \
                   [{"bc_amount_db": 0.0, "brightness_db": t, "strength": s, "warmth_db": w}
                    for s in STRENGTH_GRID for w in WARMTH_GRID for t in BRIGHT_GRID]
    rng = random.Random(seed)
    ids = rng.sample(range(1000, 9999), len(variants))
    peak = max(float(np.max(np.abs(x))), 1e-9)
    manifest = []
    for vid, v in zip(ids, variants):
        if v["bc_amount_db"] is None:
            y = x * (10 ** (-1 / 20) / peak) if peak > 10 ** (-1 / 20) else x
        else:
            xb = x
            if v.get("pitch_st", 0.0) != 0.0 or v.get("vtl", 1.0) != 1.0:
                from .levelb import transform
                xb = transform(x, fs, v["pitch_st"], v["vtl"])
            y = process(xb, fs, Settings(v["bc_amount_db"], v["brightness_db"], strength=v.get("strength", 1.0),
                                         warmth_db=v.get("warmth_db", 0.0)))
        # level-match all versions (same RMS) so louder ≠ "more like me"
        rms = float(np.sqrt(np.mean(np.square(y)))) or 1e-9
        y = y * (0.05 / rms)
        y = y * min(1.0, 10 ** (-1 / 20) / max(float(np.max(np.abs(y))), 1e-9))
        f = f"audio/{vid}.wav"
        sf.write(out / f, y, fs)
        manifest.append({"id": vid, "file": f, **v, "original": v["bc_amount_db"] is None})
    (out / "settings_key.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    (out / "manifest.json").write_text(json.dumps([{"id": m["id"], "file": m["file"]} for m in manifest]),
                                       encoding="utf-8")
    (out / "index.html").write_text(PAGE, encoding="utf-8")
    return out


def save_choice(folder: Path, payload: dict) -> None:
    f = folder / "choices.json"
    data = json.loads(f.read_text(encoding="utf-8")) if f.exists() else []
    data.append({"id": int(payload["id"]), "round": int(payload.get("round", 1)),
                 "time": datetime.now().isoformat(timespec="seconds")})
    f.write_text(json.dumps(data, indent=1), encoding="utf-8")


def serve(folder: Path, port: int = 8765, open_browser: bool = True) -> None:
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=str(folder), **k)

        def do_POST(self):
            if self.path != "/choice":
                self.send_error(404); return
            n = int(self.headers.get("Content-Length", 0))
            save_choice(folder, json.loads(self.rfile.read(n) or b"{}"))
            self.send_response(204); self.end_headers()

        def log_message(self, *a):
            pass

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), H)
    url = f"http://127.0.0.1:{port}/"
    print(f"Listening test at {url}  (Ctrl+C to stop when you are done)")
    if open_browser:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


def summary(folder: str | Path) -> dict:
    folder = Path(folder)
    key = {m["id"]: m for m in json.loads((folder / "settings_key.json").read_text(encoding="utf-8"))}
    picks = [key[c["id"]] for c in json.loads((folder / "choices.json").read_text(encoding="utf-8"))]
    n_orig = sum(p["original"] for p in picks)
    proc = [p for p in picks if not p["original"]]
    res = {"picks": len(picks), "original_picked": n_orig}
    if proc:
        res["bc_amount_db"] = statistics.median(p["bc_amount_db"] for p in proc)
        res["brightness_db"] = statistics.median(p["brightness_db"] for p in proc)
        res["strength"] = statistics.median(p.get("strength", 1.0) for p in proc)
        res["warmth_db"] = statistics.median(p.get("warmth_db", 0.0) for p in proc)
        if any("pitch_st" in p for p in proc):
            res["pitch_st"] = statistics.median(p.get("pitch_st", 0.0) for p in proc)
            res["vtl"] = statistics.median(p.get("vtl", 1.0) for p in proc)
        res["consistency"] = (f"{max(proc.count(p) for p in proc)} of {len(proc)} processed picks were the same version")
    (folder / "my_settings.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("recording", nargs="?")
    ap.add_argument("--out", default="listening")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-serve", action="store_true")
    ap.add_argument("--no-open", action="store_true", help="do not open the page in the default browser")
    ap.add_argument("--summary", metavar="FOLDER")
    ap.add_argument("--stage-b", metavar="MY_SETTINGS", help="stage B: keep these Level A settings, vary pitch and VTL")
    a = ap.parse_args(argv)
    if a.summary:
        print(json.dumps(summary(a.summary), indent=1)); return
    if not a.recording:
        ap.error("give a recording, or --summary FOLDER")
    sb = json.loads(Path(a.stage_b).read_text(encoding="utf-8")) if a.stage_b else None
    folder = render(a.recording, a.out, stage_b_from=sb)
    n = len(json.loads((folder / "manifest.json").read_text(encoding="utf-8")))
    print(f"rendered {n} versions in {folder}")
    if not a.no_serve:
        serve(folder, a.port, open_browser=not a.no_open)


if __name__ == "__main__":
    main()
