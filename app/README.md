# OwnVoice app: Level A + B prototype (v0.7, 2026-12-01)

Turns a close-mic recording into an estimate of the voice as the speaker hears it while talking.

## Start
Double-click **`OwnVoice.bat`** in this folder. The first start sets up the Python packages once (a few minutes, needs Python 3.10+ and internet); later starts take seconds. Your browser opens the app.

1. **Your voice:** press **● Record** and talk normally for 10–30 s (or drop an audio file). The app detects your voice range and applies the research preset at once.
2. **Listen and compare:** the **Switch** button jumps between the original and your own voice at the same moment. Move **Effect** until it sounds like you. Headphones help; say a sentence out loud first, then listen.
3. **Keep it:** **Save as file**. **Quit** (top right) stops the app.

Nothing leaves the computer. **Advanced settings** (collapsed) holds five sliders (strength, warmth, brightness, pitch, formants) and the pitch method; they start from the current preset. Presets and their sources: `ownvoice/presets.py` (voice range from the median pitch, boundary 165 Hz, an engineering choice; strength 100 % from Pörschmann 2000; warmth +6.68 dB, pitch and formants from SELFIX 2026; BC peak +207 Hz for higher voices, inference from Suzuki 2026).

Command line (optional): `.venv\Scripts\python -m ownvoice in.wav -o out.wav` with the same settings as options (`--help`).

## Find your own settings (listening test)
```
.venv\Scripts\python -m ownvoice.tune my_recording.wav
```
Renders 19 blind, level-matched versions (own-voice strength 50/100/200 % × warmth 0/+6 dB × brightness −4/0/+3 dB, plus the original) and opens a local page (this computer only). Pick the version closest to how you hear yourself while talking; do 3–5 rounds (the order is reshuffled). Then:
```
.venv\Scripts\python -m ownvoice.tune --summary listening\my_recording
.venv\Scripts\python -m ownvoice my_recording.wav -o my_ownvoice.wav --settings listening\my_recording\my_settings.json
```
Stage B (pitch and formants, after stage A): keeps your Level A settings and varies pitch (0, −0.5, −1 st) × VTL (0.98, 1.00, 1.02):
```
.venv\Scripts\python -m ownvoice.tune my_recording.wav --stage-b listening\my_recording\my_settings.json
.venv\Scripts\python -m ownvoice.tune --summary listening\my_recording_stageB
```
The stage-B `my_settings.json` holds all four values (BC amount, brightness, pitch, VTL) for `--settings`.
Recordings and results stay in `listening/` (not in git).

## Level B: pitch and formants (v0.2)
```
.venv\Scripts\python -m ownvoice my_recording.wav -o out.wav --pitch-st -0.7 --vtl 1.01
```
PSOLA via Praat "Change gender" by default (re-spaces the real waveform periods; natural for small shifts), WORLD vocoder optional (`--method world`); applied before the Level A filter. `--pitch-st` −2 … +2 semitones, `--vtl` 0.90 … 1.10 (vocal-tract length; > 1 moves formants up). Ranges as in SELFIX (Orepić et al. 2026), where male users chose on average −0.74 st and VTL 1.01: you tend to hear yourself slightly lower. Defaults are neutral (no change).

## How it works
y = shelf( x + g_bc · BP(x) ): the recording plus a band-pass "bone-conduction" branch, added in phase, then a brightness shelf. Response plot: `docs/response.png`.

Defaults (`ownvoice/default_params.json`) are fitted by `python -m ownvoice.fit` to Pörschmann 2000, Fig. 10 (own-voice sum minus air-conducted path): f0 ≈ 1055 Hz, Q 0.75, one 2nd-order section, g_bc 1.3 (peak +7.2 dB); fit RMS 0.8 dB, max 2.4 dB (400 Hz–5.9 kHz).

## Design decisions (head of development, 2026-12-01; evidence in `research/reports/own-voice-round-2.md`)
| Question | Decision | Why |
|---|---|---|
| Q-a summation | in phase (pressure sum) | Pörschmann's plotted sum fits in-phase (0.28 dB error) better than power sum (2.37 dB) |
| Q-b BC peak | fitted to Pörschmann (≈ 1.05 kHz); `--bc-f0` for 1.5–2 kHz (Reinfeldt) | only source with transfer re a close mic; the two studies disagree |
| Q-c stapedius stage | left out of v0.1 | no human dB value found (Q6) |
| Q-d sliders | BC amount + brightness | round-1 plan; supported by Won (two-part model) and SELFIX (low-shelf boost) |

## Owner listening test 1 (2026-12-01)
With v0.1–v0.3 the owner heard no difference between versions, or between a version and the original, beyond their own uncertainty. Measured on the owner's recording: after level matching the versions differed by only 1–4 dB per band, and the old BC slider moved its band by only about ±1–2 dB (the in-phase sum saturates). This agrees with the literature: fixed own-voice filters are weak (Kimura & Yotsumoto 2018: no general filter; Suzuki et al. 2026: step filter rated less own-like than the plain recording), while users who tune themselves move much further (SELFIX: +6.7 dB low shelf, −0.7 st). v0.4 therefore: strength 0–200 % (dB-scaled), a 600 Hz warmth shelf ±10 dB, and an A/B switch at the same playback position. The re-rendered grid now spans up to ≈ 10 dB between bands.

## Owner listening test 2 (2026-12-01)
The owner found settings that sound close (strength 140 %, warmth +7 dB, brightness −5 dB, pitch −1.6 st, formants 0.93; saved in `listening/my_settings_gui.json`), but heard an "electrical" sound after rendering. Measured: no extra noise in pauses; the WORLD vocoder raised the harmonics-to-noise ratio from 11.8 dB (original) to 14.4 dB, i.e. the voice became more periodic than a real voice (the typical buzzy vocoder sound). v0.5: Level B uses PSOLA (Praat "Change gender") by default, HNR 12.2 dB (close to the original); WORLD stays selectable.

## Status and limits
- The default curve rests on figure readings by Claude (`research/figures/`), checked by a second independent AI reading (not by the owner).
- No measured AC/BC delay: none applied. No mic/device correction yet.
- Personalisation matters (Kimura 2018, SELFIX 2026): a fixed default will not suit everyone; the sliders are the answer for now.
- Next: listening test on the owner's voice → defaults; add Level B to the listening test; a simple GUI.

Tests: `.venv\Scripts\python -m pytest tests`
