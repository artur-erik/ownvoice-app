# Search log: OwnVoice

Format: research-guide templates §3. `scopus_search.py` and `openalex_search.py` append their own entries; all other searches are added by hand.

## 2026-11-25 15:31 W. Europe Standard Time | Scopus | q1-own-voice-conduction

- **Query:** `TITLE-ABS-KEY ( ( "own voice" OR "one's own voice" OR "self-voice" OR "self-perceived voice" ) AND ( "bone conduct*" OR "air conduct*" OR "transfer function" OR "occlusion effect" ) ) AND DOCTYPE ( ar OR cp OR re )`
- **Engine:** Scopus Search API, view STANDARD (no abstracts: off campus, no VPN/token)
- **Hits:** 90 total, 90 retrieved
- **Abstracts:** 0 from Scopus, 59 from OpenAlex, 31 missing
- **Results file:** `results/20261125-153138_q1-own-voice-conduction.csv`
- **API quota left this week:** 19968
- **Screening:** _pending: kept ?, dropped ? (reasons)_
- **Mode / step:** setup test (brief §3). Checks: 71/90 records with DOI, 59/90 with abstract (all via OpenAlex). Of the brief's known papers, the query returned Pörschmann 2000 (no DOI in record), Reinfeldt 2010 (10.1121/1.3458855) and Vurma 2014 (10.3109/14015439.2013.775334); not returned: Kimura & Yotsumoto 2018, Won 2014 thesis (theses not in Scopus). Not a recall test: those papers were not fixed as a must-find set beforehand. Screening is done in the first mode B run.

## 2026-11-25 15:34 | OpenAlex | porschmann2000-title (mode A, task 1, step 1)
- **Query:** title search `"Influences of bone conduction and air conduction on the sound of one's own voice"`
- **Engine/tool:** OpenAlex connector search_works, search_in=title, rerank=false. OQL: `get works with (stemmed "Influences of bone conduction and air conduction on the sound of one's own voice") in the title`. Rerun: https://api.openalex.org/?oql=get%20works%20with%20(stemmed%20%22Influences%20of%20bone%20conduction%20and%20air%20conduction%20on%20the%20sound%20of%20one's%20own%20voice%22)%20in%20the%20title
- **Hits:** 0 reported, 0 retrieved. The paper is not in OpenAlex (known gap for Acustica 2000, see skill §2); the Scopus record exists (EID 2-s2.0-0041110551, no DOI, from q1).
- **Kept / dropped:** none.
- **Mode / step:** A, find primary source.

## 2026-11-25 15:34 | Web search (landing pages only, rule 1) | porschmann2000-copy (mode A, task 1, step 2)
- **Queries:** (1) `"Influences of bone conduction and air conduction on the sound of one's own voice" Pörschmann pdf`; (2) `Pörschmann "bone conduction and air conduction on the sound of one's own voice"` restricted to researchgate.net, ingentaconnect.com, th-koeln.de.
- **Engine/tool:** Claude Code WebSearch (standard). Used only to locate a free copy; the summary text it returned is not used as evidence.
- **Hits:** 10 + 10 links.
- **Kept:** https://www.researchgate.net/publication/257128919_Influences_of_bone_conduction_and_air_conduction_on_the_sound_of_one's_own_voice (title shows "(PDF)", so an author upload by rule 4; ResearchGate blocks scripts, owner to save PDF).
- **Dropped:** other results (citing papers, other topics). Secondary summaries of the paper's values in the search output are leads only, not cited.
- **Mode / step:** A, licence / free copy.

## 2026-11-25 16:15 | Crossref + OpenAlex (scripts) | reinfeldt2010-record (mode A, task 2)
- **Query:** DOI 10.1121/1.3458855 via `ref_check.py --doi` and `oa_locations.py`
- **Hits:** 1 record (Crossref); 1 OA location: DiVA Linköping, submittedVersion, other-oa (green)
- **Kept:** 10.1121/1.3458855; full text from https://liu.diva-portal.org/smash/get/diva2:345783/FULLTEXT01.pdf (post-print). Record page is behind a bot check (Anubis): not bypassed; the direct file link answered normally.
- **Raw response:** verification/reinfeldt2010-refcheck.md, raw/reinfeldt2010/oa_locations.txt
- **Mode / step:** A, find source + licence

## 2026-11-26 12:40 | Crossref + OpenAlex (scripts) + web (landing pages only) | vurma2014-copy (mode A, task 3)
- **Queries:** `ref_check.py --doi 10.3109/14015439.2013.775334`; `oa_locations.py` (same DOI); WebSearch `"The timbre of the voice as perceived by the singer him-/herself" Vurma pdf`; WebSearch `Vurma "timbre of the voice as perceived by the singer"` restricted to researchgate.net, eamt.ee, academia.edu, etis.ee
- **Hits:** 1 Crossref record (online 2013, print 2014; (a)(b) ok); OA status closed, no free copy in OpenAlex; web 10 + 9 links
- **Kept:** https://www.researchgate.net/publication/236062658_The_timbre_of_the_voice_as_perceived_by_the_singer_him-herself ("(PDF)": author upload, rule 4; ResearchGate blocks scripts → owner saves PDF)
- **Dropped:** Vurma 2007 dissertation (digar.ee; different work, older than the paper: possible background only), other Vurma papers, Monks 2007 thesis (lead for task 7, not used here). Search-tool summaries not used as evidence.
- **Screening:** kept 1, dropped rest (other works)
- **Mode / step:** A, licence / free copy

## 2026-11-26 12:45 | Stanford PURL (stable URL, thesis) | won2014-thesis (mode A, task 4)
- **Query:** record https://purl.stanford.edu/zg953cx6994.xml (MODS + rights); file https://stacks.stanford.edu/file/druid:zg953cx6994/SY_thesis_final-augmented.pdf
- **Hits:** 1 record; licence CC BY-NC 3.0, read access world; PDF 127 pages
- **Kept:** Won 2014 thesis (full text). Raw: raw/won2014/purl.xml
- **Screening:** kept 1
- **Mode / step:** A, source + licence

## 2026-11-26 12:42 | Crossref/OpenAlex (scripts) + PLOS JATS | kimura2018-source (mode A, task 5)
- **Query:** `ref_check.py` and `oa_locations.py` on 10.1371/journal.pone.0199443; JATS XML from journals.plos.org (manuscript file)
- **Hits:** 1 record; CC BY 4.0 gold (PLOS, Europe PMC)
- **Kept:** Kimura & Yotsumoto 2018 (full text). Raw: raw/kimura2018/
- **Screening:** kept 1
- **Mode / step:** A

## 2026-11-26 12:50 | OpenAlex connector + scripts + web (landing pages only) | borg1975 (mode A, task 6 part)
- **Query:** OQL `get works from 1975 with (stemmed "stapedius muscle") in the title where byline has Borg` (rerun https://api.openalex.org/?oql=get%20works%20from%201975%20with%20(stemmed%20%22stapedius%20muscle%22)%20in%20the%20title%20where%20byline%20has%20Borg); `ref_check.py`/`oa_locations.py` on 10.3109/00016487509124694; WebSearch `"The activity of the stapedius muscle in man during vocalization" Borg Zakrisson pdf`
- **Hits:** OpenAlex 2 reported, 2 retrieved; closed access, no free copy; web 10 links, no author copy
- **Kept:** 10.3109/00016487509124694 (abstract_only: measures stapedius EMG, not dB attenuation). **Dropped:** Zakrisson et al. 1975 (auditory fatigue, other question).
- **Screening:** kept 1 (abstract_only), dropped 1
- **Mode / step:** A; the dB-vs-frequency question goes to the mode B plan (round 2)

## 2026-11-26 12:55 W. Europe Standard Time | Scopus | st2-perception-r1

- **Query:** `TITLE-ABS-KEY ( ( "own voice" OR "self-voice" OR "recorded voice" ) AND ( filter* OR equaliz* OR simulat* ) AND ( "bone conduct*" OR perceiv* ) )`
- **Engine:** Scopus Search API, view STANDARD (no abstracts: off campus, no VPN/token)
- **Hits:** 30 total, 30 retrieved
- **Abstracts:** 0 from Scopus, 19 from OpenAlex, 11 missing
- **Results file:** `results/20261126-125545_st2-perception-r1.csv`
- **API quota left this week:** 19936
- **Screening:** _pending: kept ?, dropped ? (reasons)_

## 2026-11-26 12:55 W. Europe Standard Time | Scopus | st2-perception-r2

- **Query:** `TITLE-ABS-KEY ( ( "own voice" OR "one's own voice" OR "self-voice" OR "own-voice" ) AND ( "reverse correlation" OR "voice transformation" OR "recorded voice" OR "recording of" OR "voice recording" ) AND ( perceiv* OR perception OR "sounds like" OR recogni* OR natural* ) ) AND PUBYEAR > 2017`
- **Engine:** Scopus Search API, view STANDARD (no abstracts: off campus, no VPN/token)
- **Hits:** 20 total, 20 retrieved
- **Abstracts:** 0 from Scopus, 16 from OpenAlex, 4 missing
- **Results file:** `results/20261126-125556_st2-perception-r2.csv`
- **API quota left this week:** 19933
- **Screening:** _pending: kept ?, dropped ? (reasons)_

## 2026-11-26 12:56 W. Europe Standard Time | Scopus | st2-opposite

- **Query:** `TITLE-ABS-KEY ( ( "own voice" OR "self-voice" OR "one's own voice" ) AND ( "recorded voice" OR recording ) AND ( prefer* OR "more natural" OR "as natural" OR attractiv* OR "sounds better" ) )`
- **Engine:** Scopus Search API, view STANDARD (no abstracts: off campus, no VPN/token)
- **Hits:** 11 total, 11 retrieved
- **Abstracts:** 0 from Scopus, 7 from OpenAlex, 4 missing
- **Results file:** `results/20261126-125605_st2-opposite.csv`
- **API quota left this week:** 19932
- **Screening:** _pending: kept ?, dropped ? (reasons)_

## 2026-11-26 12:55 W. Europe Standard Time | Scopus | st3-scopus-a

- **Query:** `TITLE-ABS-KEY ( ( stapedius OR "middle ear muscle*" OR "acoustic reflex" ) AND ( vocaliz* OR vocalis* OR "own voice" OR phonation OR "self-vocali*" ) ) AND PUBYEAR > 1999`
- **Engine:** Scopus Search API, view STANDARD (no abstracts: off campus, no VPN/token)
- **Hits:** 43 total, 43 retrieved
- **Abstracts:** 0 from Scopus, 25 from OpenAlex, 18 missing
- **Results file:** `results/20261126-125552_st3-scopus-a.csv`
- **API quota left this week:** 19934
- **Screening:** _pending: kept ?, dropped ? (reasons)_

## 2026-11-26 12:56 | s2 | s2_st2-perception-r1-from2000
- **Query:** `("own voice" | "self-voice" | "one's own voice" | "recorded voice") + (filter* | equaliz* | simulat*) + ("bone conduction" | "bone-conducted" | perceived | perception)`
- **Rerun URL:** https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22own+voice%22+%7C+%22self-voice%22+%7C+%22one%27s+own+voice%22+%7C+%22recorded+voice%22%29+%2B+%28filter%2A+%7C+equaliz%2A+%7C+simulat%2A%29+%2B+%28%22bone+conduction%22+%7C+%22bone-conducted%22+%7C+perceived+%7C+perception%29&fields=title%2Cauthors%2Cyear%2Cvenue%2Cjournal%2CexternalIds%2Cabstract%2CcitationCount%2CpublicationTypes%2CopenAccessPdf&year=2000-
- **Engine/tool:** Semantic Scholar /paper/search/bulk (fixed order by paperId) via `engine_search.py`; from year 2000
- **Hits:** 76 reported, 76 retrieved
- **DOIs:** 44/76; **abstracts:** 33/76
- **Results file:** `results/20261126-125613_s2_st2-perception-r1-from2000.csv`
- **Screening:** _pending_

## 2026-11-26 12:56 | s2 | s2_st2-perception-r2-from2000
- **Query:** `("own voice" | "self-voice" | "one's own voice") + ("reverse correlation" | "voice transformation" | "self-perceived" | "how we hear ourselves" | "hear themselves")`
- **Rerun URL:** https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22own+voice%22+%7C+%22self-voice%22+%7C+%22one%27s+own+voice%22%29+%2B+%28%22reverse+correlation%22+%7C+%22voice+transformation%22+%7C+%22self-perceived%22+%7C+%22how+we+hear+ourselves%22+%7C+%22hear+themselves%22%29&fields=title%2Cauthors%2Cyear%2Cvenue%2Cjournal%2CexternalIds%2Cabstract%2CcitationCount%2CpublicationTypes%2CopenAccessPdf&year=2000-
- **Engine/tool:** Semantic Scholar /paper/search/bulk (fixed order by paperId) via `engine_search.py`; from year 2000
- **Hits:** 16 reported, 16 retrieved
- **DOIs:** 13/16; **abstracts:** 8/16
- **Results file:** `results/20261126-125614_s2_st2-perception-r2-from2000.csv`
- **Screening:** _pending_

## 2026-11-26 12:56 | arxiv | arxiv_st2-perception-r1
- **Query:** `(abs:"own voice" OR abs:"self-voice" OR abs:"one's own voice" OR abs:"recorded voice") AND (abs:filter OR abs:equalization OR abs:simulation OR abs:perceived OR abs:"bone conduction")`
- **Rerun URL:** https://export.arxiv.org/api/query?search_query=%28abs%3A%22own+voice%22+OR+abs%3A%22self-voice%22+OR+abs%3A%22one%27s+own+voice%22+OR+abs%3A%22recorded+voice%22%29+AND+%28abs%3Afilter+OR+abs%3Aequalization+OR+abs%3Asimulation+OR+abs%3Aperceived+OR+abs%3A%22bone+conduction%22%29&sortBy=submittedDate&sortOrder=ascending
- **Engine/tool:** arXiv API (sorted by submittedDate asc) via `engine_search.py`
- **Hits:** 23 reported, 23 retrieved
- **DOIs:** 23/23; **abstracts:** 23/23
- **Results file:** `results/20261126-125614_arxiv_st2-perception-r1.csv`
- **Screening:** _pending_

## 2026-11-26 12:56 W. Europe Standard Time | Scopus | st3-scopus-b

- **Query:** `TITLE-ABS-KEY ( ( stapedius OR "middle ear muscle*" OR "acoustic reflex" OR "tensor tympani" ) AND ( speech OR vocaliz* ) AND ( attenuat* OR "transmission" ) ) AND PUBYEAR > 1999`
- **Engine:** Scopus Search API, view STANDARD (no abstracts: off campus, no VPN/token)
- **Hits:** 30 total, 30 retrieved
- **Abstracts:** 0 from Scopus, 25 from OpenAlex, 5 missing
- **Results file:** `results/20261126-125610_st3-scopus-b.csv`
- **API quota left this week:** 19930
- **Screening:** _pending: kept ?, dropped ? (reasons)_

## 2026-11-26 12:56 | s2 | s2_st3-a-from2000
- **Query:** `(stapedius | "middle ear muscle" | "middle ear muscles" | "acoustic reflex" | "tensor tympani") + (vocalization | vocalisation | "own voice" | phonation | "self-vocalization")`
- **Rerun URL:** https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28stapedius+%7C+%22middle+ear+muscle%22+%7C+%22middle+ear+muscles%22+%7C+%22acoustic+reflex%22+%7C+%22tensor+tympani%22%29+%2B+%28vocalization+%7C+vocalisation+%7C+%22own+voice%22+%7C+phonation+%7C+%22self-vocalization%22%29&fields=title%2Cauthors%2Cyear%2Cvenue%2Cjournal%2CexternalIds%2Cabstract%2CcitationCount%2CpublicationTypes%2CopenAccessPdf&year=2000-
- **Engine/tool:** Semantic Scholar /paper/search/bulk (fixed order by paperId) via `engine_search.py`; from year 2000
- **Hits:** 38 reported, 38 retrieved
- **DOIs:** 28/38; **abstracts:** 11/38
- **Results file:** `results/20261126-125624_s2_st3-a-from2000.csv`
- **Screening:** _pending_

## 2026-11-26 12:56 | s2 | s2_st3-opp-from2000
- **Query:** `("middle ear muscle" | stapedius | "acoustic reflex") + (vocalization | speech | phonation) + ("no effect" | "no attenuation" | "not significant" | absent)`
- **Rerun URL:** https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22middle+ear+muscle%22+%7C+stapedius+%7C+%22acoustic+reflex%22%29+%2B+%28vocalization+%7C+speech+%7C+phonation%29+%2B+%28%22no+effect%22+%7C+%22no+attenuation%22+%7C+%22not+significant%22+%7C+absent%29&fields=title%2Cauthors%2Cyear%2Cvenue%2Cjournal%2CexternalIds%2Cabstract%2CcitationCount%2CpublicationTypes%2CopenAccessPdf&year=2000-
- **Engine/tool:** Semantic Scholar /paper/search/bulk (fixed order by paperId) via `engine_search.py`; from year 2000
- **Hits:** 179 reported, 179 retrieved
- **DOIs:** 138/179; **abstracts:** 91/179
- **Results file:** `results/20261126-125625_s2_st3-opp-from2000.csv`
- **Screening:** _pending_

## 2026-11-26 12:56 | OpenAlex | st2-perception-r1
- **Query:** `get works since 2000 with (("own voice" OR "self-voice" OR "one's own voice" OR "recorded voice") AND ("bone conduction" OR "self-perceived" OR "filter" OR "equalizer" OR "reverse correlation")) in the title or abstract`
- **Rerun URL:** https://api.openalex.org/?oql=get%20works%20since%202000%20with%20((%22own%20voice%22%20OR%20%22self-voice%22%20OR%20%22one's%20own%20voice%22%20OR%20%22recorded%20voice%22)%20AND%20(%22bone%20conduction%22%20OR%20%22self-perceived%22%20OR%20%22filter%22%20OR%20%22equalizer%22%20OR%20%22reverse%20correlation%22))%20in%20the%20title%20or%20abstract
- **Engine/tool:** OpenAlex API via `openalex_search.py` (OQL, default sort, no rerank)
- **Hits:** 4038 reported, 500 retrieved
- **Abstracts:** 367/500
- **Results file:** `results/20261126-125631_st2-perception-r1.csv`
- **Screening:** _pending_

## 2026-11-26 12:56 W. Europe Standard Time | Scopus | st1-r1-transfer

- **Query:** `TITLE-ABS-KEY ( ( "own voice" OR "one's own voice" OR "self-voice" OR "own speech" OR "self-generated speech" OR "autophon*" ) AND ( "bone conduct*" OR "air conduct*" OR "body conduct*" OR "occlusion effect" OR "ear canal" ) AND ( "transfer function*" OR transmission OR "sound pressure" OR vibration* OR measur* ) ) AND PUBYEAR > 1999 AND DOCTYPE ( ar OR cp OR re )`
- **Engine:** Scopus Search API, view STANDARD (no abstracts: off campus, no VPN/token)
- **Hits:** 83 total, 83 retrieved
- **Abstracts:** 0 from Scopus, 54 from OpenAlex, 29 missing
- **Results file:** `results/20261126-125612_st1-r1-transfer.csv`
- **API quota left this week:** 19926
- **Screening:** _pending: kept ?, dropped ? (reasons)_

## 2026-11-26 12:56 W. Europe Standard Time | Scopus | st1-r2-occlusion

- **Query:** `TITLE-ABS-KEY ( "occlusion effect" AND ( vocaliz* OR vocalis* OR humming OR phonat* OR "own voice" OR "self-generated" OR "speaking" ) ) AND PUBYEAR > 1999 AND DOCTYPE ( ar OR cp OR re )`
- **Engine:** Scopus Search API, view STANDARD (no abstracts: off campus, no VPN/token)
- **Hits:** 51 total, 51 retrieved
- **Abstracts:** 0 from Scopus, 35 from OpenAlex, 16 missing
- **Results file:** `results/20261126-125644_st1-r2-occlusion.csv`
- **API quota left this week:** 19923
- **Screening:** _pending: kept ?, dropped ? (reasons)_

## 2026-11-26 12:57 W. Europe Standard Time | Scopus | st1-opp-negligible

- **Query:** `TITLE-ABS-KEY ( ( "own voice" OR "one's own voice" OR "self-voice" OR "own speech" ) AND ( "bone conduct*" ) AND ( negligible OR insignificant OR "minor contribution" OR "small contribution" OR "air conduction dominat*" OR "no significant" ) )`
- **Engine:** Scopus Search API, view STANDARD (no abstracts: off campus, no VPN/token)
- **Hits:** 1 total, 1 retrieved
- **Abstracts:** 0 from Scopus, 0 from OpenAlex, 1 missing
- **Results file:** `results/20261126-125704_st1-opp-negligible.csv`
- **API quota left this week:** 19922
- **Screening:** _pending: kept ?, dropped ? (reasons)_

## 2026-11-26 12:57 | OpenAlex | st3-a
- **Query:** `get works since 2000 with (("stapedius" OR "middle ear muscle" OR "middle ear muscles" OR "acoustic reflex" OR "tensor tympani") AND ("vocalization" OR "vocalisation" OR "own voice" OR "phonation" OR "speaking")) in the title or abstract`
- **Rerun URL:** https://api.openalex.org/?oql=get%20works%20since%202000%20with%20((%22stapedius%22%20OR%20%22middle%20ear%20muscle%22%20OR%20%22middle%20ear%20muscles%22%20OR%20%22acoustic%20reflex%22%20OR%20%22tensor%20tympani%22)%20AND%20(%22vocalization%22%20OR%20%22vocalisation%22%20OR%20%22own%20voice%22%20OR%20%22phonation%22%20OR%20%22speaking%22))%20in%20the%20title%20or%20abstract
- **Engine/tool:** OpenAlex API via `openalex_search.py` (OQL, default sort, no rerank)
- **Hits:** 38 reported, 38 retrieved
- **Abstracts:** 32/38
- **Results file:** `results/20261126-125718_st3-a.csv`
- **Screening:** _pending_

## 2026-11-26 12:57 | s2 | s2_st1-r1-transfer-from2000
- **Query:** `("own voice" | "self-voice" | "one's own voice" | "own speech" | "self-generated speech") + ("bone conduction" | "bone-conducted" | "air conduction" | "occlusion effect" | "ear canal") + ("transfer function*" | transmission | measurement* | "sound pressure")`
- **Rerun URL:** https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22own+voice%22+%7C+%22self-voice%22+%7C+%22one%27s+own+voice%22+%7C+%22own+speech%22+%7C+%22self-generated+speech%22%29+%2B+%28%22bone+conduction%22+%7C+%22bone-conducted%22+%7C+%22air+conduction%22+%7C+%22occlusion+effect%22+%7C+%22ear+canal%22%29+%2B+%28%22transfer+function%2A%22+%7C+transmission+%7C+measurement%2A+%7C+%22sound+pressure%22%29&fields=title%2Cauthors%2Cyear%2Cvenue%2Cjournal%2CexternalIds%2Cabstract%2CcitationCount%2CpublicationTypes%2CopenAccessPdf&year=2000-
- **Engine/tool:** Semantic Scholar /paper/search/bulk (fixed order by paperId) via `engine_search.py`; from year 2000
- **Hits:** 60 reported, 60 retrieved
- **DOIs:** 42/60; **abstracts:** 23/60
- **Results file:** `results/20261126-125728_s2_st1-r1-transfer-from2000.csv`
- **Screening:** _pending_

## 2026-11-26 12:57 | OpenAlex | st1-r1-transfer
- **Query:** `get works since 2000 with (("own voice" OR "self-voice" OR "one's own voice" OR "own speech" OR "self-generated speech") AND ("bone conduction" OR "bone-conducted" OR "air conduction" OR "occlusion effect" OR "ear canal")) in the title or abstract`
- **Rerun URL:** https://api.openalex.org/?oql=get%20works%20since%202000%20with%20((%22own%20voice%22%20OR%20%22self-voice%22%20OR%20%22one's%20own%20voice%22%20OR%20%22own%20speech%22%20OR%20%22self-generated%20speech%22)%20AND%20(%22bone%20conduction%22%20OR%20%22bone-conducted%22%20OR%20%22air%20conduction%22%20OR%20%22occlusion%20effect%22%20OR%20%22ear%20canal%22))%20in%20the%20title%20or%20abstract
- **Engine/tool:** OpenAlex API via `openalex_search.py` (OQL, default sort, no rerank)
- **Hits:** 211 reported, 211 retrieved
- **Abstracts:** 194/211
- **Results file:** `results/20261126-125736_st1-r1-transfer.csv`
- **Screening:** _pending_

## 2026-11-26 12:57 | s2 | s2_st1-r2-occlusion-from2000
- **Query:** `"occlusion effect" + (vocalization | vocalisation | humming | phonation | "own voice" | speaking)`
- **Rerun URL:** https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%22occlusion+effect%22+%2B+%28vocalization+%7C+vocalisation+%7C+humming+%7C+phonation+%7C+%22own+voice%22+%7C+speaking%29&fields=title%2Cauthors%2Cyear%2Cvenue%2Cjournal%2CexternalIds%2Cabstract%2CcitationCount%2CpublicationTypes%2CopenAccessPdf&year=2000-
- **Engine/tool:** Semantic Scholar /paper/search/bulk (fixed order by paperId) via `engine_search.py`; from year 2000
- **Hits:** 75 reported, 75 retrieved
- **DOIs:** 58/75; **abstracts:** 20/75
- **Results file:** `results/20261126-125747_s2_st1-r2-occlusion-from2000.csv`
- **Screening:** _pending_

## 2026-11-26 12:57 | OpenAlex | st1-r2-occlusion
- **Query:** `get works since 2000 with ("occlusion effect" AND ("vocalization" OR "vocalisation" OR "humming" OR "phonation" OR "speaking" OR "own voice")) in the title or abstract`
- **Rerun URL:** https://api.openalex.org/?oql=get%20works%20since%202000%20with%20(%22occlusion%20effect%22%20AND%20(%22vocalization%22%20OR%20%22vocalisation%22%20OR%20%22humming%22%20OR%20%22phonation%22%20OR%20%22speaking%22%20OR%20%22own%20voice%22))%20in%20the%20title%20or%20abstract
- **Engine/tool:** OpenAlex API via `openalex_search.py` (OQL, default sort, no rerank)
- **Hits:** 82 reported, 82 retrieved
- **Abstracts:** 78/82
- **Results file:** `results/20261126-125750_st1-r2-occlusion.csv`
- **Screening:** _pending_

## 2026-11-26 12:57 W. Europe Standard Time | Scopus | st3-scopus-allyears

- **Query:** `TITLE-ABS-KEY ( ( stapedius OR "middle ear muscle*" OR "acoustic reflex" OR "tensor tympani" ) AND ( vocaliz* OR vocalis* OR "own voice" OR phonation OR speaking ) )`
- **Engine:** Scopus Search API, view STANDARD (no abstracts: off campus, no VPN/token)
- **Hits:** 83 total, 83 retrieved
- **Abstracts:** 0 from Scopus, 47 from OpenAlex, 36 missing
- **Results file:** `results/20261126-125719_st3-scopus-allyears.csv`
- **API quota left this week:** 19918
- **Screening:** _pending: kept ?, dropped ? (reasons)_

## 2026-11-26 12:57 | s2 | s2_st3-b
- **Query:** `(stapedius | "middle ear muscle" | "middle ear muscles" | "middle-ear muscle" | "acoustic reflex" | "tensor tympani") + (speaking | "speech production" | "self-generated" | "self-produced" | singing)`
- **Rerun URL:** https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28stapedius+%7C+%22middle+ear+muscle%22+%7C+%22middle+ear+muscles%22+%7C+%22middle-ear+muscle%22+%7C+%22acoustic+reflex%22+%7C+%22tensor+tympani%22%29+%2B+%28speaking+%7C+%22speech+production%22+%7C+%22self-generated%22+%7C+%22self-produced%22+%7C+singing%29&fields=title%2Cauthors%2Cyear%2Cvenue%2Cjournal%2CexternalIds%2Cabstract%2CcitationCount%2CpublicationTypes%2CopenAccessPdf
- **Engine/tool:** Semantic Scholar /paper/search/bulk (fixed order by paperId) via `engine_search.py`
- **Hits:** 40 reported, 40 retrieved
- **DOIs:** 33/40; **abstracts:** 12/40
- **Results file:** `results/20261126-125754_s2_st3-b.csv`
- **Screening:** _pending_

## 2026-11-26 12:58 W. Europe Standard Time | Scopus | st1-r3-bc-occlusion

- **Query:** `TITLE-ABS-KEY ( "occlusion effect" AND ( "bone conduct*" OR "bone-conduct*" ) AND ( model* OR measur* OR "transfer function*" ) ) AND PUBYEAR > 1999 AND DOCTYPE ( ar OR cp OR re )`
- **Engine:** Scopus Search API, view STANDARD (no abstracts: off campus, no VPN/token)
- **Hits:** 47 total, 47 retrieved
- **Abstracts:** 0 from Scopus, 39 from OpenAlex, 8 missing
- **Results file:** `results/20261126-125834_st1-r3-bc-occlusion.csv`
- **API quota left this week:** 19916
- **Screening:** _pending: kept ?, dropped ? (reasons)_

## 2026-11-26 13:00 | OpenAlex | st2-perception-r2
- **Query:** `get works since 2000 with (("own voice" OR "self-voice" OR "one's own voice" OR "recorded voice") AND ("bone conduction" OR "bone-conducted" OR "equalizer" OR "equalization" OR "reverse correlation" OR "self-perceived voice" OR "timbre")) in the title or abstract`
- **Rerun URL:** https://api.openalex.org/?oql=get%20works%20since%202000%20with%20((%22own%20voice%22%20OR%20%22self-voice%22%20OR%20%22one's%20own%20voice%22%20OR%20%22recorded%20voice%22)%20AND%20(%22bone%20conduction%22%20OR%20%22bone-conducted%22%20OR%20%22equalizer%22%20OR%20%22equalization%22%20OR%20%22reverse%20correlation%22%20OR%20%22self-perceived%20voice%22%20OR%20%22timbre%22))%20in%20the%20title%20or%20abstract
- **Engine/tool:** OpenAlex API via `openalex_search.py` (OQL, default sort, no rerank)
- **Hits:** 506 reported, 500 retrieved
- **Abstracts:** 425/500
- **Results file:** `results/20261126-130022_st2-perception-r2.csv`
- **Screening:** _pending_

## 2026-11-26 13:06 W. Europe Standard Time | Scopus | st3g-scopus-wai

- **Query:** `TITLE-ABS-KEY ( ( "wideband acoustic immittance" OR absorbance OR reflectance OR "middle ear impedance" OR "acoustic impedance" OR admittance OR immittance OR "middle ear muscle reflex" OR memr ) AND ( vocaliz* OR vocalis* OR speaking OR humming OR phonation OR "own voice" OR "self-generated" OR "self-produced" OR singing ) AND ( "middle ear" OR stapedius OR "acoustic reflex" OR "tensor tympani" ) ) AND PUBYEAR > 1999`
- **Engine:** Scopus Search API, view STANDARD (no abstracts: off campus, no VPN/token)
- **Hits:** 13 total, 13 retrieved
- **Abstracts:** 0 from Scopus, 6 from OpenAlex, 7 missing
- **Results file:** `results/20261126-130607_st3g-scopus-wai.csv`
- **API quota left this week:** 19915
- **Screening:** _pending: kept ?, dropped ? (reasons)_

## 2026-11-26 13:06 | s2 | s2_st3g-wai-from2000
- **Query:** `("wideband acoustic immittance" | absorbance | reflectance | "middle ear impedance" | admittance | immittance | "middle ear muscle reflex" | MEMR) + (vocalization | vocalisation | speaking | humming | phonation | "own voice" | "self-generated" | singing) + ("middle ear" | stapedius | "acoustic reflex")`
- **Rerun URL:** https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22wideband+acoustic+immittance%22+%7C+absorbance+%7C+reflectance+%7C+%22middle+ear+impedance%22+%7C+admittance+%7C+immittance+%7C+%22middle+ear+muscle+reflex%22+%7C+MEMR%29+%2B+%28vocalization+%7C+vocalisation+%7C+speaking+%7C+humming+%7C+phonation+%7C+%22own+voice%22+%7C+%22self-generated%22+%7C+singing%29+%2B+%28%22middle+ear%22+%7C+stapedius+%7C+%22acoustic+reflex%22%29&fields=title%2Cauthors%2Cyear%2Cvenue%2Cjournal%2CexternalIds%2Cabstract%2CcitationCount%2CpublicationTypes%2CopenAccessPdf&year=2000-
- **Engine/tool:** Semantic Scholar /paper/search/bulk (fixed order by paperId) via `engine_search.py`; from year 2000
- **Hits:** 33 reported, 33 retrieved
- **DOIs:** 22/33; **abstracts:** 12/33
- **Results file:** `results/20261126-130616_s2_st3g-wai-from2000.csv`
- **Screening:** _pending_

## 2026-11-26 13:06 | OpenAlex | st3g-wai
- **Query:** `get works since 2000 with (("wideband acoustic immittance" OR "absorbance" OR "reflectance" OR "admittance" OR "immittance" OR "middle ear muscle reflex" OR "MEMR") AND ("vocalization" OR "vocalisation" OR "speaking" OR "humming" OR "phonation" OR "own voice" OR "self-generated" OR "singing") AND ("middle ear" OR "stapedius" OR "acoustic reflex")) in the title or abstract`
- **Rerun URL:** https://api.openalex.org/?oql=get%20works%20since%202000%20with%20((%22wideband%20acoustic%20immittance%22%20OR%20%22absorbance%22%20OR%20%22reflectance%22%20OR%20%22admittance%22%20OR%20%22immittance%22%20OR%20%22middle%20ear%20muscle%20reflex%22%20OR%20%22MEMR%22)%20AND%20(%22vocalization%22%20OR%20%22vocalisation%22%20OR%20%22speaking%22%20OR%20%22humming%22%20OR%20%22phonation%22%20OR%20%22own%20voice%22%20OR%20%22self-generated%22%20OR%20%22singing%22)%20AND%20(%22middle%20ear%22%20OR%20%22stapedius%22%20OR%20%22acoustic%20reflex%22))%20in%20the%20title%20or%20abstract
- **Engine/tool:** OpenAlex API via `openalex_search.py` (OQL, default sort, no rerank)
- **Hits:** 18 reported, 18 retrieved
- **Abstracts:** 17/18
- **Results file:** `results/20261126-130619_st3g-wai.csv`
- **Screening:** _pending_


# Round 2 (2026-11-26): connector and manual searches by subagents
Merged by the lead from `logs/round2-*.md` (kept there as originals). Script runs of round 2 logged themselves above.

## From logs/round2-st1.md

# Search log: round 2, subtopic 1 (measured AC/BC transfer of one's own voice)

Researcher subagent, research-guide v0.9, mode B, 2026-11-26. The scripts (`scopus_search.py`, `engine_search.py`, `openalex_search.py`) wrote their own entries to `research/search-log.md`; their screening counts are filled in below (the subagent does not edit `search-log.md` by hand). Connector, curl and download steps are logged here only.
Screening: single AI screener, title/abstract stage, rerunnable `screening/st1_screen.py` → `results/st1-pool-r3-screened.csv`; seeded (20261126) 10 % audit sample of exclusions → `screening/st1-audit-sample-10pct.csv` (31 records, for the owner).

### 2026-11-26 12:55 | Script searches: screening counts (entries in search-log.md)
- **Scopus q1** (2026-11-25, 90/90), **st1-r1-transfer** (83/83), **st1-r2-occlusion** (51/51), **st1-r3-bc-occlusion** (47/47), **st1-opp-negligible** (1/1); **S2** st1-r1-transfer (60/60), st1-r2-occlusion (75/75); **OpenAlex** st1-r1-transfer (211/211), st1-r2-occlusion (82/82). Exact queries: `queries/st1-*.txt|.s2.txt|.oql`, and the notes file § Searches run.
- **Merged pool:** `results/st1-pool-r3.csv`, 354 unique (merge_pool.py: r1 286, r2 312, r3 354).
- **Screening:** kept 41 records (≈ 36 unique works after versions are merged), excluded 313 (reason: not own-voice AC/BC transfer data: hearing-aid fitting/vents, OE-cancellation DSP, BC stimulation only, clinical, psychology, other).
- **Recall (estimate (script), must-find/st1-transfer.recall.txt):** Scopus r1 2/3, r2 1/3, r3 1/3; S2 r1 1/3, r2 1/3; OpenAlex r1 1/3, r2 1/3; combined pool 3/3 = 100 %. S2/OpenAlex below 80 % per engine; not revised (budget). Pörschmann 2000 is not in OpenAlex.
- **Opposite-direction query:** 1 hit, "OWN-VOICE PITCH PERCEPTION ISN'T JUST ABOUT BONE CONDUCTION" (Canadian Acoustics 2025): kept as a lead for subtopic 2, not a transfer study.

### 2026-11-26 12:54 | OpenAlex connector check_oql | st1-r1-transfer.oql, st1-r2-occlusion.oql
- **Query:** the two OQL strings in `queries/st1-r1-transfer.oql` and `queries/st1-r2-occlusion.oql`.
- **Hits:** none (syntax check only); both valid.
- **Screening:** n/a.

### 2026-11-26 12:57 | Crossref (curl, query.bibliographic) | must-find DOIs
- **Queries:** `https://api.crossref.org/works?query.bibliographic=Stenfelt+Reinfeldt+2007+occlusion+effect+bone-conducted+International+Journal+of+Audiology&rows=3`; `…query.bibliographic=Morgan+Dirks+1975+Journal+Acoustical+Society+America+57+411&rows=3`.
- **Hits:** 3 + 3 retrieved. Raw: `raw/st1/crossref_stenfelt2007.json`, `raw/st1/crossref_morgan1975.json`.
- **Kept:** 10.1080/14992020701545880 ("A model of the occlusion effect with bone-conducted stimulation", Int J Audiol 46, 595–608); 10.1121/1.380464 (Morgan 1975, JASA). Confirmed with `ref_check.py` (`raw/st1/refcheck_mustfind.md`): (a)(b) ok, no retraction flagged. Morgan & Dirks belongs to subtopic 3 (handed on).
- **Dropped:** 4 other Crossref matches (other works).

### 2026-11-26 12:59 | OpenAlex connector list_citations | snowball citing Reinfeldt 2010
- **Query:** `get works citing (W2038323875), newest first`, pages 1–2. Rerun: https://api.openalex.org/?oql=get%20works%20citing%20(W2038323875)%2C%20newest%20first
- **Hits:** 98 reported, 98 retrieved.
- **Kept (new, not in pool):** 8. Toya et al. 2020 (10.1044/2020_jslhr-20-00097); Toya et al. 2019 SPECOM (10.1007/978-3-030-26061-3_50); Baraduc & Vilain 2022 JEP (10.21437/jep.2022-104); Vancheri et al. 2024 ISSP (HAL hal-04801044) and 2024 HAL (hal-04623070); Richard et al. 2024 (10.1016/j.apacoust.2024.110293); Rahman & Shimamura 2019 (10.1250/ast.40.293); Stenfelt 2011 (10.1159/000323574). Already in pool: Ohlenbusch 2024, Blau-related, Orepić 2023, etc.
- **Dropped:** about 70 (self-voice psychology, BC devices/crosstalk, unrelated magazine items); some perception papers handed on to subtopic 2 (Ohlenbusch 2026 10.1051/aacus/2026021, SELFIX 2026 10.21437/interspeech.2026-1395, Súsonnudóttir 2026 10.1177/23312165261435260, Hengen 2025 10.1177/23312165251322064).
- **Share new relevant:** 8 / ≈ 44 ≈ 18 % (< 20 %; count by Claude, inference).

### 2026-11-26 12:59 and 13:00 | Semantic Scholar graph API (curl) | snowball citing Pörschmann 2000
- **Query:** `https://api.semanticscholar.org/graph/v1/paper/search/match?query=Influences of bone conduction and air conduction on the sound of one's own voice`, then `/paper/<id>/citations`.
- **Hits:** HTTP 429 (Too Many Requests) at first try and again after a 20 s wait. **UNVERIFIABLE.** Raw: `raw/st1/s2_porschmann_match.json`.
- **Screening:** none.

### 2026-11-26 13:00 | Scopus (scopus_search.py) | snowball citing Pörschmann 2000, other engine
- **Query:** `REFEID ( 2-s2.0-0041110551 )` (`queries/st1-snow-porschmann-citing.txt`).
- **Hits:** HTTP 400 "Use of certain field restrictions in the search query is not allowed for this requestor" (off campus, no institutional token). **UNVERIFIABLE.** Rerun on campus or with eduVPN.
- **Screening:** none.

### 2026-11-26 13:00 | Licence checks (oa_locations.py) and full-text downloads
- **oa_locations.py:** 10.1051/aacus/2024032 (diamond, CC BY; arXiv 2310.06554 CC BY); 10.1051/aacus/2025055 (diamond, CC BY; Zenodo 20070938 CC BY; RWTH copy); 10.1121/1.5068103 (closed); 10.1250/ast.18.67 (bronze, J-STAGE PDF); 10.1121/1.1906501 (closed); 10.1080/14992020701545880 (closed); 10.1044/2020_jslhr-20-00097 (hybrid, CC BY-ND, no PDF link); 10.1250/ast.40.293 (diamond, J-STAGE PDF).
- **Downloads:** EDP PDF links for both Acta Acustica papers → JS/ad-block check page (not bypassed). ASHA PDF (Toya 2020) → Cloudflare "Just a moment" (not bypassed; owner to save). HAL file link `…/file/ISSP24---v2.pdf` → Anubis bot check; documented direct link `https://hal.science/hal-04801044/document` tried once → PDF.
- **Saved:** `raw/ohlenbusch2024/ohlenbusch2024_arxiv2310.06554.pdf` (arXiv preprint, CC BY); `raw/blau2025/blau2025_zenodo.pdf` (Zenodo API file, CC BY 4.0; copy shows the published layout "Acta Acustica 2025, 9, 73", OpenAlex labels the Zenodo location submittedVersion: both recorded); `raw/vancheri2024/vancheri2024_issp.pdf` (HAL v1 deposit, no licence stated: free copy of the same paper). Text: `*_flow.txt` via `pdf_pages.py --text`.
- **Not fetched (budget):** Nakayama 1997 and Rahman 2019 J-STAGE PDFs; Canadian Acoustics 1998; ICMC 2005; Reinfeldt 2009 thesis; Stenfelt 2011 DiVA.

## From logs/round2-st2.md

# Search log, round 2 subtopic 2 (perceptual own-voice simulation), researcher subagent, 2026-11-26
Script runs (scopus_search.py, engine_search.py, openalex_search.py) logged themselves in search-log.md; their screening counts are given here (single AI screener, decisions in `screening/scripts/st2_screen.py` → `screening/st2-pool-screened.csv`; 10 % audit sample `screening/st2-audit-sample-10pct.csv`). Pool `screening/st2-pool.csv`: 626 unique records, 31 kept, 595 dropped (595 = title_only or title_abstract: no own-voice + simulation/perception content; mostly "student/employee voice", voice disorders, hearables own-voice pickup).

Screening counts per script run (kept = in the 31 included): Scopus r1 30 hits → 22 kept-candidates incl. 3/4 must-find; Scopus r2 20 → Toyomura 2026 new; Scopus opposite 11 → 3 kept (Hughes 2013, Peng 2019, Rosi); S2 r1 76 → 4/4 must-find; S2 r2 16 → 0 new beyond r1; arXiv 23 → 0 kept; OpenAlex r1 4038/500 CAPPED → Suzuki 2026, SELFIX, Orepić items; OpenAlex r2 506/500 CAPPED → 2 new (Orepić & Pinheiro 2026 review; 2014 headphone EQ paper).

### 2026-11-26 12:55 | OpenAlex connector | st2 OQL check
- **Query:** `get works since 2000 with (("own voice" OR "self-voice" OR "one's own voice" OR "recorded voice") AND ("bone conduction" OR "self-perceived" OR "filter" OR "equalizer" OR "reverse correlation")) in the title or abstract`
- **Engine/tool:** OpenAlex check_oql (free)
- **Filters:** since 2000
- **Hits:** n/a (validity check: valid)
- **Kept:** –  **Dropped:** –
- **Mode / step:** B round 2, subtopic 2

### 2026-11-26 13:00 | OpenAlex connector | st2 snowball citing Kimura 2018
- **Query:** `get works citing (W2810109073), newest first` — https://api.openalex.org/?oql=get%20works%20citing%20(W2810109073)%2C%20newest%20first
- **Engine/tool:** OpenAlex list_citations, direction=citing, sort=publication_date
- **Filters:** none, limit 50
- **Hits:** 32 reported, 32 retrieved
- **Kept:** 10.21437/interspeech.2026-1395 (SELFIX, already in pool); 10.21437/interspeech.2026-973 (Fukuda & Takamichi, new); 10.1016/j.specom.2025.103335 (Yanagida, new); 10.1250/ast.42.218 (Morii & Sato, new); 10.1177/17456916261422585 (Orepić & Pinheiro review); 10.1098/rsos.221561; 10.1098/rsos.241081; 10.5075/epfl-thesis-8468; 10.2139/ssrn.6410686; 10.1111/ajpy.12235
- **Dropped:** 22 (self-voice in HCI/emotion/hallucination, neural, uncanny valley, unrelated)
- **Mode / step:** B round 2, snowball

### 2026-11-26 13:00 | OpenAlex connector | st2 snowball citing Vurma 2014
- **Query:** `get works citing (W2051791320), newest first` — https://api.openalex.org/?oql=get%20works%20citing%20(W2051791320)%2C%20newest%20first
- **Engine/tool:** OpenAlex list_citations, direction=citing
- **Hits:** 14 reported, 14 retrieved
- **Kept:** SELFIX, Orepić & Pinheiro 2026, Orepić 2023, Morii & Sato 2021, Orepić 2020 thesis, Kimura 2018 (all already kept)
- **Dropped:** 8 (singing pedagogy, pitch perception of singers, neural, Tomatis, unrelated)
- **Mode / step:** B round 2, snowball

### 2026-11-26 13:00 | OpenAlex connector | Saleeby 1976 lookup
- **Query:** `Saleeby own voice recorded perceived` (keyword), to_year 1980 — https://api.openalex.org/?oql=get%20works%20before%201981%20about%20(Saleeby%20own%20voice%20recorded%20perceived)
- **Hits:** 0 reported, 0 retrieved
- **Kept:** –  **Dropped:** –  → status not in registry (check by hand)
- **Mode / step:** B round 2, lead check

### 2026-11-26 13:01 | Crossref REST | Saleeby 1976 lookup
- **Query:** `https://api.crossref.org/works?query.author=Saleeby&filter=until-pub-date:1980&rows=10`
- **Hits:** 77 reported, 10 retrieved
- **Kept:** 0  **Dropped:** 10 (medicine/geology 1905–1978, none on voice)
- **Mode / step:** B round 2, lead check

### 2026-11-26 12:58–13:02 | oa_locations.py | licence checks
- DOIs: 10.21437/interspeech.2026-1395 (bronze, free publisher PDF), 10.31234/osf.io/3xkb2_v1 (CC BY), 10.1098/rsos.221561 (CC BY), 10.21437/interspeech.2021-473 (closed), 10.1098/rsos.241081 (CC BY), 10.1109/gcce62371.2024.10760786 (closed), 10.1121/10.0041337 (closed), 10.1250/ast.42.218 (diamond, free PDF), 10.1016/j.specom.2025.103335 (CC BY-NC-ND), 10.21437/interspeech.2026-973 (bronze, free PDF)
- Downloads (curl, direct publisher/repository links): SELFIX, Suzuki, Fukuda, Morii PDFs; Orepić 2023 and Neamaalkassis 2025 Europe PMC fullTextXML (RSOS/PMC PDF links returned HTML, not used).

## From logs/round2-st3.md

# Round 2, subtopic 3 (stapedius / MEMR during vocalisation, humans only): connector and manual searches
Researcher subagent, research-guide skill v0.9, 2026-11-26. Script runs (Scopus, S2, OpenAlex) log themselves in `search-log.md`; their screening is summarised at the end of this file.

### 2026-11-26 12:55 | OpenAlex connector resolve_references | st3-mf-resolve
- **Query:** free-text reference "Morgan DE, Dirks DD (1975) Influence of middle-ear muscle contraction on pure-tone suprathreshold loudness judgments. J Acoust Soc Am 57, 411-420"
- **Hits:** 1 reported / 1 retrieved: W2042271344, DOI 10.1121/1.380464, match exact (match_p 1).
- **Screening:** kept 1 (must-find paper; DOI added to `must-find/st3-stapedius.txt` and `must-find/st3-stapedius.recall.txt`).

### 2026-11-26 12:57 | OpenAlex connector check_oql | st3-a.oql
- **Query:** `get works with (("stapedius" OR "middle ear muscle" OR "middle ear muscles" OR "acoustic reflex" OR "tensor tympani") AND ("vocalization" OR "vocalisation" OR "own voice" OR "phonation" OR "speaking")) in the title or abstract` -> valid. Run with `since 2000` by `openalex_search.py` (own log entry).

### 2026-11-26 12:57 | OpenAlex connector list_citations (citing) | st3-snowball-borg1975
- **Query:** works citing W1972646346 (Borg & Zakrisson 1975, 10.3109/00016487509124694), most cited first. Rerun: https://api.openalex.org/?oql=get%20works%20citing%20(W1972646346)%2C%20most%20cited%20first
- **Hits:** 89 reported / 50 retrieved (page 1 only; pages 2 of 2 not read: budget).
- **Screening:** kept 9: 10.1121/1.3458855 (Reinfeldt 2010, already noted), 10.1159/000323574 (Stenfelt 2011, BC review), 10.1177/1084713810381771 (Mukerji 2010, review), 10.1016/s0006-3223(04)00263-x (Bar-Haim 2004), 10.1016/j.biopsych.2006.02.020 (Arie 2006), 10.1097/aud.0b013e31827ad9d3 (Aiken 2013), 10.1121/1.1467670 (Phillips 2002), 10.1007/bf00456383 (Sesterhenn & Breuninger 1978), 10.1016/b978-0-12-643450-7.50008-1 (Borg et al. 1984 chapter). Dropped 41: animal-only (cats, chickens, birds, frogs, bats, guinea pigs, rats: owner exclusion) 13; vision/cognition/tinnitus/clinical topics without vocalisation-MEMR 28.

### 2026-11-26 12:57 | PubMed connector search_articles | st3-pubmed-1
- **Query:** `("Reflex, Acoustic"[MeSH Terms] OR "Stapedius"[MeSH Terms] OR "middle ear muscle"[Title/Abstract]) AND (vocalization[Title/Abstract] OR phonation[Title/Abstract] OR "own voice"[Title/Abstract] OR speaking[Title/Abstract])`, no date limit, sort relevance.
- **Hits:** 20 reported / 20 retrieved (metadata + abstracts via get_article_metadata).
- **Screening:** kept 7 (humans, vocalisation and middle-ear muscles): PMID 3788538 (Howell 1986, 10.3109/00016488609119423), 24892365 (2015 case, 10.1097/MAO.0000000000000447), 24107432 (Henkin 2013, 10.1159/000354160), 956009 (1976, J Am Audiol Soc, no DOI), 15158424 (Bar-Haim 2004), 11033263 (Kawase 2000, 10.1016/s0378-5955(00)00192-1), 697648 (Sesterhenn 1978, 10.1007/BF00456383). Dropped 13: animal-only 8 (bats, chickens, owls, rats, guinea pigs), off-topic 5 (NIHL, language impairment, review of IC pathways, Vurma 2014 = subtopic 2, stuttering 1966 kept as lead only -> counted dropped for st3 values).
- **Second PubMed round:** not run (budget); saturation per engine not reached for PubMed (1 round).

### 2026-11-26 12:58 | oa_locations.py (script, Unpaywall data via OpenAlex) | st3-licences
- 10 DOIs checked: closed with no free copy known: 10.21437/issp.2024-30 (but see next entry), 10.1121/1.1467670, 10.1097/aud.0b013e31827ad9d3, 10.1016/s0378-5955(00)00192-1, 10.1121/1.380464, 10.3109/00016488609119423, 10.1007/bf00456383, 10.1002/lary.23711. Green: 10.1159/000323574 (DiVA, submittedVersion, other-oa), 10.1177/1084713810381771 (PMC3624626, no licence). Later: 10.14288/1.0101882 and 10.14288/1.0093115 green (UBC cIRcle / Open Collections, no licence); 10.5115/acb.21.032 hybrid CC BY-NC (PMC9256479); 10.1121/1.3588563 closed.

### 2026-11-26 13:00 | Manual: direct downloads of free copies | st3-fulltext
- ISCA archive `https://www.isca-archive.org/issp_2024/terband24_issp.pdf` (tried once; publisher free PDF; same paper: title, authors and DOI 10.21437/issp.2024-30 printed on p. 115) -> saved `raw/terband2024/terband24_issp.pdf`, text `raw/terband2024/terband24_issp_flow.txt` (pdf_pages.py --text, text layer, 4 pages). No licence statement in the PDF.
- Europe PMC fullTextXML PMC9256479 (Edmonson 2022, CC BY-NC, study use) -> `raw/edmonson2022/PMC9256479.xml`, text `raw/edmonson2022/edmonson2022_text.txt`.
- Europe PMC fullTextXML PMC3624626 (Mukerji 2010) -> HTTP 500 (not retried: budget) = UNVERIFIABLE, not read.
- DiVA FULLTEXT01 for Stenfelt 2011 -> wrong record id guessed, 99-byte non-PDF; not read (file deleted).
- UBC Open Collections (10.14288/1.0101882, 10.14288/1.0093115): media download link returned HTML; doi.library.ubc.ca landing page shows a bot challenge -> not bypassed; listed for the owner.

### Screening summary of the script runs (entries in search-log.md)
| Run | Engine | Hits rep./retr. | Kept (relevant, human, vocalisation x middle-ear muscle) | Main drop reasons |
|---|---|---|---|---|
| st3-scopus-a (2000+) | Scopus | 43/43 | 4: Kawase 2000, 2015 case, Terband 2024, Bar-Haim 2004 | animals, off-topic clinical |
| st3-scopus-b (2000+) | Scopus | 30/30 | 2 (overlap): Phillips 2002, Bance 2012 TT markers (related) | off-topic |
| st3-a-from2000 | S2 | 38/38 | 3 (overlap) + Shuster & Durrant 2003 (lead, other subtopic) | animals (bats, birds) |
| st3-opp-from2000 (opposite direction) | S2 | 179/179 | 1: Kawase 2000 (absence of stapedius contraction during vocalisation effort without sound; overlap) | keyword filter on titles/abstracts, 22 candidates read by title; clinical ART/CI papers |
| st3-a.oql (2000+) | OpenAlex | 38/38 | 0 new relevant | animals, selective mutism (Henkin group, kept as context) |
| st3-scopus-allyears | Scopus | 83/83 | new pre-2000 leads: Borg & Zakrisson 1975, Howell 1986, Shearer & Simmons 1965, Luterman & Karlovich 1969, 1972 TTS/humming (10.1121/1.1913221), Sesterhenn 1978; 2000+: none new | animals, off-topic |
| st3-b (all years) | S2 | 40/40 | new: UBC theses 10.14288/1.0101882, 10.14288/1.0093115; Barac-Cikoja 2011 (10.1121/1.3588563); Edmonson 2022 (10.5115/acb.21.032) | animals, off-topic |
- Pools: `results/st3-pool-r1.csv` (88 unique), `results/st3-pool-r2.csv` (166 unique). Decisions above are by hand (single AI screener); no seeded 10 % audit sample written (budget) -> open task for the lead.
- **Recall** (estimate (script), `recall_test.py must-find/st3-stapedius.recall.txt`): 2000+ runs 0/2 by design (both must-find papers are 1975); Scopus all-years 1/2 = 50 %; pool r2 1/2 = 50 %. Missed: Morgan & Dirks 1975 (its title/abstract are about loudness judgments, not vocalisation: terminology gap, not a cap). Query not revised (budget).
- **Saturation** (count by hand, not a script): round 1 gave about 7 relevant 2000+ papers; round 2 added about 4 (Barac-Cikoja 2011, Edmonson 2022, Arie 2006, 2 UBC theses with unknown original year) = above 20 %, so the stop rule is NOT met; few of the additions carry dB data. Reported as "literature thin" for measured dB values.

## From logs/round2-st3-gap.md

# Round 2, subtopic 3, gap round (vocalisation-induced middle-ear muscle attenuation, humans only)
Researcher subagent (gap round), research-guide skill v0.9, 2026-11-26. Script runs (Scopus, S2, OpenAlex) log themselves in `search-log.md`; their screening is recorded here. Mode B, step 9 (gap round).

### 2026-11-26 13:04 | OpenAlex connector list_citations (citing) | st3g-snow-morgan1975-citing
- **Query:** works citing W2042271344 (Morgan & Dirks 1975, 10.1121/1.380464), most cited first. Rerun: https://api.openalex.org/?oql=get%20works%20citing%20(W2042271344)%2C%20most%20cited%20first
- **Engine/tool:** OpenAlex list_citations, direction=citing, limit 50
- **Filters:** none
- **Hits:** 22 reported, 22 retrieved
- **Kept:** 10.1121/1.3458855 (Reinfeldt 2010, already noted); W1588031634 (Rabinowitz 1977 MIT thesis, hdl 1721.1/16406, no DOI: acoustic-reflex effect on human middle-ear transfer, acoustic elicitor, not vocalisation; context only); 10.1016/0022-460x(79)90578-9 (Lutman & Martin 1979, middle-ear + acoustic reflex analogue model; context); 10.3109/00206097809101305 (Humes 1978, MEM contraction effect on thresholds; context); 10.1007/bf00456383 (Sesterhenn & Breuninger 1978, already pending); 10.1007/978-1-4614-6591-1_6 (Stenfelt 2013, BC and the middle ear chapter; may discuss muscles and BC); 10.1016/s0022-460x(78)80081-9 (Lutman & Martin 1978, reflex and loudness; context)
- **Dropped:** 15 (alcohol/noise/industrial/startle/click-rate topics, textbook chapters, loudness-disorder review; none on vocalisation)
- **Mode / step:** B round 2, gap round (snowball)

### 2026-11-26 13:04 | OpenAlex connector list_citations (references) | st3g-snow-morgan1975-refs
- **Query:** works cited by W2042271344. Rerun: https://api.openalex.org/?oql=get%20works%20cited%20by%20(W2042271344)%2C%20most%20cited%20first
- **Hits:** 0 reported, 0 retrieved (OpenAlex holds no reference list for this 1975 record; not "none exist")
- **Kept:** none. **Dropped:** 0
- **Mode / step:** B round 2, gap round (snowball)

### 2026-11-26 13:04 | OpenAlex connector list_citations (citing + references) | st3g-snow-terband2024
- **Query:** works citing / cited by W4400172056 (Terband et al. 2024, 10.21437/issp.2024-30). Rerun: https://api.openalex.org/?oql=get%20works%20citing%20(W4400172056)%2C%20most%20cited%20first and https://api.openalex.org/?oql=get%20works%20cited%20by%20(W4400172056)%2C%20most%20cited%20first
- **Hits:** citing 0 / 0; references 0 / 0 (OpenAlex has no reference list for this ISCA record)
- **Kept:** none. **Dropped:** 0
- **Mode / step:** B round 2, gap round (snowball)

### 2026-11-26 13:05 | OpenAlex connector check_oql | st3g-wai.oql
- **Query:** `get works since 2000 with (("wideband acoustic immittance" OR "absorbance" OR "reflectance" OR "admittance" OR "immittance" OR "middle ear muscle reflex" OR "MEMR") AND ("vocalization" OR "vocalisation" OR "speaking" OR "humming" OR "phonation" OR "own voice" OR "self-generated" OR "singing") AND ("middle ear" OR "stapedius" OR "acoustic reflex")) in the title or abstract` -> valid. Run by `openalex_search.py` (own entry in search-log.md).

### 2026-11-26 13:05 | PubMed connector search_articles | st3g-pubmed-2
- **Query:** `("middle ear muscle"[Title/Abstract] OR "middle ear muscles"[Title/Abstract] OR "acoustic reflex"[Title/Abstract] OR stapedius[Title/Abstract]) AND (humming[Title/Abstract] OR singing[Title/Abstract] OR "self-generated"[Title/Abstract] OR admittance[Title/Abstract] OR immittance[Title/Abstract]) AND (vocalization OR phonation OR humming OR singing OR voice)`
- **Engine/tool:** PubMed search_articles, sort relevance; metadata via get_article_metadata (4 of 5 PMIDs returned; 28613560 returned no record = UNVERIFIABLE for that one)
- **Filters:** no date limit
- **Hits:** 5 reported, 5 retrieved (4 with metadata)
- **Kept:** 0 new. 10.3109/14015439.2013.775334 (Vurma 2014) = subtopic 2, already known
- **Dropped:** 4: chickens (10.1098/rsos.171286, animal), singer survey without measurement (10.1016/j.jvoice.2022.12.016), ataxia audiology (10.1055/s-0039-1693676), PMID 28613560 (no metadata)
- **Mode / step:** B round 2, gap round

### Screening of the script runs (entries in search-log.md)
| Run | Engine | Hits rep./retr. | Kept | Dropped (reasons) |
|---|---|---|---|---|
| st3g-scopus-wai (2000+) | Scopus | 13/13 | 0 new: Terband not returned; 2015 case report (10.1097/MAO.0000000000000447) and Bance 2013 (10.1002/lary.23711) already known | 11: bats/noise (Cui 2024, 10.1007/s00359-024-01714-5, animal), primates, whales, frogs, otitis/screening, textbooks, NIHL |
| st3g-wai-from2000 | Semantic Scholar | 33/33 | 0 new: Terband 2024 (known) | 32: otitis/cleft/mobile-phone/off-topic 27, animals 4 (bats, rats, bamboo rat, frogs), 2026 own-voice loudness self-estimation (subtopic 2, not MEM) |
| st3g-wai.oql (2000+) | OpenAlex | 18/18 | 1 new context: Ghaffari 2013 DiVA MSc thesis (no DOI, urn:nbn:se:liu:diva-98992; absorbance change by *acoustically* elicited stapedius reflex; not vocalisation); known: Terband 2024, Andrews UBC thesis 10.14288/1.0093115 | 15: bats, textbooks/magazine items, NIHL, Parkinson loudness, mobile-phone |
- **Recall** (estimate (script) not rerun): must-find set `must-find/st3-stapedius.recall.txt` holds two 1975 papers, so 2000+ runs score 0/2 by design; Morgan & Dirks found by citation route only (its own record).
- **Saturation** (count by hand): this round added 0 relevant papers with vocalisation-induced dB data (3 engine runs + PubMed + 3 snowball calls). New context papers (acoustic elicitor only): Rabinowitz 1977, Ghaffari 2013, Lutman & Martin 1979, Humes 1978. Literature thin.

### 2026-11-26 13:07 | Manual: free-copy attempts | st3g-fulltext
- `oa_locations.py W1588031634` (Rabinowitz 1977): green, DSpace@MIT, submittedVersion, licence none, page http://hdl.handle.net/1721.1/16406. Landing page fetched; documented bitstream link `https://dspace.mit.edu/bitstreams/298bb38a-dcc0-4f4f-8bf9-53c62491ef97/download` tried once -> 1.5 kB HTML, not a PDF. Not retried, not bypassed; both HTML files deleted. Listed for the owner.
- `oa_locations.py 10.1002/lary.23711` (Bance 2013): closed, no free copy known -> owner reads.
- Terband 2024 quotes re-extracted by script from `raw/terband2024/terband24_issp_flow.txt` (whitespace-normalised).

## Lead note: subtopic 3 screening
Per-record decisions were not written by the screener; recorded afterwards by `screening/st3_decisions.py` (11 include = DOIs used in the notes; 155 'not selected', reason not recorded). Owner audit sample: `screening/st3-audit-sample-10pct.csv` (16 records, seed 20261126).

## 2026-12-01 11:26 W. Europe Standard Time | Scopus | demo-delay

- **Query:** `TITLE-ABS-KEY ( ( "bone conduct*" OR "body conduct*" OR "bone-conduct*" ) AND ( "own voice" OR "self-generated" OR vocaliz* OR "speech production" OR phonation ) AND ( delay OR latency OR "time difference" OR "phase difference" OR "group delay" OR "time lag" ) )`
- **Engine:** Scopus Search API, view STANDARD (no abstracts: off campus, no VPN/token)
- **Hits:** 5 total, 5 retrieved
- **Abstracts:** 0 from Scopus, 5 from OpenAlex, 0 missing
- **Results file:** `results/20261201-112604_demo-delay.csv`
- **API quota left this week:** 19996
- **Screening:** _pending: kept ?, dropped ? (reasons)_

## 2026-12-01 11:26 | s2 | s2_demo-delay
- **Query:** `("bone conduction" | "bone-conducted" | "body-conducted") + ("own voice" | vocalization | "speech production") + (delay | latency | "phase difference" | "time difference")`
- **Rerun URL:** https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22bone+conduction%22+%7C+%22bone-conducted%22+%7C+%22body-conducted%22%29+%2B+%28%22own+voice%22+%7C+vocalization+%7C+%22speech+production%22%29+%2B+%28delay+%7C+latency+%7C+%22phase+difference%22+%7C+%22time+difference%22%29&fields=title%2Cauthors%2Cyear%2Cvenue%2Cjournal%2CexternalIds%2Cabstract%2CcitationCount%2CpublicationTypes%2CopenAccessPdf
- **Engine/tool:** Semantic Scholar /paper/search/bulk (fixed order by paperId) via `engine_search.py`
- **Hits:** 15 reported, 15 retrieved
- **DOIs:** 12/15; **abstracts:** 3/15
- **Results file:** `results/20261201-112617_s2_demo-delay.csv`
- **Screening:** _pending_

## 2026-12-01 11:26 | Scopus + Semantic Scholar (scripts) | demo-delay (mode A, plugin demo)
- **Queries:** `queries/demo-delay.txt` (Scopus) and `queries/demo-delay.s2.txt` (S2): bone/body conduction × own voice/vocalisation × delay/latency/phase/time difference
- **Hits:** Scopus 5/5; S2 15/15 (entries above, written by the scripts)
- **Kept:** none that measures an AC/BC delay. Abstracts read: Rehman et al. 2026 (occlusion-control device; only its own processing delay), Toya et al. 2016 (delayed auditory feedback). **Dropped:** 18 (delayed-feedback studies, hearing-aid delay, unrelated)
- **Screening:** kept 0, dropped 20 (titles/abstracts)
- **Mode / step:** A, new angle on the round-2 gap "AC/BC delay"

## 2026-12-01 11:35 | Publisher page via Claude in Chrome | toya2020-read (mode A, plugin demo)
- **Source:** https://pubs.asha.org/doi/10.1044/2020_JSLHR-20-00097 (CC BY-ND 4.0, open access); bot check passed by itself in the owner's browser; nothing downloaded
- **Result:** phase/delay not investigated (quote T1 in papers/10.1044_2020_jslhr-20-00097.md)
- **Screening:** kept 1 (read in full)
