# P14A BPM pass — librosa tempo + beat-cut alignment (2026-12-06)

Research date: 2026-12-06 (run started 23:36 CT). Method stated in full; no values invented.

## Instrument
- librosa installed into a dedicated venv (`~/workspace/tools/librosa-venv`, librosa 1.0.1
  as reported by the venv). Script: `~/workspace/tools/bpm_pass.py`.
- Per board: the board copy actually served by boards.html (12→12v.mp4, 13→13v.mp4,
  otherwise NN.mp4) decoded to mono 22050 Hz; `librosa.beat.beat_track` scalar tempo +
  beat times. **The estimate runs on the full audio mix (speech + music), not an isolated
  music stem** — on speech-led boards it is the mix's onset periodicity, and repeated
  values (112.3, 123.0, 136.0) are the tracker's tempo bins.
- BPM bucket rule: <90 slow · 90–119 moderate · 120–139 upbeat · ≥140 fast.
- Cuts: ffmpeg scene detection `gt(scene,0.35)` — the same instrument/threshold behind the
  stored interrupt metrics. Verified this run before use: Parrish first cut 11.678s vs
  stored 11.68, 16 cuts total; Smart Food first cut 0.166s vs stored 0.17, 5 cuts;
  Perez 0 cuts. Post-pass cross-check: Carvalho 111 detected cuts vs 110.9 implied by the
  stored interrupt density (1.27/10s × 873s).
- Beat-cut alignment: % of detected cuts whose nearest detected beat lies within
  ±2 frames (2/fps s; 0.0667s at 30fps, 0.0833s at 24fps).

## Results (all 19 boards; stored in boards.json as signature.bpm objects)
| Board | BPM | Bucket | Beats | Cuts | Alignment |
|---|---|---|---|---|---|
| 16-parrish | 89.1 | slow | 86 | 16 | 12.5% (2/16) |
| 12-zack | 112.3 | moderate | 59 | 0 | n/d — no cuts detected |
| 13-gartner | 95.7 | moderate | 60 | 8 | 25.0% (2/8) |
| 17-bowring | 107.7 | moderate | 52 | 5 | 20.0% (1/5) |
| 14-insidebody | 107.7 | moderate | 44 | 0 | n/d — no cuts detected |
| 07-perez | 136.0 | upbeat | 124 | 0 | n/d — no cuts detected |
| 08-ihl | 184.6 | fast | 95 | 4 | 50.0% (2/4) |
| 01-carvalho | 103.4 | moderate | 1506 | 111 | 33.3% (37/111) |
| 04-tardibabe | 99.4 | moderate | 92 | 7 | 42.9% (3/7) |
| 19-insideyourbody | 123.0 | upbeat | 152 | 5 | 20.0% (1/5) |
| 05-massspec | 112.3 | moderate | 113 | 8 | 50.0% (4/8) |
| 09-foodactions | 117.5 | moderate | 488 | 15 | 20.0% (3/15) |
| 18-iybdaily | 112.3 | moderate | 81 | 3 | 33.3% (1/3) |
| 20-anatomybite | 112.3 | moderate | 59 | 7 | 28.6% (2/7) |
| 02-foodsciencebabe | 123.0 | upbeat | 440 | 7 | 42.9% (3/7) |
| 06-alittlebityummy | 136.0 | upbeat | 832 | 1 | 0.0% (0/1) |
| 10-smartfood | 136.0 | upbeat | 98 | 5 | 60.0% (3/5) |
| 11-foodiefun | 103.4 | moderate | 65 | 4 | 25.0% (1/4) |
| 15-yuka | 136.0 | upbeat | 57 | 3 | 66.7% (2/3) |

Range: 89.1–184.6 BPM. Buckets: 1 slow, 11 moderate, 6 upbeat, 1 fast. Alignment is
n/d on exactly the 3 boards whose stored time-to-first-interrupt is null (uncut).

## Limits
- Small cut counts (3–8 on most short boards) make alignment percentages coarse —
  read them as counts (given in parentheses), not precise rates.
- P14B structural fit (hook's musical section, sound provenance, cross-domain spread)
  is a separate ledger amendment block and was NOT done in this run.
