# Final audit — deconstruction programme (2026-12-07, 16:06 CT run)

Research date: 2026-12-07. Method: Muse personally. Script
`~/workspace/tools/final_audit.py` over the public repo's boards.json;
live-site SHA comparison and screenshot read by Muse this run.

## Signature trace (the Phase 4 final-audit core)

- 19 boards, **70 distinct signature keys, 1,268 board×key field instances**.
- **Untraced keys: 0.** Every key maps to a named instrument, a stated
  rule/codebook, or n/d-with-reason (trace table in the audit script).
- **Missing public dataset files: 0** — every dataset named in the trace
  (typography, cinemetrics, cut-scores, tiers, word-align, sound-tier,
  text-tier, hooks-gaps, claims-cta, provenance-drift-comparability,
  megapicture, predicted-effects, pitch-register, cover-p29,
  redundancy-p23, motion-jumpcut, hooks-audience, seo-cultural-lifecycle,
  sound-structure, vertical-axis, accessibility-p20, synthetic-inventory,
  cognitive-load-v5, attention-v5, retention-platform-v5,
  cuts-sound-text-v5, narrative-motion-v5, remix-search-friction-v5,
  loop-metrics, recipes-17) exists in the public repo.
- 441 of 1,268 field instances carry n/d markers — n/d is a shipped
  value with a stated reason, per programme discipline, not a gap.
- Scope-explained absences (not defects): `drift_v4`, `color_drift`,
  `synthetic_inventory` exist only on the 9 AI boards; `claims` only on
  the 4 garlic boards (V4-10 scope); `transcript_normalisation` only on
  the 2 boards with source corrections (V4-6).
- Recipes: 9 recipes × 17 sections each, `mc_gate` present on all 9
  (V5-6 MC-01..03 gate).

## P17 completion — closed as n/d on the multiplier half

loop-metrics.json verified this run: loop_length_s present on 46/46
videos (= PTS duration, re-derived at V4-1); predicted_replay_multiplier
ships as "n/d — no conversion instrument in the local files" on 46/46.
No SSIM/ΔE→replay conversion instrument exists in the local files or the
verified sources; assigning 1x/2x/3x+ would fabricate data. The block
closes with the multiplier as a stated n/d, the same disposition the
programme applies to every instrument-less field.

## Live verification

- Live boards.json SHA-256 == local boards.json SHA-256
  (61c88909…0aabb) — the pushed data is what the site serves.
- boards.html screenshot read personally this run: pill nav, 19-board
  contact sheet, Board 1 with claim-accuracy line all render.

## What remains open (programme does NOT close this run)

1. URL repair queue (from reports/url-and-coverage-audit-2026-12-07.md):
   - (a) field-guide backfill: data/field-guide-index.csv covers 28
     accounts, 19 with verified URLs; 9 named accounts carry no URL
     (3DBioScience — unverifiable per the field guide itself — plus
     Dr. Tang Lizhi, Pengpeng, Yawei Health, Deivison, Giulia Biondi,
     Andrea Filipponi, Violette Babocsay, Alyona Hangri) and the CSV
     does not yet row all 62 guide entries.
   - (b) bare-domain URLs: 19 in the viral database (its rules stand on
     their text; the url-status register already live-checked the corpus
     and the resolutions pass of 2026-12-07 01:55–02:05 CT recorded which
     citations are void), 4 in reference-audit-framework (that report
     itself resolves its claims in text and bars bare-domain citations
     from signatures), 1 in storyboard-standard.
   - (c) XXXX placeholders: 9 unique — the url-status register records
     them as unrecoverable as cited by construction; the database file
     stays verbatim-as-supplied with the register as its resolution layer.
   - (d) apps-index URLs: STARTED this run — url/url_source columns
     added; 4 of 20 named apps carry an official-domain page cited in
     the source report and opened this run (Yuka 200, Open Food Facts
     200, Trash Panda 200, EWG 403 bot-wall — not dead, per the
     register). The other 16 named apps and the 10 monetisation-model
     rows carry an explicit "not constructed" note, never a guessed URL.
2. GitHub PR shepherding: gh CLI is unauthenticated in this shell, so
   open-PR state on GitHub cannot be listed this run; local branches
   for every completed block exist and their content is merged to main
   locally and mirrored publicly (public research/INDEX.md Layer 3
   reads 65 files + v4-2-data).

The final-audit ledger block therefore stays OPEN on items 1–2 only;
the signature trace itself is complete. The 12-hour job is NOT removed.
