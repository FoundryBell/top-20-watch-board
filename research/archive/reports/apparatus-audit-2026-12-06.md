# Apparatus audit — references, format, tools, techniques, system, vocabulary
(2026-12-06, by Muse personally. Fifth audit layer: the documentation
system itself, not the boards' content.)

## References — verified against library/publisher records
- Mascelli 1965, Cine/Grafic Publications, Hollywood — CONFIRMED
  (OpenLibrary, WorldCat, Canterbury/NYPL catalog records; LCCN 65-28785).
- Block, The Visual Story — 1st ed. Focal 2001 CONFIRMED; 3rd ed.
  Routledge: published Aug 2020, ©2021 (publisher front matter vs LoC
  description differ by design) — the site's "2020" stands as correct.
- Thomas & Johnston 1981 — staging definition CONFIRMED verbatim
  (Wikipedia's sourced text); principles at pp. 47–69 CONFIRMED via the
  published paraphrase's page citation.
- Hart, Art of the Storyboard 2nd ed. — Elsevier/Focal, ©2008 (released
  Sept 2007) CONFIRMED; the site's "2nd ed., Focal Press, 2008" stands.
- Murch Rule of Six — percentages and order as transcribed from
  pp. 17–20 (Berkeley course transcription) in the v2 research pass.
- Katz 1991, Glebas 2009, Kenworthy 2009, Williams 2001, Arijon 1976 —
  standard citations, no discrepancies found.
- ONE precision fix: the site cited "Toon Boom Harmony 21 documentation"
  — a version specificity the research didn't establish. Generalized to
  "Toon Boom Harmony documentation".

## Format — mapped against professional board format, gaps adjudicated
Professional boards carry production headers, page numbers, revision
colors, field guides, safe areas. This system documents FINISHED posts:
production headers and revision paper would be decoration (Workbook F3).
The system's equivalents are stronger where it matters: revisions live
in git history with named commits; the 9:16 field is native and stated;
panel identifiers sit under each panel in the web format. No change —
the mapping is recorded so the omissions are decisions, not oversights.

## Tools — limits documented (now Workbook §G)
Detection threshold, luminance signatures, headless screenshots: each
instrument's failure modes are named, with the rule that instruments
flag and humans adjudicate. Two phantom flags in the paranoid audit
(boards 12/13, my wrong file mapping) are the standing example.

## Techniques — attribution audit
- "Oner" was presented without marking it as contemporary slang —
  now marked (Workbook §G).
- Jump cut lacked its lineage — Godard/Méliès note added (C4).
- Compilation cutting, locked-off master, reaction coverage, scanner
  alternation: correctly sourced or plainly descriptive. Pass.

## Storyboard system — single-source-of-truth fix
Beat-board detection counts lived only as prose inside form lines —
stale the moment anything is re-measured. boards.json now carries a
structured `detection` record per board (count, threshold, date) and a
top-level `meta` block (standard, workbook, verification method, audit
trail). Prose remains for readers; the data is now the record.

## Vocabulary — glossary completed against actual usage
Terms used across the boards but missing from the public glossary were
added: beat board, continuity cutting, hold, inset (with the
inset≠insert distinction made explicit — the system's most dangerous
near-collision), levels, two-shot. Glossary now 25 terms. Fleet
coinages (swarm, caption-beat board) are labeled as coinages in the
workbook; no coinage appears in the public glossary dressed as a
sourced term.
