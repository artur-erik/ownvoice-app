# Plan: round 2 literature search (tasks 6 + 7), for owner approval

Skill: research-guide v0.9, mode B (full literature search). Status: **approved by the owner 2026-11-26** with: years 2000–2026 + snowball; 3 researcher subagents; Q6 animal data **excluded** (human only); figures read by Claude with `fig_points.py`, owner checks (a 4th subagent does the figure readings).

## Questions (neutral)
- **Q7:** What has been measured or built since 2000 (focus 2018–2026) to estimate or simulate how a talker hears their own voice, and what parameters does it give for a recording-to-own-voice transfer function?
- **Q6:** How much does the middle-ear muscle (stapedius) reflex attenuate sound reaching the cochlea during one's own vocalisation in humans, in dB vs frequency, and does it affect AC and BC alike?

## PICO
| | Q7 | Q6 |
|---|---|---|
| P | adult talkers/singers, normal hearing | humans only (owner decision) |
| I | own-voice transfer (AC, BC, occlusion), own-voice simulation filters | stapedius / middle-ear-muscle contraction during vocalisation |
| C | external recording; other filters | no contraction / contralateral reflex |
| O | dB vs frequency, filter parameters, perceptual match | attenuation in dB vs frequency, onset timing |

## Subtopics (one researcher subagent each)
1. Measured AC/BC transfer of one's own voice (incl. occlusion, ear-canal and skull measurements, hearing-aid own-voice studies with transfer data).
2. Perceptual own-voice simulation and filters (EQ/matching experiments, reverse correlation, ML voice transforms aimed at own-voice perception).
3. Stapedius / MEMR during vocalisation (Q6).

## Engines and queries (all logged; query files in `research/queries/`)
1. **Scopus** (`scopus_search.py`): the three queries in the brief (q1 done 2026-11-25; q2, q3 to run).
2. **Semantic Scholar** (`engine_search.py s2`): the same concepts in S2 Boolean syntax (picks up ICMPC, theses).
3. **OpenAlex** (`openalex_search.py`, OQL checked with `check_oql` first): same concepts, since 2000.
4. **PubMed** connector: subtopic 3 (MeSH "Reflex, Acoustic", "Stapedius", "Voice").
5. **arXiv** (`engine_search.py arxiv`): subtopic 2 (DSP/ML voice transforms).
6. **Opposite-direction queries:** Q7: recorded voice judged as natural as / preferred to filtered voice; Q6: no measurable middle-ear attenuation during vocalisation.
- Then snowballing (citing and cited) from the key papers: Pörschmann 2000, Reinfeldt 2010, Won 2014, Kimura 2018, Borg & Zakrisson 1975.

## Criteria
- Include: peer-reviewed articles, conference papers, theses; humans; data or models on own-voice transfer/perception (Q7) or middle-ear-muscle effect during vocalisation (Q6).
- Exclude: hearing-aid fitting without own-voice transfer data; voice disorders without perception of own voice; animal-only work (owner: excluded, also for Q6).
- Single AI screener → seeded 10 % audit sample of exclusions for the owner.

## Must-find papers (recall test; chosen before running, with origin)
| Paper | Origin |
|---|---|
| Pörschmann 2000, Acustica 86 (Scopus EID 2-s2.0-0041110551) | owner's brief |
| Reinfeldt et al. 2010, 10.1121/1.3458855 | owner's brief |
| Vurma 2014, 10.3109/14015439.2013.775334 | owner's brief |
| Won 2014 thesis (purl zg953cx6994) / Won, Berger & Slaney 2014 ICMPC | owner's brief; Kimura ref. [13] |
| Kimura & Yotsumoto 2018, 10.1371/journal.pone.0199443 | owner's brief |
| Borg & Zakrisson 1975, 10.3109/00016487509124694 | owner's brief |
| Morgan & Dirks 1975, JASA 57, 411–420 (DOI to resolve by `ref_check`) | Reinfeldt 2010 reference list |
| Stenfelt & Reinfeldt 2007, Int J Audiol 46, 595–608 (DOI to resolve) | Reinfeldt 2010 reference list |
| Shuster & Durrant 2003, 10.1016/S0021-9924(02)00132-6 | Kimura 2018 reference list |

Recall below 80 % per engine → revise the query (logged).

## Budget
3 researcher subagents (about 15 tool calls each), 1 report-writer subagent (reads notes only), 1 fresh verifier (mode E). At most one gap round.

## Output
1. `research/reports/own-voice round 2.md`: answers to Q6 and Q7, contradictions (e.g. BC peak 0.7–1.2 kHz vs 1.5–2 kHz), gaps.
2. **Verified parameter table for G(f)**: every value with quote + location + DOI, or marked figure reading / pending / inference.
3. Updated owner-reading list.

## Acceptance criteria (checked at the end)
1. Recall ≥ 80 % on the must-find set for Q7 and ≥ 2 of 3 for Q6 (Borg, Morgan & Dirks, plus any human dB measurement found).
2. Saturation: the last round adds < 20 % new relevant papers, or "literature thin" is reported.
3. Every row of the G(f) table has quote + location + DOI, or an explicit status (figure reading / pending / inference).
4. Q6 gives attenuation in dB vs frequency with conditions, or "not found (N searches, engines)".
5. Contradictions are listed with both sides' evidence.
6. Every search is in `search-log.md` with screening counts filled in.
7. Owner-reading list names paper + section/figure for every pending value.

## Open (owner to choose)
- **Years:** (a) 2000–2026 with snowballing to older key papers [recommended]; (b) all years.
- **Depth:** (a) as above, 3 subagents [recommended]; (b) lighter: lead agent only, no subagents (slower, less parallel).
- **Q6 animal data:** (a) background only, labelled [recommended]; (b) exclude.
