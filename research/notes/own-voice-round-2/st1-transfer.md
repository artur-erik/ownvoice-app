# Subtopic 1 (round 2): measured AC and BC transfer of one's own voice

Researcher subagent, research-guide v0.9 mode B, 2026-11-26. Engines: Scopus, Semantic Scholar, OpenAlex, Crossref. Pool: `results/st1-pool-r3.csv` (354 unique records). Screening: `results/st1-pool-r3-screened.csv` (41 kept, 313 excluded; rerunnable `screening/st1_screen.py`, single AI screener, audit sample `screening/st1-audit-sample-10pct.csv`, 31 records). Search log: `logs/round2-st1.md`.
Quotes from Pörschmann 2000 and Reinfeldt 2010 come from the verified notes `papers/porschmann2000.md` and `papers/10.1121_1.3458855.md` (script-extracted 2026-11-25; notes re-read in this session). The other quotes were extracted by script in this session from the saved texts under `raw/`. Ligatures ("ﬁ") and line-break hyphens in the extracted text are written out here, marked [joined].

## 1. What AC and BC transfer functions (dB vs frequency) from the mouth or recording position to the ear or cochlea have been measured during one's own vocalisation, and under which conditions?

### Takeaway
Only two primary studies read in full give AC and BC own-voice transfer to the ear in dB vs frequency: Pörschmann 2000 (AC: ear canal re 40 mm in front of the lips, n = 18; BC: masked thresholds for /s/ and /z/, 400–6500 Hz) and Reinfeldt et al. 2010 (BC re AC by ear-canal pressure plus thresholds, 10 phonemes, n = 20). Newer work (2018–2026) measures own voice in the occluded ear (hearables, earplugs), from the outer mic to an in-ear mic, not to the open-ear cochlea.

### Cited findings
- Pörschmann's AC transfer was measured from 40 mm in front of the lips to 5 mm inside the ear canal, during reading, n = 18 — "performed for 18 subjects" (p. 1039, §2.1; method in `papers/porschmann2000.md`) — no DOI, Scopus EID 2-s2.0-0041110551.
- H_Air has minima near 0.9 and 2.7 kHz and maxima near 1.8 and 4 kHz — "At frequencies of about 900 Hz and 2.7 kHz the frequency response shows two minima while at frequencies of about 1.8 kHz and 4 kHz maxima can be observed." (p. 1039, §2.1.2) — Scopus EID 2-s2.0-0041110551. Magnitudes (≈ −14.5 dB flat at 100–600 Hz, ≈ −30 dB at 6.5–8 kHz) are **figure reading by Claude** (Fig. 2), pending the owner's check.
- BC was measured with masked thresholds under large ear protectors (> 40 dB AC attenuation, no occlusion effect), for unvoiced /s/ and voiced /z/ only — "masked thresholds were determined for frequencies between 400 Hz and 6500 Hz in steps of 500 Hz or less." (p. 1041) — Scopus EID 2-s2.0-0041110551. The number of BC subjects is not found in the text.
- H_Bone has resonances at multiples of 900 Hz — "Resonances of HBone at about 900 Hz, 1800 Hz, and 3600 Hz, which are all multiples of 900 Hz, can be observed." (p. 1042, §3.1.2) — Scopus EID 2-s2.0-0041110551. Magnitudes (plateau ≈ −13 dB at 0.7–1 kHz, ≈ −20 dB at 2 kHz, ≈ −39 dB at 5 kHz) are **figure reading by Claude** (Fig. 7), pending.
- Reinfeldt 2010: 20 subjects, 10 Swedish phonemes; BC = ear-canal pressure near the eardrum under a large non-occluding muff; AC = ear-canal-entrance pressure × entrance-to-eardrum transfer; both scaled by AC and BC hearing thresholds — "All measurements were conducted on twenty voluntary subjects (10 male and 10 female" (post-print p. 9) — 10.1121/1.3458855.
- Reinfeldt's result is a ratio, positive when BC is higher — "A positive value indicates that the BC component is higher than the AC component." (post-print p. 24) — 10.1121/1.3458855.
- Vancheri et al. 2024 used Reinfeldt's ear-canal method on running speech (6 subjects, French) and give its limits — "we adopted the same method, notwithstanding its limitations (it does not estimate BC sounds above 4 kHz)." (HAL hal-04801044v1, p. 1, Introduction) — no DOI (HAL hal-04801044). They report information differences per phoneme, not dB transfer functions.
- Occluded ear, own voice (hearables): with the in-ear mic referenced to the mic at the canal entrance, 18 talkers — "for most talkers the low frequency region below approximately 600 Hz is amplified at the in-ear microphone relative to the microphone at the entrance of the occluded ear canal, whereas the frequency region above approximately 1.5 kHz is attenuated." (arXiv 2310.06554 preprint, Results, discussion of Fig. 8) — 10.1051/aacus/2024032 (preprint read; published version not read).
- Same study: the phoneme matters below 2.5 kHz — "for different phonemes, the RTFs differ a lot in the low-frequency region below 2.5 kHz, while above 2.5 kHz the RTFs are very similar." (arXiv 2310.06554, Results, Fig. 7) — 10.1051/aacus/2024032.
- Own-voice occlusion effect, 19 participants, vented hearable, running speech and sung /i:/: "an ampli[fi]cation of the sound pressure in the occluded, relative to the open ear, below about 700 Hz and an attenuation above 700 Hz" (§3.1.2) — 10.1051/aacus/2025055.

### Inferences
- **Inference:** Pörschmann 2000 is still the only study found that gives both H_Air and H_Bone against the same close-mic reference (MRP 40 mm). It maps most directly onto G(f) for a close-mic recording. Reinfeldt gives only BC re AC (a ratio), so its absolute AC level must come from elsewhere (e.g. Pörschmann H_Air).
- **Inference:** the occluded-ear studies (Ohlenbusch 2024, Blau 2025) measure the ear canal with a device inserted. They describe what an earplug does to one's own voice, not the open-ear self-hearing that G(f) targets. Use them only for an optional "occluded" mode or as a check of the BC low-frequency emphasis.

### Gaps
- Toya, Birkholz & Unoki 2020 (10.1044/2020_jslhr-20-00097, CC BY-ND) measured "transmission characteristics related to bone-conducted speech" with excitation signals in the oral cavity. The publisher page is behind a Cloudflare check, so no free copy could be read: values **pending** (owner).
- Pending (closed, not read): Stenfelt & Reinfeldt 2007 (10.1080/14992020701545880); von Békésy 1949 (10.1121/1.1906501); Toya et al. 2018 JASA (10.1121/1.5068103); "Transformation of live versus recorded speech from the mouth to the open or occluded ear" 2007 (10.1121/1.4782379, JASA meeting abstract); "Consideration on multiple body-conduction transfer functions…" 2025 (10.1121/10.0041337); AES 2008 "Estimating the transfer function from air conduction recording to ones own hearing" (Scopus EID 2-s2.0-84866523861, no DOI).
- Not fetched (free copy probably exists, budget ran out): "Air conducted and body conducted sound produced by own voice", Canadian Acoustics 1998 (Scopus EID 2-s2.0-0032093813); Nakayama 1997 (10.1250/ast.18.67, J-STAGE free PDF); ICMC 2005 "Estimating transfer function from air to bone conduction using singing voice" (Scopus EID 2-s2.0-84923923600); Reinfeldt 2009 thesis (OpenAlex W210232213).
- No AC + BC transfer function for running speech (rather than single phonemes) was found that reaches the cochlea in the open ear (5 search rounds across 3 engines + snowballing).

## 2. Where is BC stronger than AC (frequency range, dB), and how do the studies disagree?

### Takeaway
Both full-text studies find BC ≥ AC somewhere between 0.7 and 2 kHz and BC < AC above about 3 kHz. They disagree on where BC peaks: 0.7–1.2 kHz (Pörschmann, masking, /s/ /z/) vs 1.5–2 kHz (Reinfeldt, ear-canal pressure, 10 phonemes). The difference in phonemes and methods is the likely cause, but this is not tested. No study found the BC contribution negligible (1 opposite-direction query, Scopus).

### Cited findings
- BC dominates at 700–1200 Hz — "between 700 Hz and 1200 Hz bone conduction is the dominant pathway, for the other frequencies air-conducted sound dominates in the perception process of a person's own voice." (p. 1042, §3.1.2) — Scopus EID 2-s2.0-0041110551. How large: peak ≈ +4 dB, energetic mean (Fig. 6, **figure reading by Claude**, pending); contradicted by: "In our results, the highest contributions of the BC part of one's own vocalization were at frequencies between 1.5 and 2 kHz." (post-print p. 32, §IV.C) — 10.1121/1.3458855.
- BC dominates at 1–2 kHz for most phonemes — "The results of ten phonemes showed that the BC part of one's own voice dominated at frequencies between 1 and 2 kHz for most of the phonemes." (post-print p. 3, Abstract) — 10.1121/1.3458855.
- Exception /k/ — "for all phonemes in this study, except for /k/, the BC component was greater than the AC component of the sensitivity of one's own voice in the 1.5 to 2 kHz frequency range." (post-print p. 32, §IV.C) — 10.1121/1.3458855.
- Size by phoneme: nasals ≈ +12 dB — "[nasals] the BC part was about 12 dB higher than the AC part around 1 – 2 kHz." (post-print p. 33, §V); /o/ ≈ +15 dB — "the BC component for /o/ is even higher; it is about 15 dB higher than the AC component at 2 kHz." (post-print p. 26, §III.B) — 10.1121/1.3458855.
- Below 350 Hz, BC dominates for fricatives and plosives — "our own perception of the fricatives was dominated by BC sound at frequencies below 350 Hz and between 1.4 and 2.1 kHz." (post-print p. 31, §IV.C); "they had larger BC contribution at low frequencies (below 300 Hz)." (post-print p. 33, §V) — 10.1121/1.3458855.
- Reinfeldt's ratios may be biased upwards — "BCreACOV_ECSP and BCreACOV_Sens may be biased towards higher values." (post-print p. 28, §IV.A) — 10.1121/1.3458855.
- The ear-canal-pressure method misses high-frequency BC — "our estimation of the BC component is dominated by soft tissue vibration, dampening the high frequencies." (HAL hal-04801044v1, p. 1, Discussion) — HAL hal-04801044 (no DOI). This is a limit of the same method Reinfeldt used.
- Earliest claim (lead): "Since Békésy (1949), who first reported that the aerial-conducted (AC) and bone-conducted (BC) speech signals were of similar magnitude" (HAL hal-04801044v1, p. 1) — **lead (via Vancheri 2024)** for von Békésy 1949, 10.1121/1.1906501 (closed, not read).
- Pörschmann on summing the two paths — "This summation can only be considered as a rough estimate, as the hearing system cannot be considered as a linear system." (p. 1044, §6) — Scopus EID 2-s2.0-0041110551.

### Inferences
- **Inference:** the BC peak frequency is uncertain by about an octave (≈ 0.8–2 kHz) and depends on the phoneme. With R8 (upward bias) and the soft-tissue caveat (Vancheri), the size of the BC excess is also uncertain: about +3 to +6 dB for /s/ /z/ (Pörschmann, figure reading) vs up to +12 to +17 dB for vowels and nasals (Reinfeldt). A fixed default should sit near the lower end, with a user slider.
- **Inference:** the two methods measure different things. Pörschmann measures loudness-equivalent masked thresholds, so the cochlear BC includes every path. Reinfeldt measures ear-canal sound pressure, so it is mainly the outer-ear BC path, scaled by thresholds. That may explain the peak shift, but no paper tests it.

### Gaps
- Opposite direction (BC contribution negligible): Scopus `st1-opp-negligible` returned 1 record, "OWN-VOICE PITCH PERCEPTION ISN'T JUST ABOUT BONE CONDUCTION" (Canadian Acoustics 2025, no DOI in the record; a perception study, belongs to subtopic 2; not read). No transfer study claiming negligible BC found (1 query, Scopus).
- No study found that tests the cause of the 0.7–1.2 vs 1.5–2 kHz disagreement directly (5 rounds, 3 engines, snowballing of Reinfeldt 2010's 98 citing works in OpenAlex).
- Stapedius effect on BC vs AC during vocalisation: left out of Reinfeldt by design (R9, `papers/10.1121_1.3458855.md`); this is subtopic 3.

## 3. What values could serve a filter G(f) = AC branch + BC branch on a close-mic recording (delays, gains, corner frequencies)?

### Takeaway
The texts give band edges (BC ≥ AC at 0.7–1.2 kHz or 1–2 kHz; BC < AC above ≈ 3 kHz; resonances at about 0.9 / 1.8 / 3.6 kHz in H_Bone) and BC re AC levels (+12 to +15 dB peaks for some phonemes). Absolute branch gains exist only as figure readings (Pörschmann Figs. 2, 7, 10). No measured AC or BC delay was found.

### Cited findings
- BC band (corner values): 700–1200 Hz — "For frequencies between 700 Hz and 1200 Hz bone conduction dominates the perception of a person's own voice." (p. 1044, §6) — Scopus EID 2-s2.0-0041110551; contradicted by 1.5–2 kHz (post-print p. 32, §IV.C) — 10.1121/1.3458855.
- BC resonance frequencies: 0.9, 1.8 and 3.6 kHz (p. 1042, §3.1.2, quoted under KQ1) — Scopus EID 2-s2.0-0041110551.
- BC peak gain re AC: +12 dB for nasals at 1–2 kHz, +15 dB for /o/ at 2 kHz (post-print pp. 33, 26) — 10.1121/1.3458855; Pörschmann's ≈ +4 dB peak is a **figure reading** (Fig. 6), pending.
- BC high-frequency limit of the measurements: "it does not estimate BC sounds above 4 kHz" (HAL hal-04801044v1, p. 1) — HAL hal-04801044.
- Variance between talkers in the occluded-ear own-voice OE: "Data for individual ears deviate from this general trend by typically less than ±(2−3) dB for speech." (§3, discussion of Fig. 11) — 10.1051/aacus/2025055 (this is the measurement error between methods, not the OE itself).
- Absolute values: H_Air ≈ −14.5 dB (100–600 Hz) and H_Bone ≈ −13 dB (0.7–1 kHz) re MRP40, and the Fig. 10 sum curve: **figure readings by Claude** (stored in `figures/porschmann2000_fig10.json/.csv` and `papers/porschmann2000.md`), pending the owner's check.

### Inferences
- **Inference (parameter sketch, not measured):** BC branch = band-pass centred at ≈ 0.9 kHz (Pörschmann) or ≈ 1.6–2 kHz (Reinfeldt), upper slope steep enough to put BC ≥ 10 dB below AC above ≈ 3–4 kHz. Pörschmann Fig. 6 shows BC ≈ 9 dB below AC at 400 Hz (figure reading), which supports a band-pass rather than a low-pass. The round-1 "resonant low-pass, fc 0.8–1.2 kHz" fits Pörschmann's peak but not his 400 Hz value, and not Reinfeldt's 1.5–2 kHz peak.
- **Inference:** AC branch relative to a close mic = Pörschmann H_Air (mouth-to-ear diffraction, minima at 0.9 and 2.7 kHz, falling above 4 kHz). Delay: the path difference mouth→ear (≈ 0.1–0.2 m around the head) gives ≈ 0.3–0.6 ms (c = 343 m/s). That is geometry, not a measurement.
- **Inference:** the BC delay relative to AC is not measured in any source read. The skull sound speed would make it sub-millisecond, but no source was read that states one.

### Gaps
- AC or BC delay (ms) during own vocalisation: not found (5 search rounds in Scopus, S2 and OpenAlex; snowballing; 4 full texts read).
- Phase of H_Bone vs H_Air: not found in the texts read. Possibly in Toya 2020 (pending, owner) and Stenfelt & Reinfeldt 2007 (pending).
- Gains below 400 Hz: Pörschmann has no data below 400 Hz; Reinfeldt gives ratios only (figure reading, pending).

## Searches run
Recall = estimate (script), `recall_test.py` against `must-find/st1-transfer.recall.txt` (same 3 papers as `must-find/st1-transfer.txt`; Stenfelt & Reinfeldt 2007 DOI resolved via Crossref + `ref_check.py`). "Hits" = reported / retrieved.

| # | Engine | Exact query | Date | Hits | Recall |
|---|---|---|---|---|---|
| 0 | Scopus | q1 (`queries/q1-own-voice-conduction.txt`, run 2026-11-25; screened here) | 2026-11-25 | 90 / 90 | in pool |
| 1 | Scopus | `TITLE-ABS-KEY ( ( "own voice" OR "one's own voice" OR "self-voice" OR "own speech" OR "self-generated speech" OR "autophon*" ) AND ( "bone conduct*" OR "air conduct*" OR "body conduct*" OR "occlusion effect" OR "ear canal" ) AND ( "transfer function*" OR transmission OR "sound pressure" OR vibration* OR measur* ) ) AND PUBYEAR > 1999 AND DOCTYPE ( ar OR cp OR re )` | 2026-11-26 | 83 / 83 | 2/3 = 67 % |
| 2 | Scopus | `TITLE-ABS-KEY ( "occlusion effect" AND ( vocaliz* OR vocalis* OR humming OR phonat* OR "own voice" OR "self-generated" OR "speaking" ) ) AND PUBYEAR > 1999 AND DOCTYPE ( ar OR cp OR re )` | 2026-11-26 | 51 / 51 | 1/3 |
| 3 | Scopus (revised after recall < 80 %) | `TITLE-ABS-KEY ( "occlusion effect" AND ( "bone conduct*" OR "bone-conduct*" ) AND ( model* OR measur* OR "transfer function*" ) ) AND PUBYEAR > 1999 AND DOCTYPE ( ar OR cp OR re )` | 2026-11-26 | 47 / 47 | 1/3 (finds Stenfelt 2007) |
| 4 | Scopus (opposite) | `TITLE-ABS-KEY ( ( "own voice" OR "one's own voice" OR "self-voice" OR "own speech" ) AND ( "bone conduct*" ) AND ( negligible OR insignificant OR "minor contribution" OR "small contribution" OR "air conduction dominat*" OR "no significant" ) )` | 2026-11-26 | 1 / 1 | – |
| 5 | Semantic Scholar bulk, from 2000 | `("own voice" \| "self-voice" \| "one's own voice" \| "own speech" \| "self-generated speech") + ("bone conduction" \| "bone-conducted" \| "air conduction" \| "occlusion effect" \| "ear canal") + ("transfer function*" \| transmission \| measurement* \| "sound pressure")` | 2026-11-26 | 60 / 60 | 1/3 |
| 6 | Semantic Scholar bulk, from 2000 | `"occlusion effect" + (vocalization \| vocalisation \| humming \| phonation \| "own voice" \| speaking)` | 2026-11-26 | 75 / 75 | 1/3 |
| 7 | OpenAlex (OQL, `check_oql` valid) | `get works since 2000 with (("own voice" OR "self-voice" OR "one's own voice" OR "own speech" OR "self-generated speech") AND ("bone conduction" OR "bone-conducted" OR "air conduction" OR "occlusion effect" OR "ear canal")) in the title or abstract` | 2026-11-26 | 211 / 211 | 1/3 (Pörschmann is not in OpenAlex) |
| 8 | OpenAlex (OQL, `check_oql` valid) | `get works since 2000 with ("occlusion effect" AND ("vocalization" OR "vocalisation" OR "humming" OR "phonation" OR "speaking" OR "own voice")) in the title or abstract` | 2026-11-26 | 82 / 82 | 1/3 |
| 9 | OpenAlex `list_citations` (snowball) | `get works citing (W2038323875), newest first` (Reinfeldt 2010), pages 1–2 | 2026-11-26 | 98 / 98 | – |
| 10 | Semantic Scholar graph API (snowball) | citations of Pörschmann 2000 (title match) | 2026-11-26 | HTTP 429 twice: **UNVERIFIABLE** | – |
| 11 | Scopus (snowball) | `REFEID ( 2-s2.0-0041110551 )` | 2026-11-26 | HTTP 400 "field restriction not allowed" (off campus): **UNVERIFIABLE** | – |
| 12 | Crossref | `query.bibliographic` for Stenfelt & Reinfeldt 2007 and Morgan & Dirks 1975 (`raw/st1/crossref_*.json`), then `ref_check.py` | 2026-11-26 | 3 + 3 | resolved 10.1080/14992020701545880, 10.1121/1.380464 |

Combined pool (all Scopus + S2 + OpenAlex): recall 3/3 = 100 % (estimate (script)). Per engine, S2 and OpenAlex stay at 1/3: below 80 %, not revised for lack of budget (Pörschmann is structurally missing from OpenAlex, and Stenfelt 2007 has no own-voice terms in its record).
Saturation (counts from the screening script, inference about relevance): Scopus round 2 added 1 relevant record (OE with receiver size, then excluded) and round 3 added 2 (Stenfelt 2007; Stenfelt 2003 outer ear), both < 20 % of ≈ 36 unique kept works. S2 and OpenAlex round 2 added no new kept works. The Reinfeldt snowball added 8 relevant works not in the pool (Toya 2019, Toya 2020, Baraduc & Vilain 2022, Vancheri 2024 ×2, Richard 2024, Rahman & Shimamura 2019, Stenfelt 2011): ≈ 18 % (< 20 %). Saturation reached. The Pörschmann snowball could not be run (UNVERIFIABLE).

## Papers for Zotero
| Paper | DOI / ID | Licence / copy | Local PDF (if allowed) |
|---|---|---|---|
| Pörschmann 2000, Acustica 86(6) | no DOI; Scopus EID 2-s2.0-0041110551 | free copy (ResearchGate author upload), published version | raw/porschmann2000/porschmann2000.pdf (already in Zotero) |
| Reinfeldt, Östli, Håkansson, Stenfelt 2010, JASA 128(2) | 10.1121/1.3458855 | DiVA post-print (free copy, submitted/post-print) | raw/reinfeldt2010/reinfeldt2010_submitted.pdf |
| Ohlenbusch, Rollwage, Doclo 2024, Acta Acustica | 10.1051/aacus/2024032 | CC BY (published); arXiv 2310.06554 preprint CC BY read | raw/ohlenbusch2024/ohlenbusch2024_arxiv2310.06554.pdf (preprint) |
| Blau, Roden, Hauenschild, Kersten, Rehman, Vorländer, Fels 2025, Acta Acustica 9, 73 | 10.1051/aacus/2025055 | CC BY 4.0 (Zenodo record 20070938; copy has the published layout, OpenAlex calls it submittedVersion) | raw/blau2025/blau2025_zenodo.pdf |
| Vancheri, Vilain, Henrich Bernardoni, Baraduc 2024, ISSP 2024 | no DOI; HAL hal-04801044 (OpenAlex W4405255017) | HAL author deposit v1, no licence stated (free copy) | raw/vancheri2024/vancheri2024_issp.pdf |
| Toya, Birkholz, Unoki 2020, JSLHR | 10.1044/2020_jslhr-20-00097 | CC BY-ND (OpenAlex); not downloaded (Cloudflare) | – (owner to save) |
| Stenfelt & Reinfeldt 2007, Int J Audiol 46 | 10.1080/14992020701545880 | closed | – |
| von Békésy 1949, JASA | 10.1121/1.1906501 | closed | – |
| Toya, Birkholz, Unoki 2018, JASA | 10.1121/1.5068103 | closed | – |

## For the owner to read
| Paper | Where | Value needed |
|---|---|---|
| Toya et al. 2020, 10.1044/2020_jslhr-20-00097 (CC BY-ND; publisher page blocked by a bot check; please save the PDF into `raw/toya2020/`) | results figures and tables | BC transmission magnitude (dB vs Hz) from the oral cavity to the ear canal or cochlea; phase or delay if given |
| Stenfelt & Reinfeldt 2007, 10.1080/14992020701545880 (closed) | own-voice or BC occlusion results | outer-ear BC share vs frequency; occlusion effect for own voice if reported |
| von Békésy 1949, 10.1121/1.1906501 (closed) | results on own voice | AC vs BC loudness of one's own voice (the lead "similar magnitude", via Vancheri 2024) |
| Pörschmann 2000 (EID 2-s2.0-0041110551) | Figs. 2, 6, 7, 10 | check Claude's figure readings (H_Air, BC − AC peak ≈ +4 dB, H_Bone) or digitise them |
| Reinfeldt 2010, 10.1121/1.3458855 | Fig. 7 (JASA version) | BCreAC_OV_Sens per phoneme, 0.1–5 kHz (check Claude's reading) |
| Ohlenbusch et al. 2024, 10.1051/aacus/2024032 (CC BY; the EDP site blocked the script with a JS check) | published PDF; Fig. 8 | to confirm the preprint matches the published text; talker-averaged in-ear RTF magnitude |
| AES 2008 "Estimating the transfer function from air conduction recording to ones own hearing" (EID 2-s2.0-84866523861, no DOI) | whole paper | its measured AC → own-hearing transfer function (directly relevant; AES e-library, likely paywalled) |
