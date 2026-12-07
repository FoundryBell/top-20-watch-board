# V4-12 / V4-13 / V4-14 — provenance, drift, comparability (2026-12-07)

Research date: 2026-12-07 (05:06 CT run). Method: byte scan of all 46 files in the public
repo's videos/ for C2PA/JUMBF markers; IPTC Digital Source Type vocabulary verified
first-hand at cv.iptc.org (scheme page: 20 terms, "Indicates from which source a digital
image was created") with term labels cross-read from search-result summaries of the
vocabulary; consecutive-frame global SSIM at 1 fps (90×160 luma, retained P17 SSIM
implementation) on the 9 AI-involved boards; views strings parsed exactly as recorded.
Script: ~/workspace/tools/v4_12_14_provenance_drift_comparability.py. Public dataset:
provenance-drift-comparability.json. Health claims: none made; counts are dated
snapshots from the board record (December 2026 deep pass).

## V4-12 — C2PA manifest states + IPTC source type

C2PA is logged as manifest STATES (spec 1.3), never as a value judgment:
- Byte scan, all 46 board-copy files: **0 JUMBF boxes, 0 `urn:c2pa` strings, 0 Content
  Credentials strings in any file.** The single raw `c2pa` substring in 20.mp4 sits
  inside compressed video data (surrounding bytes are non-structural) and is not a
  manifest. ffprobe on sampled files shows encoder Lavf — the board copies are
  re-encodes.
- Per board: embedded = **not found in board copy** (19/19); external = unknown;
  redacted assertions = n/d; ingredient count = n/d — the last three because the
  platform originals are not inspectable from here. Absence in a re-encode is
  no-evidence about the original, never a finding.
- Disclosure channel (platform AI label / in-video / bio / website): **n/d on all 19** —
  not recorded in the board record and not re-checked on platform pages in this run.
- IPTC Digital Source Type, analyst-assigned from each board's coded provenance class
  (a coding, NOT metadata read from any file; mapping rule + per-board basis in the
  dataset): digitalCapture ×9 (Parrish, Bowring, Pérez, Carvalho, TardiBabe, MassSpec,
  FoodScienceBabe, ALBY, FoodieFun); trainedAlgorithmicMedia ×6 (InsideBody,
  InsideYourBody, FoodActions, IYB Daily, AnatomyBite, Smart Food);
  compositeSynthetic ×2 (Gartner — human capture + CGI source; IHL — stock +
  animation); algorithmicMedia ×1 (Zack — human-authored CGI render, no trained-model
  generation evidenced in the record); screenCapture ×1 (Yuka — app-UI screen
  recording). The ad-hoc provenance labels are retained alongside; the IPTC term is
  the controlled-vocabulary layer, not a replacement of the evidence.

## V4-13 — similarity-dip seam location + hand drift log

- Instrument: consecutive-frame SSIM at 1 fps on the 9 AI-involved boards. VBench
  metrics were NOT used as the detector. The drift-saturation claim's second citation
  (arXiv 2602.04939) is SynthForensics, a deepfake-detection benchmark with no drift
  content — retired at R0; the claim rests on zero verified sources and is not cited.
- Deepest dip per board (SSIM to the previous 1 fps frame; a dip locates a candidate
  seam OR an adjudicated cut/scene change — it does not by itself prove drift):
  Zack 0.592 @ 3.5 s (no adjudicated cuts — a within-move dip); Gartner −0.203 @ 12.5 s;
  IHL −0.209 @ 25.5 s; InsideBody −0.106 @ 2.5 s; InsideYourBody −0.032 @ 8.5 s;
  FoodActions −0.155 @ 244.5 s; IYB Daily 0.007 @ 18.5 s; AnatomyBite −0.166 @ 27.5 s;
  Smart Food −0.125 @ 14.5 s. Full dip series (five deepest per board) in the dataset.
- Hand drift log: **zero codable entries from the boarded panel records** — panel
  action/continuity prose was re-checked for change/morph/drift language on all AI
  boards; every hit is a narrative change (healing tissue, appearing bacteria, labels
  appearing), not an artefact change. Object/character drift therefore stays **n/d**,
  consistent with P8 (panel-mean colour cannot prove object drift; no tracking
  instrument in the local files).
- Corpus hand-log entry one stands outside the boarded set: Nico Reeves' flag with
  11 stripes (wrong star count; two flags stacked in some videos) — entity/attribute/
  first-seen/changed-at/severity coded in the dataset, sourced to Upworthy
  frame-by-frame via reports/ai-viral-accounts-2026-12-06.md (second-hand, labelled).
  The post is an AI-card post, not one of the boarded 19, so no board signature
  carries it.

## V4-14 — comparability fields + recipe element tiering

Per board (signature.comparability + dataset):
- Post date: n/d (not in the board record) — 19/19. Scrape/record date: 2026-12-06.
- Followers-at-posting: n/d — no dated snapshot at posting time in the local files.
- Account median + breakout multiple: n/d — exactly one boarded post per account, so
  no account median exists in the corpus; multiples are computed only within one
  metric regime in any case.
- Views as recorded, numeric-parsed only where the string counts views/plays (never
  likes): 9/19 boards carry a numeric view/play count — Parrish 2,090,000,000; Zack
  255,900,000; Gartner 85,100,000; Bowring 14,200,000; InsideBody 7,900,000; Pérez
  1,400,000; Carvalho 1,537,558; InsideYourBody 1,184,321; IHL 194,300. TardiBabe's
  record is likes-only (240K likes; views n/d) and is never converted.
- Metric definition per board, by platform: YouTube Shorts views = any start/replay
  with no minimum watch time from 2025-03-31 (YouTube Help, verified first-hand at
  R0; the pre-change metric survives as Engaged views); YouTube long-form views;
  TikTok plays; Instagram likes ≠ views; Facebook as recorded. Metric regime per
  Shorts post: n/d — post date is n/d, so pre/post 2025-03-31 cannot be determined.
  This closes the METRIC REGIME amendment: every outcome number now carries its
  definition, and no breakout multiple is computed across regimes.
- Documented breakouts belong to non-boarded AI-card posts and are filed as such:
  Ken Remedie "Comment 'GUT'" 4.3M views, 52× his usual (Klint, via the watch-board
  card); WhisperMaddie 22.8M breakout against AIPopDB's Nov 2026 average of 18.9K
  views/video over 176 posts — the plan's ≈1,200× is the ratio of those two recorded
  numbers, not a median-based multiple, and is labelled so.
- Recipe element tiering (observed n=1 / replicated ≥3 independent / tested = a
  corpus variant lacking the element, per the FRAPA/C21 repeatability definition in
  the reference audit): the AI Anatomy Template's three non-negotiables (same body /
  same route / same order) are **replicated** across 6 independent swarm boards;
  every other recipe's elements are **observed (n=1)**; **no element is tiered
  tested** — no controlled variant pair is coded in the corpus. Recipe 9 (Ambient
  Accident) states in its own text that it is not a format; tiered accordingly.
- All cross-post reading is associational only, with corpus scope n=19.

## Render + verification
boards.json signature.provenance_v4 + signature.comparability on all 19 boards,
signature.drift_v4 on the 9 AI boards; boards.html gains a "Provenance, drift &
comparability (V4-12/13/14)" line per board plus a standard-section paragraph.
Live-site screenshot verification follows in the run record (ledger check-off).
