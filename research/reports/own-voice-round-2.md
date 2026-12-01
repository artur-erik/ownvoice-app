# Own voice, round 2: Q7 (own-voice transfer and simulation since 2000) and Q6 (stapedius during vocalisation) (report, 2026-11-26)

Report writer, research-guide skill v0.9, mode B step 10. Written only from: `notes/own-voice-round-2/` (st1-transfer, st2-perception, st3-stapedius, st3-gap-round), `papers/*.md` (round 1), `figures/README.md` + `figures/*.csv`, `plans/round2-plan.md`, `INDEX.md`. No new searches. Quotes are short extracts; the full quote and its extraction path are in the note named in each row. Figure readings are by Claude. On 2026-12-01 an independent second reading checked Pörschmann Figs. 2, 7, 10 and Won Figs. 4.11 (top), 5.2: mean differences 0.02–0.39 dB, largest 2.9 dB (Fig. 7, 4 kHz slope) (`figures/check2/comparison.md`). Status: AI-checked, not owner-checked (owner delegated checks, 2026-12-01). Pörschmann Fig. 6, Reinfeldt Fig. 7 and Won Fig. 4.11 (lower) are not yet checked.

## Answer

- **Q7.** Only two studies read in full give AC and BC own-voice transfer in dB vs frequency: Pörschmann 2000 (H_Air and H_Bone, both re a mic 40 mm in front of the lips) and Reinfeldt et al. 2010 (BC re AC, 10 phonemes). Since 2018 the work moved to perception: user sliders (SELFIX, Won's two-weight model) and reverse correlation (Suzuki 2026, preprint). Fixed published filters do not work for everyone; personalised ones rate higher. The BC branch looks like a **band-pass** (Pörschmann, figure reading), not the round-1 low-pass. No measured AC or BC delay was found.
- **Q6.** **Not found**: there is no measured human dB-vs-frequency attenuation from middle-ear muscle contraction during one's own vocalisation in any source read in full (14 engine runs and connector searches in Scopus, Semantic Scholar, OpenAlex and PubMed, plus snowballing; literature thin). The only measurement during speaking is a −0.376 dB change in reflected click level (Terband 2024). That is a reflectance change, not a transmission loss. The contraction starts before speech onset.

## Evidence (measured in studies)

| # | Claim / value | Quote (short) | Location | Source (DOI / ID) | Design, n | Status |
|---|---|---|---|---|---|---|
| E1 | H_Air: minima ≈ 0.9 and 2.7 kHz, maxima ≈ 1.8 and 4 kHz | "At frequencies of about 900 Hz and 2.7 kHz the frequency response shows two minima while at frequencies of about 1.8 kHz and 4 kHz maxima can be observed." | p. 1039, §2.1.2 | Pörschmann 2000, no DOI, Scopus EID 2-s2.0-0041110551 | reading task, ear canal re MRP40, n = 18 | confirmed quote |
| E2 | BC dominates at 0.7–1.2 kHz | "between 700 Hz and 1200 Hz bone conduction is the dominant pathway" | p. 1042, §3.1.2; also p. 1044, §6 | EID 2-s2.0-0041110551 | masked thresholds, /s/ /z/, 400–6500 Hz; BC n not found | confirmed quote |
| E3 | H_Bone resonances at 0.9, 1.8, 3.6 kHz | "Resonances of HBone at about 900 Hz, 1800 Hz, and 3600 Hz" | p. 1042, §3.1.2 | EID 2-s2.0-0041110551 | as E2 | confirmed quote |
| E4 | AC + BC summation is rough | "can only be considered as a rough estimate" | p. 1044, §6 | EID 2-s2.0-0041110551 | – | confirmed quote |
| E5 | BC dominates at 1–2 kHz for most phonemes | "BC part … dominated at frequencies between 1 and 2 kHz" | post-print p. 3, Abstract | 10.1121/1.3458855 | ear-canal pressure + thresholds, 10 phonemes, n = 20 | confirmed quote |
| E6 | BC peak at 1.5–2 kHz (authors compare with Pörschmann) | "highest contributions of the BC part … between 1.5 and 2 kHz" | post-print p. 32, §IV.C | 10.1121/1.3458855 | as E5 | confirmed quote |
| E7 | BC re AC: nasals ≈ +12 dB at 1–2 kHz; /o/ ≈ +15 dB at 2 kHz | "about 12 dB higher" / "about 15 dB higher … at 2 kHz" | post-print pp. 33, 26 | 10.1121/1.3458855 | as E5 | confirmed quote |
| E8 | Fricatives: BC dominates below 350 Hz. Plosives: larger BC contribution below 300 Hz (dominance not stated) | "own perception of the fricatives was dominated by BC sound at frequencies below 350 Hz"; plosives "had larger BC contribution at low frequencies (below 300 Hz)" | post-print p. 31 (fricatives), p. 33 (plosives) | 10.1121/1.3458855 | as E5 | confirmed quote (fricatives); corrected after verification (plosives) |
| E9 | Reinfeldt ratios may be biased upward | "may be biased towards higher values" | post-print p. 28, §IV.A | 10.1121/1.3458855 | – | confirmed quote |
| E10 | Stapedius effect on BC is unknown in humans | "not known in the human" | post-print p. 30, §IV.C | 10.1121/1.3458855 | – | confirmed quote |
| E11 | Ear-canal BC method misses BC above 4 kHz | "it does not estimate BC sounds above 4 kHz" | p. 1, Introduction | Vancheri et al. 2024, no DOI, HAL hal-04801044 | running speech, n = 6 | confirmed quote |
| E12 | Occluded ear: in-ear mic amplifies < ≈ 600 Hz, attenuates > ≈ 1.5 kHz re canal entrance | "below approximately 600 Hz is amplified … above approximately 1.5 kHz is attenuated" | arXiv 2310.06554, Results, Fig. 8 | 10.1051/aacus/2024032 (preprint read) | hearable, 18 talkers | confirmed quote (preprint) |
| E13 | Own-voice occlusion effect: gain < ≈ 700 Hz, loss > 700 Hz | "below about 700 Hz and an attenuation above 700 Hz" | §3.1.2 | 10.1051/aacus/2025055 | vented hearable, n = 19 | confirmed quote |
| E14 | No general own-voice filter | "no general filter that represented own voice" | Exp. 1 > Results > para 2 | Kimura & Yotsumoto 2018, 10.1371/journal.pone.0199443 | paired comparison, n = 10 | confirmed quote |
| E15 | Step filter rated less like own voice than plain recording | "recorded voice was rated as significantly more like … than the step-filtered voice" | Results > Phase 2, Study 1 | Suzuki et al. 2026, 10.31234/osf.io/3xkb2_v1 (preprint) | n = 24 | confirmed quote (preprint) |
| E16 | Individual RC filter beats recording and step filter; averaged RC filter beats recording for new speakers | t(46) = 2.55 (vs recording); t(106) = 2.44 (generalised) | Results > Phase 2, Studies 1–2 | 10.31234/osf.io/3xkb2_v1 | n = 24; n = 54; /a:/ only | confirmed quote (preprint) |
| E17 | RC filter shape: cut < ≈ 630 Hz, boost 630–1530 Hz, cut 1530–3190 Hz | "attenuation … below approximately 630 Hz … amplification … between 630 and 1530 Hz" | Results > Phase 1 | 10.31234/osf.io/3xkb2_v1 | n = 24 | confirmed quote (preprint); dB values pending |
| E18 | SELFIX: 600 Hz low shelf raised by +6.68 dB on average; trapezoid no effect | "mean = 6.68 dB, t(124) = 6.77" | p. 3509, §3.1 | Orepić et al. 2026, 10.21437/interspeech.2026-1395 | sliders, laptop mic + speakers, N = 25 | confirmed quote |
| E19 | SELFIX match ≈ 76/100; settings stable within subject (r ≥ 0.75) | "mean ± SD = 76.46 ± 19.39" | p. 3510, §3.1–3.2 | 10.21437/interspeech.2026-1395 | N = 25 | confirmed quote |
| E20 | SELFIX: males lowered pitch (−0.74 st) and raised VTL (1.01) | "Males lowered pitch (mean = −0.74 semitones" | p. 3509, §3.1 | 10.21437/interspeech.2026-1395 | N = 25 | confirmed quote |
| E21 | Won model rated 86.1 proximity | "rated this model was 86.1 in average" | thesis p. 92, §5 | Won 2014 thesis, no DOI, https://purl.stanford.edu/zg953cx6994 | n = 14 | confirmed quote |
| E22 | Won EQ results: broad band-pass, emphasis 300–1200 Hz | "strong emphasis from 300 Hz to 1200 Hz" | thesis p. 48, §3.4 | purl zg953cx6994 | 8-band EQ, n = 8 + 13 | confirmed quote |
| E23 | MEMR during speaking: reflected-click change −0.376 dB, larger than listening | "the intercept for condition B (-0.376 dB)" | p. 117, §3 | Terband et al. 2024, 10.21437/issp.2024-30 | word "cup", n = 10 analysed, low SNR | confirmed quote (ear-canal reflectance, not transmission) |
| E24 | MEMR starts before speech onset, not before playback | "activated prior to the onset of speech" | p. 115, Abstract | 10.21437/issp.2024-30 | n = 15 recruited | confirmed quote |
| E25 | MEMR effect lies "below about 1.5kHz" | "particularly below about 1.5kHz" | p. 115, §1 | 10.21437/issp.2024-30 (citing Metz 1952) | background | lead (via Terband) |
| E26 | Human middle-ear muscle effects range "from no effect" to 40 dB below 2 kHz | "reaching 40 dB" | post-print p. 30 | 10.1121/1.3458855 (citing Morgan & Dirks 1975, 10.1121/1.380464) | elicitor unknown | lead (via Reinfeldt); pending |

## Parameter table for G(f)

Levels "re MRP40" are dB re the sound pressure 40 mm in front of the lips (Pörschmann's close-mic reference). Figure readings: Claude, 2026-11-26, from the CSV named; accuracy as stated in `figures/README.md` (mostly ±0.3 dB flat parts, ±1–2 dB above 3.5 kHz).

### A. Round-1 working model (AC branch ∥ BC branch, summed)

| Element | Value (unit) | Status | Source | Quote or figure + CSV | Location |
|---|---|---|---|---|---|
| Undo mic chain | – | not found | – | no input covers mic/device correction | gap |
| AC: shape of H_Air | min 0.9, 2.7 kHz; max 1.8, 4 kHz | confirmed quote | EID 2-s2.0-0041110551 | E1 | p. 1039 |
| AC: level of H_Air | −14.6 dB (100–500 Hz); −17.5 (0.9 kHz); −14.0 (1.7 kHz); −20.6 (2.7 kHz); −17.4 (4 kHz); −30.0 (8 kHz); −40.6 (9.8 kHz), re MRP40 | figure reading, AI-checked (second independent reading agrees; `figures/check2/comparison.md`) | EID 2-s2.0-0041110551 | Fig. 2, `figures/porschmann2000_fig2.csv` | p. 1039 |
| AC: "high-shelf cut ≈ 2 kHz" | −6.0 dB at 2.7 kHz, −15.4 dB at 8 kHz, −26.0 dB at 9.8 kHz re 500 Hz; not monotone | inference (eq. 1) | from row above | – | – |
| AC: delay ≈ 0.5 ms | 0.29–0.58 ms | inference (eq. 6, geometry); measured value not found | st1 note | – | – |
| AC: stapedius low shelf, depth | – | not found (Q6) | – | E23 is a reflectance change, not a gain | gap |
| AC: stapedius shelf, corner | < 1.5 kHz; < 2 kHz | lead (E25, E26); primary pending | 10.21437/issp.2024-30; 10.1121/1.3458855 | E25, E26 | p. 115; p. 30 |
| AC: stapedius shelf, proposal | corner 1–1.5 kHz, default 0 dB, slider 0 … −10 dB | inference (st3 notes; −10 dB end is an engineering choice) | – | – | – |
| AC: stapedius onset | before speech onset | confirmed quote | 10.21437/issp.2024-30 | E24 | p. 115 |
| Stapedius on AC only | – | assumption; BC effect unknown | 10.1121/1.3458855 | E10 | p. 30 |
| BC: filter type | band-pass (round 1: resonant low-pass) | inference from figure reading (eq. 2–3) | EID 2-s2.0-0041110551 | Fig. 7, `figures/porschmann2000_fig7.csv` | p. 1042 |
| BC: level of H_Bone (mean) | −23.5 (405 Hz); −20.0 (500 Hz); −13.6 (0.8–1 kHz, peak); −18.9 (2 kHz); −25.0 (3.15 kHz); −28.6 (4 kHz); −35.2 (5 kHz), re MRP40 | figure reading, AI-checked (second independent reading agrees; `figures/check2/comparison.md`) | EID 2-s2.0-0041110551 | Fig. 7, `porschmann2000_fig7.csv` | p. 1042 |
| BC: centre, −3 dB band, Q | f0 ≈ 925 Hz; 622–1375 Hz; Q ≈ 1.23 | inference (eq. 2) | from row above | – | – |
| BC: slopes | +10.1 dB/oct (0.4–0.8 kHz); −9.3 dB/oct (1–5 kHz) | inference (eq. 3) | from row above | – | – |
| BC: resonances | 0.9, 1.8, 3.6 kHz | confirmed quote | EID 2-s2.0-0041110551 | E3 | p. 1042 |
| BC: dominance band | 0.7–1.2 kHz **vs** 1–2 kHz (peak 1.5–2 kHz) | confirmed quote, both sides | EID 2-s2.0-0041110551; 10.1121/1.3458855 | E2; E5, E6 | p. 1042; pp. 3, 32 |
| BC: g_bc (BC − AC at peak) | +3.6 dB at 1 kHz (/s/ /z/ mean) | figure reading (not yet checked) | EID 2-s2.0-0041110551 | Fig. 6, `porschmann2000_fig6.csv` | p. 1042 |
| BC: g_bc, by phoneme | ≈ +12 dB nasals (1–2 kHz); ≈ +15 dB /o/ (2 kHz); possibly biased upward | confirmed quote | 10.1121/1.3458855 | E7, E9 | pp. 33, 26, 28 |
| BC − AC at 400 Hz | −8.6 dB | figure reading (not yet checked) | EID 2-s2.0-0041110551 | Fig. 6, `porschmann2000_fig6.csv` | p. 1042 |
| BC below 350 Hz | BC > AC for fricatives; larger BC contribution for plosives (no dominance stated) | confirmed quote (corrected after verification) | 10.1121/1.3458855 | E8 | pp. 31, 33 |
| BC: delay re AC | – | not found | – | – | gap |
| BC above 4 kHz | not measurable with the ear-canal method | confirmed quote | HAL hal-04801044 | E11 | p. 1 |
| Summation rule | in-phase sum fits the Fig. 10 curve (mean abs. error 0.28 dB, max ≤ 1.2 dB); power ("energetic") sum lies 1.4–3.1 dB below it; the paper's text calls the curve "the energetic sum" (contradiction) | inference (eq. 4) from figure reading | EID 2-s2.0-0041110551 | Fig. 10, `porschmann2000_fig10.csv`; E4 | p. 1044 |
| Net G re AC-only | +2.8 (400 Hz); +7.3 (0.8 kHz); +7.9 (1 kHz); +4.5 (2 kHz); +1.9 (4 kHz); +1.7 dB (5 kHz) | inference (eq. 5) from figure reading | EID 2-s2.0-0041110551 | Fig. 10, `porschmann2000_fig10.csv` | p. 1044 |

### B. Won H3 / Hv model (one fixed filter + two weights)

Licence: thesis CC BY-NC 3.0. Study use is fine; check again before any commercial use.

| Element | Value (unit) | Status | Source | Quote or figure + CSV | Location |
|---|---|---|---|---|---|
| EQ used to collect data | peaks 150, 300, 600, 1200, 2400, 4800, 9600 Hz + high shelf; −5 to +20 dB, 1 dB steps | confirmed quote: "the necessary range of those filters was set from -5dB to 20dB with steps of 1 dB" (the PDF text uses an 'fi' ligature, which is why the verifier's plain search missed it; re-matched by script 2026-11-26) | purl zg953cx6994 | W1, W2 (`papers/won2014-thesis.md`) | p. 38 |
| Constant filter f1′ | f1′ = 0.2275 · f1 | confirmed quote | purl zg953cx6994 | W5 | p. 67 |
| f1′ magnitude | peak −0.6 dB at 630 Hz; −15.5 dB at 125 Hz and at 10 kHz; −3 dB band ≈ 300 Hz–2.2 kHz | figure reading, AI-checked (second independent reading agrees; `figures/check2/comparison.md`); band edges inference (eq. 7) | purl zg953cx6994 | Fig. 4.11 top, `figures/won2014_fig4.11_top.csv` | p. 71 |
| Split point | 864 Hz | confirmed quote | purl zg953cx6994 | W6 | p. 69 |
| Slider 1, low part f2_low | at \|γ\| = 1: ±8.2 dB at 125 Hz, ±3.8 dB at 500 Hz, 0 dB above ≈ 1 kHz (sign vs γ not stated) | figure reading (not yet checked) | purl zg953cx6994 | Fig. 4.11 lower left, `won2014_fig4.11_bottom.csv` | p. 71 |
| Slider 2, high part f2_high | at \|δ\| = 0.5: 0 dB below 0.8 kHz, ±2.9 dB at 1.6 kHz, ±7.5 dB at 4 kHz, ±9.0 dB at 10 kHz (sign not stated) | figure reading (not yet checked) | purl zg953cx6994 | Fig. 4.11 lower right, `won2014_fig4.11_bottom_right.csv` | p. 71 |
| Ranges H3 (pilot) | γ −1 … 1 (step 0.2); δ −0.5 … 0.5 (step 0.1) | confirmed quote | purl zg953cx6994 | W8 | p. 69 |
| Ranges Hv (validation) | a = ±2, b = ±0.5 | confirmed quote | purl zg953cx6994 | W9 | p. 82 |
| Hv family spread | 315 Hz: −14.9 … +8.8 dB; 1 kHz: −2.1 … −0.6 dB; 4 kHz: −14.8 … 0.0 dB | figure reading (envelopes only; AI-checked, `figures/check2/comparison.md`) | purl zg953cx6994 | Fig. 5.2, `won2014_fig5.2.csv` | p. 77 |
| Validation score | 86.1 (n = 14) | confirmed quote | purl zg953cx6994 | E21 | p. 92 |

### C. SELFIX sliders (Orepić et al. 2026)

| Element | Value (unit) | Status | Source | Quote or figure + CSV | Location |
|---|---|---|---|---|---|
| Low shelf at 600 Hz | shown ±10 dB, allowed ±60 dB, step 1 dB | confirmed quote | 10.21437/interspeech.2026-1395 | Table 1 | p. 3509 |
| Low shelf, group result | +6.68 dB mean (boost) | confirmed quote | 10.21437/interspeech.2026-1395 | E18 | p. 3509 |
| Pitch (F0) shift | shown ±2.0 st, allowed ±12.0 st, step 0.1 | confirmed quote | 10.21437/interspeech.2026-1395 | Table 1 | p. 3509 |
| VTL ratio | shown 0.90–1.10 | confirmed quote | 10.21437/interspeech.2026-1395 | Table 1 | p. 3509 |
| Trapezoid amount | 0–100 % | confirmed quote | 10.21437/interspeech.2026-1395 | Table 1 | p. 3509 |
| Trapezoid shape | pass ≈ 1.7–3.2 kHz **vs** low-pass < 300 Hz | lead (two secondary sources disagree); primary pending (Vurma 2014, 10.3109/14015439.2013.775334) | 10.21437/interspeech.2026-1395; 10.1250/ast.42.218 | st2 note | p. 3507; §1 |
| Male settings | pitch −0.74 st; VTL 1.01 | confirmed quote | 10.21437/interspeech.2026-1395 | E20 | p. 3509 |

### D. Reverse-correlation template (Suzuki et al. 2026, preprint) and fixed filters

| Element | Value (unit) | Status | Source | Quote or figure + CSV | Location |
|---|---|---|---|---|---|
| RC band edges | cut < 630 Hz; boost 630–1530 Hz; cut 1530–3190 Hz | confirmed quote (preprint) | 10.31234/osf.io/3xkb2_v1 | E17 | Results > Phase 1 |
| RC gains (dB) | – | pending (figure reading of Fig. 2a, Fig. S2 not done) | 10.31234/osf.io/3xkb2_v1 | – | Fig. 2a, S2 |
| RC applied gain | "constant gain of 50" | confirmed quote (preprint) | 10.31234/osf.io/3xkb2_v1 | st2 note | Method > Phase 2 |
| Male vs female RC filter | same shape, shifted "by 207 Hz toward the higher frequencies" | confirmed quote (preprint) | 10.31234/osf.io/3xkb2_v1 | st2 note | Supplement |
| Step filter | ±3 dB at 1 kHz; sign disputed | lead (secondary); primary pending (Shuster & Durrant 2003, 10.1016/S0021-9924(02)00132-6) | 10.1371/journal.pone.0199443; 10.31234/osf.io/3xkb2_v1 | K1 vs Suzuki Method | Exp. 1 > Intro; Method > Phase 2 |
| Band-pass filter | 300–1200 Hz; order, slope not reported | confirmed quote | 10.1371/journal.pone.0199443 | K3 | Exp. 1 > Intro > para 1 |
| Optional "occluded" mode | gain < 600–700 Hz, loss > 0.7–1.5 kHz | confirmed quote | 10.1051/aacus/2024032 (preprint); 10.1051/aacus/2025055 | E12, E13 | Results; §3.1.2 |

## Inference and estimates

All values below are **inference** from figure readings by Claude (not yet checked). Band edges and the sum check were computed by a short script over the CSVs (estimate (script)); the numbers are reproduced here with substitution.

**(1) AC high-frequency cut re low frequencies.** ΔH_Air(f) = H_Air(f) − H_Air(500 Hz).
2.7 kHz: −20.6 − (−14.6) = −6.0 dB. 8 kHz: −30.0 − (−14.6) = −15.4 dB. 9.8 kHz: −40.6 − (−14.6) = −26.0 dB.
So the AC branch is a high-frequency roll-off starting above ≈ 2 kHz, with a dip at 0.9 kHz (−2.9 dB) and a bump at 1.7 kHz (+0.6 dB). A plain shelf at 2 kHz catches the trend, not the ripple.

**(2) BC band-pass from H_Bone (Fig. 7 mean).** Peak −13.6 dB at 799 Hz; −3 dB level = −16.6 dB. Log interpolation gives f_lo = 622 Hz, f_hi = 1375 Hz.
f0 = √(f_lo · f_hi) = √(622 · 1375) = 925 Hz. Q = f0 / (f_hi − f_lo) = 925 / 753 = 1.23.

**(3) BC slopes.** s_lo = (−13.6 − (−23.5)) / log2(799/405) = 9.9 / 0.98 = +10.1 dB/oct.
s_hi = (−35.2 − (−13.7)) / log2(5000/1000) = −21.5 / 2.32 = −9.3 dB/oct.
A resonant 2nd-order low-pass is flat (0 dB/oct) below fc, so it cannot give s_lo. A 2nd-order band-pass gives ±6 dB/oct asymptotes; ≈ ±10 dB/oct fits better with a 4th-order band-pass (±12 dB/oct). Data stop at 400 Hz, so the low side below 400 Hz is open (and Reinfeldt E8 shows BC ≥ AC below 300–350 Hz for some phonemes).

**(4) How Fig. 10 sums the branches.** A = AC, B = BC (dB re MRP40).
Power sum L_pow = 10·log10(10^(A/10) + 10^(B/10)); in-phase sum L_coh = 20·log10(10^(A/20) + 10^(B/20)).
800 Hz: A = −16.3, B = −13.6 → L_pow = −11.7 dB, L_coh = −8.8 dB; read sum = −9.0 dB.
Over all 13 points the read curve is within ≤ 1.2 dB of L_coh (mean absolute error 0.28 dB) and 1.4–3.1 dB above L_pow (mean 2.37 dB) (verifier recomputation from the CSVs, `verification/own-voice-round-2-verification.md`). The paper's text (p. 1044, checked on the page image) calls the solid curve "the energetic sum of the amplitude responses". **Contradiction:** the plotted curve behaves like an in-phase (pressure) sum, the text says power sum. Unresolved: either the paper's curve or its wording is inexact, or the figure reading is biased (≈ 2 dB, larger than its estimated ±0.5 dB error). For the app, this decides whether the two branches add as pressures (in phase) or as powers.

**(5) Net own-voice correction re AC-only.** ΔG(f) = L_sum(f) − H_Air(f), from Fig. 10.
400 Hz: −12.1 − (−14.9) = +2.8 dB. 1 kHz: −9.5 − (−17.3) = +7.9 dB. 2 kHz: −12.4 − (−16.9) = +4.5 dB. 4 kHz: −16.4 − (−18.3) = +1.9 dB.
So, for /s/ /z/, the BC branch adds a broad +2 to +8 dB bump centred near 1 kHz on top of the AC path.

**(6) Delay.** τ = d / c with mouth-to-ear path d = 0.1–0.2 m (st1 note, geometry), c = 343 m/s: 0.1/343 = 0.29 ms; 0.2/343 = 0.58 ms. For an offline recording, a common delay is inaudible; only the **relative** AC–BC delay Δτ matters, because it makes a comb filter in the sum with its first notch at f_n = 1/(2Δτ). With Δτ = 0.5 ms: f_n = 1/(2 · 0.0005) = 1 kHz, right in the BC band. Δτ is not measured, so the round-1 "0.5 ms on the AC branch only" should not be applied until a value is found.

**(7) Won f1′ band.** Peak −0.6 dB at 629 Hz; −3 dB level = −3.6 dB → 300 Hz and 2.22 kHz (log interpolation). Geometric centre √(300 · 2223) = 816 Hz.

**(8) Range of g_bc.** Pörschmann (figure reading, /s/ /z/) ≈ +3.6 dB; Reinfeldt (quote, vowels and nasals) +12 to +15 dB, possibly biased upward (E9). Spread ≈ 15 − 3.6 = 11.4 dB. This supports g_bc as a user slider, default near the low end (st1 inference).

## Assumptions

- A1. Pörschmann's MRP40 reference (40 mm in front of the lips) stands in for the app's close-mic recording. Mic type, distance and device response are not covered ("undo mic chain" is a gap).
- A2. A linear, phoneme-averaged G(f) is acceptable. Pörschmann says the sum is rough (E4); Reinfeldt's BC re AC varies by phoneme (E7, E8).
- A3. The stapedius stage acts on AC only (E10: BC effect unknown).
- A4. Results from sustained /a:/ (Suzuki), single words (Terband) and /s/ /z/ (Pörschmann) carry over to running speech. Not tested in any source read.
- A5. Preprints (Suzuki 2026; Ohlenbusch 2024 preprint read) are treated as findings but marked "preprint".

## Contradictions, opposing evidence and gaps

**Where the round-1 model is contradicted**
- BC branch: round 1 "resonant low-pass, fc 0.8–1.2 kHz". Pörschmann Fig. 7 shows BC 9.9 dB lower at 405 Hz than at the peak (figure reading), i.e. a band-pass (eq. 3). Reinfeldt puts the peak at 1.5–2 kHz (E6), above the round-1 fc range.
- Stapedius low shelf: no measured value (Q6 not found). The one group-level low-frequency result goes the other way: SELFIX users **boosted** a 600 Hz low shelf by +6.68 dB (E18).
- AC delay 0.5 ms: not measured; geometry only (eq. 6), and a relative delay risks a notch near 1 kHz.
- AC high shelf at 2 kHz: right trend, but H_Air has ripple of ≈ 3 dB below 2 kHz (eq. 1).
- "Default filter + 2 sliders": supported in form by Won Hv (two weights, E21) and by Kimura's "no general filter" (E14). SELFIX used 4 sliders, incl. pitch and VTL, and the four together rated higher than its Part 1 (st2 note, p. 3510, §3.2; E19, E20).

**Between studies (both sides)**
- BC peak: 0.7–1.2 kHz (Pörschmann, E2, masking, /s/ /z/) vs 1.5–2 kHz (Reinfeldt, E6, ear-canal pressure, 10 phonemes). Cause not tested (st1: 5 rounds, 3 engines).
- BC excess: ≈ +3.6 dB (Pörschmann, figure reading) vs +12 to +15 dB (Reinfeldt, E7, possibly biased up, E9).
- Low frequencies: SELFIX boost below 600 Hz (+6.68 dB, E18) vs Suzuki RC cut below ≈ 630 Hz and a brighter self-voice (E17; higher spectral centroid and F1, st2 note). Stimuli, hardware and method differ.
- One filter for all: Suzuki's averaged RC filter beat the recording for new speakers (E16) vs Kimura "no general filter" (E14) and SELFIX "arguing against a single fixed spectral transfer function" (st2 note, p. 3510).
- Step filter sign: Kimura K1 "+3 dB … higher than 1 kHz" vs Suzuki "increased frequencies below 1 kHz by +3 dB". Both secondary; primary pending.
- Vurma trapezoid: "preserving … 1.7 and 3.2 kHz" (SELFIX) vs "low-pass … below 300 Hz" (Morii & Sato, 10.1250/ast.42.218); Kimura K2 also calls it "a lowpass filter". Primary pending.
- Opposite direction (Q7): Fukuda & Takamichi 2026 (10.21437/interspeech.2026-973, N = 459) find the dislike of one's recording is affective; BC mismatch "unlikely to account for" the individual differences.
- Opposite direction (Q6): Kawase et al. 2000 (10.1016/s0378-5955(00)00192-1) may report no stapedius contraction from vocal effort without sound (abstract only, so a lead; full text pending). Not used as evidence.

**Round-2 notes vs round-1 paper notes (both Claude's figure readings; owner to check)**
| Figure | Round-1 note (`papers/porschmann2000.md`) | Round-2 CSV |
|---|---|---|
| Fig. 6 peak, mean | ≈ +4 dB at 0.8–1 kHz | +3.6 dB at 1 kHz (+2.8 at 0.8 kHz) |
| Fig. 6 peak, unvoiced / voiced | ≈ +6 / ≈ +3 dB | +2.2 / +4.8 dB (**order reversed**) |
| Fig. 7 dip near 2.7 kHz | ≈ −26 dB at 2.7 kHz | −24.1 (2.5 kHz), −25.0 (3.15 kHz) |
| Fig. 7 at 5 kHz | ≈ −39 dB | −35.2 dB |
| Fig. 10 near 2.8 kHz | ≈ −18 dB | −16.8 (2.5 kHz), −17.6 (3.15 kHz) |
| Reinfeldt Fig. 7, /o/ peak at 2 kHz | ≈ +17 dB (reading) | +17.0 (reading); **text says ≈ +15 dB** (E7): the text value outranks both |

**Gaps** (all marked [ ])
- [ ] Measured AC or BC delay, and BC phase re AC (st1: 5 rounds, Scopus, S2, OpenAlex, snowball).
- [ ] Human dB-vs-frequency attenuation by middle-ear muscles during vocalisation (Q6); dependence on vocal level; release time.
- [ ] AC + BC transfer to the open-ear cochlea for running speech.
- [ ] Gains below 400 Hz from Pörschmann (no data); Reinfeldt bottom panel of Fig. 7 (unreadable at ~100 dpi).
- [ ] Mic-chain correction for the app's input.
- [ ] RC filter gains in dB (Suzuki Fig. 2a, S2).
- [ ] Morii & Sato preferred F0 shift (full text saved, not extracted).
- [ ] Head-to-head test of the published fixed filters on one sample and one hardware set.
- [ ] Number of subjects in Pörschmann's BC experiment.

## Acceptance criteria

Met for 5 of 7; partly met for 1; not checked for 1.

1. Recall ≥ 80 % (Q7) and ≥ 2 of 3 (Q6): **partly met.** Q7: pooled recall 3/3 (st1) and 4/4 (st2), estimate (script); per engine S2 and OpenAlex stay at 1/3 in st1 (not revised, budget). Q6: **unmet**: Borg & Zakrisson found by the all-years Scopus query (1/2); Morgan & Dirks only via Reinfeldt's reference list; no human dB measurement found.
2. Saturation or "literature thin": **met.** st1 < 20 % (≈ 18 % from the Reinfeldt snowball; the Pörschmann snowball was UNVERIFIABLE). st2 ≈ 10 % and ≈ 9 %, but arXiv had 1 round and OpenAlex runs were capped. st3: stop rule not met (> 20 %), "literature thin" reported; gap round added 0.
3. Every G(f) row has quote + location + DOI or an explicit status: **met** (this table; checked by the writer, not yet by a mode-E verifier).
4. Q6 in dB vs frequency or "not found (N, engines)": **met** as "not found (14 searches, 4 engines)".
5. Contradictions with both sides: **met** (section above).
6. Every search in `search-log.md` with screening counts: **not checked.** The writer did not read `search-log.md`. The notes say st3 and the gap round wrote no 10 % exclusion audit sample, and that subagent connector calls were logged in `logs/round2-*.md`.
7. Owner-reading list names paper + section/figure for every pending value: **met** (next section).

## Open questions / for the owner to read

**Check Claude's figure readings first** (blocks the app's parameter table):
| Paper | Figure | What to check |
|---|---|---|
| Pörschmann 2000 (EID 2-s2.0-0041110551) | Figs. 2, 6, 7, 10 (pp. 1039–1044); check images `figures/*_check.png` | H_Air, BC − AC, H_Bone, sum (Fig. 6 labels and the p. 1044 wording were checked by the verifier on the page image: voiced curve higher; text says "energetic sum") |
| Reinfeldt 2010 (10.1121/1.3458855) | Fig. 7 (JASA version) | per-phoneme BCreAC; which black curve is /e/ /i/ /o/; bottom panel |
| Won 2014 (purl zg953cx6994) | Figs. 4.10, 4.11, 5.2 (pp. 70, 71, 77) | f1′, f2_low, f2_high; which sign of γ, δ gives the top curve |
| Suzuki 2026 (10.31234/osf.io/3xkb2_v1, saved) | Fig. 2a, Fig. S2 | RC gains in dB (not yet read) |

**Pending values (closed or blocked copies)**
| Paper | Where | Value |
|---|---|---|
| Morgan & Dirks 1975, 10.1121/1.380464 | methods (elicitor), results figures | attenuation vs frequency; was it vocalisation? (top Q6 item) |
| Vurma 2014, 10.3109/14015439.2013.775334 (ResearchGate 236062658) | filter definitions, trapezoid figure | corner frequencies and slopes |
| Shuster & Durrant 2003, 10.1016/S0021-9924(02)00132-6 | method/results | sign of the ±3 dB step; EQ layout 100–6300 Hz; n |
| Toya et al. 2020, 10.1044/2020_jslhr-20-00097 (CC BY-ND; bot check: please save PDF to `raw/toya2020/`) | results | BC transmission dB vs Hz; phase or delay |
| Rabinowitz 1977, hdl 1721.1/16406 (free; please save PDF to `raw/rabinowitz1977/`) | results | reflex-induced middle-ear transfer change vs frequency (upper bound) |
| Borg & Zakrisson 1975, 10.3109/00016487509124694 | results | onset lead time; EMG vs vocal level |
| Sesterhenn & Breuninger 1978, 10.1007/bf00456383 | results | threshold shift vs frequency, AC and BC |
| Barac-Cikoja et al. 2011, 10.1121/1.3588563 | results | relative loudness of feedback while speaking vs replay |
| Kawase et al. 2000, 10.1016/s0378-5955(00)00192-1 | results | compliance change, vocalisation vs effort without sound |
| Howell et al. 1986, 10.3109/00016488609119423 | results, time course | which muscle; lead time |
| Bance et al. 2013, 10.1002/lary.23711 | results | tensor tympani change from vocalisation |
| McBay (10.14288/1.0101882) and Andrews (10.14288/1.0093115), UBC theses (bot check; please save PDFs) | results | TTS reduction by phonation at 500 Hz; admittance during humming |
| Stenfelt & Reinfeldt 2007, 10.1080/14992020701545880 | own-voice / BC occlusion results | outer-ear BC share vs frequency |
| von Békésy 1949, 10.1121/1.1906501 | own-voice results | AC vs BC loudness (lead "similar magnitude", via Vancheri) |
| AES 2008 "Estimating the transfer function from air conduction recording to ones own hearing", Scopus EID 2-s2.0-84866523861, no DOI | whole paper | AC → own-hearing transfer function |
| Toya et al. 2024, 10.1109/gcce62371.2024.10760786; Toya 2025, 10.1121/10.0041337 | filters, results | customised BC filters; ≈ 4 dB outer-ear weighting (abstract only) |
| Pucher & Woltron 2021, 10.21437/interspeech.2021-473 | check ISCA archive first | DNN AC → BC listening results |
| Ohlenbusch et al. 2024, 10.1051/aacus/2024032 | published PDF, Fig. 8 | confirm the preprint matches |

**Questions for the owner**
- Q-a. Fig. 10 sum (eq. 4): in-phase or power sum in the app? The text says power ("energetic"), the plotted curve fits in-phase (verifier: 0.28 dB vs 2.37 dB mean error). Inference: the difference is ≤ 3 dB, so it could be one more slider position rather than a design decision.
- Q-b. BC peak default: Pörschmann (≈ 0.9 kHz) or Reinfeldt (1.5–2 kHz), or a peak-frequency slider?
- Q-c. Stapedius stage: keep it with default 0 dB (inference), or drop it until Morgan & Dirks is read?
- Q-d. Level A sliders: round-1 two (g_bc, stapedius), Won's two (low part, high part), or SELFIX's low shelf?

## Method

- Mode B (research-guide v0.9), round 2, plan approved by the owner 2026-11-26 (`plans/round2-plan.md`). Three researcher subagents (st1 transfer, st2 perception, st3 stapedius), one gap round for st3, one figure-reading subagent (`fig_points.py`), this report writer (notes only).
- Engines: Scopus, Semantic Scholar, OpenAlex (scripts + connector snowball), PubMed (st3), arXiv (st2), Crossref (reference resolution). Logs: `logs/round2-st1.md`, `logs/round2-st3.md`, `logs/round2-st3-gap.md`, `search-log.md` (script runs).
- Pools and screening: `results/st1-pool-r3-screened.csv` (41 kept of 354), `screening/st2-pool-screened.csv` (31 of 626), `results/st3-pool-r2.csv` (166 unique). Single AI screener; 10 % exclusion audit samples for st1 and st2 only.
- Recall: estimate (script), `recall_test.py`; values in criterion 1.
- Verification table (mode E): **not yet done**. Next step: fresh verifier on rows marked "confirmed quote".
- Cite-then-retract pass done: claims without quote + DOI/ID or a stored CSV were removed or moved to Gaps. Not used: Irvine 1976 (animal, excluded by the owner), abstract-only values (Toya 2024, Sesterhenn 1978, Kawase 2000), all round-1 report values.
