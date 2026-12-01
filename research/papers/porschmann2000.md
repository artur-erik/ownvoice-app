# Pörschmann 2000: Influences of bone conduction and air conduction on the sound of one's own voice

- **Citation (copied from Scopus record, `raw/porschmann2000/scopus_eid_record.json`):** Pörschmann C., "Influences of bone conduction and air conduction on the sound of one's own voice", *Acustica* 86(6), 1038–1045, 2000-11-01. ISSN 00017884. Scopus EID 2-s2.0-0041110551. **No DOI** (none in Scopus; not in OpenAlex).
- **Copy read:** owner-supplied PDF (2026-11-25), saved from the ResearchGate "(PDF)" upload (publication 257128919); source confirmed by owner 2026-11-25. Version: **published** (Hirzel page layout, scan with text recognition; PDF made 2011-02-22 by iText). Licence: none; a free copy of the same paper (rule 4). Title, author and pages match the Scopus record.
- **Files:** `raw/porschmann2000/porschmann2000.pdf`, `.txt` (layout), `_flow.txt` (flow text used for quotes), page renders in `pages/`.
- **Zotero:** existing item, added to collection "OwnVoice G(f) verification 2026-11", PDF attached (2026-11-25).
- **Read:** 2026-11-25, full text, read_level `full_text`.

## Method (as reported)
- AC: transfer function H_Air = p_ERP / p_MRP40 (ERP = 5 mm inside the ear canal, MRP40 = 40 mm in front of the lips), measured in an anechoic room while subjects read a German sentence, "performed for 18 subjects" (p. 1039).
- BC: masked thresholds of pure tones; subjects wore large (2000 cm³) ear protectors, giving >40 dB AC attenuation and no occlusion effect. Series 1: own speech (BC only). Series 2: recorded speech played back, equalised to the AC level (AC only). "masked thresholds were determined for frequencies between 400 Hz and 6500 Hz in steps of 500 Hz or less." (p. 1041). Phones: unvoiced /s/ and voiced /z/ (p. 1041, text recognition gives "lSI", "Izi"). "95% confidence interval of the threshold differences is ±2.5 dB on average" (p. 1041).
- The number of subjects in the BC experiment: **not found** in the text.
- H_Bone = p_ERP,Bone / p_MRP40: the ear-canal pressure of an AC signal that is as loud as the BC sound (eq. 4, p. 1042).

## Key quotes (verbatim, extracted by script from `_flow.txt`)
| # | Quote | Location |
|---|---|---|
| Q1 | "When compared to air conduction, the perception of bone-conducted sound has the greatest influence at about 1 kHz." | p. 1042, §3.1.2, on Fig. 6 |
| Q2 | "between 700 Hz and 1200 Hz bone conduction is the dominant pathway, for the other frequencies air-conducted sound dominates in the perception process of a person's own voice." | p. 1042, §3.1.2 |
| Q3 | "For frequencies between 700 Hz and 1200 Hz bone conduction dominates the perception of a person's own voice." | p. 1044, §6 |
| Q4 | "Resonances of HBone at about 900 Hz, 1800 Hz, and 3600 Hz, which are all multiples of 900 Hz, can be observed." | p. 1042, §3.1.2 |
| Q5 | "[outer-ear vs total BC difference] exceeds 10 dB for all the frequencies above 500 Hz and increases for higher frequencies." | p. 1043, §3.2.2 |
| Q6 | "At frequencies of about 900 Hz and 2.7 kHz the frequency response shows two minima while at frequencies of about 1.8 kHz and 4 kHz maxima can be observed." | p. 1039, §2.1.2 (H_Air) |
| Q7 | "This summation can only be considered as a rough estimate, as the hearing system cannot be considered as a linear system." | p. 1044, §6 (Fig. 10) |

## Figure readings
**Status: figure reading.** Fig. 10 sum curve also stored rerunnably: `figures/porschmann2000_fig10.json` → `.csv` (fig_points.py). These values were read by Claude by eye from 200–250 dpi renders of the scanned figures. Accuracy is about ±1.5 dB, and about ±5 % in frequency. Measured data, but **not citable as exact values**. The owner checks them, or digitises the figures (e.g. WebPlotDigitizer) before they go into the parameter table.

| Figure | Curve | Reading |
|---|---|---|
| Fig. 6 (p. 1042), BC − AC masked-threshold difference, dB | energetic mean (solid) | ≈ −9 at 400 Hz; ≈ −4 at 500 Hz; crosses 0 near 0.7 kHz; peak ≈ **+4** at ≈ 0.8–1 kHz; crosses 0 near 1.2 kHz; ≈ −1.5 at 2 kHz; ≈ −5 at 2.7 kHz; ≈ −13 near 4.5 kHz |
| Fig. 6 | voiced / unvoiced peak | ≈ +5 / ≈ +2 dB (labels corrected 2026-11-26 after the round-2 verifier checked the page image; the first reading had them reversed; Reinfeldt 2010 p. 5 also reports a larger BC share for the voiced phoneme) |
| Fig. 7 (p. 1042), \|H_Bone\|, dB | energetic mean | plateau ≈ **−13** at 0.7–1 kHz; ≈ −20 at 2 kHz; dip ≈ −26 at 2.7 kHz; ≈ −21 at 3.2 kHz; ≈ −39 at 5 kHz |
| Fig. 2 (p. 1039), \|H_Air\|, dB, n = 18 | mean | ≈ −14.5 flat 100–600 Hz; min ≈ −17 at 0.9 kHz; max ≈ −14 at 1.7 kHz; min ≈ −20.5 at 2.7–3 kHz; max ≈ −17 at 4 kHz; ≈ −30 at 6.5–8 kHz; ≈ −41 at 10 kHz |
| Fig. 10 (p. 1044), energetic sum BC + AC, dB | solid | ≈ −12 at 400 Hz; peak ≈ −9 at 0.75–1 kHz; ≈ −11 at 1.5 kHz; ≈ −13 at 2 kHz; ≈ −18 at 2.8 kHz; ≈ −16 at 3.6 kHz; ≈ −19 at 5 kHz; ≈ −31 at 5.5 kHz |

## Round-1 claims checked
| Round-1 claim | Finding | Status |
|---|---|---|
| BC dominant 700–1200 Hz | Q2, Q3 | **confirmed** (quote) |
| … by 0–5 dB | Fig. 6 mean peak ≈ +4 dB (voiced ≈ +5, unvoiced ≈ +2; corrected 2026-11-26) | **confirmed approximately** (figure reading; the text gives no dB value) |
| ~20 dB BC drop above 1 kHz | H_Bone falls ≈ 7 dB by 2 kHz, ≈ 13 dB at the 2.7 kHz dip, ≈ 26 dB by 5 kHz (Fig. 7) | **corrected**: a ~20 dB drop is reached only around 4 kHz (figure reading) |

## Inferences (not measured)
- **Inference:** H_Air and H_Bone are both referenced to the sound pressure at MRP40, i.e. a close-mic recording. The Fig. 10 sum curve, minus H_Air, is therefore Pörschmann's estimate of the own-voice correction at the eardrum, relative to the AC-only signal (rough, by Q7). This is the closest published data to the AC + BC part of G(f).
- **Inference:** Fig. 6 / Fig. 10 suggest the BC branch is a band-pass, not a low-pass: BC lies ≈ 7–9 dB below AC at 400 Hz and peaks near 0.8–1 kHz. Measurements stop at 400 Hz, so below 400 Hz there are no data.
- **Gap:** only two phones (/s/, /z/). The number of subjects in the BC experiment is not given. The stapedius reflex is not considered (it is the subject of task 6).
