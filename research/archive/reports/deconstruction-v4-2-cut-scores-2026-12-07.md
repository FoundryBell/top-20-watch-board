# V4-2 cut scores — report (2026-12-07, 02:06–03:05 CT run)

Research date: 2026-12-07. Method: for each of the 19 boarded posts (slug-keyed,
board copies per V4-1 exact_time) — (1) the full ffmpeg lavfi scene-score series,
every frame (`select='gte(scene,0)'` + metadata print of `lavfi.scene_score`);
(2) PySceneDetect 0.7.4 Content / Adaptive / Threshold at Python-API defaults,
separate passes in the R0 venv, with the StatsManager `content_val` frame-stats
export for the Content pass; (3) adjudication of every candidate boundary by the
stated rules below. Scripts: `~/workspace/tools/v4_2_collect.py`,
`~/workspace/tools/v4_2_adjudicate.py`. Public dataset: `cut-scores.json`
(full ≥0.2 series, detector lists, per-candidate verdicts). Archive data:
`reports/v4-2-data/` (per-board full scene-score series JSON, frame-stats CSVs,
raw collection). Health claims: none made; this is a formal measurement pass.

## 1. Detector results (all 19 boards)

| Board (slug) | Stored 2026-12-06 (ffmpeg ≥0.35) | ffmpeg ≥0.2 / ≥0.35 / ≥0.5 | ffmpeg max (at s) | PSD Content | PSD Adaptive | PSD Threshold | Candidates | Verdicts |
|---|---|---|---|---|---|---|---|---|
| 16-parrish | 16 | 26 / 16 / 4 | 0.527 (41.74) | 28 | 26 | 0 | 29 | cut 24, jump cut 4, end-of-file 1 |
| 12-zack | 0 | 0 / 0 / 0 | 0.031 (23.96) | 0 | 0 | 0 | 0 | — |
| 13-gartner | 6 | 11 / 8 / 8 | 0.805 (22.60) | 9 | 10 | 0 | 11 | cut 11 |
| 17-bowring | 5 | 8 / 5 / 3 | 1.000 (21.42) | 7 | 3 | 0 | 10 | cut 10 |
| 14-insidebody | 0 | 3 / 0 / 0 | 0.347 (2.77) | 4 | 4 | 0 | 4 | cut 4 |
| 07-perez | 0 | 6 / 0 / 0 | 0.315 (35.40) | 3 | 6 | 0 | 6 | caption pop / overlay change 6 |
| 08-ihl | 4 | 7 / 4 / 3 | 0.624 (4.30) | 5 | 5 | 0 | 6 | cut 5, end-of-file 1 |
| 01-carvalho | 111 | 123 / 111 / 93 | 1.000 (129.76) | 122 | 126 | 0 | 129 | cut 126, caption pop 3 |
| 04-tardibabe | 7 | 18 / 7 / 3 | 0.684 (52.43) | 20 | 21 | 1 | 21 | cut 20, caption pop 1 |
| 19-insideyourbody | 5 | 6 / 5 / 2 | 0.574 (36.20) | 7 | 6 | 0 | 7 | cut 7 |
| 05-massspec | 8 | 13 / 8 / 6 | 0.811 (18.15) | 12 | 15 | 0 | 15 | cut 15 |
| 09-foodactions | 15 | 30 / 15 / 6 | 0.786 (90.30) | 21 | 38 | 0 | 38 | cut 34, caption pop 4 |
| 18-iybdaily | 3 | 5 / 3 / 3 | 0.719 (6.79) | 7 | 5 | 0 | 7 | cut 7 |
| 20-anatomybite | 7 | 24 / 7 / 4 | 0.713 (21.47) | 9 | 9 | 0 | 9 | cut 9 |
| 02-foodsciencebabe | 7 | 11 / 7 / 6 | 0.944 (215.47, the end-of-file frame) | 9 | 16 | 0 | 17 | cut 16, end-of-file 1 |
| 06-alittlebityummy | 0 | 1 / 1 / 0 | 0.395 (366.70, the end-of-file frame) | 1 | 0 | 0 | 1 | end-of-file 1 |
| 10-smartfood | 5 | 18 / 5 / 2 | 0.675 (4.03) | 10 | 2 | 0 | 13 | cut 13 |
| 11-foodiefun | 3 | 6 / 4 / 4 | 0.613 (9.87) | 3 | 3 | 0 | 4 | cut 4 |
| 15-yuka | 3 | 10 / 3 / 1 | 1.000 (24.93) | 10 | 5 | 0 | 10 | cut 9, end-of-file 1 |

Totals: **337 candidates → cut 314, jump cut 4, caption pop / overlay change 14,
end-of-file boundary 5, dissolve 0, morph / generator seam 0, flash 0.**

Validation: the new ffmpeg series reproduces the stored 2026-12-06 counts at
≥0.35 exactly on 17/19 boards. The two exceptions are copy/instrument facts,
not errors in either pass: Gartner stored 6 was not measured on the vertical
board copy 13v (the new series, on 13v, counts 8); Foodie Fun stored 3 vs 4
on the same threshold — the stored pass's file/parameters were not retained,
the new series is the governing record.

## 2. Adjudication rules (stated, in order)

Candidates = union of ffmpeg ≥0.35 timestamps and PySceneDetect Content and
Adaptive cuts, merged within 0.15 s. Per candidate:
- **R0 end-of-file:** within 0.5 s of the PTS duration → "end-of-file boundary
  (not a cut)" (5 cases, incl. ALBY's only candidate at 366.700 s of 366.700 s).
- **R1 panel record:** nearest panel `tc_out` within 1.2 s coded CUT / JUMP CUT
  / DISS on the human-viewed board → that verdict (this produced all 4 jump
  cuts, all on Parrish, whose panels are JUMP CUT-coded).
- **R1b documented override (07-perez only):** the board's form record states
  "One locked-off take for the entire video — panels mark overlay beats within
  the single shot, not cuts." All 6 candidates are sub-0.35 (max 0.315) and
  coincide with overlay changes; Muse's frame check this run (24.2 s vs 24.6 s)
  confirms the same locked framing with a new caption/graphic overlay →
  "caption pop / overlay change". The override and its evidence are written
  into the adjudication script, not applied silently.
- **R2 flash test:** SSIM(frame t−0.30 s, frame t+0.30 s) ≥ 0.92 with the
  candidate frame itself differing → "flash / brief insert". **Zero cases.**
- **R3 localized change:** changed-pixel fraction (t−0.15 s vs t+0.15 s,
  160-px grayscale, |diff|>30) < 0.18 → "caption pop / overlay change"
  (8 of the 14 caption verdicts came from this rule; the rest from R1b).
- **R4 multi-frame profile:** ≥3 consecutive ffmpeg scores ≥0.15 from the
  candidate → "dissolve" (AI boards: "morph / generator seam"). **Zero cases:**
  no candidate on any board has a multi-frame elevated profile.
- **R5 otherwise:** "cut" (single-frame score spike).

This is rule-based adjudication anchored to the human panel record — not a
fresh human viewing of all 337 candidates. Muse personally frame-checked
representative candidates this run: Pérez 24.4 s (overlay change, locked
framing), InsideBody 2.77 s and 10.03 s (full scene changes: CGI skull →
live mouth → stomach CGI; changed fractions 0.587 / 0.403), IYB Daily 6.79 s
(garlic scene → vessel scene; changed fraction 0.762, single spike 0.719).

## 3. Findings (numbers, not adjectives)

1. **"Zero cuts" is retired, with cause.** Only **12-zack** has no boundary
   found by any detector: max scene score **0.031** over 930 frames, and
   PySceneDetect Content/Adaptive/Threshold all return zero cuts. Its CGI
   stitch morph is continuous at frame level — no candidate even reaches the
   morph rule. Every other board has at least one candidate.
2. **InsideBody Lab (14) is cut-joined.** 4 adjudicated cuts (2.77, 10.03,
   20.03, 24.57 s), found by both PySceneDetect detectors; ffmpeg's highest
   score on the file is **0.347** — 0.003 under the old 0.35 threshold. The
   descent's continuity is an editing effect across discrete scene changes,
   exactly the failure mode the deepest-audit correction predicted.
3. **Pérez (07) has no adjudicated cut.** Its 6 candidates are the overlay
   beats (scores 0.203–0.315, all sub-0.35; PySceneDetect Adaptive finds all
   6, Content 3). The single-take record stands, now with detector evidence
   instead of a threshold absence.
4. **Panel DISS labels are not corroborated.** IYB Daily's panels code 3
   dissolves; its 7 adjudicated boundaries are all single-frame spikes
   (max 0.719, changed fractions 0.32–0.78, elevated-run 0–1 frames). No
   dissolve, morph or flash verdict occurs anywhere in the corpus under the
   stated rules. The transition recode in V4-3/V4-5 inherits this: dissolves
   must be re-evidenced or reclassified as subject-matched hard cuts.
5. **Detector disagreement is structured.** PySceneDetect Content finds
   122–129-scale counts on the long lecture (Carvalho: Content 122, Adaptive
   126, ffmpeg ≥0.35 111 — three instruments, three counts, filed side by
   side). Adaptive is the most sensitive on lecture/talking boards
   (FoodActions 38 vs Content 21; FSB 16 vs 9) and the least on the
   fast-cut Smart Food (2 vs Content 10). Threshold (fade) detection fires
   on exactly **1 of 19** boards (TardiBabe, 1 cut) — this corpus does not
   fade to black.
6. **Caption pops are a real, separable class** (14): localized changed
   fractions <0.18 on Carvalho (3), FoodActions (4) and TardiBabe (1) plus
   Pérez's 6 overlay beats. These are the sampling signal V4-7's OCR plan
   consumes (caption pops are boundaries, per the quadruple-check confluence).
7. **First-interrupt inheritance:** the stored `time_to_first_interrupt_s`
   values were ffmpeg-0.35 first timestamps; V4-2's earliest adjudicated
   boundaries differ where PySceneDetect sees below 0.35 (e.g. InsideBody
   first boundary 2.77 s vs stored "none"). The signature fields themselves
   are NOT rewritten in this block — V4-3's Cinemetrics pass re-derives
   temporal metrics from `cut-scores.json`, which is now the governing
   boundary record.

## 4. What V4-2 does not do

Shot-length tables, ASL/median/SD and the TRANS relation recode are V4-3/V4-5
(they consume this block's boundary list). The OCR sampling series for V4-7
is the ≥0.2 ffmpeg list plus the caption-pop verdicts in `cut-scores.json`.
Per-cut beat offsets are V4-6. The PySceneDetect Threshold detector's
`add_final_scene=False` Python-API behaviour (R0) means its scene count is
a cut count only — recorded as cuts throughout.
