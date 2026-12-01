# Won 2014 (thesis): Simulating how humans hear themselves vocalize: a two-parameter spectral model

- **Citation (copied from Stanford PURL MODS, `raw/won2014/purl.xml`):** Won, Sook Young. *Simulating how humans hear themselves vocalize: a two-parameter spectral model.* Thesis (Ph.D.), Stanford University, Department of Music, 2014. Committee in record: Berger J., Chafe C., Slaney M., Wang G. **No DOI**; stable URL https://purl.stanford.edu/zg953cx6994.
- **Licence:** CC BY-NC 3.0 ("This work is licensed under a Creative Commons Attribution Non Commercial 3.0 Unported license (CC BY-NC)", MODS accessCondition); read access: world. Study use allowed (rule 4, NC noted in `ai-use.md`). **If the app becomes commercial, check again before reusing the model filters.**
- **Copy read:** `raw/won2014/won2014_thesis.pdf` (stacks.stanford.edu, 127 PDF pages, text layer). Page numbers below are the thesis's own page numbers.
- **Zotero:** existing item, added to collection "OwnVoice G(f) verification 2026-11", PDF attached (2026-11-26).
- **Read:** 2026-11-26, full text of the method and results sections, read_level `full_text`.

## Method (as reported)
- Experiment One: "We initially recruited ten participants" (p. 39); two were excluded, leaving 8 amateur singers (Group 1). Experiment Two: 13 classical voice students at Seoul National University (Group 2) (p. 40). Validation: "fourteen participants" (p. 91).
- The subjects processed their own recording with an 8-band equalizer until it matched the imagined own voice; the transfer function was estimated from the chosen settings.

## Key quotes (verbatim, extracted by script from `_flow.txt`)
| # | Quote | Location |
|---|---|---|
| W1 | "The center frequencies of the peak filters were at 150 Hz, 300 Hz, 600 Hz, 1200 Hz, 2400 Hz, 4800 Hz, and 9600 Hz" | p. 38, §3.2.1 (second-order peak filters; transitions at fc/2 and 2fc; plus a high shelf at 9600 Hz) |
| W2 | "the necessary range of those filters was set from -5dB to 20dB with steps of 1 dB" | p. 38, §3.2.1 |
| W3 | "all transfer functions in both groups featured a broad band-pass filters with a strong emphasis from 300 Hz to 1200 Hz" | p. 48, §3.4 (except two outliers) |
| W4 | "In Group 1, most transfer functions had peaks at 1200 Hz (the 4th slider) while many of the peaks were at 600 Hz (the 3rd slider) in Group 2" | p. 48 |
| W5 | "α = mean(v1) = 0.2275" (constant weight of the first SVD filter) | p. 67, §4 (model H2) |
| W6 | "setting the zero crossing point (864Hz) as a branch point" (second SVD filter split into a low and a high part) | p. 69, §4 (model H3) |
| W7 | "H3 = f1 ′ + γ · f2 low + δ · f2 high" | p. 69, eq. 4.10 |
| W8 | "The values for γ were from -1 to 1 with steps of 0.2, and those for δ were from -0.5 to 0.5 with steps of 0.1" | p. 69 |
| W9 | "namely, a = -2 and 2, b = -0.5 and 0.5" (weight range of the validation model Hv = Filter 1 + a·Filter 2 + b·Filter 3) | p. 82, §5 |
| W10 | "the proximity score with which participants rated this model was 86.1 in average" | p. 92, §5 summary |

## Round-1 claims checked
| Round-1 claim | Finding | Status |
|---|---|---|
| 8-band EQ curves | Band layout and gain range confirmed (W1, W2). The **per-subject curves are shown only in figures** (Fig. 3.8, p. 49; Fig. 5.5, p. 86); the text gives the shape (W3, W4) | **confirmed (structure)**; curve values **pending** (figure reading or digitising) |
| Rank-2 model filters F1–F3 | Confirmed as H3 / Hv: one constant band-pass filter (f1′ = 0.2275·f1), plus a low-pass part (below 864 Hz) and a high band-cut part of the second SVD filter, with two user weights (W5–W9). The filter shapes are **only in figures** (Figs. 4.3 p. 61, 4.8 p. 67, 4.10 p. 70, 4.11 p. 71; 5.2 p. 77; pages checked by script) | **confirmed (structure)**; filter magnitudes **pending** |

## Note on a range difference in the thesis
- H3 (pilot): γ ∈ [−1, 1] (W8). Hv (validation): a ∈ [−2, 2] (W9). The text doesn't explain why the range changed; use the validation range (W9) for an app slider and say so.

## Inferences (not measured)
- **Inference:** Won's result (emphasis 300–1200 Hz, broad band-pass) agrees in direction with Pörschmann 2000 (BC strongest at 0.7–1.2 kHz). Its upper edge also reaches toward the Reinfeldt 2010 BC peak (1.5–2 kHz) for 5 of 21 subjects ("broader bandwidth extended as high around 2400 Hz", p. 48).
- **Inference:** H3/Hv is a ready-made, perceptually validated form for the app's level A: one fixed filter plus two sliders (low part, high part). This matches the round-1 plan of a default filter plus 2 sliders, but with a data-driven basis instead of a physical AC/BC model. Its slider ranges are W8/W9.
- **Gap:** the numeric filter shapes need digitising (Figs. 4.10 p. 70, 4.11 p. 71, 5.2 p. 77) before use, so no G(f) values from this thesis yet.
