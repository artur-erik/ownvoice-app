# AI use: OwnVoice

## 2026-11-25 | Project setup and test search
- Tool / model / version: Claude Opus 5.5 (claude-opus-5-5), Claude Code desktop; research-guide skill v0.5; connectors: none used; subagents: 0
- Research stage: search (setup test)
- What AI did: created the project folder and brief from the owner's handoff brief; ran Scopus query q1 with `scopus_search.py` (abstracts filled from OpenAlex).
- References found, selected or edited with AI help: no (no screening yet)
- Outputs / sections affected: `research/project-brief.md`, `research/search-log.md`, `research/results/20261125-153138_q1-own-voice-conduction.csv`
- How it was verified: script output counts checked against the CSV (90 rows, 71 DOIs, 59 abstracts)
- Prompts and logs kept at: this chat; `research/search-log.md`

## 2026-11-25 | Task 1: Pörschmann 2000 quick fact check (mode A)
- Tool / model / version: Claude Opus 5.5 (claude-opus-5-5), Claude Code desktop; research-guide v0.5; connectors: OpenAlex; WebSearch (landing page only); subagents: 0
- Research stage: search, extraction, verification
- What AI did: located the record (Scopus, OpenAlex) and the ResearchGate copy; extracted quotes by script from the owner-supplied PDF; read Figs. 2, 6, 7, 10 by eye from page renders; pushed the item to Zotero.
- References found, selected or edited with AI help: yes, Pörschmann 2000 (metadata from Scopus record by script)
- Outputs / sections affected: papers/porschmann2000.md, INDEX.md, Zotero collection "OwnVoice G(f) verification 2026-11"
- How it was verified: quotes matched by regex in the extracted text; figure readings flagged for owner check or digitising; ref_check.py not run (no DOI)
- Prompts and logs kept at: this chat; search-log.md; zotero/*.log.json

## 2026-11-25 | Task 2: Reinfeldt et al. 2010 quick fact check (mode A)
- Tool / model / version: Claude Opus 5.5 (claude-opus-5-5), Claude Code desktop; research-guide v0.6; scripts ref_check, oa_locations, pdf_pages, zotero_push; subagents: 0
- Research stage: retrieval, extraction, verification
- What AI did: checked DOI and licence; downloaded the DiVA post-print; extracted quotes by script; read Fig. 7 by eye; pushed to Zotero.
- References found, selected or edited with AI help: yes, Reinfeldt 2010; leads for task 6 (Borg & Zakrisson 1975, Irvine 1976, Morgan & Dirks 1975) noted as leads only
- Outputs / sections affected: papers/10.1121_1.3458855.md, INDEX.md, search-log.md, Zotero collection
- How it was verified: ref_check (a)(b); quotes regex-matched in extracted text; Fig. 7 readings flagged for owner check
- Prompts and logs kept at: this chat; search-log.md; logs/raw-2026-11.jsonl

## 2026-11-26 | Tasks 3–4: Vurma 2014 (licence and copy search), Won 2014 thesis (mode A)
- Tool / model / version: Claude Opus 5.5 (claude-opus-5-5), Claude Code desktop; research-guide v0.9; scripts ref_check, oa_locations, pdf_pages, zotero_push; WebSearch (landing pages only); subagents: 0
- Research stage: retrieval, extraction
- What AI did: Vurma: checked DOI/licence, found the author upload (owner to save). Won: read the CC BY-NC thesis (study use, non-commercial; recheck if the app becomes commercial), extracted quotes by script, checked figure pages by script; Zotero record copied from Stanford MODS.
- References found, selected or edited with AI help: yes (Vurma 2014, Won 2014)
- Outputs / sections affected: papers/won2014-thesis.md, INDEX.md, search-log.md, Zotero collection
- How it was verified: quotes and page labels regex-matched in extracted text; MODS fields copied by script
- Prompts and logs kept at: this chat; search-log.md

## 2026-11-26 | Round 2 literature search (mode B, tasks 6 + 7)
- Tool / model / version: Claude Opus 5.5 (claude-opus-5-5), Claude Code desktop; research-guide v0.9; connectors: OpenAlex, PubMed; scripts scopus_search, engine_search (S2, arXiv), openalex_search, ref_check, oa_locations, pdf_pages, fig_points, zotero_push; subagents: 3 researchers + 1 gap round + 1 figure reader (report writer and verifier follow)
- Research stage: search, screening (single AI screener per subtopic, 10 % audit samples for the owner), extraction, figure reading
- What AI did: searched, screened, extracted quotes by script, read 8 figures by calibrated eye (fig_points.py, owner to check), pushed 25 items to Zotero ("OwnVoice round 2 2026-11")
- Licences: NC material read for study use only: Won 2014 thesis (CC BY-NC), Edmonson et al. 2022 (CC BY-NC, 10.5115/acb.21.032). Free copies without licence: SELFIX 2026, Fukuda 2026, Terband 2024 (ISCA free PDFs), Morii 2021, Vancheri 2024 (HAL). Recheck all NC items if the app becomes commercial.
- References found, selected or edited with AI help: yes (see notes/own-voice-round-2/*, zotero/manifest_round2.json)
- How it was verified: quotes by script; recall tests; report writer reads notes only; fresh verifier (mode E) to follow
- Prompts and logs kept at: this chat; logs/round2-*.md merged into search-log.md

## 2026-12-01 | Plugin demo: AC/BC delay (mode A)
- Tool / model / version: Claude Opus 5.5 (claude-opus-5-5), Claude Code desktop; research-guide plugin v1.0 (rules followed from its SKILL.md); Claude in Chrome (owner's browser) for one open-access page; subagents: 0
- Research stage: search, screening, extraction
- What AI did: two logged searches, title/abstract screening, read Toya 2020 (CC BY-ND) in the browser, extracted quotes by in-page script
- How it was verified: quotes matched by regex on the page text; status "not found" with search counts
