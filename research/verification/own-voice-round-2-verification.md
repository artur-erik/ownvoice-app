# Verification: own-voice-round-2 (mode E, 2026-11-26)

Target: `research/reports/own-voice-round-2.md` (not edited). Verifier: fresh, read-only subagent, research-guide skill v0.9, mode E, templates §6.
Evidence used: saved full texts in `research/raw/<paper>/` (flow text / text / XML, plus page images rendered with `pdf_pages.py`), figure CSVs in `research/figures/`, `ref_check.py` (Crossref + OpenAlex). Notes and `papers/` notes were **not** used as evidence.
Scripts (scratchpad, rerunnable): quote matcher (NFKC + whitespace/hyphen normalisation, case-insensitive, fragments split at "…" and matched in order), context printer, Fig. 10 sum recomputation.

## (a)(b) Existence, metadata, retraction

`ref_check.py` on all 26 DOIs in the report: **26/26 exist, metadata (first author, year) matches, no retraction or correction flagged.** Notes from the script:
- Vurma: online 2013, print 2014 (report says 2014: fine). Bance: online 2012, print 2013 (report says 2013: fine). Borg, Howell, Stenfelt, von Békésy: online date later than print (no issue).
- Suzuki 2026 (10.31234/osf.io/3xkb2_v1): preprint, not peer reviewed (report says so).
- Licences: Ohlenbusch 2024 and Blau 2025 cc-by; Kimura 2018 cc-by; Suzuki cc-by; Toya 2020 cc-by-nd (report says CC BY-ND: correct). Won 2014 thesis: `raw/won2014/purl.xml` gives CC BY-NC 3.0 (report: correct).
- No DOI, not run through `ref_check.py`: Pörschmann 2000 (Scopus EID record saved in `raw/porschmann2000/scopus_eid_record.json`, not re-queried), Vancheri 2024 (HAL hal-04801044, PDF saved), Won 2014 (purl record saved), AES 2008 EID 2-s2.0-84866523861 (**not checked**: no saved record, no DOI).

## Verification table (templates §6)

(a)(b)/Retraction = result of `ref_check.py` ("ok" = exists, matches, none flagged). "Match" = script result of the report's quote in the saved text.

| # | Claim (single) | Reference | DOI / ID | (a) | (b) | Retr. | Quote (verbatim, from saved text) | Location | (c) supports | Status | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | H_Air minima ≈ 0.9, 2.7 kHz; maxima ≈ 1.8, 4 kHz | Pörschmann 2000 | EID 2-s2.0-0041110551 | record saved | – | – | "At frequencies of about 900 Hz and 2.7 kHz the frequency response shows two minima while at frequencies of about 1.8 kHz and 4 kHz maxima can be observed." | p. 1039 | yes | **corrected** | Report's quote fragments are out of order ("two minima … 900 Hz …"): use the verbatim sentence. Scanned PDF: both OCR texts agree; page image of p. 1039 not viewed. n = 18 confirmed ("performed for 18 subjects"). |
| E2 | BC dominant 0.7–1.2 kHz | Pörschmann 2000 | EID | record | – | – | "between 700 Hz and 1200 Hz bone conduction is the dominant pathway" | p. 1042 (page image checked); also p. 1044 §6 | yes | confirmed | |
| E3 | H_Bone resonances 0.9, 1.8, 3.6 kHz | Pörschmann 2000 | EID | record | – | – | "Resonances of HBone at about 900 Hz, 1800 Hz, and 3600 Hz" | p. 1042 (page image checked) | yes | confirmed | |
| E4 | AC + BC sum is rough | Pörschmann 2000 | EID | record | – | – | "This summation can only be considered as a rough estimate" | p. 1044 §6 + Fig. 10 caption (page image checked) | yes | confirmed | Same sentences call the sum "energetic": see check (ii). |
| E5 | BC dominates 1–2 kHz | Reinfeldt 2010 | 10.1121/1.3458855 | ok | ok | none | match in order ("BC part … dominated at frequencies between 1 and 2 kHz") | post-print Abstract | yes | confirmed | "for most phonemes" not checked word by word. |
| E6 | BC peak 1.5–2 kHz | Reinfeldt 2010 | same | ok | ok | none | "the highest contributions of the BC part of one's own vocalization were at frequencies between 1.5 and 2 kHz" | post-print §IV.C | yes | confirmed | |
| E7a | Nasals BC ≈ +12 dB re AC at 1–2 kHz | Reinfeldt 2010 | same | ok | ok | none | "the BC part was about 12 dB higher than the AC part around 1 - 2 kHz" | post-print | yes | confirmed | |
| E7b | /o/ BC ≈ +15 dB re AC at 2 kHz | Reinfeldt 2010 | same | ok | ok | none | "it is about 15 dB higher than the AC component at 2 kHz" | post-print | yes | confirmed | |
| E8a | Fricatives: BC dominates < 350 Hz | Reinfeldt 2010 | same | ok | ok | none | "our own perception of the fricatives was dominated by BC sound at frequencies below 350 Hz and between 1.4 and 2.1 kHz" | post-print | yes | confirmed | |
| E8b | Plosives: BC dominates < 300 Hz (and parameter row "BC ≥ AC") | Reinfeldt 2010 | same | ok | ok | none | "the plosives (/k/ and /t/); they had larger BC contribution at low frequencies (below 300 Hz)" | post-print §V | partly | **demoted** | Text says "larger BC contribution", not "dominated" / BC ≥ AC. Reword to the quote unless another sentence states dominance. |
| E9 | Ratios may be biased upward | Reinfeldt 2010 | same | ok | ok | none | "may be biased towards higher values" | post-print §IV.A | yes | confirmed | |
| E10 | Stapedius effect on BC unknown in humans | Reinfeldt 2010 | same | ok | ok | none | "since the influence from the stapedius muscle on BC sound transmission is not known in the human" | post-print §IV.C | yes | confirmed | |
| E11 | Ear-canal method misses BC > 4 kHz | Vancheri 2024 | HAL hal-04801044 | not run (no DOI) | – | – | "(it does not estimate BC sounds above 4 kHz)" | p. 1 | yes | confirmed | |
| E12 | Occluded: in-ear mic amplifies < 600 Hz, attenuates > 1.5 kHz | Ohlenbusch 2024 (arXiv preprint read) | 10.1051/aacus/2024032 | ok | ok | none | "the low frequency region below approximately 600 Hz is amplified at the in-ear microphone … whereas the frequency region above approximately 1.5 kHz is attenuated" | arXiv text, Results | yes | confirmed (preprint) | Published version is CC BY / diamond OA: can be read to drop the "preprint" caveat. Statement is "for most talkers", speech-independent RTFs. |
| E13 | Own-voice OE: gain < 700 Hz, loss > 700 Hz | Blau 2025 | 10.1051/aacus/2025055 | ok | ok | none | "an amplification of the sound pressure in the occluded, relative to the open ear, below about 700 Hz and an attenuation above 700 Hz" | §3.1.2 (not checked) | yes | confirmed | n = 19 not checked. |
| E14 | No general own-voice filter | Kimura 2018 | 10.1371/journal.pone.0199443 | ok | ok | none | match: "no general filter that represented own voice" | Exp. 1 Results | yes | confirmed | n = 10 not found by script (pattern miss; not checked). |
| E15 | Step filter rated less like own voice than recording | Suzuki 2026 | 10.31234/osf.io/3xkb2_v1 | ok | ok | none | Study 1: "the recorded voice was rated as significantly more like the participants' own voices than the step-filtered voice (t(46) = 6.64 …)"; same in Study 2 (t(106) = 4.21) | Results > Phase 2 | yes | confirmed (preprint) | |
| E16 | RC beats recording, t(46) = 2.55; generalised RC beats recording, t(106) = 2.44 | Suzuki 2026 | same | ok | ok | none | "the RC voice was rated as significantly more similar to one's own voice than both the recorded (t(46) = 2.55 …"; "the generalized RC voice was rated … than both the recorded (t(106) = 2.44 …" | Results > Phase 2, Studies 1–2 | yes | confirmed (preprint) | n = 24 and 54 confirmed. |
| E17 | RC shape: cut < 630, boost 630–1530, cut 1530–3190 Hz | Suzuki 2026 | same | ok | ok | none | "power attenuation was observed in the low-frequency band below approximately 630 Hz, whereas power amplification was found in the mid-frequency band between 630 and 1530 Hz. Conversely, power attenuation was again observed in the high-frequency band between 1530 and 3190 Hz" | Results > Phase 1 | yes | confirmed (preprint) | Matches in `suzuki2026_clean.txt` (line numbers break the flow text). |
| E18 | SELFIX low shelf +6.68 dB; trapezoid no effect | Orepić 2026 | 10.21437/interspeech.2026-1395 | ok | ok | none | "The 600 Hz low-shelf filter was significantly increased (mean = 6.68 dB, t(124) = 6.77 …) … whereas the trapezoid filter showed no effect" | §3.1 | yes | confirmed | |
| E19 | Match ≈ 76/100; settings stable r ≥ 0.75 | Orepić 2026 | same | ok | ok | none | "(mean ± SD = 76.46 ± 19.39)"; "all pairwise rs ≥0.75" | §3.1–3.2 | yes | confirmed | N = 25 confirmed. |
| E20 | Males −0.74 st pitch, VTL 1.01 | Orepić 2026 | same | ok | ok | none | "Males lowered pitch (mean = -0.74 semitones … ) and increased VTL (mean = 1.01 …)" | §3.1 | yes | confirmed | |
| E21 | Won model rated 86.1 | Won 2014 | purl zg953cx6994 | record saved | – | – | "the proximity score with which participants rated this model was 86.1 in average" | thesis p. 92 | yes | confirmed | n = 14 confirmed. |
| E22 | Won EQ: broad band-pass, emphasis 300–1200 Hz | Won 2014 | purl | record | – | – | "all transfer functions in both groups featured a broad band-pass filters with a strong emphasis from 300 Hz to 1200 Hz" | thesis p. 48 | yes | confirmed | Text: "except the two outliers". |
| E23 | MEMR while speaking: −0.376 dB, larger than listening | Terband 2024 | 10.21437/issp.2024-30 | ok | ok | none | "the intercept for condition B (-0.376 dB) was outside of the 95% confidence interval for condition A … the speak condition (condition B) produced a larger effect of the MEMR" | §3 | yes | confirmed | n = 10 analysed ("the 10 participants") confirmed. Reflectance, not transmission: report's caveat is right. |
| E24 | MEMR before speech onset, not before playback | Terband 2024 | same | ok | ok | none | "MEMR was activated prior to the onset of speech, but not prior to the playback" | Abstract | yes | confirmed | 15 speakers confirmed. |
| E25 | MEMR effect below ≈ 1.5 kHz | Terband 2024 citing Metz 1952 | same | ok | ok | none | "(Metz 1952), particularly below about 1.5kHz" | §1 | yes (as citation) | lead | Correctly a lead. |
| E26 | Human MEM effects: no effect to 40 dB below 2 kHz | Reinfeldt citing Morgan & Dirks 1975 | 10.1121/1.3458855; 10.1121/1.380464 | ok; ok | ok; ok | none | "range from no effect to an attenuation that increases with decreased frequency below 2 kHz reaching 40 dB (Morgan and Dirks, 1975)" | post-print | yes (as citation) | lead / pending | Correctly a lead; Morgan & Dirks closed. |
| P-C1 | SELFIX Table 1 ranges (LS ±10 / ±60 dB step 1; F0 ±2 / ±12 st step 0.1; VTL 0.90–1.10; trapezoid 0–100 %) | Orepić 2026 | same | ok | ok | none | "Pitch (F0) shift semitone 0.0 [−2.0, +2.0] [−12.0, +12.0] 0.1 … (VTL) scaling ratio 1.0 [0.90, 1.10] … (LS) dB 0.0 [−10, +10] [−60, +60] 1 Trapezoid filter [13] % 0 [0, 100]" | Table 1 | yes | confirmed | |
| P-C2 | Trapezoid 1.7–3.2 kHz vs low-pass < 300 Hz | Orepić 2026; Morii 2021 | …-1395; 10.1250/ast.42.218 | ok | ok | none | "preserving energy approximately between 1.7 and 3.2 kHz"; "the low-pass filter that passes the low-frequency band below 300 Hz most closely reproduced one's own voice" | SELFIX §1; Morii §1 | yes (both secondary) | lead | Correct as lead; Vurma pending. |
| P-D1 | Step filter sign disputed | Kimura 2018; Suzuki 2026 | as above | ok | ok | none | Kimura: "+3 dB for a signal higher than 1 kHz and -3 dB for a signal lower than 1 kHz"; Suzuki: "increased frequencies below 1 kHz by +3 dB and decreased frequencies above 1 kHz by -3 dB" | Exp. 1 Intro; Method | yes | lead | Morii 2021 (3rd secondary) is garbled ("steps of 3 dB for signals higher … and +3 dB for signals lower than 1,000 Hz"), leaning to Suzuki's sign. Could be added. |
| P-D2 | Kimura band-pass 300–1200 Hz | Kimura 2018 | as above | ok | ok | none | "filter passing from 300 to 1200 Hz as a bandpass filter" | Exp. 1 Intro | yes | confirmed | Secondary description of ref [13]. |
| P-D3 | RC gain "constant gain of 50"; male/female shift 207 Hz | Suzuki 2026 | as above | ok | ok | none | "constant gain of 50"; "the male average filter was shifted by 207 Hz toward the higher frequencies" | Method; Supplement | yes | confirmed (preprint) | Quote taken directly here, not from a note. |
| P-B1 | Won EQ peaks 150 … 9600 Hz + high shelf | Won 2014 | purl | record | – | – | "center frequencies of the peak filters were at 150 Hz, 300 Hz, 600 Hz, 1200 Hz, 2400 Hz, 4800 Hz, and 9600 Hz, and the high shelf filter" | thesis ch. 3 | yes | confirmed | |
| P-B2 | Won EQ gain −5 … +20 dB, 1 dB steps | Won 2014 | purl | – | – | – | not found by script (only "-5 dB to 5 dB with steps of 1dB" for the example Fig. 3.2) | p. 37–38 | unclear | **pending** | Range −5…+20 dB not located; recheck p. 38 or reword to the quote. |
| P-B3 | Constant weight 0.2275; split 864 Hz; γ −1…1 step 0.2, δ −0.5…0.5 step 0.1; a ±2, b ±0.5 | Won 2014 | purl | – | – | – | "constant weight α = 0.2275"; "the zero crossing point (864Hz) as a branch point"; "γ were from -1 to 1 with steps of 0.2 … δ were from -0.5 to 0.5 with steps of 0.1"; "a = [-2: 0.2: 2] and b = [-0.5: 0.1: 0.5]" | pp. 66–76 | yes | confirmed | Report writes "f1′ = 0.2275 · f1": text gives α as a weight; same meaning. |
| O1 | Fukuda: N = 459; BC mismatch "unlikely to account for" individual differences | Fukuda 2026 | 10.21437/interspeech.2026-973 | ok | ok | none | "(N = 459)"; phrase "unlikely to account for" matched | Abstract | yes | confirmed | |
| X1 | SELFIX "arguing against a single fixed spectral transfer function" | Orepić 2026 | …-1395 | ok | ok | none | match | p. 3510 | yes | confirmed | |

### Figure readings (value vs CSV, not vs figure)

All by Claude, not checked by the owner → status **figure reading (by Claude)** stays.

| Report row | CSV | Result |
|---|---|---|
| AC level H_Air (Fig. 2) | `porschmann2000_fig2.csv` | All 7 values match (0.9 kHz −17.54; 1.7 kHz −13.97; 2.7 kHz −20.61; 4 kHz −17.43; 8 kHz −30.00; 9.8 kHz −40.63). "−14.6 (100–500 Hz)": CSV spans −13.97 … −14.62 there; write "−14.0 … −14.6". |
| H_Bone mean (Fig. 7) | `porschmann2000_fig7.csv` | All 7 values match. |
| g_bc +3.6 at 1 kHz, +2.8 at 0.8 kHz; −8.6 at 400 Hz; unvoiced/voiced peaks +2.2 / +4.8 (Fig. 6) | `porschmann2000_fig6.csv` | All match (3.62, 2.83, −8.57; unvoiced 2.19, voiced 4.83). |
| Fig. 10 points, net G (eq. 5, parameter row) | `porschmann2000_fig10.csv` | All match (e.g. 0.8 kHz −8.98 − (−16.28) = +7.30; 5 kHz +1.69). |
| Won f1′, f2_low, f2_high, Fig. 5.2 envelopes | `won2014_*.csv` | All values match. |
| Reinfeldt /o/ peak +17.0 | `reinfeldt2010_fig7_top.csv` | Matches (16.98). Text value (+15 dB, E7b) outranks it: report says so. |
| Round-1 vs round-2 table, round-2 column | CSVs | All round-2 values match. Round-1 column not checked (notes are not evidence). |

### Inferences: arithmetic (recomputed by script)

| Eq. | Result |
|---|---|
| (1) | −6.0, −15.4, −26.0 dB; dip −2.9, bump +0.6: correct. |
| (2) | f_lo 621.6, f_hi 1374.9, f0 924.4 Hz, Q 1.227: correct. |
| (3) | +10.14 and −9.28 dB/oct: correct (s_hi uses the 1 kHz point, −13.7, while s_lo uses the 0.8 kHz peak: fine, but say so). |
| (4) | 800 Hz: L_pow −11.73, L_coh −8.82: correct. "Within 1.1 dB of L_coh": max deviation is **1.16 dB** (3.15 kHz) → write "≤ 1.2 dB". "1.5–3.1 dB above L_pow": 1.45–3.08 → "1.4–3.1 dB". |
| (5) | +2.78, +7.86, +4.53, +1.85 dB: correct. |
| (6) | 0.29, 0.58 ms; f_n = 1 kHz: correct. |
| (7) | 299 Hz, 2223 Hz, centre 816 Hz: correct. |
| (8) | 11.4 dB: correct. |

## Claim → source sweep

**Factual sentences without a citation or quote**
1. Contradictions, "Low frequencies": Suzuki "brighter self-voice; higher spectral centroid and F1 (st2 note)": no quote or location, only a note. Add the quote or drop.
2. Contradictions, "Default filter + 2 sliders": SELFIX "the four together rated higher than its Part 1 (st2 note, p. 3510, §3.2)": no quote. Add the quote.
3. Answer Q6 and acceptance criterion 4: "14 engine runs … 4 engines": process claim from the logs; not checked here (logs not read).
4. A1: MRP40 = "40 mm in front of the lips": no quote in the report (not checked against the text).
5. E13 "n = 19", E14 "n = 10", E5 "for most phonemes", E12 "18 talkers" (the text says "all 18 talkers": confirmed): design columns without quotes; E13/E14 n not checked.

**References never cited in a claim**: all DOIs in "Pending values" (Rabinowitz, Toya 2020/2024/2025, Borg & Zakrisson, Sesterhenn, Barac-Cikoja, Howell, Bance, McBay, Andrews, Stenfelt & Reinfeldt, von Békésy, AES 2008, Pucher & Woltron) appear only in the reading list. Acceptable as reading-list items (each has a DOI or ID); none carries a value.

## The two specific checks

**(i) Pörschmann Fig. 6, unvoiced vs voiced.** Page 5 (journal p. 1042) rendered at 250 dpi and a 500 dpi crop of Fig. 6. The figure has no legend; it carries the in-figure labels "unvoiced" (beside the **dash-dot** curve, which is the upper curve at 1.25–3.5 kHz, peak ≈ +1 dB near 3 kHz) and "voiced" (beside the **dashed** curve, the lower one there). The curves cross at ≈ 1.25 kHz. Below the crossing the **dashed (voiced) curve is on top, peak ≈ +5 dB near 0.9–1 kHz**, and the dash-dot (unvoiced) curve is below the solid mean, peak ≈ +2 dB. So the figure shows **voiced > unvoiced at the peak**: the round-2 CSV (+2.2 unvoiced / +4.8 voiced) is right and the round-1 note (unvoiced +6 / voiced +3) is reversed. Fig. 7 has the same styles and labels, and the text (p. 1042) says that between 1.2 and 3 kHz "for voiced phones the decrease … is steeper than for the unvoiced phones", which fits dashed = voiced. Caveat: identity rests on label placement (no legend); the owner should confirm by eye.

**(ii) Fig. 10 sum rule.** Recomputed from `porschmann2000_fig10.csv`, 13 points (paired by index; AC/BC x values differ by ≤ 3 % from the sum's x):

| Rule | Mean absolute error vs read sum | Max abs. error |
|---|---|---|
| Energetic (power) sum 10·log10(10^(A/10)+10^(B/10)) | **2.37 dB** (read curve is 1.45–3.08 dB above it at every point) | 3.08 dB (629 Hz) |
| In-phase (pressure) sum 20·log10(10^(A/20)+10^(B/20)) | **0.28 dB** | 1.16 dB (3.15 kHz) |

The readings fit the in-phase sum far better. **But the paper's own text says otherwise**: p. 1044 §6 (page image checked) "The solid line represents the energetic sum of the amplitude responses of the two components", and the Fig. 10 caption calls it "this energetic summation". So: the plotted curve behaves like a pressure (amplitude) sum while the text calls it energetic. The report's open question "either the paper defines the sum another way, or the reading is off; owner to check against p. 1044" is now answered as far as the text goes: the text says "energetic", the plot (as read) does not match a power sum. The reading error (±0.3 dB flat parts) cannot explain a systematic +2.4 dB offset.

## Required corrections to the report (most important first)

1. **Eq. (4) / Summation-rule row / Q-a / owner list:** replace "Either the paper defines the sum another way, or the reading is off. Owner to check against p. 1044" with the verbatim text (p. 1044 §6: "The solid line represents the energetic sum of the amplitude responses of the two components"; caption: "energetic summation") and state the conflict: the plot as read fits an in-phase sum (MAE 0.28 dB) and not a power sum (MAE 2.37 dB, always 1.4–3.1 dB higher). Change "within 1.1 dB" to "≤ 1.2 dB". The decision for the app stays with the owner (Q-a), now with both facts.
2. **Fig. 6 comparison table and owner list:** the page image shows voiced (dashed) ≈ +5 dB and unvoiced (dash-dot) ≈ +2 dB at the peak, so the round-2 CSV labelling is right and the round-1 note is reversed. Replace "order reversed" with "round-1 note reversed; figure (labels) agrees with round-2 CSV", keep the owner's visual check.
3. **E8 / "BC below 350 Hz" row:** for plosives the source says "larger BC contribution at low frequencies (below 300 Hz)", not that BC dominates or BC ≥ AC. Reword (fricatives: dominance confirmed; plosives: "larger BC contribution").
4. **E1 quote:** use the verbatim sentence (fragments are out of order in the report).
5. **Won EQ range "−5 … +20 dB"** (part B, row 1): not found in the saved text; only "−5 dB to 5 dB with steps of 1 dB" (example, Fig. 3.2). Mark pending or reword until W1/W2 is rechecked on p. 38.
6. **Two uncited sentences** in "Contradictions" (Suzuki brighter self-voice; SELFIX four sliders vs Part 1): add quote + location or move to Gaps.
7. **AC level row:** "−14.6 dB (100–500 Hz)" → "−14.0 … −14.6 dB (100–500 Hz)" (CSV).
8. **Eq. (3):** note that s_hi is taken from the 1 kHz point, s_lo to the 0.8 kHz peak (arithmetic is right).
9. Optional: P-D1 can add Morii 2021 as a third secondary description of the step filter; E12 can be upgraded by reading the published CC BY version.

Not checked in this pass: AES 2008 EID (no record), Pörschmann Scopus record (saved, not re-queried), round-1 note values (not evidence), search counts and logs (criterion 6), E13/E14 sample sizes, A1 MRP40 definition. The owner should spot-check a sample of the confirmed (c) rows (mode E step 4).

## Lead's actions on this verification (2026-11-26)
- E1: quote replaced by the full verbatim sentence (p. 1039).
- E8: corrected (fricatives: dominance quoted; plosives: "larger BC contribution", no dominance); same fix in papers/10.1121_1.3458855.md and INDEX.md.
- Won EQ range: confirmed. The saved text has the quote with an 'fi' ligature ("ﬁlters"), so the plain search missed it; re-matched by script, p. 38.
- Fig. 6 labels: round-1 note papers/porschmann2000.md corrected (voiced ≈ +5, unvoiced ≈ +2 dB).
- Fig. 10 summation: report text updated with the recomputed errors (in-phase 0.28 dB mean, ≤ 1.2 dB; energetic 2.37 dB mean) and the contradiction with the paper's wording "energetic sum".
