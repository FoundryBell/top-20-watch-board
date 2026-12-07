# P8 colour drift — panel-level ΔE2000 drift log (2026-12-07)

Research date: 2026-12-07 (run 00:06 CT). Method: script `~/workspace/tools/color_drift_pass.py` run with `~/workspace/tools/whisper-venv/bin/python` (numpy 2.5.4 + PIL 13.0.0). Per published panel (`mine-public/panels/<id>/shot-NN.jpg`, board order): mean sRGB over all pixels → CIELAB (D65, standard sRGB matrix) → CIEDE2000 (Sharma formulation) between consecutive panel means. Drift class thresholds (stated rule): mean consecutive ΔE2000 <5 stable · 5–15 moderate · >15 high.

Scope: the 9 boards whose `signature.provenance_class` is not purely human-captured — 7 AI-generated (14-insidebody, 08-ihl, 19-insideyourbody, 09-foodactions, 18-iybdaily, 20-anatomybite, 10-smartfood), 1 AI-assisted CGI (12-zack), 1 hybrid human+CGI (13-gartner). All 19 boards were measured; the 10 human-captured boards are the comparison set below and carry no `color_drift` field.

## Limit (binding)

This is a scene-inclusive global-colour instrument. Consecutive panels are different shots/scenes, so each step mixes scene change with any object/character colour change. It does not track a specific object, character or face. Object/character-specific drift therefore ships as **n/d** in every signature, with this reason. The comparison set proves the limit matters: human-captured Carvalho has the highest mean step of all 19 boards (32.18), and human-captured ALBY the lowest (0.73).

## AI boards — summary (stored in `signature.color_drift`)

| board | panels | mean consec. ΔE2000 | max step ΔE2000 | max at | first→last ΔE2000 | cumulative path | class |
|---|---|---|---|---|---|---|---|
| 12-zack | 5 | 12.52 | 37.37 | shot-04>shot-05 | 28.45 | 50.08 | moderate (5-15) |
| 13-gartner | 5 | 18.01 | 27.27 | shot-02>shot-03 | 11.92 | 72.03 | high (>15) |
| 14-insidebody | 7 | 17.75 | 27.77 | shot-04>shot-05 | 10.98 | 106.52 | high (>15) |
| 08-ihl | 5 | 20.2 | 24.58 | shot-01>shot-02 | 22.22 | 80.78 | high (>15) |
| 19-insideyourbody | 6 | 17.57 | 28.29 | shot-05>shot-06 | 15.66 | 87.87 | high (>15) |
| 09-foodactions | 10 | 23.7 | 43.4 | shot-06>shot-07 | 2.68 | 213.27 | high (>15) |
| 18-iybdaily | 4 | 26.37 | 33.75 | shot-03>shot-04 | 42.26 | 79.12 | high (>15) |
| 20-anatomybite | 5 | 12.12 | 18.81 | shot-03>shot-04 | 15.74 | 48.46 | moderate (5-15) |
| 10-smartfood | 6 | 22.58 | 33.99 | shot-05>shot-06 | 2.92 | 112.88 | high (>15) |

Mean of the 9 AI-board means: 18.98 ΔE2000. Pure AI-generated subset (7 boards): 20.04. Human-captured comparison (10 boards): 11.26 — with wide overlap, per-board above.

## AI boards — full per-panel log

### 12-zack (AI-assisted 3D (human-authored CGI))
Panel mean Lab (L, a, b): shot-01 (56.4, 9.61, 10.12) · shot-02 (53.28, 10.88, 12.08) · shot-03 (49.72, 16.88, 15.99) · shot-04 (47.67, 17.47, 11.8) · shot-05 (73.05, -5.04, -11.45)
Consecutive ΔE2000: shot-01>shot-02 3.31 · shot-02>shot-03 5.67 · shot-03>shot-04 3.73 · shot-04>shot-05 37.37

### 13-gartner (hybrid (human reaction + CGI source))
Panel mean Lab (L, a, b): shot-01 (62.26, 4.62, -1.01) · shot-02 (59.87, 14.24, 20.87) · shot-03 (92.31, 1.69, 4.17) · shot-04 (63.49, 6.04, 5.59) · shot-05 (58.68, 11.71, 12.4)
Consecutive ΔE2000: shot-01>shot-02 16.16 · shot-02>shot-03 27.27 · shot-03>shot-04 21.06 · shot-04>shot-05 7.54

### 14-insidebody (AI-generated)
Panel mean Lab (L, a, b): shot-01 (61.26, -5.38, 14.74) · shot-02 (52.14, 9.19, 15.41) · shot-03 (56.01, -2.49, 16.74) · shot-04 (53.94, -18.08, 28.02) · shot-05 (49.88, 13.17, 17.03) · shot-06 (47.58, -2.91, 14.44) · shot-07 (57.78, -20.04, 28.36)
Consecutive ΔE2000: shot-01>shot-02 19.12 · shot-02>shot-03 14.15 · shot-03>shot-04 11.8 · shot-04>shot-05 27.77 · shot-05>shot-06 17.6 · shot-06>shot-07 16.08

### 08-ihl (AI-generated (stock + animation))
Panel mean Lab (L, a, b): shot-01 (49.13, 49.94, 48.24) · shot-02 (68.38, 22.72, 9.4) · shot-03 (48.64, 11.78, 7.35) · shot-04 (59.09, 2.21, 27.49) · shot-05 (56.3, 8.43, 6.58)
Consecutive ΔE2000: shot-01>shot-02 24.58 · shot-02>shot-03 19.14 · shot-03>shot-04 20.67 · shot-04>shot-05 16.39

### 19-insideyourbody (AI-generated)
Panel mean Lab (L, a, b): shot-01 (37.59, 1.98, 4.56) · shot-02 (49.37, 20.88, 24.87) · shot-03 (58.61, 10.79, 29.55) · shot-04 (41.82, 8.9, 22.05) · shot-05 (47.47, 18.44, 19.63) · shot-06 (42.59, -1.41, -13.31)
Consecutive ΔE2000: shot-01>shot-02 20.0 · shot-02>shot-03 12.5 · shot-03>shot-04 17.15 · shot-04>shot-05 9.93 · shot-05>shot-06 28.29

### 09-foodactions (AI-generated (3D))
Panel mean Lab (L, a, b): shot-01 (84.19, -2.8, 5.24) · shot-02 (82.62, -0.68, 6.31) · shot-03 (83.31, 2.11, 6.03) · shot-04 (54.91, 16.0, 10.4) · shot-05 (84.2, 2.67, 3.99) · shot-06 (47.71, 32.09, 15.85) · shot-07 (89.64, -3.02, 3.29) · shot-08 (82.99, 5.39, 6.61) · shot-09 (48.35, 11.09, -5.69) · shot-10 (81.14, -1.48, 5.15)
Consecutive ΔE2000: shot-01>shot-02 3.23 · shot-02>shot-03 3.97 · shot-03>shot-04 25.82 · shot-04>shot-05 25.92 · shot-05>shot-06 35.38 · shot-06>shot-07 43.4 · shot-07>shot-08 12.55 · shot-08>shot-09 30.51 · shot-09>shot-10 32.49

### 18-iybdaily (AI-generated)
Panel mean Lab (L, a, b): shot-01 (52.31, 15.46, 21.44) · shot-02 (18.82, 15.01, 7.63) · shot-03 (37.44, 29.04, 9.55) · shot-04 (10.84, -0.52, -12.94)
Consecutive ΔE2000: shot-01>shot-02 29.3 · shot-02>shot-03 16.07 · shot-03>shot-04 33.75

### 20-anatomybite (AI-generated)
Panel mean Lab (L, a, b): shot-01 (57.34, 9.2, 0.84) · shot-02 (59.71, 10.81, 9.58) · shot-03 (44.39, 27.98, 24.42) · shot-04 (62.35, 14.95, 18.48) · shot-05 (65.49, 12.7, 21.13)
Consecutive ΔE2000: shot-01>shot-02 7.07 · shot-02>shot-03 18.62 · shot-03>shot-04 18.81 · shot-04>shot-05 3.96

### 10-smartfood (AI-generated)
Panel mean Lab (L, a, b): shot-01 (24.1, 24.12, 18.4) · shot-02 (22.96, 31.56, 0.03) · shot-03 (30.92, 17.66, -23.51) · shot-04 (28.85, 32.76, 11.65) · shot-05 (48.73, 52.69, -22.44) · shot-06 (23.01, 19.08, 17.18)
Consecutive ΔE2000: shot-01>shot-02 13.5 · shot-02>shot-03 17.86 · shot-03>shot-04 22.4 · shot-04>shot-05 25.13 · shot-05>shot-06 33.99

## Human-captured comparison set (same instrument, not stored)

| board | panels | mean consec. ΔE2000 | max step ΔE2000 | max at | first→last ΔE2000 | class |
|---|---|---|---|---|---|---|
| 16-parrish | 6 | 3.69 | 5.06 | shot-02>shot-03 | 6.0 | stable (<5) |
| 17-bowring | 7 | 12.55 | 20.39 | shot-05>shot-06 | 2.38 | moderate (5-15) |
| 07-perez | 6 | 2.61 | 5.12 | shot-02>shot-03 | 1.17 | stable (<5) |
| 01-carvalho | 10 | 32.18 | 56.05 | shot-06>shot-07 | 21.54 | high (>15) |
| 04-tardibabe | 6 | 18.9 | 32.99 | shot-01>shot-02 | 25.6 | high (>15) |
| 05-massspec | 4 | 12.49 | 14.96 | shot-02>shot-03 | 20.11 | moderate (5-15) |
| 02-foodsciencebabe | 4 | 14.61 | 21.02 | shot-03>shot-04 | 2.51 | moderate (5-15) |
| 06-alittlebityummy | 8 | 0.73 | 1.62 | shot-06>shot-07 | 0.7 | stable (<5) |
| 11-foodiefun | 4 | 6.31 | 9.84 | shot-01>shot-02 | 9.01 | moderate (5-15) |
| 15-yuka | 5 | 8.57 | 13.16 | shot-03>shot-04 | 8.48 | moderate (5-15) |

## Findings

- Highest AI-board mean step: 18-iybdaily 26.37 (max step 33.75 at shot-03>shot-04; first→last 42.26 — the board's colour world ends far from where it starts).
- Lowest AI-board mean step: 20-anatomybite 12.12 (moderate), then 12-zack 12.52 — Zack's single continuous CGI process holds its palette tighter than any multi-scene AI board, and its max step (37.37 at shot-04>shot-05) is the magnification/healing-phase change, a stated scene change, not a character change.
- No AI board classes stable (<5). All 7 pure AI-generated boards class moderate (1: AnatomyBite 12.12) or high (6: 17.57–26.37).
- The instrument cannot separate AI generation inconsistency from ordinary scene-to-scene colour change — Carvalho (human, location changes) at 32.18 exceeds every AI board. Any future object-level claim needs a tracking/segmentation instrument that does not exist in the local files; until then object/character drift = n/d.
