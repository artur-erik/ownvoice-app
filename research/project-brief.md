# Project brief: OwnVoice
Owner: Artur Erik · Updated: 2026-11-25
Source: owner's handoff brief of 2026-11-20 (`<owner's original brief (private)>`).

## Goal
A filter G(f) that turns a recording (air-conducted copy, taken in front of the mouth) into an estimate of the voice as the speaker hears it while talking. Output: verified parameter table for G(f), updated report, then a Python prototype.

Round-1 working model (**lead, not yet verified**): self-heard voice = AC path + BC path summed linearly at the cochlea. Proposed G(f) = undo mic chain → AC branch (high-shelf cut ~2 kHz, low-shelf for stapedius reflex, ~0.5 ms delay) in parallel with BC branch (resonant low-pass, fc 0.8–1.2 kHz, gain g_bc), summed. Personalisation: generic default + 2 sliders (BC amount, brightness); optional BC-sensor calibration later.

## Standard PICO
- **P:** adult talkers with normal hearing, own voice during speech/vocalisation.
- **I:** own-voice transfer (AC and BC paths to the cochlea; stapedius / middle-ear-muscle reflex during vocalisation), and filters that simulate it on a recording.
- **C:** recorded (external AC) voice; listeners' judgments of filtered vs unfiltered recordings.
- **O:** transfer functions or AC/BC level ratios in dB vs frequency (Hz); filter parameters (fc, gain dB, Q, delay ms); perceptual match ratings.

## Lenses for multi-lens scoping
1. Physical measurement (AC/BC transfer, occlusion, ear-canal and skull vibration).
2. Psychoacoustics (perceived own voice, matching experiments).
3. Signal processing / implementation (simulation filters, EQ models).
4. Physiology (stapedius / middle-ear-muscle reflex during vocalisation).
5. Applications (hearing aids, own-voice detection, voice training).

## Engines
1. Scopus via `scopus_search.py` (key set; off campus no abstracts → filled from OpenAlex).
2. OpenAlex (connector + `openalex_search.py`).
3. PubMed connector (audiology, physiology).
4. Crossref via `ref_check.py`.
5. Semantic Scholar and arXiv via `engine_search.py` (since skill v0.7; S2 also indexes ICMPC papers such as Won et al. 2014). CORE needs a free key (env `CORE_API_KEY`, not set yet). IEEE Xplore not set up. Consensus / FastTrack only as leads (re-find in an allowed engine).
6. Zotero via `zotero_push.py` (Web API key set), one collection per report.

## Field notes (topic facts; moved here from the research-guide skill on 2026-11-26)
- *Acta Acustica* (EDP, 2020–) is CC BY gold OA; *Acta Acustica united with Acustica* (Hirzel, ≤ 2019) is not. Check each paper with `oa_locations.py`.
- *Acustica* 2000 papers (e.g. Pörschmann 2000) have no DOI and are not in OpenAlex: use `scopus_record.py` with the Scopus EID.
- AI-use disclosure for *Acta Acustica* (EDP): at submission (check the journal's author page first).
- Semantic Scholar indexes ICMPC proceedings (Won et al.), which Scopus does not.
- Search strings that worked (2026-11-25): Scopus q1 (`research/queries/q1-own-voice-conduction.txt`); Semantic Scholar `("own voice" | "self-voice" | "one's own voice") + ("bone conduction" | "bone-conducted" | "occlusion effect")`; OQL `get works since 2018 with (("own voice" OR "self-voice") AND ("bone conduction" OR "occlusion effect")) in the title or abstract`.

## Open research tasks
Verify round-1 numbers against primary sources:
1. Pörschmann 2000, Acta Acustica 86(6) 1038–1045: AC vs BC dominance by frequency (claimed BC dominant 700–1200 Hz by 0–5 dB; ~20 dB BC drop above 1 kHz).
2. Reinfeldt et al. 2010, JASA 128(2) 751–762: BC/AC ratio per phoneme (claimed BC dominant 1–2 kHz, below AC under 500 Hz).
3. Vurma 2014, Logopedics Phoniatrics Vocology, DOI 10.3109/14015439.2013.775334: trapezoid filter parameters.
4. Won 2014 Stanford thesis (purl.stanford.edu/zg953cx6994): 8-band EQ curves, rank-2 model filters F1–F3.
5. Kimura & Yotsumoto 2018, PLoS ONE, DOI 10.1371/journal.pone.0199443: filter specs.
6. Stapedius reflex during vocalisation (Borg & Zakrisson 1975 and newer): attenuation in dB vs frequency.
7. Newer work (2018–2026) on own-voice simulation and perception that round 1 missed.

(Bibliographic details above are copied from the owner's brief; check each against its registry record before citing.)

Starting Scopus queries (owner's brief):
```
TITLE-ABS-KEY ( ( "own voice" OR "one's own voice" OR "self-voice" OR "self-perceived voice" ) AND ( "bone conduct*" OR "air conduct*" OR "transfer function" OR "occlusion effect" ) ) AND DOCTYPE ( ar OR cp OR re )
TITLE-ABS-KEY ( ( "own voice" OR "self-voice" OR "recorded voice" ) AND ( filter* OR equaliz* OR simulat* ) AND ( "bone conduct*" OR perceiv* ) )
TITLE-ABS-KEY ( ( stapedius OR "middle ear muscle*" OR "acoustic reflex" ) AND ( vocaliz* OR speech OR "own voice" ) )
```

## Owner preferences
- Engineer-level explanations; numbered formulas with substitution.
- Concise documents.
- Paywalled papers obtained via HAN/UT library are never processed by AI; the owner reads them and enters values.
