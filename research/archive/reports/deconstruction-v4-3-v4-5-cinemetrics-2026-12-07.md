# V4-3/V4-5 — Cinemetrics tables + field redefinitions
Date: 2026-12-07. Method: rule-based computation over the published panel record
(boards.json, 113 shots / 19 boards) and the V4-2 adjudicated candidate list
(cut-scores.json). Script: ~/workspace/tools/v4_3_5_cinemetrics.py (retained).
Dataset: cinemetrics.json in the public repo; structured fields per shot in
boards.json (size_structured / angle_structured / camera_structured /
transition_structured); signature.cinemetrics per board; rendered on boards.html.

## Three separate tables (V4-3)
- SHOTS = human logged panels. n/ASL/median/SD/min/max + full sequence per board.
  Panel ASL range: Bowring 4.143 s (n=7, SD 1.641) to Carvalho 87.3 s (n=10, SD 20.189).
- BEATS = detected-shot intervals between V4-2 adjudicated cut/jump-cut timestamps
  (0 and PTS duration as bounds). Carvalho: 127 intervals, ASL 6.877 s, median and SD
  in the dataset — a different object from its 10 panels, never mixed with them.
  Zack and ALBY: 1 interval each (no adjudicated cut) — ASL = file duration.
- EVENTS = stored text_events count per board (timing n/d until the V4-7 OCR tier)
  + timed caption-pop/overlay candidates from V4-2 (Perez 6/6 timed; Carvalho 3;
  Foodactions 4; TardiBabe 1; all other boards 0 timed).

## Scale shares + full matrix
Per-shot (panel count) and per-second (duration-weighted PRIMARY scale of each
panel; a panel's secondary scale dwell is n/d) shares per board, plus the FULL
scale transition matrix per board (not top-3 — this also closes the triple-check
P11 MATRIX block). RECONCILIATION: the triple-check per-second shares (public
commit 0b9b4f9; generating method not retained in either repo) differ from the
stated primary-scale rule on 7/19 boards (Zack, Gartner, Carvalho, InsideYourBody,
Foodactions, AnatomyBite, SmartFood — e.g. Carvalho stored MS 45 / FS 45 / ECU 10
vs recomputed MS 35 / FS 65). The stated rule governs from this run; the stored
value and the recomputed value are both filed per board in
signature.cinemetrics.scale_share_reconciliation. fingerprint.scale_mix_pct is
relabelled as a per-shot (panel) count share.

## Field redefinitions (V4-5)
- SIZE: primary + secondary scale, anatomical cut-line anchor per scale class
  (ECU = detail inside the subject; CU = head-and-shoulders; MCU = chest-up;
  MS = waist-up; FS = full body; WS = environment as subject), and
  subject_height_ratio = n/d on all 113 shots — no segmentation/tracking
  instrument exists in the local files and a panel still is one frame, not the
  shot. Every scale field carries "relative to copy framing" (Salt's
  transfer/cropping caution). Automated scale classification was NOT used
  (MovieShots close-up accuracy ~84.5% is the standing caution).
- ANGLE split into viewpoint / height / subject orientation. Corpus (113 panels):
  viewpoint stated on 75 — frontal 71, overhead 3, profile 1, unstated 38;
  height stated on 41 — eye level 32, child-height eye level 6, overhead/bench 3,
  unstated 72; subject orientation n/d (not stated separately in panel strings;
  V4-4 tier pass). The old combined "frontal + eye-level" tally conflated two
  axes and is retired.
- CAMERA split into movement / mechanism (physical / generator-simulated CGI-AI /
  digital still-graphic-screen) / subject movement (n/d, V4-4). Salt's rule
  applied: movement counts only for >10° pan/tilt or true translation.
  Corpus: 18/113 panels count (push-in, pull-back, tracking on physical or
  generated scenes); 95 excluded — static/locked-off 74, handheld micro-motion 14,
  digital zoom on stills 3, push-in on still/graphic sources 4. The old
  per-board camera_moving_pct counted handheld and is not a Salt share.
- TRANS: join mechanism separated from relations. Mechanisms across 113 panels:
  cut 64, end 19, continuous (CONT 10 + section beats 7 + overlay beats 5) 22,
  jump cut 5, dissolve (panel label) 3. Total 113.
  Bordwell–Thompson relations per join: graphic (scale held/changed, measured
  from the panel pair) and rhythmic (incoming duration vs board median) coded;
  spatial = n/d (panel continuity is prose, recoded in V4-4); temporal coded
  only where the mechanism states it (jump cut = ellipsis; continuous = no join;
  plain cut = n/d).
- Murch: stored as an ordinal ranking (1 emotion … 6 3D space) with a
  sacrificed_first field per join (jump cut: 3D spatial continuity, rank 6,
  spent first). His percentages are NOT used as weights anywhere in this pass.

## Limits
Panel durations are whole-second published strings; detected-beat statistics are
the exact-time layer. Spatial/temporal Bordwell relations, subject movement,
subject orientation and subject-height ratio ship n/d with reasons, per the
programme discipline — they are V4-4/V4-7 work, not inventions here.
