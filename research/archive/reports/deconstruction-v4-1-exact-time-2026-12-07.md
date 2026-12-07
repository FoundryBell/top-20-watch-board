# V4-1 exact time — report (2026-12-07, 01:36–02:05 CT run)

Research date: 2026-12-07. Method: ffprobe stream rates + full per-frame PTS
extraction for all 46 files in `mine-public/videos/` (script
`~/workspace/tools/v4_1_exact_time.py`, whisper-venv); VFR flag from ffmpeg
vfrdet (R0 audit data) plus distinct-PTS-duration count — rate equality alone
never used as CFR proof. Dataset: public repo `exact-time.json`. boards.json
re-derived slug-keyed; boards.html renders an Exact time line per signature.

## 1. Corpus exact time (all 46 files)

- Rates: exactly 30/1 ×27; 30000/1001 ×6; 2997/100 ×3; 25/1 ×3 (incl. 44.mp4);
  24/1 ×2 (18, 21); 24000/1001 ×2 (23, 27); 96945/3232 ×1 (02, 29.9954 fps);
  29999/1000 ×1 (30); 7487/250 ×1 (40, 29.948 fps). Total frames by PTS: 137,556
  (matches the R0 count).
- VFR: 45/46 CFR (vfrdet 0.000000 and ≤2 distinct PTS durations — the two
  values are the 1 µs rounding pair of one constant interval). Sole VFR:
  **32.mp4** — vfrdet 0.005699 (15/2,617 intervals), 3 distinct PTS durations,
  r_frame_rate 30/1 ≠ avg 2633/88. Its timeline is PTS-built, not rate-built.
- PTS-built durations differ from the stored integer `duration_s` on all 19
  boards (e.g. Parrish 59 → 59.293 s at 29.97 fps — the board copy 16.mp4 is
  30000/1001, not 30/1; IYB Daily 47 → 46.542 s at 24/1; Carvalho 873 →
  873.339 s). `duration_s` now carries the PTS duration (2 dp).

## 2. boards.json re-derivation

- Per board: `exact_time` object (file, both rates, exact fps, PTS frame
  count, PTS duration, VFR flag + vfrdet ratio); `fps` = exact decimal rate;
  all **113 shot `frames` fields** re-derived as round(shot seconds × exact
  fps), tilde removed (shot TCs stay on the source viewing grid — stated in
  the rewritten boards.json `note`). Largest rate corrections: 18-iybdaily
  was already filed at 24; 02-foodsciencebabe 30 → 29.9954; the 29.97 boards
  (01, 05, 12v, 16, 17) lose ~0.1% per count.
- BPM qualifier (owed by R0 §5) added to every board's `signature.bpm` and
  rendered on boards.html: default-prior estimate, octave-ambiguous.

## 3. Loop SSIM reconciliation — verdict

Stored Phase 1 `signature.loop` values vs the P17 re-implementation differed
by mean |ΔSSIM| 0.111 (max ΔE divergence 35.99, IYB Daily). The Phase 1
generating script was not retained in either repo. Probe (2026-12-07,
`/tmp/ssim_recon.py`, `/tmp/panel_recon.py`): first/last **frame** at sseof
−0.04 / −0.1 / −0.5 / −1.0 × mean-gray and ITU-601 luma SSIM, CIEDE2000 and
CIE76, plus first/last **panel** pairs — no variant reproduces the stored
values across boards:

| Board | Stored SSIM/ΔE | Frame variants (range) | Panel pair |
|---|---|---|---|
| 07-perez | 0.943 / 5.11 | SSIM 0.828–0.917, ΔE 4.66–7.64 | 0.612 / 13.92 |
| 06-alittlebityummy | 0.881 / 5.03 | SSIM 0.009–0.944 (end-frame sensitive), ΔE 3.44–16.21 | 0.932 / 3.11 |
| 18-iybdaily | 0.092 / 57.83 | SSIM 0.139, ΔE 21.84 (identical at all offsets) | 0.039 / 47.70 |
| 05-massspec | 0.428 / 19.30 | SSIM 0.082–0.209, ΔE 18.40–19.96 | −0.030 / 22.23 |
| 01-carvalho | −0.150 / 41.67 | SSIM −0.089, ΔE 44.71 | −0.028 / 36.63 |

Verdict: the stored Phase 1 values are **irreproducible** — no stated
instrument produces them, so they cannot govern. The retained, fully stated
P17 re-implementation (`tools/loop_all46_pass.py`) is the governing
instrument. `signature.loop` on all 19 boards is corrected to its values
(18 of 19 boards' numbers change), with the correction recorded in
boards.json `loop_reconciliation` and here — never silently. Class flips
(exactly the two the P17 run flagged): **07-perez** seamless candidate →
no visual loop (0.897 / 5.46); **06-alittlebityummy** no visual loop →
seamless candidate (0.906 / 4.41). `loop-metrics.json` durations and loop
lengths are re-derived from PTS; its per-board `stored_*` fields now carry a
superseded note. Predicted replay multiplier remains n/d (no conversion
instrument) — the P17-completion amendment stays half-open on that half only.

## 4. What V4-1 does not do

Cut scores, adjudication and the "zero cuts" language retirement are V4-2.
ASL/temporal figures derived from detected cuts inherit exact rates only
when V4-2 re-derives the cut series; stored ASL values are untouched here.
