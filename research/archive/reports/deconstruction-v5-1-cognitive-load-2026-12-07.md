# V5-1 Cognitive load (CL-01…05) — deconstruction programme
Date: 2026-12-07 (13:06 CT run). Method: Muse personally, no delegation. Script
~/workspace/tools/v5_1_cognitive_load.py; public dataset cognitive-load-v5.json;
boards.json signature.cognitive_load_v5 x19; recipes-17.json §8 gains the CL-02
WMC declaration x9; boards.html renders a Cognitive load (V5-1) line per board.

## Source verification first-hand (R0 pattern, this run)
- CL-02 VERIFIED: Crossref/OpenAlex metadata for Pinelli & Cojean, Education and
  Information Technologies 30(13):18955–18973 (2025), DOI 10.1007/s10639-025-13545-1,
  title exact ("A working memory reversal effect on design principles? Evidence on
  pauses in video among children"). ACM page itself 403. An independent 2026 paper
  quotes the finding as benefit for low-WMC and NO benefit for high-WMC — the
  database's "may even be detrimental" is stronger than that quoting source; nuance filed.
- CL-03 VERIFIED: Haavisto, Lepola & Jaakkola, Learning and Instruction 100:102200
  (2025) exists (OUCI + University of Turku records); findings as supplied (video >
  illustrated text on retention, delayed retention, cognitive load, efficiency; no
  transfer difference; slower readers benefit most). Evidence scope: fifth graders.
- CL-01 / CL-04 handbook chapter URLs as supplied carry hash-like segments and do
  not resolve as canonical Cambridge chapter URLs — URLs UNVERIFIED; the CTML
  dual-channel and redundancy principles are cited at one remove from the handbook.
- CL-04 caveat (Carranza & Geller 2026, Educational Psychology): NOT FOUND in
  search 2026-12-07 — carried as UNVERIFIED.
- CL-05 Frontiers URL as supplied returns 404 (2026-12-07) — UNVERIFIED. CL-05 is
  labelled OBS (operational synthesis) in the database itself; the metric below
  ships as our stated operationalisation, not as a sourced finding.

## Measured (from the P23 upgrade pass — measured Pass A + coded Pass B)
- CL-01 novel channels per shot (visual 1 + speech + novel text + inset; cap ≤3):
  corpus distribution 1x13 / 2x54 / 3x35 / 4x11, mean 2.39. 11/113 shots (9.7%)
  exceed the cap, all at 4 channels. Highest board means: Perez 3.33, Carvalho /
  MassSpec / FoodScienceBabe 3.0.
- CL-05 channel conflict, operationalised: two-channel conflict = a shot whose
  speech and burned-in text carry different propositions (V4-7 text class
  independent / over-non-speech / no-codable-tokens). Corpus: 33 shots, 0.84/min.
  Against the ≤3/min cap, 6/19 boards are OVER: Smart Food 6.75/min, Perez 5.38,
  Bowring 4.09, MassSpec 4.00, Gartner 3.17, FoodieFun 3.16. Three-channel
  conflict ships n/d corpus-wide: visual proposition-distinctness was coded only
  on caption-of-speech candidates (P23 Pass B), and conflict shots are
  non-candidates by definition — a count would require a new visual pass.
- CL-04 (adjudication A): redundancy index applies to decorative burned-in text
  only — 24/113 shots (21.2%) three-channel redundant (P23). Accessibility
  captions remain the separate CAPTION channel (P20 tiers), never penalised.
- CL-02: WMC target band added to all 9 recipes as a DECLARATION in §8 Cognitive
  (low-WMC-first where the representative board's mean load ≥2.0; n/d-basis for
  the two unboarded exemplars) — labelled a declaration, not a measurement.
- CL-03: per-board reading-load note carried in the dataset with the fifth-grade
  scope caveat; nothing measured on this corpus.

Health claims: none made; form only. PG/PR status per rule is carried in
data/viral-operational-rules-index.csv unchanged.
