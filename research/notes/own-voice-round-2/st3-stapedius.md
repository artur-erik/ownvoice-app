# Subtopic 3: middle-ear muscles (stapedius, tensor tympani) during one's own vocalisation, humans only
Researcher subagent, research-guide skill v0.9, 2026-11-26. Engines: Scopus, Semantic Scholar, OpenAlex, PubMed, OpenAlex citations (snowball). Search log: `research/logs/round2-st3.md` (connector calls) + `research/search-log.md` (script runs). Animal studies excluded (owner decision).
Full texts read in this task: Terband et al. 2024 (publisher free PDF, published version, no licence stated; `raw/terband2024/terband24_issp_flow.txt`; page numbers are the proceedings pages printed on the PDF), Edmonson et al. 2022 (CC BY-NC, study use; `raw/edmonson2022/edmonson2022_text.txt`). Reinfeldt et al. 2010 quotes are taken from the stored note `research/papers/10.1121_1.3458855.md` (full text read in round 1).

## 1. How much does the middle-ear muscle contraction during vocalisation attenuate sound transmission to the cochlea in humans, in dB vs frequency, and at which vocal levels?
### Takeaway
No source read in full gives a measured attenuation of sound transmission to the cochlea (dB vs frequency) caused by vocalisation-induced middle-ear muscle contraction in humans. The one recent measurement (Terband et al. 2024) shows a small change in reflected ear-canal click level (about −0.4 dB) during speaking, which is a reflectance change, not a transmission loss.

### Cited findings
- During speaking, the MEMR effect measured as a change of reflected click magnitude in the ear canal was small, and larger for speaking than for listening to one's own recorded voice — "the intercept for condition B (-0.376 dB) was outside of the 95% confidence interval for condition A (-0.307 dB to -0.029 dB), highlighting that the Speak condition (condition B) produced a larger effect of the MEMR than the Listen condition (condition A)." (p. 117, §3 Results) — 10.21437/issp.2024-30
- Method context for that value (word "cup", ear-canal levels matched between Speak and Listen) — "subjects were visually cued to produce the word “cup” five times, with a 2.5s inter-stimulus interval" and "The stimulus played in the Listen condition was an ear canal recording of the participant speaking, adjusted so that ear canal sound pressures during Listen and Speak conditions were approximately the same." (p. 116, §2.2) — 10.21437/issp.2024-30
- Data quality / sample: "Because the data had a less than optimal signal-to-noise ratio, median values were considered when fitting and reporting the data." and "the median values of the 10 participants" (p. 117, §3); 15 recruited, "The first five participated in pre-pilot and development." (p. 115, §2.1) — 10.21437/issp.2024-30
- Frequency range of the effect: stated only as background, citing Metz 1952 (lead, not a measurement in this paper) — "particularly below about 1.5kHz, which in turn reduces the input to the cochlea at these frequencies." (p. 115, §1) — 10.21437/issp.2024-30
- Vocal level: contraction is reported at normal effort, citing Borg & Zakrisson 1975 (lead via Terband) — "MEMR can also occur without acoustic stimulation during (and in anticipation of) vocalization at normal vocal effort (Borg & Zakrisson 1975)." (p. 115, §1) — 10.21437/issp.2024-30
- Lead via Reinfeldt 2010 (secondary citation of Morgan & Dirks 1975, 10.1121/1.380464): human effects "range from no effect to an attenuation that increases with decreased frequency below 2 kHz reaching 40 dB" (Reinfeldt p. 30, as stored in `papers/10.1121_1.3458855.md`) — 10.1121/1.3458855. Status: **lead**; Morgan & Dirks is closed, value **pending** (owner reads); it is not known from any source read whether that range refers to vocalisation-induced contraction.

### Inferences
- **Inference:** Terband's −0.376 dB is a change in the click level reflected from the eardrum (ear-canal measure), not the drop in cochlear input; converting it to a transmission loss needs a middle-ear model or a calibration against a known reflex-induced transmission change, which the paper does not give.
- **Inference:** the size of Terband's effect (sub-dB reflectance change) suggests that vocalisation-induced contraction at conversational level (single word, normal effort) is weak compared with the strong acoustically elicited reflex; it does not support a large (> 10 dB) default stapedius cut for normal speech. This is an engineering reading, not a measured transmission value.
- **Inference:** the only frequency statements (below ~1.5 kHz, below 2 kHz) are secondary and refer to the reflex in general.

### Gaps
- Measured dB-vs-frequency transmission loss during own vocalisation in humans: **not found** in sources read in full (7 engine runs in Scopus, S2, OpenAlex + 1 PubMed search + 1 citation snowball; 2 full texts read). Literature thin.
- **Pending** (closed, no free copy; value may be in the paper): Borg & Zakrisson 1975 (10.3109/00016487509124694; EMG, closed), Morgan & Dirks 1975 (10.1121/1.380464), Sesterhenn & Breuninger 1978 (10.1007/bf00456383; its PubMed abstract reports a threshold shift for a *simulated* tensor reflex by ear-canal pressure, abstract_only, not cited), Barac-Cikoja et al. 2011 (10.1121/1.3588563; relative loudness of speech feedback while speaking, abstract_only), UBC theses McBay (10.14288/1.0101882) and Andrews (10.14288/1.0093115) on TTS reduction by phonation at 500 Hz (abstract_only; free copies behind a bot check).
- Dependence on vocal level (soft / normal / loud / singing): not found in full texts read.
- Mukerji et al. 2010 review (10.1177/1084713810381771, PMC3624626): full text not read (Europe PMC HTTP 500) = UNVERIFIABLE.

## 2. Does it affect air-conducted and bone-conducted sound alike, and what is its timing (onset before/at vocalisation, duration)?
### Takeaway
Onset: the reflex starts before speech onset during speaking but not before playback of one's own recording (Terband 2024, confirming Borg & Zakrisson 1975 per Terband). Its effect on bone-conducted sound in humans is unknown according to Reinfeldt 2010; no full-text source gives AC vs BC values.

### Cited findings
- Onset before speech — "Data from 15 healthy young adult speakers show 1) that MEMR was activated prior to the onset of speech, but not prior to the playback of the recorded utterances and 2) that MEMR is stronger for self-generated sound." (p. 115, Abstract) — 10.21437/issp.2024-30
- Same finding framed as agreement with EMG data — "the results were consistent with the EMG findings of Borg & Zakrisson (1975) that the MEMR 1) is activated prior to the onset of speech, but not prior to the playback of the recorded utterances, and 2) is stronger for self-generated sound." (p. 117, §4) — 10.21437/issp.2024-30
- Latency for external sound is only a *predicted* value in a figure caption, not a result — "In response to external sound (A), the reflexes will turn on after onset, with a delay of ~100ms. The reflexes will turn off after the sound stops with the same delay." (p. 116, Fig. 2 caption, "predicted results") — 10.21437/issp.2024-30
- Time resolution of the measurement — "changes in recorded waveform magnitude averaged over five 100 ms time windows during the inter-stimulus intervals" (p. 116–117, §3) — 10.21437/issp.2024-30
- BC effect unknown in humans — "Since the influence from the stapedius muscle on BC sound transmission is not known in the human, its effect is not included in the calculations of BCreACOV_Sens." (p. 30, §IV.C, via stored note R9) — 10.1121/1.3458855
- Which muscle: a CC BY-NC review states that the tensor tympani contracts with vocalisation (secondary, refs [12–15] not checked) — "it is believed that in humans, the TTM contracts in response to self-generated auditory stimuli such as swallowing [ 11 ], chewing [ 9 ], or vocalization [ 12 - 15 ]." (Europe PMC XML, body text; section heading not resolved in the flattened text) — 10.5115/acb.21.032. Status: **lead** for the primary refs.

### Inferences
- **Inference:** because the contraction begins before voicing, a filter that simulates it can apply the stapedius/MEMR stage from the first sample of an utterance (no attack ramp needed at the start of speech); the release time after speech ends is not measured in any source read.
- **Inference:** Terband measured in the inter-stimulus intervals (between words), so the reported −0.376 dB shows a contraction that persists between words of a 2.5 s-spaced sequence; whether it is stronger during voicing itself is not measured.
- **Inference:** for the G(f) model, applying the stapedius shelf only to the AC branch (as in the round-1 working model) is an assumption; Reinfeldt explicitly left the BC effect out because it is unknown.

### Gaps
- AC vs BC effect of vocalisation-induced middle-ear muscle contraction in humans: **not found** (same searches as Q1). **Pending:** Sesterhenn & Breuninger 1978 (10.1007/bf00456383) appears from its abstract to compare AC and BC for a simulated tensor reflex (abstract_only, not cited; owner reads). Stenfelt 2011 BC review (10.1159/000323574, DiVA submittedVersion) not read (download failed) — may discuss middle-ear muscles and BC.
- Muscle identity (stapedius vs tensor tympani before vocalisation): Howell et al. 1986 (10.3109/00016488609119423) and the 1976 J Am Audiol Soc paper (PubMed 956009, no DOI) address it; both closed / abstract_only = **pending**. Kawase et al. 2000 (10.1016/s0378-5955(00)00192-1, opposite-direction result: no stapedius contraction during vocalisation effort without sound in laryngectomy/tracheostomy patients, per abstract) = **pending**, closed.
- Duration / release time after vocalisation: not found.

## 3. What value (if any) could a "stapedius low-shelf" in an own-voice filter use (corner frequency, dB), and how certain is it?
### Takeaway
No measured value is available from sources read in full; any corner frequency or depth would be an inference from secondary statements (effect below ~1.5–2 kHz). The evidence supports a default of 0 dB (off) or a small user-adjustable cut, with the depth marked "inference / pending".

### Cited findings
- Frequency range (secondary, Metz 1952) — "particularly below about 1.5kHz, which in turn reduces the input to the cochlea at these frequencies." (p. 115, §1) — 10.21437/issp.2024-30
- Frequency trend and maximum (secondary, Morgan & Dirks 1975, lead) — "range from no effect to an attenuation that increases with decreased frequency below 2 kHz reaching 40 dB" (Reinfeldt p. 30, stored note) — 10.1121/1.3458855
- Measured size during speaking, as an ear-canal reflectance change only — "the intercept for condition B (-0.376 dB)" (p. 117, §3) — 10.21437/issp.2024-30
- The own-voice transfer model that the project builds on left the stapedius out — R9 quote under Q2 (p. 30, §IV.C) — 10.1121/1.3458855

### Inferences
- **Inference (parameter proposal, not evidence):** shelf corner in the range 1–1.5 kHz (cut below it), slope following "increases with decreased frequency"; depth default 0 dB, slider range 0 to about −10 dB until a primary value is read. The −10 dB end is an engineering choice, not a measured value; the 40 dB maximum (lead) is far above what the sub-dB reflectance change during single-word speech suggests.
- **Inference:** certainty is low: no primary measurement of transmission loss during vocalisation in humans; the two frequency statements are secondary; the one recent measurement is indirect, small-sample (N = 10 analysed) and low-SNR by the authors' own statement.
- **Inference:** the shelf should be applied from utterance onset (pre-voicing activation, Q2) and, given Reinfeldt R9, to the AC branch only as a stated assumption.

### Gaps
- Primary dB-vs-frequency value for the shelf: **pending** (Morgan & Dirks 1975; Borg & Zakrisson 1975 gives EMG, not dB) or **not found** (2000–2026 literature: 7 engine runs + PubMed + snowball, 4 engines).
- No perceptual study found that tested whether adding a low-frequency cut for the stapedius improves own-voice match ratings (would be subtopic 2's area; not searched here).

## Searches run
All on 2026-11-26. Recall: estimate (script), `recall_test.py must-find/st3-stapedius.recall.txt` (2 papers, both 1975, so 2000+ runs score 0/2 by design).
| Engine | Exact query | Hits reported / retrieved | Recall |
|---|---|---|---|
| Scopus (`scopus_search.py`, STANDARD view) | `TITLE-ABS-KEY ( ( stapedius OR "middle ear muscle*" OR "acoustic reflex" ) AND ( vocaliz* OR vocalis* OR "own voice" OR phonation OR "self-vocali*" ) ) AND PUBYEAR > 1999` (`queries/st3-scopus-a.txt`) | 43 / 43 | 0/2 (by design) |
| Scopus | `TITLE-ABS-KEY ( ( stapedius OR "middle ear muscle*" OR "acoustic reflex" OR "tensor tympani" ) AND ( speech OR vocaliz* ) AND ( attenuat* OR "transmission" ) ) AND PUBYEAR > 1999` (`queries/st3-scopus-b.txt`) | 30 / 30 | 0/2 (by design) |
| Scopus | `TITLE-ABS-KEY ( ( stapedius OR "middle ear muscle*" OR "acoustic reflex" OR "tensor tympani" ) AND ( vocaliz* OR vocalis* OR "own voice" OR phonation OR speaking ) )` (`queries/st3-scopus-allyears.txt`) | 83 / 83 | 1/2 = 50 % (Morgan & Dirks missed: terminology) |
| Semantic Scholar (`engine_search.py s2 --from-year 2000`) | `(stapedius \| "middle ear muscle" \| "middle ear muscles" \| "acoustic reflex" \| "tensor tympani") + (vocalization \| vocalisation \| "own voice" \| phonation \| "self-vocalization")` (`queries/st3-a.s2.txt`) | 38 / 38 | 0/2 (by design) |
| Semantic Scholar (opposite direction, from 2000) | `("middle ear muscle" \| stapedius \| "acoustic reflex") + (vocalization \| speech \| phonation) + ("no effect" \| "no attenuation" \| "not significant" \| absent)` (`queries/st3-opp.s2.txt`) | 179 / 179 | 0/2 (by design) |
| Semantic Scholar (all years) | `(stapedius \| "middle ear muscle" \| "middle ear muscles" \| "middle-ear muscle" \| "acoustic reflex" \| "tensor tympani") + (speaking \| "speech production" \| "self-generated" \| "self-produced" \| singing)` (`queries/st3-b.s2.txt`) | 40 / 40 | 0/2 |
| OpenAlex (`openalex_search.py`, OQL checked with `check_oql`) | `get works since 2000 with (("stapedius" OR "middle ear muscle" OR "middle ear muscles" OR "acoustic reflex" OR "tensor tympani") AND ("vocalization" OR "vocalisation" OR "own voice" OR "phonation" OR "speaking")) in the title or abstract` (`queries/st3-a.oql`) | 38 / 38 | 0/2 (by design) |
| PubMed connector | `("Reflex, Acoustic"[MeSH Terms] OR "Stapedius"[MeSH Terms] OR "middle ear muscle"[Title/Abstract]) AND (vocalization[Title/Abstract] OR phonation[Title/Abstract] OR "own voice"[Title/Abstract] OR speaking[Title/Abstract])` | 20 / 20 | 0/2 |
| OpenAlex list_citations (snowball) | works citing W1972646346 (Borg & Zakrisson 1975) | 89 / 50 (page 1) | n/a |
| OpenAlex resolve_references | Morgan & Dirks 1975 citation -> W2042271344, 10.1121/1.380464 (exact) | 1 / 1 | n/a |
- Pooled: `results/st3-pool-r1.csv` (88 unique), `results/st3-pool-r2.csv` (166 unique).
- Saturation (count by hand): round 2 added about 4 relevant papers to about 7 from round 1 (> 20 %): stop rule **not met**; PubMed had 1 round only. Stopped for budget; reported as **literature thin** for measured dB values. No seeded 10 % exclusion audit sample written (open for the lead).

## Papers for Zotero
| Paper | DOI / ID | Licence / copy | Local file |
|---|---|---|---|
| Terband, Cross, Berger, Goodman 2024, ISSP 2024 | 10.21437/issp.2024-30 | publisher free PDF (ISCA archive), published version, no licence stated (OpenAlex says closed) | `research/raw/terband2024/terband24_issp.pdf` (PDF attach only if the lead's licence rule allows a no-licence free copy) |
| Edmonson et al. 2022, Anat Cell Biol | 10.5115/acb.21.032 | CC BY-NC (study use; note in ai-use.md) | `research/raw/edmonson2022/PMC9256479.xml` |
| Reinfeldt et al. 2010 | 10.1121/1.3458855 | already in round-1 collection | — |
| Borg & Zakrisson 1975 | 10.3109/00016487509124694 | closed | DOI only |
| Morgan & Dirks 1975 | 10.1121/1.380464 | closed | DOI only |
| Kawase, Ogura, Kakehata 2000 | 10.1016/s0378-5955(00)00192-1 | closed | DOI only |
| Howell, Marchbanks, El-Yaniv 1986 | 10.3109/00016488609119423 | closed | DOI only |
| Sesterhenn & Breuninger 1978 | 10.1007/bf00456383 | closed | DOI only |
| Barac-Cikoja et al. 2011 | 10.1121/1.3588563 | closed | DOI only |
| McBay (UBC thesis) | 10.14288/1.0101882 | free repository copy, no licence (bot check) | none |
| Andrews (UBC thesis) | 10.14288/1.0093115 | free repository copy, no licence (bot check) | none |
| Mukerji, Windsor, Lee 2010 | 10.1177/1084713810381771 | PMC3624626, no licence | none (Europe PMC 500) |
| Stenfelt 2011 | 10.1159/000323574 | DiVA submittedVersion, other-oa | none (download failed) |

## For the owner to read
| Paper | Where | Value needed |
|---|---|---|
| Morgan & Dirks 1975, 10.1121/1.380464 (closed) | Results figures/tables on loudness change | Attenuation (dB) vs frequency for middle-ear muscle contraction; which elicitor (vocalisation or other) and at what level. Checks the Reinfeldt lead "no effect ... reaching 40 dB below 2 kHz". |
| Borg & Zakrisson 1975, 10.3109/00016487509124694 (closed) | Results on onset time and vocal level | Onset lead time (ms) before voicing; EMG vs vocal level (soft/normal/loud); any dB estimate of transmission change. |
| Sesterhenn & Breuninger 1978, 10.1007/bf00456383 (closed) | Results, threshold-shift vs frequency | Threshold shift (dB) vs frequency for AC and for BC (abstract mentions 500 Hz maximum and a weaker BC effect; read the values). |
| Barac-Cikoja et al. 2011, 10.1121/1.3588563 (closed) | Results | Relative loudness (dB) of speech feedback while speaking vs replay. |
| Kawase et al. 2000, 10.1016/s0378-5955(00)00192-1 (closed) | Results | Compliance change during vocalisation vs vocalisation effort without sound (opposite-direction evidence). |
| Howell et al. 1986, 10.3109/00016488609119423 (closed) | Results, time course | Which muscle contracts before vocalisation; lead time (ms). |
| McBay and Andrews UBC theses, 10.14288/1.0101882, 10.14288/1.0093115 | Free on UBC Open Collections but behind a bot check: owner please save the PDFs to `research/raw/mcbay-ubc/` and `research/raw/andrews-ubc/` | TTS reduction (dB) by phonation during a 500 Hz exposure; admittance change during humming; original thesis year. |
| Mukerji et al. 2010, PMC3624626 | Retry Europe PMC/PMC or save from PMC | Any human values for MEMR attenuation and pre-vocal activation (review, leads only). |
