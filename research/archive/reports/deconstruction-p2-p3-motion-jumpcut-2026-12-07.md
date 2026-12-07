# P2/P3 — CameraBench-style camera primitives + jump-cut sub-typing (2026-12-07)

Research date: 2026-12-07. Method: stated-rule mapping of the V4-5
camera_structured coding (boards.json, 113 shots) onto the CameraBench
primitive taxonomy; jump-cut sub-typing from V4-2 adjudicated verdicts +
panel transition records, with the audio axis read from the V4-6 aligned
word stream. Script: tools/p2_p3_motion_jumpcut.py. Public dataset:
motion-jumpcut.json; boards.json signature.motion_jumpcut ×19; boards.html
"Motion & jump cuts (P2/P3)" line per board.

## Sources verified first-hand this run
- CameraBench project page (Lin et al., "Towards Understanding Camera
  Motions in Any Video", NeurIPS 2025 Datasets & Benchmarks Spotlight),
  opened 2026-12-07: https://linzhiqiu.github.io/papers/camerabench/ —
  taxonomy built with cinematographers; groups include translation,
  rotation, intrinsic changes (zoom-in), circular motion (arcing),
  steadiness (shaky) and tracking shots (e.g. side-tracking); three
  reference frames (object-, ground-, camera-centric). The page's own
  caution: a novice may confuse zoom-in (intrinsics) with translating
  forward (extrinsics).
- Dost & Huang (2026) jump-cut distinction: JC-01…03 in
  reports/viral-informational-content-operational-database-2026-12-07.md
  and EX-1 in reports/reference-extractions-2026-12-07.md (full paper
  read first-hand in that earlier pass): seamless = pause removed,
  posture/room-tone continuity preserved; overlapping = next-sentence
  audio overlaps the tail of the previous. Field benchmark from 50
  best-practice informative TikToks (PySceneDetect): mean 0.37 cuts/s,
  bands low 0.189 / median 0.331 / high 0.517 cuts/s.

## P2 — primitive coding (all 113 shots; flagship 41 flagged in the dataset)
Mapping rules: static → static; handheld → static + handheld steadiness
(CameraBench steadiness axis; Salt-excluded at V4-5); push-in / pull-back
→ "dolly vs zoom n/d" (no parallax/SfM instrument in the local files can
split translation from intrinsic change — the split ships n/d, never
guessed); tracking → object-centric tracking (tail/lead/side n/d unless
the record states a direction); digital punch-in on a still/graphic →
zoom-in (intrinsic).

Corpus per shot: static 74 · static + handheld steadiness 14 ·
push-in 13 (6 physical, 7 generator-simulated) · pull-back 3 ·
tracking 6 (3 physical, 3 generator-simulated) · zoom-in 3.
Groups: static 74 · steadiness 14 · translation-or-intrinsic
(unresolved) 16 · object-centric tracking 6 · intrinsic change 3.
The panel record codes ZERO pan / tilt / roll / truck / pedestal / arc
primitives on any shot — stated as a record property: a sub-Salt-threshold
pan/tilt is reframing and was excluded at V4-5, so this is not a
frame-measured negative. Per-board mixes ship per shot AND per second
(duration-weighted from the cinemetrics shot sequence) in the dataset.

Flagship notes: Parrish is the only flagship with a handheld-steadiness
majority (5/6 shots; the 6th is a handheld push-in). Zack's 5 shots are
4 push-in + 1 pull-back, all unresolved dolly-vs-zoom (3 of the push-ins
physical-camera record, the rest generator-simulated). Gartner, Bowring,
Perez and IHL flagships are 100% static per shot.

## P3 — jump-cut sub-typing
Jump-cut joins exist on exactly 1 of 19 boards: Parrish, 9 joins —
5 panel transitions (shots 1–5 out-points, panel-grid times 9/18/27/36/48 s)
+ 4 V4-2 adjudicated candidates (8.1415 / 18.4518 / 26.7934 / 35.8692 s,
the frame-exact counterparts inside the same steps).
- Visual axis (from the Bordwell relations coded at V4-5): all 9 are
  same-setup time ellipses; at panel level 4 are scale-held (MS→MS) and
  1 is a scale change (MS→CU, shot 5).
- Audio axis (V4-6 aligned words): NO join is seamless-like — aligned
  speech gaps across the joins run 0.8–6.8 s. These joins cut between
  baking steps, not pauses inside speech, so Dost & Huang's
  seamless-pause-removal form is not evidenced anywhere in the corpus.
- Overlapping subtype: n/d on all 9 joins, with reason — an ASR word
  stream is sequential and cannot represent audio overlap; no waveform
  cross-correlation instrument exists in the local files.

## Cut-rate classification (all 19 boards, V4-2 adjudicated cuts + jump cuts ÷ PTS duration)
Against the Dost & Huang field bands: 11 boards low (<0.189 cuts/s),
8 mid, 0 high. Highest: Parrish 0.472, Yuka 0.355, TardiBabe 0.354,
Bowring 0.341. Zero: Zack, Perez, ALBY (no adjudicated cut/jump-cut
boundary). This is a classification against an external field sample,
associational only — no effect on liking/engagement is claimed for any
board (the experiment's outcomes are hypotheses at corpus scope, n=19).

## n/d register for this block
- Dolly vs zoom split on 16 push/pull shots: n/d (no parallax/SfM instrument).
- Pan/tilt/roll/truck/pedestal/arc: 0 coded in the record (record property, above).
- Tracking direction (tail/lead/side): n/d except downward components stated in the record (InsideBody descent shots).
- Overlapping jump-cut subtype: n/d on all joins (ASR limitation, above).
- Camera speed / steadiness magnitude: n/d (no trajectory instrument).
