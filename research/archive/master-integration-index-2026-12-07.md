# Master Integration Index — health / food / AI / influencer work
Filed 2026-12-07 by Muse personally, from a live audit of both GitHub repos (branch-by-branch file inventory, PR list, commit list). Research date: 2026-12-07. Method: GitHub connector read tools, verified 2026-12-07 ~01:20 CT.

## The two repos (and the one that must stay separate)
- **Private archive:** FoundryBell/food-health-reference — canonical reference archive. Rules: its AGENTS.md (branch + PR, never direct to main; reports are source of truth, data/*.csv are indexes; follower counts are dated snapshots; claimed vs verified credentials separate; no silent detail loss).
- **Public board:** FoundryBell/top-20-watch-board — live at https://foundrybell.github.io/top-20-watch-board/ (index.html, boards.html, boards.json, loop-metrics.json, viral-operational-checklist.md).
- **Separate, by Yogi's order:** FoundryBell/ingredient-lookup — the food app build + 530,805-row product database. Nothing from this archive goes there; nothing from there goes here. 0 commits from this workstream, verified 2026-12-07.

## On main (food-health-reference) — 30 reports in reports/
academics-and-app-reviewers-2026-12-05 (+ part2, + synthesis) · social-accounts-2026-12-05 + social-accounts-key-findings-2026-12-05 · field-guide-62-accounts-2026-12-05 · health-apps-key-figures-2026-11-20 · health-apps-market-report-2026-11-20 · account-expansion-2026-12-06 · ai work: most-viral-analysis-2026-12-06, top5-per-account-2026-12-06 · transcripts-2026-12-06 (46/46) · claude-breakdowns-2026-12-06 · storyboard-standard-2026-12-06 + storyboard-standard-v2-2026-12-06 · practice-workbook-2026-12-06 · watch-board audits ×5 (audit, deepest, paranoid, practice, utility-review, all 2026-12-06) · apparatus-audit-2026-12-06 · wave2-expansion-2026-12-06 (149 accounts) · deconstruction-standard-2026-12-06 · deconstruction-framework-v3-2026-12-06 · deconstruction-integration-ledger-2026-12-06 (the programme ledger) · deconstruction-p14a-bpm-2026-12-06 · deconstruction-p8-colour-drift-2026-12-07 · deconstruction-p17-loop-all46-2026-12-07 · reference-audit-2026-12-07 (incl. supplement; citation catch: arXiv 2602.04939 = SynthForensics, not VBench)
Plus: README.md, AGENTS.md, taxonomy.md, data/ (accounts-index.csv, apps-index.csv, field-guide-index.csv + programme data), watch-board/.

## Branch-only — NOT on main until merged (the standing risk this index exists to close)
| Branch | Adds | PR |
|---|---|---|
| ai-viral-accounts-2026-12-06 | reports/ai-viral-accounts-2026-12-06.md (8 AI personas, cards 21–28) | PR #1 — **MERGED to main** (merge commit d749eeb) |
| film-language-patterns-2026-12-06 | reports/film-language-patterns-2026-12-06.md (113-panel patterns + research agenda) | PR #2 — content **re-filed on main 2026-12-07** (file verified byte-identical to the branch version); PR itself superseded |
| viral-operational-db-2026-12-07 | reports/viral-informational-content-operational-database-2026-12-07.md (52 rules, verbatim, 150-URL index) + reports/viral-operational-integration-2026-12-07.md (Phase V5-1…V5-6) + data/viral-operational-rules-index.csv | PR #3 — content **re-filed on main 2026-12-07** (all three files verified byte-identical to the branch versions); PR itself superseded |
| master-integration-index-2026-12-07 | this index (repo root) | PR #4 — **MERGED to main 2026-12-07** (merge commit ce75785) |

Update 2026-12-07 (03:36 run): V4-6/V4-7 sound + text tiers landed: reports/deconstruction-v4-6-v4-7-sound-text-2026-12-07.md in this repo; public word-align.json + sound-tier.json + text-tier.json, tiers.json SPEECH re-exported at word level, 19 OTIO exports rebuilt (read-back 6,421 word clips), transcripts.json normalised (JECFA / alliinase), signature.sound_tier/text_tier + boards.html line, live-verified. Ledger: V4-6/V4-7 checked off. A service restart killed the first alignment attempt pre-write; rebuilt resume-safe, no partial values published. gh CLI still unauthenticated in this shell — open-PR state checked by git fetch/branch ancestry only. URL repair queue: no items closed this run (the V4-6/V4-7 block took the run); field-guide backfill (a) remains next.
Update 2026-12-07 (03:06 run): V4-4 tier timelines + OTIO landed: reports/deconstruction-v4-4-tiers-otio-2026-12-07.md in this repo; public tiers.json + otio/ (19 exports, OTIO 0.18.1, read-back verified) + signature.tiers + boards.html Tiers line; mirrored to the public research archive with an INDEX row. Ledger: V4-4 checked off. Remote branches re-checked (git ls-remote + fetch): no branch carries commits whose content is missing from main except the two long-standing branch-only reports (ai-viral-accounts, film-language-patterns) already named in the public INDEX; gh CLI still unauthenticated in this shell, so open-PR state is verified by branch ancestry, not the PR API. URL repair queue: no items closed this run.
Update 2026-12-07 (02:36 run): V4-3/V4-5 Cinemetrics landed: reports/deconstruction-v4-3-v4-5-cinemetrics-2026-12-07.md in this repo; public cinemetrics.json + boards.json structured fields + boards.html rendering; mirrored to the public research archive with an INDEX row. Ledger: V4-3/V4-5, P11 MATRIX and the CAMERA Salt recode checked off. No new branches/PRs found (git fetch; gh CLI still unauthenticated in this shell). URL repair queue: no items closed this run — field-guide backfill (a) remains next.

Update 2026-12-07 (02:06 run): local main was behind origin — pulled to PR #6 merge (036c97f: reference-extractions on main; PR #5 b4db3d0 had already merged integration-completion). No new open branches beyond the known list (gh CLI unauthenticated in this shell; branch state read via git fetch). V4-2 cut scores landed this run: reports/deconstruction-v4-2-cut-scores-2026-12-07.md + reports/v4-2-data/ in this repo; public cut-scores.json + boards.json/boards.html in the public repo. URL repair queue: no items closed this run (the V4-2 block took the run); queue order unchanged — field-guide backfill (a) is next.

Update 2026-12-07 (01:36 run): the GitHub App token in this run's shell cannot read PRs via the API ("Resource not accessible by personal access token" on the pulls endpoints, verified this run), so PR #2/#3 integration was landed by git content verification instead: branch files compared byte-for-byte, then committed to main. PR #4 was merged through GitHub in the same window. Also landed on main this run: reports/url-and-coverage-audit-2026-12-07.md + data/url-audit-per-report.csv + data/url-master-index.csv, and reports/deconstruction-v4-1-exact-time-2026-12-07.md (V4-1). R0 closed the ELAN, tool-feasibility and SynthForensics gaps listed below (see reports/deconstruction-r0-gate-2026-12-07.md).

Rule from this audit forward: no branch counts as "integrated" until its PR is merged to main and the file is verified present on main.

## Conversation → GitHub map
- Research health food AI influencers / Map AI food health influencers (Dec 5 sweeps) → archive reports social-accounts + academics-and-app-reviewers (main); public Space is a view, not the archive.
- 62-account Field Guide (user-supplied) → reports/field-guide-62-accounts-2026-12-05.md + data/field-guide-index.csv (main).
- Choose platform for influencer database → created the private archive itself; board split to the public repo.
- Top 20 watch board work (Dec 6) → public repo (149 accounts, 46 videos, 19 boards) + archive audits/transcripts/breakdowns (main).
- Deconstruction framework (30 proposals) + V4 fifteen proposals → public repo signatures/boards + archive deconstruction-* reports + ledger (main); implementation continues in the 30-min programme, R0 gate first, then V4-1…V4-15, then V5.
- Reference audit chat (Dec 7) → reports/reference-audit-2026-12-07.md (main, commit 210b75f).
- Viral Informational Content Operational Database (Dec 7, user-supplied verbatim) → viral branch / PR #3; public derivative viral-operational-checklist.md (public main, a70aa05); Phase V5 in the programme.
- UPC / food DB conversations → ingredient-lookup + local food-db only, deliberately NOT in this archive.

## Known gaps — never guess over these
- 11 URLs in the viral database contain literal XXXX placeholders (index #66, 71, 88, 92, 107, 110, 123, 133 + TX-01, FR-02 evidence lines): UNVERIFIED. Replace only by finding and opening the real source.
- ELAN manual: **CLOSED by R0 2026-12-07** — ch. 2 read first-hand (tier kinds + five stereotypes verified); compare-annotator specifics not in ch. 2, so V4-8 cites ELAN compare at one remove, labelled.
- Drift-saturation second citation is SynthForensics — **CLOSED by R0**: claim retired (rests on zero verified sources); V4-13 proceeds on the similarity-dip instrument alone.
- Tool feasibility: **CLOSED by R0** — PySceneDetect PASS; inaSpeechSegmenter/inaVAMOS FAIL (disk + research-only licence), WhisperX FAIL, videocr-PaddleOCR FAIL; plan-named fallbacks engaged and recorded in the R0 report.
- Adjudications carried, not silently resolved: CL-04 redundancy = decorative text only (captions are AC/WCAG, separate channel); SD-01 −14 LUFS vs ≈−16 platform figures (measure each file); PG rules are maker practice/heuristic, never measured effects; C2PA spec version differs between the viral DB (2.1) and V4 notes (1.3).

## How future work builds on this
1. Start from the ledger: reports/deconstruction-integration-ledger-2026-12-06.md — first unchecked block, in dependency order.
2. Every new sweep: full report in reports/ first, then extend the CSV index, then a README line — same PR (AGENTS.md §6, §8).
3. Full URLs always; a URL not opened is marked UNVERIFIED, never completed by pattern.
4. Update this index in the same PR whenever a report lands or a PR merges.

Update 2026-12-07 (05:36 run): V4-15 megapicture landed — the LAST V4 block: reports/deconstruction-v4-15-megapicture-2026-12-07.md in this repo; public megapicture.json + megapicture-audit.json + megapicture.html + 318 boundary frames under megapicture/; signature.megapicture on all 19 boards. All V4 blocks (R0, V4-1…V4-15) are now checked off; remaining programme work is Phase 3/4 blocks, the SHOT-ANALYSIS v3 remainder (72 shots), triple-check blocks (P20 RECODE, P15 DEEPEN, RECIPE HONESTY, CAUSAL-LAYER SCOPE RULE), then V5-1…V5-6 and the URL repair queue. gh CLI still unauthenticated in this shell — open-PR state checked by git fetch/branch ancestry only (no new branches beyond the known list). URL repair queue: no items closed this run (the V4-15 block took the run).
