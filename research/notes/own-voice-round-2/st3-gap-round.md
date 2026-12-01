# Subtopic 3, gap round: vocalisation-induced middle-ear muscle attenuation, humans only
Researcher subagent (gap round), research-guide skill v0.9, 2026-11-26. Engines: Scopus, Semantic Scholar, OpenAlex (script + connector snowball), PubMed. Search log: `research/logs/round2-st3-gap.md` (connector calls + screening) and `research/search-log.md` (script runs). Background: `notes/own-voice-round-2/st3-stapedius.md` (round 1). Animal studies excluded (owner decision).
Full texts read in this round: none new. Quotes below are re-extracted by script from `raw/terband2024/terband24_issp_flow.txt` (publisher free PDF, published version, no licence stated; page numbers printed on the PDF) and from the stored note `papers/10.1121_1.3458855.md` (Reinfeldt 2010, full text read in round 1).

## How much does middle-ear muscle contraction during one's own vocalisation attenuate sound transmission in humans (dB vs frequency)?
### Takeaway
Still no measured human dB-vs-frequency transmission loss caused by contraction during one's own vocalisation in any source read in full. The gap round (3 new-term engine runs, 1 PubMed search, 3 snowball calls) found no new primary measurement; it found only papers on the *acoustically elicited* reflex (Rabinowitz 1977, Ghaffari 2013, Lutman & Martin 1979, Humes 1978), which may give a reflex-induced transfer change vs frequency but not one for vocalisation. The only direct human measurement during speaking stays Terband et al. 2024: an ear-canal reflectance change of about −0.4 dB, not a transmission loss.

### Cited findings
- During speaking, the MEMR measured as a change of reflected click level was −0.376 dB, larger than when listening to one's own recording — "the intercept for condition B (-0.376 dB) was outside of the 95% confidence interval for condition A (-0.307 dB to -0.029 dB), highlighting that the Speak condition (condition B) produced a larger effect of the MEMR than the Listen condition (condition A)." (p. 117, §3 Results) — 10.21437/issp.2024-30; contradicted by: none found.
- Frequency range of the effect, given only as background (secondary, Metz 1952 = lead via Terband) — "particularly below about 1.5kHz, which in turn reduces the input to the cochlea at these frequencies." (p. 115, §1) — 10.21437/issp.2024-30
- Pre-voicing activation and stronger effect for self-generated sound — "MEMR was activated prior to the onset of speech, but not prior to the playback of the recorded utterances and 2) that MEMR is stronger for self-generated sound." (p. 115, Abstract) — 10.21437/issp.2024-30
- Lead via Reinfeldt 2010 (secondary citation of Morgan & Dirks 1975, 10.1121/1.380464): human effects "range from no effect to an attenuation that increases with decreased frequency below 2 kHz reaching 40 dB" (Reinfeldt p. 30, stored note `papers/10.1121_1.3458855.md`) — 10.1121/1.3458855. Status: **lead**; the Morgan & Dirks value stays **pending** (closed; owner reads). Whether that range refers to vocalisation-induced contraction is not known from any source read.

### Inferences
- **Inference:** the snowball from Morgan & Dirks 1975 (22 citing works) leads only to acoustically elicited reflex work (loudness, thresholds, analogue models, admittance). The 40 dB maximum therefore most likely belongs to an acoustic or other non-vocal elicitor rather than to speech; this stays unconfirmed until the owner reads Morgan & Dirks.
- **Inference:** a reflex-induced transfer change vs frequency in humans (acoustic elicitor) could serve as an upper bound for a "stapedius shelf", if Rabinowitz 1977 or Lutman & Martin 1979 gives it; vocalisation at normal effort would be expected to give less (Terband's sub-dB reflectance change). Engineering reading, not evidence.
- **Inference:** the round-1 parameter proposal (shelf corner 1–1.5 kHz, default 0 dB, user range to about −10 dB, AC branch only) is unchanged by this round.

### Gaps
- Measured dB-vs-frequency transmission loss during own vocalisation in humans: **not found** in sources read in full. This round: 7 searches (Scopus 1, Semantic Scholar 1, OpenAlex 1 script run + 3 connector snowball calls, PubMed 1), 0 new relevant papers with vocalisation data. With round 1: 14 engine runs/connector searches across Scopus, Semantic Scholar, OpenAlex, PubMed. **Literature thin.**
- Wideband acoustic immittance / absorbance / reflectance change during speaking, humming or singing: no study besides Terband 2024 found (Scopus, S2, OpenAlex, PubMed).
- Snowball coverage limits: OpenAlex holds **no reference list** for Morgan & Dirks 1975 or for Terband 2024, and Terband 2024 has **no citing works** in OpenAlex; backward snowballing from these two was therefore not possible in OpenAlex (not "no references exist").
- **Pending** (closed or not readable, owner to read): Morgan & Dirks 1975 (10.1121/1.380464); Bance et al. 2013 (10.1002/lary.23711, closed; tested adequate stimuli for tensor tympani contraction in humans per Scopus abstract, abstract_only, not cited); Rabinowitz 1977 MIT thesis (hdl 1721.1/16406, no DOI, OpenAlex W1588031634; free on DSpace@MIT but the direct file link returned HTML, not a PDF); plus all pending items from round 1 (Borg & Zakrisson 1975, Sesterhenn & Breuninger 1978, Barac-Cikoja 2011, Kawase 2000, Howell 1986, UBC theses McBay and Andrews).
- PubMed PMID 28613560 returned no metadata = UNVERIFIABLE (not screened).

## Searches run
All 2026-11-26; details and screening in `logs/round2-st3-gap.md`.
| Engine | Exact query / call | Hits reported / retrieved | New relevant |
|---|---|---|---|
| OpenAlex list_citations citing W2042271344 (Morgan & Dirks 1975) | `get works citing (W2042271344), most cited first` | 22 / 22 | 0 vocalisation; 6 context (acoustic reflex) |
| OpenAlex list_citations references W2042271344 | `get works cited by (W2042271344)` | 0 / 0 (no reference list in OpenAlex) | — |
| OpenAlex list_citations citing + references W4400172056 (Terband 2024) | `get works citing (W4400172056)`; `get works cited by (W4400172056)` | 0 / 0; 0 / 0 | — |
| Scopus (`scopus_search.py`, `queries/st3g-scopus-wai.txt`) | `TITLE-ABS-KEY ( ( "wideband acoustic immittance" OR absorbance OR reflectance OR "middle ear impedance" OR "acoustic impedance" OR admittance OR immittance OR "middle ear muscle reflex" OR memr ) AND ( vocaliz* OR vocalis* OR speaking OR humming OR phonation OR "own voice" OR "self-generated" OR "self-produced" OR singing ) AND ( "middle ear" OR stapedius OR "acoustic reflex" OR "tensor tympani" ) ) AND PUBYEAR > 1999` | 13 / 13 | 0 |
| Semantic Scholar (`engine_search.py s2 --from-year 2000`, `queries/st3g-wai.s2.txt`) | `("wideband acoustic immittance" \| absorbance \| reflectance \| "middle ear impedance" \| admittance \| immittance \| "middle ear muscle reflex" \| MEMR) + (vocalization \| vocalisation \| speaking \| humming \| phonation \| "own voice" \| "self-generated" \| singing) + ("middle ear" \| stapedius \| "acoustic reflex")` | 33 / 33 | 0 |
| OpenAlex (`openalex_search.py`, `queries/st3g-wai.oql`, checked with `check_oql`) | `get works since 2000 with (("wideband acoustic immittance" OR "absorbance" OR "reflectance" OR "admittance" OR "immittance" OR "middle ear muscle reflex" OR "MEMR") AND ("vocalization" OR "vocalisation" OR "speaking" OR "humming" OR "phonation" OR "own voice" OR "self-generated" OR "singing") AND ("middle ear" OR "stapedius" OR "acoustic reflex")) in the title or abstract` | 18 / 18 | 0 vocalisation; 1 context (Ghaffari 2013) |
| PubMed connector | `("middle ear muscle"[Title/Abstract] OR "middle ear muscles"[Title/Abstract] OR "acoustic reflex"[Title/Abstract] OR stapedius[Title/Abstract]) AND (humming[Title/Abstract] OR singing[Title/Abstract] OR "self-generated"[Title/Abstract] OR admittance[Title/Abstract] OR immittance[Title/Abstract]) AND (vocalization OR phonation OR humming OR singing OR voice)` | 5 / 5 (4 with metadata) | 0 |
- Result files: `results/20261126-130607_st3g-scopus-wai.csv`, `results/20261126-130616_s2_st3g-wai-from2000.csv`, `results/20261126-130619_st3g-wai.csv`. Not merged into a pool (no new relevant records). Single AI screener; no 10 % exclusion audit sample written (budget; open for the lead).

## Papers for Zotero
| Paper | DOI / ID | Licence / copy | Local file |
|---|---|---|---|
| Rabinowitz 1977, "Acoustic-reflex effects on the input admittance and transfer characteristics of the human middle-ear." (MIT dissertation) | no DOI; hdl 1721.1/16406; OpenAlex W1588031634 | green, DSpace@MIT, submittedVersion, licence none | none (download returned HTML) |
| Lutman & Martin 1979, "Development of an electroacoustic analogue model of the middle ear and acoustic reflex", J Sound Vib | 10.1016/0022-460x(79)90578-9 | closed (not checked with oa_locations) | DOI only |
| Humes 1978, "The effects of middle ear muscle contraction on auditory and overload thresholds", Int J Audiol | 10.3109/00206097809101305 | not checked | DOI only |
| Bance, Makki, Garland 2013 (OpenAlex year 2012), "Effects of tensor tympani muscle contraction on the middle ear and markers of a contracted muscle", Laryngoscope | 10.1002/lary.23711 | closed | DOI only |
| Stenfelt 2013, "Bone Conduction and the Middle Ear" (Springer handbook chapter) | 10.1007/978-1-4614-6591-1_6 | closed (not checked with oa_locations) | DOI only |
| Ghaffari 2013, "Estimation of Stapedius-Muscle Activation using Ear Canal Absorbance Measurements" (DiVA, Linköping) | no DOI; urn:nbn:se:liu:diva-98992 | DiVA, licence not checked | none |
Round-1 items (Terband 2024, Morgan & Dirks 1975, etc.) are listed in `st3-stapedius.md`.

## For the owner to read
| Paper | Where | Value needed |
|---|---|---|
| Morgan & Dirks 1975, 10.1121/1.380464 (closed) | Methods (elicitor) and results figures | Attenuation (dB) vs frequency; was the contraction elicited by vocalisation, by an acoustic tone, or voluntarily? Checks the Reinfeldt lead "no effect ... reaching 40 dB below 2 kHz". (Unchanged from round 1, now the top item.) |
| Rabinowitz 1977, MIT thesis, http://hdl.handle.net/1721.1/16406 (free; automated download returned HTML) | Please save the PDF into `research/raw/rabinowitz1977/` | Reflex-induced change in middle-ear transfer (dB vs frequency) in humans, acoustic elicitor; upper-bound context for the shelf. |
| Bance et al. 2013, 10.1002/lary.23711 (closed) | Methods/results on adequate stimuli | Whether vocalisation contracts the tensor tympani, and the size of the middle-ear change (dB or admittance) it causes. |
