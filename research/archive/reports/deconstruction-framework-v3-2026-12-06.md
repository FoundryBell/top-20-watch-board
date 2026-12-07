# Deconstruction framework v3 — the 30-proposal integration (2026-12-06)

Method: Yogi supplied the full 30-proposal framework (Proposals 11–30 in the supplied text,
referencing 1–10 from the earlier strata) with the order: integrate all of it explicitly and
granularly, work continuously for 12 hours, personally. This file records what was integrated,
where, and by what instrument or rule. The integration ledger (same folder) tracks the phases.

## What the framework adds (its own diagnosis, kept)
The storyboard framework could describe what a post IS but not why a formal choice works,
under what platform conditions, for which audience, and with what decay curve. The 30
proposals add seven strata: I Image track (P11 scale taxonomy + distributions + vertical
exception; P12 transition taxonomy beyond cut/dissolve — correspondence + cognitive function;
P13 text typography, reading time, safe-zone geometry) · II Sound track (P14 BPM/structural
fit/sonic branding; P15 synthetic voice as a formal variable) · III Platform layer (P16
completion rate as master variable; P17 loop engineering measured; P18 trend lifecycle and
the 72-hour horizon) · IV (P19 AI provenance + C2PA; P20 accessibility/caption layer; P21
cross-platform differentiation) · V Attention & cognition (P22 hook + pattern-interrupt
taxonomy; P23 information density + dual cognitive pathway) · VI Search (P24 four-layer SEO
stack; P25 Creative Center trend state) · VII Audience & culture (P26 comment sentiment +
engagement–sentiment gap; P27 Hofstede/Hall cultural variation; P28 duet/stitch remix
mechanics; P29 thumbnail/cover analysis) · P30 the unified 17-section format-recipe schema.
Sources as supplied in the framework text (Salt/Cinemetrics; FRAPA; J-STAGE and MPI
transition studies; Scientific Reports speed-watching studies; Emplifi loop study; TikTok
newsroom C2PA; Publicis/TikTok 72-hour horizon; the Engagement–Sentiment Gap study) — full
URLs are recorded in the framework text itself, held with this file's programme records.

## Phase 1 integration (2026-12-06 evening, computed, live on boards.html)
Every board in boards.json now carries a `signature` object:
- P11: per-scale ASL (mean duration per Salt scale) + top scale transitions (Markov pairs).
- P12: transition mechanical mix + correspondence (high/low) + cognitive function
  (continuity/elision/fluency-reset/terminal), coded by rule: CONT and in-scene CUT = high/
  continuity; JUMP CUT = high/fluency-reset; DISS = low/elision; END = terminal.
- P1B loudness (pulled forward from Phase 2): LUFS-I + LRA via ffmpeg loudnorm analysis.
  Board range: −12.1 LUFS (Zack) to −26.0 LUFS (Perez) — a 14 LU spread the platforms will
  normalise very differently.
- P17: loop metrics — first vs last frame global SSIM + mean CIEDE2000 (own numpy
  implementation). Perez 0.943 (locked shot returns to itself), ALBY 0.881; all others < 0.65:
  no other boarded post is visually looped, whatever its other virtues.
- P22: hook trigger class per board (from the verified viewing record) + time-to-first
  interrupt from ffmpeg scene timestamps (Smart Food 0.17s, Foodie Fun 0.13s, FoodActions
  39.5s, FSB 32.9s) + interrupt density per 10s.
- P23: information-density proxy (speech words/s + text events/s + detected changes/s),
  dual-channel share (% shots where speech and text both carry content), channel-conflict
  flag (Perez = conflict by design: captions carry the tree, speech carries the talk),
  dual-pathway class by stated thresholds (Bowring, FSB, Foodie Fun = overload-prone).
- P29: poster colourfulness (Hasler–Süsstrunk) + edge density.
- P15/P19/P20/P21/P28 coded layer: voice provenance per board (human / TTS / none, engine
  n/d — never guessed), provenance class (human-captured / AI-generated / hybrid), C2PA
  recorded as absent in board copies (re-encodes; originals not inspectable from here),
  accessibility tier by rule, platform tag + completion-design class, remix class
  (Gartner = reaction/PiP; all others original).
- P14 BPM: field present, value "pending (Phase 2, librosa)" — librosa is not installed;
  no substitute metric invented.

## Phases 2–4
Tracked in deconstruction-integration-ledger-2026-12-06.md; a scheduled run every ~2 hours
advances them for 12 hours from 2026-12-06 22:30 CT and reports to the originating chat.

## Addendum — careful re-read (2026-12-06 22:40)
Three corrections of emphasis the re-read forced:
1. The framework's core demand is CAUSAL, not descriptive: each measured parameter must
   carry its predicted effect and the conditions (platform, audience, decay) under which
   it holds. Phase 1's signatures are the instrument layer; the predicted-effect layer is
   now an explicit ledger block (Phase 3).
2. P30 s.1 temporal signature requires distributional shape (CV, lognormal sigma,
   first-sixth ratio), not just ASL/MSL — now computed (see ledger).
3. P30's 17 sections, enumerated: 1 Temporal, 2 Scale, 3 Transition, 4 Sonic, 5 Text,
   6 Motion, 7 Hook, 8 Cognitive, 9 Platform, 10 Discoverability, 11 Provenance,
   12 Accessibility, 13 Audience, 14 Cultural, 15 Remix, 16 Lifecycle, 17 Outcome.
   A recipe is complete only when all 17 sections exist (values may be n/d with reasons).

## Addendum 2 — TRIPLE-CHECK AUDIT (2026-12-07 00:45, on Yogi's order)
Every proposal re-checked against what is actually integrated. Status key:
INTEGRATED (measured/coded + rendered) · PARTIAL (real but incomplete or approximate) ·
MISALIGNED (present but not what the proposal specifies) · QUEUED (ledgered, not yet done).

- P11 Scale: PARTIAL -> improved. Was: panel-share histogram + per-scale ASL + top-3
  transitions. Caught by V4-3 and fixed 2026-12-07: per-SECOND scale shares added (panel
  shares retained, labelled). NEW: scale grammar classification computed — and it CORRECTS
  a recipe: Zack's film is scale-OSCILLATING (figure FS <-> wound CU/ECU), not monotonic
  "escalating magnification"; escalation happens WITHIN each process stage. Recipe text
  must be amended (Phase 4 block). Full transition matrix (not top-3) still QUEUED.
- P11C Vertical axis: QUEUED (Phase 3). Not present in any signature yet.
- P12 Transitions: PARTIAL. Correspondence was coded by transition TYPE alone (CUT=high),
  but the proposal's correspondence is a property of the JOIN (same subject/space vs new
  scene), and V4-5 adds Bordwell's four relations (graphic/rhythmic/spatial/temporal) as
  the richer coding. Current coding is a first approximation; the relation-based recode
  is QUEUED in the V4 schema work. Predicted-effect lines: QUEUED (causal layer block).
- P13 Text geometry: QUEUED (Phase 3 + V4-7 OCR). Nothing integrated yet beyond TEXT
  quotation and text-event counts.
- P14 Sound structure: PARTIAL. BPM + buckets + beat-cut alignment INTEGRATED (P14A run).
  Structural fit (hook's musical section, sound provenance, cross-domain spread): QUEUED.
  Note the confluence: alignment % is the coarse form of V4-6's per-cut beat offsets.
- P15 Voice: PARTIAL. Provenance coded; speaking rate measured (wps). Pitch register and
  prosodic variability NOT coded — but they are computable (librosa pyin F0 median + F0
  dispersion) now that the BPM venv exists: new ledger block added.
- P16 Completion: PARTIAL. Design class coded from duration/loop only; recipe-level
  targets + the survival method for non-negotiables QUEUED (Phase 4). See P30 note on
  element tiering — the recipes' "non-negotiables" are currently n=1 observations and
  must be labelled as such until replicated/tested (V4-14). Only the swarm recipe is
  replicated (>=3 independent posts).
- P17 Loop: INTEGRATED for 19 boards (SSIM + dE2000 + class); extension to 46 videos
  QUEUED behind V4-1/V4-2 (timeline dependency, correctly re-ordered by the work-plan
  chat); loop length + replay multiplier QUEUED.
- P18 Lifecycle: QUEUED (Phase 4); saturation/half-life will be n/d-with-reason for most
  formats — no lawful instrument in the local data. Adaptability score IS codable from
  the mechanic type (sound/transition/formula travel; premise decays) — Phase 4.
- P19 Provenance: PARTIAL. Classes coded in ad hoc vocabulary; V4-12 requires IPTC
  Digital Source Type vocabulary + "manifest found: yes/no/unknown" as a separate axis
  from disclosure channel. Migration QUEUED. Current C2PA wording ("absent in board
  copies") is accurate for the copies and says nothing about originals — kept, with the
  V4-12 inference warning attached in Phase 3.
- P20 Accessibility: MISALIGNED. My rule tiers do not implement the proposal's 0-3
  definitions (speaker ID + non-speech information are the discriminators). Recode block
  added: tiers recomputed from panel evidence (caption presence per board is documented;
  speaker-ID and non-speech-info coded from the boards' SOUND/TEXT fields).
- P21 Cross-platform: PARTIAL. Platform tag + per-platform parameter reporting exist for
  single-platform copies; same-format cross-platform pairs mostly do not exist in the
  corpus -> the split will be n/d-with-reason except where a format genuinely spans
  platforms (the swarm). Stated plainly in Phase 4.
- P22 Hooks: PARTIAL. Trigger class + first-interrupt + density INTEGRATED, but the
  trigger class is a single-coder interpretive label presented without a reliability
  statement. V4-8 supplies the method (written codebook, 3-channel coding at 0-3s,
  inter-coder alpha) and a draft codebook that overlaps mine (anomaly ~ surprising
  image; question ~ provocative question). Alignment + reliability labelling QUEUED;
  until then hook_trigger must be read as interpretive, and the render should say so.
- P23 Cognition: PARTIAL. Density proxy + dual-channel share + pathway class INTEGRATED;
  the true three-channel redundancy index and WM-load count QUEUED (Phase 3). Also the
  proxy's "semantic units" are operationalised as words+text-events+changes per second —
  a stated operationalisation, not the proposal's semantic unit; the standard records it.
- P24 SEO: QUEUED (Phase 4). Spoken/on-screen keyword inventories are derivable from
  transcripts + TEXT fields; hashtag tiers and search-intent classes codable; search
  volumes n/d (no instrument).
- P25 Creative Center: QUEUED -> likely permanently n/d for these historical posts; the
  framework's own source notes trend data decays fast and is "largely useless for
  post-hoc analysis". Recorded as a finding, not a failure.
- P26 Sentiment: QUEUED. Only where comments are publicly readable without login;
  otherwise n/d. Needs V4-14's controls (followers, age, account median) to mean anything.
- P27 Culture: QUEUED (Phase 4). Language stored; Hofstede/Hall tags + glocalisation
  strategy codable from the record for the non-English boards (Perez ES, and Douyin-origin
  material in the wider corpus).
- P28 Remix: PARTIAL. Gartner coded (reaction/PiP); conversational move + source
  visibility + response latency not yet coded even for Gartner. QUEUED (Phase 3).
- P29 Cover: PARTIAL. Colourfulness + edge density INTEGRATED; cover type, face presence,
  text concreteness, cover-text sentiment, grid/search safe-zone compliance QUEUED (Phase 3).
- P30 Schema: QUEUED (Phase 4, now via V4-4 tiers + OTIO as the vehicle). The 17 sections
  are enumerated in Addendum 1; recipes gain element tiering (observed/replicated/tested).

## Self-catches against earlier claims (the audit's real yield)
1. "Detects ZERO cuts" (deepest audit language) overclaims: a slow morph is built to sit
   under a hard-cut threshold. Correct language: "no boundary found by [detectors],
   adjudicated" — V4-2 implements this; earlier board form lines carry the old wording
   until the V4-2 pass rewrites them.
2. Murch's Rule of Six percentages are presented on boards.html as weights; Murch himself
   calls them slightly tongue-in-cheek (V4-5). Reframe as an ordinal sacrifice record in
   the Phase 4 schema pass.
3. The Zack recipe's "every sentence opens a question" is not literally true of the
   stitches transcript (zero explicit question marks — V4-9). The gaps are IMPLIED;
   the gap ledger will record explicit vs implied separately and the recipe will be
   reworded to match the ledger.
4. The board's outcome numbers mix metric definitions (YouTube views post-2025-03-31
   count starts/replays; TikTok plays; IG likes in places) — P30 s.17 needs a
   metric-definition field per post (V4-14). Not yet present.
5. Frame counts in boards derive from an assumed ~30 fps; several files are 29.97 or
   24 fps (V4-1) — frame figures for those boards are overstated until V4-1 lands.

## Confluence map (where the proposals meet — the integrated reasoning)
- ONE TIMELINE: V4-1 exact time is the denominator of ASL (P11), beat alignment (P14),
  loop windows (P17), temporal shape (P4/P30 s.1) and gap timing (V4-9). Fix time first;
  every stratum inherits the correction.
- TRANSITION = RELATION: P12's correspondence/function and V4-5's Bordwell relations are
  one coding at two resolutions; jump-cut fluency (P12) IS graphic/rhythmic dominance
  (V4-5) described from the viewer's side.
- HOOK = COVER = FIRST FRAME: P22 (feed surface), P29 (grid/search surface) and V4-15's
  t=0-aligned cross-post stack measure the same object on different surfaces.
- GAP LEDGER IS THE CAUSAL BRIDGE: V4-9's opened/closed gap pairs are the mechanism that
  P16's completion target and P30 s.17's outcome signature need; description (storyboard)
  connects to causation (completion) only through logged gaps.
- VOICE IS PROVENANCE YOU CAN HEAR: P15 (sonic variable) and P19/V4-12 (provenance) —
  TTS detection is both a sound-tier fact and a synthetic-element inventory entry.
- DRIFT PIPELINE: P8 panel dE (coarse) locates candidate seams; V4-13's adjacent-frame
  dips + hand log (entity/attribute/first-seen/changed-at/severity) document them. One
  pipeline, two resolutions — same pattern as BPM vs per-cut beat offsets (P14 x V4-6).
- NORMALISATION MEDIATES EVERYTHING HEARD: P1 loudness deltas mean the delivered sonic
  signature (P14/P15) is platform-transformed; a recipe's sound spec must state the
  platform target, not the file value (P21 x P1).
- OUTCOME NEEDS CONTROLS: P26 sentiment and P18 lifecycle are uninterpretable without
  V4-14's baselines (account median, breakout multiple, post/scrape dates, metric
  definitions). The audience stratum sits downstream of the comparability stratum.
- SATURATION SELECTS FOR MECHANICS: P18's adaptability (sounds/transitions/formulas
  travel; premises decay) predicts which recipe elements can be "replicated" tier —
  lifecycle and element-tiering are the same judgment at different scales.
