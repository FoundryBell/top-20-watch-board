# Viral Operational Database — integration map (2026-12-07)

Companion to `reports/viral-informational-content-operational-database-2026-12-07.md`
(the supplied database, verbatim) and `data/viral-operational-rules-index.csv`
(52 rules, machine-readable). Written by Muse personally, 2026-12-07, on Yogi's
order to integrate the database into the health / food / AI / influencer work
and its actionable scheduled tasks, in parallel with the running 12-hour
deconstruction programme (`deconstruction-12h-programme`, every ~30 min).

## How it lands: new ledger phase V5

The database does not replace the deconstruction framework (30 proposals) or
the V4 blocks (15 proposals) — it is the **operational layer above them**: V4
measures the corpus exactly; this database says what the measurements mean
against external evidence, and what a maker changes. It enters the programme
ledger as **Phase V5**, taken by the scheduled programme after the V4 blocks,
in this order:

- **V5-1 Cognitive load (CL-01…05).** New per-board fields: novel-element
  count per shot (visual + auditory + text, counted separately), channel-
  conflict moments per minute (cap ≤3, CL-05), target WMC band declared per
  format (CL-02 — a declaration, not a measurement). Redundancy coding
  (CL-04) applies to *burned-in decorative text only* — see adjudication A.
- **V5-2 Attention & first frame (AT-01…05).** Face-to-frame ratio measured
  on frame 0 of all 46 videos (≥15% rule, AT-02); eyes-visible / gaze-at-lens
  coded for presenter-led posts (AT-01). Thumbnail rules (AT-03) are PG
  heuristics — recorded as the accounts' apparent practice, never as effects.
  AT-05 (thumbnail × title interaction) adds two fields to the Most Viral
  table: cover complexity (low/high) and title sentiment.
- **V5-3 Retention & platform (RT-01…05, PL-01…04).** The corpus has no
  access to the accounts' real retention curves, so RT-01…03 ship as the
  **diagnostic vocabulary** for any curve Yogi or a maker supplies, and as
  design constraints on the board's own format recipes — never as claims
  about these 46 posts. RT-05's loop criteria join the existing P17 loop
  metrics (SSIM/dE2000 already measured for all 46): add first/last-frame
  composition-rhyme coding. PL-03/04 set the per-platform objective field
  every recipe must declare (completion for TikTok/Douyin, watch time for
  Shorts) — this is MC-01's platform line.
- **V5-4 Cuts, sound, text (JC-01…03, SD-01…04, TX-01…04).** JC's
  seamless/overlapping distinction is a **join-mechanism axis** and folds
  into V4-5's TRANS definitions (alongside Bordwell–Thompson relations) —
  coded per join on the 19 boards, with frequency per 10 s (JC-02 boundary:
  overlapping ≤1/10 s). SD extends V4-6's sound tier: per-file LUFS-I/dBTP
  against the −14/−1.0 target (see adjudication B), ducking depth under
  voice from the ebur128 series V4-6 already produces, BPM-to-cut alignment
  reusing the P14A beat grid (with its R0 sensitivity caveat), sound-source
  cross-category spread coded for the trending sounds in the corpus (SD-04).
  TX extends V4-7's text tier: CPS computed per caption line from OCR +
  word timings (≤20 cap, TX-01), line-count field (TX-02), safe-zone
  violation flag per board against the conservative all-three band
  (288 top / 672 bottom / 120 left / 300 right, TX-04).
- **V5-5 Narrative & motion (NS-01…05, MF-01…03).** E/I/P/R coding joins
  V4-3's beats table (per boarded post: pattern E+I+P+R+ / E+I+R+ / chain /
  other, Linker flag separate, NS-02). NS-03's three small-story codes
  (situational embeddedness, audience awareness, temporal openness) are
  interpretive variables — codebook + second-coder discipline exactly as
  V4-8/V4-9 already require for hooks and gaps; NS-04's gap rules are the
  same ledger V4-9 keeps, now with the inverted-U size field (small /
  moderate-solvable / large) and the ≤80%-of-runtime close deadline.
  NS-05: reward schedule is a descriptive code only — the causal virality
  claim is explicitly not carried. MF: easing type coded per animated
  element on AI boards (MF-01), decorative-motion flag (MF-02), fps field
  already exact from V4-1 (MF-03's 60 fps line is a production rule for
  future fleet content, not a corpus judgement).
- **V5-6 Remix, search, friction, provenance, accessibility (RM, SE, FR,
  PV, AC) + the MC checklist as the standing per-post gate.** RM-01/02
  code any duet/stitch in the corpus and govern fleet remix choices.
  SE-01…03 add the four-layer keyword check to each boarded post (spoken
  ≤10 s / on-screen ≤5 s / caption / hashtag count 3–5). FR-01 classifies
  each of the 19 formats friction-sensitive vs friction-resistant; FR-02
  codes hook valence vs payoff valence per post. PV-01/02 extend V4-12:
  add platform AI-label and synthetic-element-inventory fields; note the
  source cites the C2PA **2.1** explainer while the programme's binding
  note cites spec 1.3 manifest states — V5-6 records both and uses the
  2.1 `digitalSourceType` vocabulary for the typed field. AC-01/02 set
  each boarded post's caption tier (0–3) from the V4-7 text tier plus
  speaker-ID presence — the board's own transcripts already carry speaker
  turns, so tier ≥2 is checkable today. **MC-01…03 become the standing
  checklist printed on every format recipe**: declarations before, the
  seven measurements during, the curve diagnosis after.

## Adjudications (flagged, not silently resolved)

- **A. CL-04 vs captions.** The redundancy principle (with its 2026
  replication caveat, carried in the database itself) governs decorative
  burned-in text that duplicates narration. Accessibility captions are a
  standards requirement (AC-01/02, WCAG 1.2.2), not redundancy. Board
  coding therefore keeps two separate text channels — TEXT (decorative,
  CL-04 applies) and CAPTION (accessibility, AC applies) — which is
  exactly the split V4-4's tier schema already makes.
- **B. SD-01 loudness.** −14 LUFS-I / −1.0 dBTP is the maker's master
  target; the same index (#95–99) reports platforms normalising toward
  ≈−16 LUFS. Both are recorded; V4-6/V5-4 measure each file's actual
  LUFS-I and report the number, and no board line will claim a platform
  target the platform has not published.
- **C. PG weight.** Every PG rule (AT-03, RT, PL-01/02, SD, SE, FR-02…)
  is practitioner evidence. On the public board these may appear only as
  "what the format does" or "the heuristic the maker appears to follow",
  never as measured effects — the programme's standing discipline
  (interpretive/causal lines are hypotheses with corpus scope) governs.

## Cross-conversation resource inventory (verified against this repo, 2026-12-07)

Everything the health / food / AI / influencer conversations produced, and
where it lives in GitHub — checked file by file against this archive:

| Conversation (Dec 5–7) | Material | In this repo |
|---|---|---|
| Research health food AI influencers | Cross-platform account sweep, Taxonomy A–F, ecosystem analysis | `reports/social-accounts-2026-12-05.md` + key findings; `taxonomy.md`; `data/accounts-index.csv` |
| Map AI food health influencers | 62-account Field Guide (grew database 20 → 53 accounts) | `reports/field-guide-62-accounts-2026-12-05.md`; `data/field-guide-index.csv` |
| Choose platform for influencer database | Archive decision (GitHub = vault, separate from app build); academics + app reviewers; apps market report | `reports/academics-and-app-reviewers-2026-12-05*.md` (3 files); `reports/health-apps-market-report-2026-11-20.md`; `data/apps-index.csv` |
| Build influencer AI health work plan | Watch board programme: expansion to 149 accounts, AI-persona cards 21–28, top-5-per-account dossier, transcripts, storyboards, film-language patterns, deconstruction framework + V4 + reference audit | `reports/account-expansion-2026-12-06.md`, `reports/top5-per-account-2026-12-06.md`, `reports/transcripts-2026-12-06.md`, `reports/deconstruction-framework-v3-2026-12-06.md`, `reports/deconstruction-integration-ledger-2026-12-06.md`, `reports/reference-audit-2026-12-07.md`, audits ×5, standards ×2, workbook; public repo `FoundryBell/top-20-watch-board` (live site) |
| Find free UPC ingredient datasets | Food/product DB + external dataset evaluation | Separate by design (archive rule 1): `~/workspace/food-db/` + the public `ingredient-lookup` repo — **not** in this archive, deliberately |
| This conversation (Dec 7) | Viral Informational Content Operational Database (52 rules, 150-URL index) | `reports/viral-informational-content-operational-database-2026-12-07.md` (verbatim) + this map + `data/viral-operational-rules-index.csv`; public checklist in `FoundryBell/top-20-watch-board` |

Known gaps carried openly: PR #1 (AI-viral accounts addendum branch) and the
film-language-patterns branch were still unmerged at last check; the 11
placeholder URLs in the new database (see its integrity notes); ELAN manual
still unverified first-hand (owed by R0).

## Verification owed (continuous, per Yogi's order)

1. Each V5 block, when the programme takes it, verifies its family's
   primary PR/ST sources first-hand before coding (the R0 pattern).
2. The 11 placeholder URLs are to be replaced only if the real sources are
   found and opened — never by guessing a URL.
3. Every number the V5 blocks put on the public board is screenshot-verified
   live by Muse personally before it is reported (standing rule).
