# Subtopic 2: perceptual simulation of one's own voice from a recording (round 2)

Researcher subagent, research-guide skill v0.9, mode B round 2, 2026-11-26. Engines: Scopus, Semantic Scholar, arXiv, OpenAlex (script + connector), Crossref. Quotes extracted by script from saved full texts (paths below). Earlier verified notes reused, not redone: `papers/10.1371_journal.pone.0199443.md` (Kimura 2018, K-quotes), `papers/won2014-thesis.md` (W-quotes). Vurma 2014 is pending with the owner; nothing below quotes Vurma directly.

## 1. Which filters or transforms have been proposed to turn a recording into the self-perceived voice, with what parameters?

### Takeaway
Fixed filters from the literature are a ±3 dB step at 1 kHz (Shuster & Durrant 2003, sign of the step reported differently by citing papers), a 300–1200 Hz band-pass (Won), and Vurma's "trapezoid" (parameters reported inconsistently by citing papers); newer tools add a 600 Hz low shelf, pitch shift and vocal-tract-length scaling (SELFIX, 4 sliders) or a data-driven reverse-correlation spectral filter (Suzuki et al. 2026, preprint).

### Cited findings
- SELFIX uses four user sliders: pitch, vocal-tract length, a 600 Hz low shelf and Vurma's trapezoid — "this proof-of-concept study used four: pitch (F0) shift, VTL scaling, a 600 Hz low-frequency shelving filter (LS), Vurmas trapezoid filter, preserving 1.7–3.2 kHz and attenuating outside it [13]" (p. 3508, §2.1) — DOI 10.21437/interspeech.2026-1395
- SELFIX slider ranges (Table 1, p. 3509): pitch shift neutral 0.0 semitone, shown range "[−2.0, +2.0]", allowed "[−12.0, +12.0]", step 0.1; VTL ratio shown "[0.90, 1.10]"; low shelf at 600 Hz in dB shown "[−10, +10]", allowed "[−60, +60]", step 1; trapezoid "%" "[0, 100]" (Table 1, p. 3509) — DOI 10.21437/interspeech.2026-1395
- SELFIX processing chain: "(1) pitch and vocal-tract-length (VTL) changes are applied using PSOLA (Pitch-Synchronous Overlap and Add) resynthesis, (2) the signal is decomposed into source and filter components using linear predictive coding (LPC)" … "(4) spectral filtering is applied using a set of parametric filters (e.g., low-shelf and trapezoid-shaped responses)" (p. 3508, §2.1) — DOI 10.21437/interspeech.2026-1395
- Step filter (Kimura's description of Shuster & Durrant): "+3 dB for a signal higher than 1 kHz and -3 dB for a signal lower than 1 kHz as a step filter [ 11 ]" (Experiment 1 > Introduction > para 1; note K1) — DOI 10.1371/journal.pone.0199443; **contradicted by**: "a step filter to the base voice that increased frequencies below 1 kHz by +3 dB and decreased frequencies above 1 kHz by -3 dB to simulate bone conduction characteristics, following a previous study (Shuster & Durrant, 2003)" (Method > Phase 2, preprint) — DOI 10.31234/osf.io/3xkb2_v1. Both are secondary descriptions of Shuster & Durrant 2003 (DOI 10.1016/S0021-9924(02)00132-6): status **lead**, primary value **pending** (closed paper).
- Shuster & Durrant's equaliser range, as cited by Morii & Sato: "adjust the amplitude of their own recorded voice to be closer to their own voice at each frequency, in the range from 100 to 6,300 Hz" (§1 Introduction) — DOI 10.1250/ast.42.218 (secondary: **lead**).
- Vurma's trapezoid, as cited by SELFIX: "a trapezoid-shaped filter that at-tenuated both low and high frequencies while preserving energy approximately between 1.7 and 3.2 kHz [13]" (p. 3507, §1) — DOI 10.21437/interspeech.2026-1395; **contradicted by**: "the low-pass ﬁlter that passes the low-frequency band below 300 Hz most closely reproduced one's own voice" (§1 Introduction) — DOI 10.1250/ast.42.218. Both secondary: **lead**; primary (Vurma 2014, DOI 10.3109/14015439.2013.775334) **pending** with the owner.
- Band-pass: "filter passing from 300 to 1200 Hz as a bandpass filter [ 13 ]" (Experiment 1 > Introduction > para 1; note K3) — DOI 10.1371/journal.pone.0199443; matches Won's own result "a broad band-pass filters with a strong emphasis from 300 Hz to 1200 Hz" (thesis p. 48; note W3) — no DOI, https://purl.stanford.edu/zg953cx6994
- Reverse-correlation filter: "Using the CLEESE toolbox (Burred et al., 2019), 1000 voice stimuli were generated for the RC task by applying random spectral amplitude fluctuations (both amplifications and attenuations) to the spectral envelope of each participant's base voice" (Method > Phase 1, preprint) — DOI 10.31234/osf.io/3xkb2_v1
- Shape of the average RC filter: "power attenuation was observed in the low-frequency band below approximately 630 Hz, whereas power amplification was found in the mid-frequency band between 630 and 1530 Hz. Conversely, power attenuation was again observed in the high-frequency band between 1530 and 3190 Hz." (Results > Phase 1, preprint) — DOI 10.31234/osf.io/3xkb2_v1. Gains in dB only in Fig. 2 / Fig. S2: **figure reading needed**.
- RC filter applied "to the recorded voice with a constant gain of 50—a gain value was determined based on previous research (Ponsot, Arias et al., 2018)" (Method > Phase 2, preprint) — DOI 10.31234/osf.io/3xkb2_v1
- Male and female average RC filters differ by a frequency shift: "by 207 Hz toward the higher frequencies. This outcome confirmed that, when accounting for the overall shift in the frequency band, the general shapes of the male and female filters were similar." (Supplement, preprint) — DOI 10.31234/osf.io/3xkb2_v1
- Pitch-only transform: Morii & Sato adjusted "fo of the participant's recorded voice to ascend or descend using the mel scale, a perceptual scale of the pitch" (§5 Conclusion) — DOI 10.1250/ast.42.218
- Won's two-parameter model (one fixed filter + two weights; validation weights "a = -2 and 2, b = -0.5 and 0.5", thesis p. 82, note W9) — no DOI, purl zg953cx6994.

### Inferences
- **Inference:** the two secondary descriptions of the Shuster step filter disagree on its sign (boost above vs. boost below 1 kHz). A low-frequency boost is what the SELFIX and Suzuki authors attribute to bone conduction, so the Suzuki/Morii reading looks more plausible, but this must be settled from Shuster & Durrant 2003 itself (pending).
- **Inference:** the Vurma trapezoid parameters given by citing papers (pass 1.7–3.2 kHz vs. low-pass below 300 Hz) are incompatible; no value from either secondary source should enter the G(f) table before the owner reads Vurma 2014.
- **Inference:** the SELFIX 600 Hz low shelf with ±10 dB shown range is a ready-made slider definition for app level A; pitch and VTL are level-B (vocoder) parameters.

### Gaps
- Primary parameters of Shuster & Durrant 2003 and Vurma 2014: **pending** (closed; owner).
- Toya et al. 2024 (DOI 10.1109/gcce62371.2024.10760786), Toya 2025 (DOI 10.1121/10.0041337), Toya et al. 2022 ICA (no DOI), Chen et al. 2021 APSIPA (no DOI, S2 537a980a78e1f1427a87428b2088434310f25d8a), Pucher & Woltron 2021 (DOI 10.21437/interspeech.2021-473, DNN AC→BC conversion), Won et al. 2006 (S2 2313340f951399253bdc96af66fe9fd15e13ac6b), Won 2005 ICMC (S2 dc9803d6e7a89b80c3a51935d10d891740839330): filter/transfer-function parameters **pending** (only abstracts seen, abstract_only; no free copy found by `oa_locations.py` for the DOIs; author-copy search not done within budget).
- dB values of the RC filters: only in figures (Suzuki Fig. 2, Fig. S2): figure reading needed.
- Saleeby et al. 1976: **not in registry (check by hand)** — OpenAlex keyword search (1 search, ≤1980) 0 hits; Crossref author search "Saleeby" ≤1980 (77 reported, 10 retrieved, none on voice). Not found in the 626-record pool (pre-2000 filter in S2). Title/venue needed from the owner or the citing paper.

## 2. How well did they work perceptually, and is there a filter that works for everyone or is personalisation needed?

### Takeaway
Fixed spectral filters do not work for everyone: Kimura (n = 10) found no general filter, and in Suzuki et al. (n = 24) the step filter was rated less like one's own voice than the unprocessed recording; personalised or data-driven methods rated better (SELFIX match ≈ 76/100, n = 25; Won model 86.1 proximity, n = 14; individual and averaged RC filters beat recording and step filter). Whether one averaged filter is enough is contested: Suzuki's generalised RC filter beat the recording for new speakers (n = 54), whereas SELFIX found only the low-frequency boost common to all.

### Cited findings
- No general filter: "Individual differences were found in the own voice rating, indicating there was no general filter that represented own voice." (Experiment 1 > Results and discussions > para 2; note K4), n = 10 — DOI 10.1371/journal.pone.0199443
- Step filter worse than the plain recording: "the recorded voice was rated as significantly more like the participants' own voices than the step-filtered voice (t(46) = 6.64, padj < .001, d = 1.92, 95% CI [1.25–2.59])" (Results > Phase 2, Study 1, n = 24, preprint) — DOI 10.31234/osf.io/3xkb2_v1
- Individual RC filter better than recording and step filter: "the RC voice was rated as significantly more similar to one's own voice than both the recorded (t(46) = 2.55, padj = .014, d = 0.74, 95% CI [0.14–1.33]) and step-filtered voices (t(46) = 9.19, padj < .001, d = 2.65, 95% CI [1.91–3.40])" (Results > Phase 2, Study 1, preprint) — DOI 10.31234/osf.io/3xkb2_v1
- Generalised (averaged) RC filter for new speakers: "the generalized RC voice was rated as significantly more similar to one's own voice than both the recorded (t(106) = 2.44, padj = .017, d = 0.47, 95% CI [0.08– 0.85])" (Results > Phase 2, Study 2, n = 54, preprint) — DOI 10.31234/osf.io/3xkb2_v1; abstract: "Although limited to the sustained vowel /a:/, a generalized filter approximated the self-voice for novel speakers" (Abstract, preprint). **Contradicted in part by** Kimura K4 above (no general filter; different filters and stimuli) and by SELFIX: "the trapezoid filter [13] did not show a consistent group effect, arguing against a single fixed spectral transfer function [15]" (p. 3510, §4) — DOI 10.21437/interspeech.2026-1395
- SELFIX shared effect: "The 600 Hz low-shelf filter was significantly increased (mean = 6.68 dB, t(124) = 6.77, p < .001, d = 0.61), indicating robust low-frequency amplification, whereas the trapezoid filter showed no effect (t(124) = 0.33, p = .741)" (p. 3509, §3.1), N = 25 — DOI 10.21437/interspeech.2026-1395
- SELFIX match ratings: "Subjective match ratings were generally high (mean ± SD = 76.46 ± 19.39)" (p. 3510, §3.1); four sliders together rated higher: "Match ratings were significantly higher than in Part 1 (t(24) = 4.36, p < .001, d = 0.87)" (p. 3510, §3.2) — DOI 10.21437/interspeech.2026-1395
- SELFIX individual settings are stable: "Parameter configurations were also consistent across the three multi-slider trials despite randomized order (Fig. 4; all pairwise rs ≥0.75, all ps < .001), indicating stable individual target configurations." (p. 3510, §3.2) — DOI 10.21437/interspeech.2026-1395
- SELFIX hardware caveat: "using the integrated digital microphone array and built-in speakers. No dedicated studio microphone or head-phones were used" (p. 3508, §2.2) — DOI 10.21437/interspeech.2026-1395
- Won model: "the proximity score with which participants rated this model was 86.1 in average" (thesis p. 92; note W10), 14 participants — purl zg953cx6994 (no DOI).
- Opposite direction (recording not disliked as such): Fukuda & Takamichi, N = 459: "Playback produced more negative affective evaluations than imagery, especially higher discom- fort, whereas self-likeness did not show the same pattern." (Abstract) — DOI 10.21437/interspeech.2026-973

### Inferences
- **Inference:** for the app, a default plus personal sliders is better supported than any single fixed filter: every fixed published filter tested by a third party (step, trapezoid, the three Kimura filters) failed to give a consistent group gain, while all personalised methods (EQ, sliders, RC) reached high ratings.
- **Inference:** the one group-level spectral effect that agrees across SELFIX (low-shelf boost below 600 Hz, mean +6.7 dB) and Suzuki (attenuation below ≈630 Hz in the RC filter) is in **opposite directions**. Differences in stimulus (sentence vs. sustained /a:/), playback hardware (laptop speakers vs. lab) and method (adjustment vs. forced choice) could explain it; this is unresolved and should be listed as a contradiction in the report.
- **Inference:** the Suzuki step-filter result (worse than no filter) is a warning that a wrong-sign or untuned fixed filter can make things worse than doing nothing.

### Gaps
- Per-subject match/preference data of Shuster & Durrant 2003 and Vurma 2014: **pending** (owner).
- Toya et al. 2024 (DOI 10.1109/gcce62371.2024.10760786) reports a ~4 dB outer-ear BC weighting in its abstract only — abstract_only, not citable: **pending**.
- Suzuki 2026 is a preprint (not peer-reviewed; PsyArXiv page says "This is a preprint that has not yet undergone peer review."); no published version found (OpenAlex record 2026; Crossref relations not checked within budget).
- No study found that compares the published fixed filters head-to-head on one large sample with the same hardware (searches listed below, 4 engines).

## 3. What do studies since 2018 add beyond spectral filtering?

### Takeaway
Since 2018 the field adds: pitch (F0) and vocal-tract-length changes (SELFIX, Morii & Sato), data-driven reverse-correlation templates showing a "brighter and clearer" (higher spectral centroid, higher F1) self-voice representation, vibrotactile bone-conduction stimulation (Orepić 2023), and evidence that self-relevance/affect (not only acoustics) drives the "not my voice" response.

### Cited findings
- Pitch and VTL beyond EQ: "Males lowered pitch (mean = −0.74 semitones, t(64) = −3.79, p < .001, d = −0.47) and increased VTL (mean = 1.01, t(64) = 3.84, p < .001, d = 0.48), whereas females showed a trend to lower pitch (mean = −0.28 semitones, t(59) = −1.77, p = .083)" (p. 3509, §3.1) — DOI 10.21437/interspeech.2026-1395
- SELFIX conclusion: "self-voice approximation extends beyond spectral filtering alone" (p. 3510, §4) — DOI 10.21437/interspeech.2026-1395
- RC representation brighter, not lower: "the RC voice exhibited a significantly higher spectral centroid frequency than both the recorded voice (t(46) = 3.04, padj = .008, d = 0.88, 95% CI [0.28–1.48]) and step-filtered voices" (Results > Phase 1, preprint); "the RC voice exhibited a significantly higher F1 frequency than the recorded voice (t(23) = 3.44, padj = .009, d = 0.70" (Results > Phase 1, preprint); summary "the RC voice had higher spectral centroid and steeper spectral tilt, higher F1, and larger power of F1, F2, and F3 than those of other voices" — DOI 10.31234/osf.io/3xkb2_v1. **Contradicts** the low-frequency-boost view held by SELFIX (low shelf +6.68 dB, above).
- Pitch-only manipulation as a route: Morii & Sato (13 participants: "Thirteen Japanese students (7 males and 6 females, mean age 22.1 years" (§2.1)) adjusted F0 on a mel scale (§5) — DOI 10.1250/ast.42.218. Size and direction of the preferred F0 shift: **not extracted** (see Gaps).
- Vibrotactile BC: "concomitant vibrotactile stimulation improves auditory self-identification, thereby portraying self-voice as a fundamentally multi-modal construct" (Abstract) — DOI 10.1098/rsos.221561 (CC BY; PMC XML read). Same paper on earlier filter attempts: "These attempts, however, yielded contradictory results [ 50 – 54 ], as they indicated preferences for different acoustic transformations." (Introduction) — DOI 10.1098/rsos.221561
- Non-acoustic factor: "a mismatch in bone-conducted transmission alone is unlikely to account for the large individ- ual differences we observe" (§1 Introduction) — DOI 10.21437/interspeech.2026-973

### Inferences
- **Inference:** the app's level B (vocoder pitch/formant sliders) is supported by SELFIX (F0 and VTL sliders used systematically, at least by men; ranges in Table 1) and by Suzuki (formant/F1 changes); level A spectral filtering alone is unlikely to be enough for all users.
- **Inference:** no ML voice transform aimed at the self-perceived voice (as opposed to AC→BC conversion, Pucher & Woltron 2021, or voice cloning, Rosi et al. 2025) was found; the ML lead remains Pucher & Woltron 2021 (pending).

### Gaps
- Morii & Sato 2021 preferred F0 shift (mel) per participant: full text saved (`raw/morii2021/42_E2103_flow.txt`, J-STAGE free publisher PDF, licence not stated by OpenAlex = free copy of the same paper), values **not extracted within budget** — next reader should extract Results §3.
- Orepić 2020 EPFL thesis (DOI 10.5075/epfl-thesis-8468, OA) and Orepić & Pinheiro 2026 review (DOI 10.1177/17456916261422585, OA): found, **not read** (budget).
- Yanagida et al. 2025 (DOI 10.1016/j.specom.2025.103335, CC BY-NC-ND, study use ok) and "Preferred EQ-setting for highest comfort when listening to one's own voice through headphones while speaking" (2014, no DOI in OpenAlex record): found, **not read**.
- arXiv gave no relevant ML own-voice simulation papers (1 query, 23 hits, 0/4 must-find; all hits on hearables own-voice pickup, not perception).

## Searches run
All 2026-11-26. Recall vs `must-find/st2-perception.txt` (4 papers; must-find set chosen before the searches, origin owner's brief + Kimura reference list), computed by `recall_test.py` on a reformatted copy (scratchpad `st2-mustfind-recallfmt.txt`; the original file lacks the `label | DOI | fragment` layout the script expects) — estimate (script).

| # | Engine | Exact query | Reported / retrieved | Recall |
|---|---|---|---|---|
| 1 | Scopus (`scopus_search.py`) | `queries/st2-perception-r1.txt`: TITLE-ABS-KEY ( ( "own voice" OR "self-voice" OR "recorded voice" ) AND ( filter* OR equaliz* OR simulat* ) AND ( "bone conduct*" OR perceiv* ) ) | 30 / 30 | 3/4 (75 %; Won ICMPC not indexed) |
| 2 | Scopus | `queries/st2-perception-r2.txt` (own voice × reverse correlation / voice transformation / recording × perception, PUBYEAR > 2017) | 20 / 20 | n/a (2018+ only) |
| 3 | Scopus (opposite direction) | `queries/st2-opposite.txt` (own voice × recording × prefer*/natural/attractiv*) | 11 / 11 | n/a |
| 4 | Semantic Scholar (`engine_search.py s2`, from 2000) | `queries/st2-perception-r1.s2.txt` | 76 / 76 | 4/4 (100 %) |
| 5 | Semantic Scholar | `queries/st2-perception-r2.s2.txt` (reverse correlation / voice transformation / self-perceived / hear themselves) | 16 / 16 | n/a |
| 6 | arXiv (`engine_search.py arxiv`) | `queries/st2-perception-r1.arxiv.txt` | 23 / 23 | 0/4 |
| 7 | OpenAlex (`openalex_search.py`, OQL checked with `check_oql`: valid) | `queries/st2-perception-r1.oql` | 4038 / 500 **CAPPED**, low precision | 1/4 |
| 8 | OpenAlex | `queries/st2-perception-r2.oql` (narrower: bone conduction / equalizer / reverse correlation / timbre) | 506 / 500 **CAPPED** | 3/4 |
| 9 | OpenAlex connector `list_citations` (citing Kimura 2018, W2810109073) | `get works citing (W2810109073), newest first` | 32 / 32 | – |
| 10 | OpenAlex connector `list_citations` (citing Vurma 2014, W2051791320) | `get works citing (W2051791320), newest first` | 14 / 14 | – |
| 11 | OpenAlex connector `search_works` | `Saleeby own voice recorded perceived`, ≤1980 | 0 / 0 | – |
| 12 | Crossref REST (curl) | `query.author=Saleeby`, until 1980 | 77 / 10 (none relevant) | – |

- Pool: `screening/st2-pool.csv` (626 unique records from runs 1–7); decisions by `screening/scripts/st2_screen.py` → `screening/st2-pool-screened.csv` (31 include, 595 exclude); seeded 10 % audit sample of exclusions (60) in `screening/st2-audit-sample-10pct.csv` for the owner (single AI screener).
- Saturation (count by hand from the script outputs): round 1 (runs 1, 4, 6, 7) gave 30 of the 31 included; round 2 (runs 2, 5, 8) added 3 relevant (Toyomura 2026, the 2014 headphone EQ paper, Orepić & Pinheiro 2026) ≈ 10 %; snowball (runs 9–10) added 3 more (Fukuda 2026, Yanagida 2025, Morii 2021) ≈ 9 %. Both < 20 %. arXiv had only 1 round (off-topic results), so the "≥ 2 rounds per engine" criterion is **not met for arXiv**; OpenAlex runs were capped, so OpenAlex is not a complete search.
- Combined recall over the pool: 4/4 (estimate (script)).

## Papers for Zotero
| Paper | DOI / ID | Licence | Local copy |
|---|---|---|---|
| Orepić, Moran, Dellwo 2026, SELFIX, Interspeech 2026 | 10.21437/interspeech.2026-1395 | no licence stated (bronze); publisher free PDF of same paper, published version | `research/raw/selfix2026/orepic26_interspeech.pdf` |
| Suzuki, Kuroda, Nagai 2026, The Positively Reconstructed Self-Voice (preprint) | 10.31234/osf.io/3xkb2_v1 | CC BY, submitted version | `research/raw/suzuki2026/suzuki2026_psyarxiv.pdf` |
| Orepić, Kannape, Faivre, Blanke 2023, Bone conduction facilitates self-other voice discrimination, R Soc Open Sci | 10.1098/rsos.221561 | CC BY, published (PMC XML) | `research/raw/orepic2023/PMC9929504.xml` |
| Fukuda & Takamichi 2026, What Makes Us Hate Our Own Voice?, Interspeech 2026 | 10.21437/interspeech.2026-973 | no licence stated (bronze); publisher free PDF | `research/raw/fukuda2026/fukuda26_interspeech.pdf` |
| Morii & Sato 2021, Expression of one's own voice by fo manipulation, Acoust Sci Tech | 10.1250/ast.42.218 | no licence stated (diamond); publisher free PDF | `research/raw/morii2021/42_E2103.pdf` |
| Neamaalkassis et al. 2025, The fundamental frequencies of our own voice, R Soc Open Sci | 10.1098/rsos.241081 | CC BY | Europe PMC XML fetch attempted (`raw/neamaalkassis2025/PMC11836694.xml`); not read |
| Kimura & Yotsumoto 2018 (already in Zotero) | 10.1371/journal.pone.0199443 | CC BY | existing |
| Leads, no PDF: Toya et al. 2024 (10.1109/gcce62371.2024.10760786), Toya 2025 (10.1121/10.0041337), Pucher & Woltron 2021 (10.21437/interspeech.2021-473), Shuster & Durrant 2003 (10.1016/S0021-9924(02)00132-6), Yanagida et al. 2025 (10.1016/j.specom.2025.103335, CC BY-NC-ND), Orepić 2020 thesis (10.5075/epfl-thesis-8468), Orepić & Pinheiro 2026 (10.1177/17456916261422585), Rosi et al. 2026 Cognition (10.1016/j.cognition.2026.106501, CC BY), Chen et al. 2021 APSIPA (S2 537a980a78e1f1427a87428b2088434310f25d8a), Won et al. 2014 ICMPC (S2 b8f3750715897fc5d5742053b006698cf1e40e42) | | | |

## For the owner to read
| Paper | Where | Value needed |
|---|---|---|
| Shuster & Durrant 2003, DOI 10.1016/S0021-9924(02)00132-6 (closed) | Method/Results (step filter) | Sign of the ±3 dB step at 1 kHz (boost above or below 1 kHz?); EQ band layout 100–6300 Hz; n and preference results |
| Vurma 2014, DOI 10.3109/14015439.2013.775334 (ResearchGate 236062658, already listed) | Filter definitions + figure of the trapezoid | Corner frequencies and slopes of the "trapezoid" (citing papers disagree: pass 1.7–3.2 kHz vs. low-pass < 300 Hz) |
| Toya, Kouno, Ozawa 2024, DOI 10.1109/gcce62371.2024.10760786 (closed IEEE) | Filters and results | Customised BC filter shapes; the ~4 dB outer-ear vs middle/inner-ear weighting |
| Toya 2025, DOI 10.1121/10.0041337 (JASA, closed; check whether it is a meeting abstract = whole publication) | Whole text | Transfer functions oral cavity → ear canal and vibration TF used for simulation |
| Pucher & Woltron 2021, DOI 10.21437/interspeech.2021-473 | Check the ISCA archive for a free PDF first (not tried) | DNN AC→BC conversion: listening-test results |
| Suzuki et al. 2026 preprint (CC BY, saved) | Fig. 2a and Fig. S2 | dB values of the average RC filter (figure reading; check before use) |
| SELFIX (saved) | Fig. 3; OSF https://osf.io/6nxzw/ | Per-participant slider values if a default slider position is wanted |
