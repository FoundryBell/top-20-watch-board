# V5-3 Retention & platform (RT-01…05, PL-01…04) — deconstruction programme
Date: 2026-12-07 (14:06 CT run). Method: Muse personally, no delegation. Script
~/workspace/tools/v5_3_retention_platform.py; public dataset
retention-platform-v5.json; boards.json signature.retention_platform_v5 x19;
recipes-17.json §9 gains pl_objective_declaration_v5 x9; boards.html renders a
Retention & platform (V5-3) line per board.

## Source verification first-hand (R0 pattern, this run)
- RT-03 / RT-04 / PL-01 / PL-02 VERIFIED: the supplied TikTok heuristics page
  (github.com/sergebulaev/tiktok-skills, algorithm-heuristics.md) was opened in
  full 2026-12-07. It states completion as the heaviest input ("A 20-second
  video watched fully beats a 90-second video watched halfway"), the exact
  PL-02 signal order (completion highest > rewatch very high > share/save high
  > comment medium-high > follow high long-term > like low; swipe-away <2 s
  heavy penalty), "No intro. Logos, greetings, and slow zooms in the first
  second are the top completion killers", and "a rewatch counts almost like a
  fresh view". Status stays PG — the page itself says reported numbers are
  community-measured, not officially confirmed.
- RT-01 / RT-02 PARTIAL: the supplied Glama/WhisperCUT URL was opened — the
  page exists but the blob content did not load in the text fetch ("Loading
  blob content..."), and search found no WhisperCUT retention text. The six
  shapes and the drop-point table are carried as database text (PG), not as
  first-hand verified content.
- RT-05 UNVERIFIED: the supplied ReelMind URL returned 404. Search found a
  different ReelMind loop article (ending frames must match the initial frame
  state) — a different document, so the supplied source stays UNVERIFIED.
- PL-03 / PL-04 UNVERIFIED: the supplied ACM URL returned 403 (a standing
  corpus pattern) and search did not surface the paper. The Douyin-completion /
  Shorts-watch-time divergence is carried as database text (labelled PR in the
  database); objectives ship as DECLARATIONS, not verified findings.

## Fielded / measured
- RT-01/RT-02: curve shape coded on 0/19 — no retention curve exists for any
  boarded post in the local files (P10 ships n/d for the same reason). The six
  shapes and eight drop-point fixes ship as diagnostic vocabulary in the
  dataset only, for any curve a maker later supplies; they are never claims
  about these posts (integration-map instruction for V5-3, honoured).
- RT-03 proxies (measured, from existing instruments): hook-window boundary
  class + channels active 0–3 s + first aligned word carried per board from
  signature.hook_audience / word-align.json. Retention at 3 s ships n/d x19 —
  the 80%-at-3 s threshold cannot be evaluated without a curve.
- RT-04: loop-point-within-3 s-of-payoff ships n/d x19 — the V4-9 gap ledger
  stores outcome, not payoff close timestamps, so no payoff time exists to
  measure the window against.
- RT-05 composition rhyme (stated rule: first vs last panel primary scale
  token equal): rhyme on 7/19 (Perez, Carvalho, MassSpec, FoodActions,
  FoodScienceBabe, ALBY, FoodieFun), no rhyme on 12/19. This sits alongside
  the measured P17 loop values per board (SSIM/ΔE as reconciled at V4-1);
  scale rhyme alone is not a loop finding — only ALBY classes seamless on the
  measured instrument among the rhyme set. Audio seam match n/d x19 (no seam
  waveform instrument in the local files).
- PL objectives (declarations, MC-01 platform line): TikTok boards (5) =
  completion; YouTube Shorts boards (6) = watch time + engagement; YouTube
  long-form (2, Carvalho/FoodActions) = watch time + engagement as declared
  from PL-03's YouTube line, with the Shorts duration band marked n/a;
  Instagram/Facebook boards (6) = n/d — PL-01…04 state no objective for those
  families and none is inferred. PL-03's 30–45 s Shorts band checked
  arithmetically on the 6 Shorts boards: 3 inside (Zack 31.031 s, Gartner
  37.9 s, AnatomyBite 33.1 s), 3 outside (Parrish 59.293 s, MassSpec 59.993 s,
  InsideYourBody 75.667 s) — a rule application, not an effect.
- PL-01/PL-02 carried per adjudication C: apparent maker practice / heuristic
  only, never measured effects.

Health claims: none made; form only. PG/PR status per rule is carried in
data/viral-operational-rules-index.csv unchanged.
