# URL and Coverage Audit — deep integration pass
Research date: 2026-12-07. Method: Muse personally, regex extraction (https?://…) over every report in this archive after the completion files below were added, counted per report and across the corpus. Machine-readable detail: `data/url-audit-per-report.csv` and `data/url-master-index.csv` (550 unique URLs with every report that cites each).

## This PR completes the archive on main
Two finished reports existed only on branches (PRs #2/#3 went `dirty` when PR #1 merged — the conflict was README-only, 1 and 3 lines; the reports themselves are additive). Rather than fight the stale branches, their exact files are re-filed here on a fresh branch from current main, and PRs #2/#3 should be closed as superseded once this merges:
- `reports/film-language-patterns-2026-12-06.md` (163 lines, from PR #2's branch, identical to the public mirror copy)
- `reports/viral-informational-content-operational-database-2026-12-07.md` (from PR #3's branch / the goal files copy)
- `reports/viral-operational-integration-2026-12-07.md`
- `data/viral-operational-rules-index.csv` (52 rules)

## Corpus totals (38 reports incl. this one and the two completions)
- **719 URL mentions, 550 unique URLs** across the archive.
- Most-cited source: the US Chamber Yuka growth story (3 reports). Only 5 URLs are cited by more than one report — the corpus is wide, not redundant.
- **24 bare-domain-only URLs** (no path — cannot be pulled as cited): 19 in the viral database, 4 in reference-audit-framework, 1 in storyboard-standard. These are the top URL-repair queue, in that order.
- **9 unique placeholder URLs containing XXXX**, all in the viral database (its index lists 11 placeholder mentions; 9 are unique URLs). UNVERIFIED — replace only by finding and opening the real source.

## The zero-URL finding (granular, per report)
25 of 38 reports contain **no http URL at all**. They split into two kinds:
1. **Board-internal reports** (audits, breakdowns, transcripts, deconstruction passes, ledger, workbook, standards v2) — their evidence is the board's own files and videos; no external URL is expected. Not a defect.
2. **Reference reports whose sources live elsewhere** — the real gap:
   - `field-guide-62-accounts-2026-12-05.md` — 62 accounts, 0 URLs in the report *and* 0 in `data/field-guide-index.csv`. Its URLs exist only in the Health Food Ingredient Social Accounts Space. **Highest-priority backfill.**
   - `apps-index.csv` — 0 URLs (app accounts indexed without links), while `accounts-expansion-index.csv` (100), `top5-index.csv` (62), `accounts-index.csv` (56), `most-viral-index.csv` (20) do carry them.
   - `ai-viral-accounts-2026-12-06.md` and `academics-and-app-reviewers-synthesis-2026-12-05.md` — 0 URLs; their evidence sits in the parent reports / board cards.
   Backfill rule: URLs are added only from a source that was opened (the Space, the board cards, the parent report) — never constructed from a handle.

## Cross-repo coverage at audit time
- Private main before this PR: 36 report files, incl. the R0 gate pass (deconstruction-r0-gate + 3 JSON audits) and reference-audit-framework, both landed by the programme after the public mirror was built.
- Public mirror (`top-20-watch-board/research/`): 32 reports + operational layer + INDEX.md, SHA-verified 39/39 in its own pass. It is **behind** private main by: deconstruction-r0-gate, reference-audit-framework, the 3 R0 JSONs, and this audit. The programme's standing integration maintenance re-mirrors these; the public INDEX.md "still in flight" layer should name them until it does.
- `ingredient-lookup` remains separate by design — 0 files from this workstream.

## Per-report URL table
| Report | URLs | Unique | Bare-domain only | XXXX |
|---|---:|---:|---:|---:|
| viral-informational-content-operational-database-2026-12-07.md | 213 | 128 | 19 | 9 |
| health-apps-market-report-2026-11-20.md | 147 | 86 | 0 | 0 |
| academics-and-app-reviewers-2026-12-05.md | 114 | 110 | 0 | 0 |
| social-accounts-2026-12-05.md | 84 | 83 | 0 | 0 |
| top5-per-account-2026-12-06.md | 79 | 79 | 0 | 0 |
| reference-audit-framework-2026-12-07.md | 26 | 26 | 4 | 0 |
| most-viral-analysis-2026-12-06.md | 24 | 24 | 0 | 0 |
| storyboard-standard-2026-12-06.md | 17 | 17 | 1 | 0 |
| film-language-patterns-2026-12-06.md | 9 | 9 | 0 | 0 |
| academics-and-app-reviewers-2026-12-05-part2.md | 4 | 4 | 0 | 0 |
| health-apps-key-figures-2026-11-20.md | 2 | 2 | 0 | 0 |
| academics-and-app-reviewers-synthesis-2026-12-05.md | 0 | 0 | 0 | 0 |
| account-expansion-2026-12-06.md | 0 | 0 | 0 | 0 |
| ai-viral-accounts-2026-12-06.md | 0 | 0 | 0 | 0 |
| apparatus-audit-2026-12-06.md | 0 | 0 | 0 | 0 |
| claude-breakdowns-2026-12-06.md | 0 | 0 | 0 | 0 |
| deconstruction-framework-v3-2026-12-06.md | 0 | 0 | 0 | 0 |
| deconstruction-integration-ledger-2026-12-06.md | 0 | 0 | 0 | 0 |
| deconstruction-p14a-bpm-2026-12-06.md | 0 | 0 | 0 | 0 |
| deconstruction-p17-loop-all46-2026-12-07.md | 0 | 0 | 0 | 0 |
| deconstruction-p8-colour-drift-2026-12-07.md | 0 | 0 | 0 | 0 |
| deconstruction-r0-gate-2026-12-07.md | 0 | 0 | 0 | 0 |
| deconstruction-standard-2026-12-06.md | 0 | 0 | 0 | 0 |
| field-guide-62-accounts-2026-12-05.md | 0 | 0 | 0 | 0 |
| practice-workbook-2026-12-06.md | 0 | 0 | 0 | 0 |
| reference-audit-2026-12-07.md | 0 | 0 | 0 | 0 |
| social-accounts-key-findings-2026-12-05.md | 0 | 0 | 0 | 0 |
| storyboard-standard-v2-2026-12-06.md | 0 | 0 | 0 | 0 |
| transcripts-2026-12-06.md | 0 | 0 | 0 | 0 |
| viral-operational-integration-2026-12-07.md | 0 | 0 | 0 | 0 |
| watch-board-audit-2026-12-06.md | 0 | 0 | 0 | 0 |
| watch-board-deepest-audit-2026-12-06.md | 0 | 0 | 0 | 0 |
| watch-board-paranoid-audit-2026-12-06.md | 0 | 0 | 0 | 0 |
| watch-board-practice-audit-2026-12-06.md | 0 | 0 | 0 | 0 |
| watch-board-utility-review-2026-12-06.md | 0 | 0 | 0 | 0 |
| wave2-expansion-2026-12-06.md | 0 | 0 | 0 | 0 |

## Repair progress — 2026-12-07 16:36 CT run

- [x] (a) Field-guide indexing pass: `data/field-guide-index.csv` expanded 28 → 63 rows (all named entries), URLs 19 → 39, sourced only from opened/verified fleet pages; 24 rows remain explicitly URL-less with reasons. Detail: `reports/url-repair-fieldguide-2026-12-07.md`. A first-hand verification pass for the 24 remains open.
- [ ] (a) Field-guide verification pass 2 (2026-12-07 evening): 6 of the 24 resolved from pages opened first-hand (Cuina Lab, Giulia Biondi, Stephanie Grasso, Violette Babocsay, Andrea Filipponi, Hervé This) — URLs 39 → 45, URL-less 24 → 18 (3 structural, 2 guide-barred, 13 awaiting). Detail: `reports/url-repair-fieldguide-verify2-2026-12-07.md`.
- [ ] (a) Field-guide verification pass 4 (2026-12-07 19:06 CT): 0 of 10 remaining searchable rows resolved — documented searches, no identity-matching document for any; URLs stay 48/63, URL-less 15. Detail: `reports/url-repair-fieldguide-verify4-2026-12-07.md`.
- [x] (b) Bare-domain URLs — DONE as a resolution pass 2026-12-07 17:36 run (report: `reports/url-repair-bare-domains-2026-12-07.md`): 6/19 viral-DB bare domains resolved to documents opened first-hand (APU PurposePresets, SoyJB LUFS, TUNI Narrare report, EBSCO-via-publisher Georgakopoulou, comfy.icu seamless-loop, UNILAB source work at WAC); 1 claim corroborated (Netflix 20 CPS) with its Antwerp repository copy unfound; 12 unresolved after documented description-search, left bare rather than substituted; the 4 reference-audit-framework domains are prose examples, not citations, and the storyboard exposure-sheet homepage is itself the document.
- [ ] (a) Field-guide verification pass 7 (2026-12-07 21:06 CT): 1 of 9 remaining searchable rows resolved (Alyona Hangri — TikTok page opened first-hand, author_name алёна хангри, Instagram named in bio, recipe hashtags match the guide) — URLs 49 → 50, URL-less 14 → 13 (3 structural, 2 guide-barred, 8 awaiting). Detail: `reports/url-repair-fieldguide-verify7-2026-12-07.md`.
- [ ] (a) Field-guide verification pass 10 (2026-12-07 22:36 CT): 0 of 8 remaining searchable rows resolved on fresh combinations (descriptive, quoted-handle and simplified-Chinese queries; Lexi S. again only other-Lexi material, kept distinct) — URLs stay 50/63, URL-less 13. Detail: `reports/url-repair-fieldguide-verify10-2026-12-07.md`.
- [ ] (a) Field-guide verification pass 9 (2026-12-07 22:06 CT): 0 of 8 remaining searchable rows resolved on fresh query combinations (quoted name + guide sequence; Lexi S. again only other-Lexi material, kept distinct; native-language queries for the 3 Douyin rows) — URLs stay 50/63, URL-less 13. Detail: `reports/url-repair-fieldguide-verify9-2026-12-07.md`.
- [ ] (c) XXXX placeholders — unchanged this run (register disposition stands).
- [x] (d) Apps-index URLs — DONE 2026-12-07 17:06 run: 4/20 → 18/20, all opened first-hand (detail: `reports/url-repair-apps-index-2026-12-07.md`). Remaining two rows documented: GoodGuide defunct (shut down 2020-06-01), Giki Badges subdomain DNS-unresolvable at check time.
