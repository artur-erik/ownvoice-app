# OwnVoice

**Hear your recorded voice the way you hear yourself while talking.**

Most people dislike how their voice sounds on a recording. Part of the reason is physical: while you talk, you hear your voice through the air *and* through your skull (bone conduction), which adds a fuller, lower sound that a microphone never picks up. OwnVoice filters a recording to put that back, based on published measurements, and lets you fine-tune it.

> Status: research prototype (v0.7). It runs locally on Windows; nothing is uploaded anywhere.

## Start (Windows)
1. Install [Python 3.10 or newer](https://www.python.org/downloads/) (tick "Add Python to PATH").
2. Download this repository (green **Code** button → **Download ZIP**) and unzip it.
3. Double-click **`app\OwnVoice.bat`**. The first start installs the Python packages once (a few minutes, needs internet). Your browser opens the app.

Then: **Record** (or drop an audio file) → **Switch** between original and "own voice" → move **Effect** until it sounds like you → **Save**. Headphones help.

Details, command line and the listening test: [`app/README.md`](app/README.md).

## How it works
- **Level A, filter:** the recording plus a band-pass "bone-conduction" branch around 1 kHz, added in phase, fitted to Pörschmann (2000); a 600 Hz warmth shelf and a 2 kHz brightness shelf.
- **Level B, pitch and formants:** small changes with PSOLA (Praat "Change gender"); people tend to hear themselves slightly lower.
- **Presets:** the app detects your voice range from the recording and starts from published averages (SELFIX, Orepić et al. 2026; Suzuki et al. 2026). One **Effect** slider scales the whole preset; **Advanced settings** has five sliders.

## Research basis
The parameters come from a documented literature review: [`research/reports/own-voice-round-2.md`](research/reports/own-voice-round-2.md), with one note per paper in `research/papers/` and the full search log in `research/search-log.md`. Every value is marked as a verbatim quote from the paper, a figure reading, an inference, or "not found". Key sources:
- Pörschmann C. (2000), *Acustica* 86(6), 1038–1045: air- and bone-conducted parts of one's own voice.
- Reinfeldt S. et al. (2010), *J. Acoust. Soc. Am.* 128(2), 751–762, doi:10.1121/1.3458855.
- Won S. Y. (2014), Stanford PhD thesis, purl.stanford.edu/zg953cx6994.
- Kimura M. & Yotsumoto Y. (2018), *PLOS ONE* 13(6), e0199443, doi:10.1371/journal.pone.0199443.
- Orepić P. et al. (2026), SELFIX, Interspeech 2026, doi:10.21437/interspeech.2026-1395.

Full-text papers, Scopus search results and library data are not included (copyright and database licences).

## Limits
- One fixed model cannot fit everyone (Kimura & Yotsumoto 2018); the sliders are there for that.
- Headphones and microphones colour the sound; the app does not correct for them yet.
- Not a medical or hearing device.

## How this was made
Code and research were done with an AI assistant (Claude, Anthropic) under the author's direction; how it was used is recorded in [`research/ai-use.md`](research/ai-use.md).

## Licence
MIT, see [`LICENSE`](LICENSE). Quotes from the cited papers remain their authors' and publishers' and are used for citation only.
