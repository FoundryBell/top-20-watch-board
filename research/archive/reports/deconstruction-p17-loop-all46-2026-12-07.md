# P17 loop extension — loop metrics for all 46 videos (2026-12-07)

Research date: 2026-12-07 (run 00:36 CT). Method: script `~/workspace/tools/loop_all46_pass.py` run with `~/workspace/tools/whisper-venv/bin/python` (numpy + PIL), frames extracted with ffmpeg 8.1.2. Full machine-readable results: `loop-metrics.json` in the public repo (mine-public), alongside the videos they measure.

## Instrument (stated, reproducible)

- First frame: first decoded frame (`ffmpeg -i <file> -frames:v 1`). Last frame: `ffmpeg -sseof -0.1 -i <file> -frames:v 1` (a frame within the final 0.1 s). No frame needed resizing in this run (all first/last pairs matched in size).
- SSIM: global (single-window) SSIM on the luma-mean grayscale image, C1=(0.01·255)², C2=(0.03·255)², population variances — the plain reading of Phase 1's "global SSIM".
- Mean ΔE2000: CIEDE2000 (Sharma formulation, same code family as the P8 colour-drift pass) per pixel between the two frames in CIELAB (D65, sRGB primaries) at native resolution, averaged over all pixels — the plain reading of Phase 1's "mean CIEDE2000".
- Loop length: the file's full duration (ffprobe) — the loop, if any, is the whole file. Every entry in the dataset carries `loop_length_s` = duration.
- Loop class by stated rule, derived from Phase 1's own calls (Perez SSIM 0.943 / ΔE 5.11 = "seamless candidate"; ALBY 0.881 / 5.03 = "no visual loop"): **seamless candidate iff SSIM ≥ 0.90 AND mean ΔE2000 ≤ 10**; otherwise "no visual loop (measured)".
- Predicted replay multiplier: **n/d** — no formula converting SSIM/ΔE2000 to a replay count exists in the local files; the Emplifi loop study is cited in the framework text but supplies no conversion instrument here. (This closes the loop-length half of the ledger's P17-completion amendment; the multiplier half stays n/d with this reason.)

## Reproducibility limit (binding)

The Phase 1 generating script was not retained in either repo, and Phase 1's exact frame-selection/SSIM details are not recorded beyond "first vs last frame global SSIM + mean CIEDE2000". This pass is therefore a stated re-implementation, not a bit-exact reproduction. On the 19 boarded files it tracks the stored Phase 1 values (mean |ΔSSIM| 0.111, max 0.346 on MassSpec 0.082 vs stored 0.428; mean |ΔΔE2000| 4.39, max 35.99 on IYB Daily 21.84 vs stored 57.83), and it flips the class of exactly two boards, both borderline within 0.05 SSIM of the 0.90 threshold:

- 07-perez: this pass 0.897 / 5.46 → "no visual loop"; stored 0.943 / 5.11 → "seamless candidate". Difference: −0.046 SSIM.
- 06-alittlebityummy (ALBY): this pass 0.906 / 4.41 → "seamless candidate"; stored 0.881 / 5.03 → "no visual loop". Difference: +0.025 SSIM.

Stored `signature.loop` values in boards.json are **not** overwritten; the two instruments sit side by side and the disagreement is recorded here and in `loop-metrics.json`. All other 17 boarded files class identically under both instruments.

## Findings

- All 46 files measured. SSIM range −0.246 (34) to 0.906 (06); mean ΔE2000 range 3.37 (31) to 47.72 (08).
- Seamless candidates under this instrument: **2 of 46** — 06 (ALBY, 366.73 s Facebook video, SSIM 0.906 / ΔE 4.41) and **44 (Dr. Ken Berry, "If You Take a Statin, Do These 7 Things Right Now", YouTube, 295.73 s, SSIM 0.900 / ΔE 5.05)** — the only unboarded file at or above the threshold, sitting exactly on it (0.900). For both, the class records that the final frame returns to the opening framing (a fixed-camera setup that ends where it began); it is a frame-return measurement, not proof of deliberate loop engineering, and both are long-form files (295.7 s / 366.7 s), not short loops.
- Closest unboarded misses: 22 (WellnessMaddie fiber reel, 0.711 / 10.79 — ΔE just over the ≤10 line), 31 (Jessie Inchauspé / Glucose Goddess, "The vinegar effect", 0.710 / 3.37 — the lowest ΔE2000 of all 46: colour returns almost exactly, structure does not), 42 (0.667 / 14.39), 33 (0.642 / 14.68).
- The two non-board vertical duplicates measure differently from their board copies, as expected for different files: plain 12 (Zack, horizontal) 0.165 / 29.22 vs board copy 12v 0.622 / 17.23; plain 13 (Gartner, horizontal) 0.391 / 28.51 vs board copy 13v 0.335 / 31.58. Neither classes as a loop under either instrument.
- 44 of 46 files class "no visual loop (measured)": across the whole watch board, first/last frame return is rare, and the two files that pass the threshold are long fixed-camera recordings, not engineered short loops.

## Full results (this pass; stored Phase 1 values shown for boarded files)

| file | duration (s) | SSIM | mean ΔE2000 | class | board | stored SSIM/ΔE2000 |
|---|---|---|---|---|---|---|
| 01 | 873.34 | -0.089 | 44.71 | no visual loop | 01-carvalho | -0.15/41.67 |
| 02 | 215.5 | 0.071 | 24.31 | no visual loop | 02-foodsciencebabe | 0.183/31.48 |
| 04 | 56.45 | 0.0 | 32.04 | no visual loop | 04-tardibabe | 0.039/30.3 |
| 05 | 60.07 | 0.082 | 18.76 | no visual loop | 05-massspec | 0.428/19.3 |
| 06 | 366.73 | 0.906 | 4.41 | seamless candidate | 06-alittlebityummy | 0.881/5.03 |
| 07 | 55.8 | 0.897 | 5.46 | no visual loop | 07-perez | 0.943/5.11 |
| 08 | 30.68 | 0.0 | 47.72 | no visual loop | 08-ihl | 0.0/47.56 |
| 09 | 251.14 | 0.115 | 11.68 | no visual loop | 09-foodactions | 0.014/11.83 |
| 10 | 44.5 | 0.064 | 34.24 | no visual loop | 10-smartfood | 0.153/28.96 |
| 11 | 37.99 | -0.059 | 30.06 | no visual loop | 11-foodiefun | 0.21/25.53 |
| 12 | 38.08 | 0.165 | 29.22 | no visual loop | — | — |
| 13 | 73.24 | 0.391 | 28.51 | no visual loop | — | — |
| 14 | 30.03 | 0.482 | 14.84 | no visual loop | 14-insidebody | 0.637/13.57 |
| 15 | 25.41 | 0.0 | 42.8 | no visual loop | 15-yuka | 0.105/31.07 |
| 16 | 59.3 | -0.008 | 29.01 | no visual loop | 16-parrish | 0.271/23.43 |
| 17 | 29.37 | -0.201 | 32.99 | no visual loop | 17-bowring | -0.155/32.49 |
| 18 | 46.64 | 0.139 | 21.84 | no visual loop | 18-iybdaily | 0.092/57.83 |
| 19 | 75.69 | 0.022 | 23.3 | no visual loop | 19-insideyourbody | 0.029/22.95 |
| 20 | 33.15 | -0.07 | 36.76 | no visual loop | 20-anatomybite | 0.085/33.86 |
| 21 | 94.04 | 0.057 | 31.52 | no visual loop | — | — |
| 22 | 51.97 | 0.711 | 10.79 | no visual loop | — | — |
| 23 | 59.98 | 0.001 | 33.25 | no visual loop | — | — |
| 24 | 154.82 | 0.402 | 15.18 | no visual loop | — | — |
| 25 | 120.0 | 0.041 | 15.73 | no visual loop | — | — |
| 26 | 75.46 | 0.346 | 21.11 | no visual loop | — | — |
| 27 | 44.03 | 0.057 | 25.67 | no visual loop | — | — |
| 28 | 79.79 | 0.473 | 11.18 | no visual loop | — | — |
| 29 | 103.57 | 0.069 | 30.32 | no visual loop | — | — |
| 30 | 88.74 | 0.29 | 22.35 | no visual loop | — | — |
| 31 | 39.42 | 0.71 | 3.37 | no visual loop | — | — |
| 32 | 88.05 | 0.507 | 21.78 | no visual loop | — | — |
| 33 | 79.51 | 0.642 | 14.68 | no visual loop | — | — |
| 34 | 103.56 | -0.246 | 34.46 | no visual loop | — | — |
| 35 | 55.64 | 0.446 | 19.72 | no visual loop | — | — |
| 36 | 71.33 | 0.195 | 24.02 | no visual loop | — | — |
| 37 | 11.42 | 0.132 | 24.24 | no visual loop | — | — |
| 38 | 99.8 | 0.21 | 28.15 | no visual loop | — | — |
| 39 | 60.03 | 0.509 | 18.74 | no visual loop | — | — |
| 40 | 38.55 | 0.239 | 27.16 | no visual loop | — | — |
| 41 | 107.54 | 0.182 | 28.56 | no visual loop | — | — |
| 42 | 81.69 | 0.667 | 14.39 | no visual loop | — | — |
| 43 | 180.01 | -0.164 | 30.32 | no visual loop | — | — |
| 44 | 295.73 | 0.9 | 5.05 | seamless candidate | — | — |
| 45 | 61.71 | 0.172 | 19.37 | no visual loop | — | — |
| 12v | 31.03 | 0.622 | 17.23 | no visual loop | 12-zack | 0.552/18.24 |
| 13v | 37.91 | 0.335 | 31.58 | no visual loop | 13-gartner | 0.173/30.99 |
