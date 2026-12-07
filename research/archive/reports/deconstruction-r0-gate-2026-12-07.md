# R0 research gate — closing report (2026-12-07, 01:06–01:40 CT run)

Research date: 2026-12-07. Method: first-hand reads of the three remaining
unverified sources (ELAN manual ch. 2, PySceneDetect 0.7 detector docs,
VBench++ arXiv abstract + CVPR supplementary); live feasibility installs/tests
on this CPU-only box (~1.5 vCPU, ~6 GB cell share); ffprobe + PTS + vfrdet
audit of all 46 files in `mine-public/videos/`; field-defect count on
boards.json (19 boards, 113 panels); librosa sensitivity re-run on all 19
board copies. Raw data: `reports/r0-ffprobe-audit-2026-12-07.json`,
`reports/r0-vfrdet-2026-12-07.json`, `reports/r0-librosa-sensitivity-2026-12-07.json`;
scripts `~/workspace/tools/r0_audit.py`, `/tmp/librosa_sens.py` (run record here).

## 1. Source verification — the three remaining items, now first-hand

- **ELAN manual, ch. 2 (mpi.nl, read 2026-12-07): VERIFIED.** Two tier kinds:
  independent (time-alignable, linked directly to the time axis) and referring
  (linked to a parent tier's annotations, inheriting their interval). Five
  tier-type stereotypes: None, Time Subdivision (no gaps allowed), Symbolic
  Subdivision (ordered chain, not time-linked), Included In (time-linked,
  gaps allowed), Symbolic Association (one-to-one with parent). Nested
  hierarchies are supported; deleting/changing a parent annotation cascades
  to children. Consequence for V4-4: SPEECH (independent) → word tier is
  Time Subdivision or Included In (Included In is the correct one where
  silences exist); TEXT/CTA coding tiers are Symbolic Association or
  independent. The manual's *compare-annotator* specifics were NOT located in
  ch. 2 — V4-8 cites ELAN compare at one remove, labelled, per the audit rule.
- **PySceneDetect 0.7 detector docs (scenedetect.com, read 2026-12-07):
  VERIFIED.** ContentDetector: weighted HSV delta vs fixed threshold
  (default 27.0, min_scene_len 15 frames Python API / 0.6 s CLI), stats key
  `content_val` (+ delta_hue/sat/lum/edges). AdaptiveDetector: two-pass,
  rolling-average ratio (adaptive_threshold 3.0, window_width 2,
  min_content_val 15.0) — designed to mitigate fast-camera-motion false
  positives. ThresholdDetector: mean RGB intensity vs threshold 12, for
  fades in/out; Python API default `add_final_scene=False` (CLI differs).
  V4-2 uses Python-API defaults and states them per run.
- **VBench / VBench++ (arXiv 2411.13503, abstract read 2026-12-07; CVPR 2024
  supplementary read via search extract): VERIFIED as a benchmark, NOT as a
  saturation detector.** 16 dimensions incl. subject consistency (DINO-feature
  cosine similarity vs first + previous frame, per the supplementary formula).
  Worked examples in the supplementary score 96.81% (consistent subject) vs
  83.25% (inconsistent) and 93.39% vs 88.08% (background) — i.e. the scale
  lives high, but the paper itself makes NO claim that scores >0.95 are
  "saturated" or unusable as a seam detector; that gloss was the proposal's,
  and it is now recorded as unverified. V4-13 therefore uses adjacent-frame
  similarity dips (our own instrument, P8 pipeline) and cites VBench only for
  the dimension definitions, never for a saturation threshold.
- **Citation fix confirmed first-hand:** arXiv 2602.04939 is SynthForensics
  (people-centric synthetic-video deepfake detection benchmark; 20,445 videos,
  detector AUC drops) — it contains nothing about VBench or drift saturation.
  It must never be cited for the V4-13 drift claim. The drift-saturation claim
  now rests on zero verified sources and is retired as a claim; V4-13 proceeds
  on the dip-location instrument alone.

All fifteen proposals' sources are now either verified first-hand or carry a
recorded fetch failure with its fallback citation route (reference audit +
supplement). The source half of R0 is closed.

## 2. Tool feasibility on this box (one small file each, runtimes recorded)

| Tool | Test | Verdict |
|---|---|---|
| PySceneDetect 0.7.4 | pip install into `~/workspace/tools/r0-venv` (succeeded despite proxy retries); Content/Adaptive/Threshold at Python defaults on 37.mp4 (341 f, 11.4 s) and 10.mp4 (1,334 f) | **PASS.** 37.mp4: Content 7 cuts, Adaptive 12 cuts, Threshold 0 scenes; 10.mp4: Content 10 cuts, Adaptive 2 cuts, Threshold 0 scenes. Total wall 9.1 s for 6 detector-runs (~0.04× realtime). Threshold returning 0 is expected behaviour (no fade-to-black; add_final_scene=False), not a failure. V4-2 proceeds as planned. |
| inaSpeechSegmenter | pip install attempted twice (240 s, then 280 s after purging a 4.7 GB pip cache) | **FAIL on this box.** Install pulls TensorFlow + NVIDIA CUDA wheels (nvidia_cublas_cu12 etc.); both attempts died with `No space left on device` inside the cell's disk quota. Module never imported. |
| inaVAMOS | not separately installed (same TensorFlow-family dependency weight; ~80 MB models but Pantagruel **research-only licence** recorded from the PyPI read) | **FAIL by dependency + licence constraint.** Plan fallback applies (below). |
| WhisperX | pip install, 200 s timeout, `--no-cache-dir` | **FAIL in this run's window.** Install did not complete (proxy disconnects on transformers wheels); `import whisperx` fails. Plan-named fallback applies: faster-whisper 1.2.1 + torch 2.3.1+cpu (already installed and proven in the transcript passes) + manual numeral pass. Diarization was already gated (HF token + pyannote agreement) per the README read. |
| videocr-PaddleOCR | pip install `videocr-paddleocr`, 200 s | **FAIL.** `No matching distribution found (from versions: none)` from the configured index; `import videocr` fails. Tesseract is also not installed on this box. OCR engine = **n/d** until an engine passes feasibility; V4-7 sampling design (V4-2 scene-score driven) stands, engine choice deferred and logged there. |

Fallbacks now binding for the affected blocks (recorded, not improvised):
- V4-6 segmentation: no independent speech/music detector is available.
  Speech intervals come from faster-whisper segment timing (transcript-derived,
  labelled as such — Dimension 5's caveat applies in full); music presence
  ships n/d per board unless a board's own record documents it. "No-speech"
  may never again be asserted from Whisper silence alone — it ships as
  "no speech transcribed (faster-whisper), independent detector n/d".
- V4-6 word alignment: faster-whisper word timestamps where the model emits
  them + manual numeral check on the numeral-heavy boards (Perez, Carvalho);
  unalignable-token caveat carried verbatim.
- V4-7 OCR: sampling plan unchanged (caption-change frames from V4-2 scores,
  fps-aware stride as floor, crop + conf_threshold logged per run when an
  engine exists); until then TEXT tier is built from the boards' verified
  panel TEXT fields, labelled human-transcribed, not OCR.

## 3. Full-corpus audit — all 46 files (ffprobe + PTS + vfrdet)

- All 46 are h264. Frame counts from PTS: 137,556 frames total; durations
  11.42 s (37.mp4) to 873.34 s (01.mp4, the long Carvalho file).
- **Rates: only 27/46 are exactly 30/1.** 30000/1001 ×6, 2997/100 ×3,
  25/1 ×3, 24/1 ×2 (18, 21), 24000/1001 ×2 (23, 27), 96945/3232 ×1 (02,
  ≈29.995), 29999/1000 ×1 (30), 7487/250 ×1 (40, ≈29.948). Any "~30 fps"
  frame arithmetic overstates 24 fps files by 25%, 25 fps files by 20%.
- **VFR: 45/46 are CFR by both instruments** — vfrdet ratio 0.000000 on 45
  files, and per-frame PTS durations take only the two 1-µs-apart rounding
  values of a constant interval (25/36/44.mp4 take exactly one value).
  **Sole exception: 32.mp4** — vfrdet 0.005699 (15 of 2,617 intervals
  variable), r_frame_rate 30/1 ≠ avg_frame_rate 2633/88 (≈29.92), 3 distinct
  PTS durations. V4-1 flags 32.mp4 VFR and builds its timeline from PTS;
  all other files get CFR + their exact rational rate.
- Resolutions are not uniform: 480×854 ×17, 480×850 ×11, 360×640 ×7,
  482×854 ×4, 480×270 ×3, 854×480 ×2 (landscape), 420×746, 396×854.
  Scale/cover geometry in V4-3/V4-5 is therefore per-file, never assumed 9:16
  at 1080-wide.

## 4. Field-defect audit — boards.json (19 boards, 113 panels)

- `Music: n/d` appears in the sound field of **113/113 panels** — the gap
  V4-6 addresses (with the §2 fallback limits now attached).
- `angle` mixes axes in one string: Frontal ×64, Eye level ×27,
  "Eye level (child height)" ×6, n/d ×5, "Eye level / frontal" ×3, plus
  arrow forms ("Frontal → eye level") — viewpoint, height and orientation
  conflated exactly as V4-5 says. Recode queued there.
- `frames` fields are all tilde estimates on the 30 fps assumption
  ("~180f" ×24, "~270f" ×10, "~2700f" ×9, "~240f" ×8, "~90f" ×8 …) —
  every one is re-derived from PTS in V4-1.
- `transition` vocabulary: CUT ×64, END ×19, CONT ×10, CONT (section beat)
  ×7, JUMP CUT ×5, CONT (overlay beat) ×5, DISS ×3 — overlay/section beats
  stored as transitions, retired by V4-4's tier model.
- Join key: slug `id` present on all 19 boards; display `board` numbers are
  1–20 (the 21–28 collision is with the AI-persona card numbers, not these)
  and filenames collide with both — slug-only joining confirmed as the rule.

## 5. Librosa sensitivity re-run (P14A, all 19 boards) — BPM DOES NOT SURVIVE

Re-ran `librosa.beat.beat_track` per board at start_bpm 60 / 120 / 180 and
tightness 10 / 100 / 400 (full table: r0-librosa-sensitivity JSON).

- **Tightness has zero effect**: all 19 boards return identical tempo at
  10, 100 and 400.
- **start_bpm changes the tempo on 19/19 boards.** Mean |start60 − start120|
  = 51.8 BPM, max 124.5 (IHL: 60.1 vs stored 184.6). The alternatives are
  mostly octave neighbours of the stored value (Perez 68.0 vs 136.0;
  ALBY 66.3 vs 136.0; Parrish 66.3 / 89.1 / 184.6 across the three priors).
- **Verdict (binding):** the stored P14A BPM values are the librosa
  default-prior estimates (start_bpm 120, tightness 100) and are
  **octave-ambiguous** on this corpus of speech+music mixes. No BPM value or
  bucket may be cited as a measured tempo without the qualifier
  "librosa default-prior estimate; sensitivity re-run 2026-12-07 shows
  start_bpm moves all 19 boards, tightness none". Beat-cut alignment % inherits
  the same status (its beat grid derives from the same prior). V4-6's per-cut
  beat offsets must carry this caveat and the ~23 ms hop-quantisation floor.
  The boards' rendered BPM line gains this qualifier when V4-1/V4-6 next
  touch boards.json — not silently rewritten by this gate.

## 6. OCR scope decision (binding for V4-7)

videocr is CPU-slow by its own README, discards sub-threshold words silently
(conf_threshold default 75), and defaults to a bottom-third crop. With no OCR
engine passing feasibility (§2), the scope decision is: **no full-corpus OCR
is attempted.** When an engine becomes available, OCR runs per board with
crop (full-frame vs bottom-third) chosen from that board's caption placement,
crop + conf_threshold + similar_image_threshold logged per run, and sampling
driven by V4-2's scene-score series with the fps-aware stride as floor.
Until then the TEXT tier ships from human-verified panel text (n/d for OCR).

## 7. Decisions carried into implementation (from the audit supplement)

- C2PA logging fields (V4-12): manifest state ∈ {embedded, external,
  redacted, none-found, unknown} + ingredient count, per spec 1.3;
  validation is not a value judgment.
- OTIO (V4-4): tiers map to native Transitions / Markers / Gaps / Stacks
  before namespaced metadata; RationalTime rates inherited from V4-1.
- CTA contrasts (V4-11) always cited with the corpus baseline (median
  3 comments). Gap closes (V4-9): payoff / reopen / closed-but-disappointing.
- Scale coding (V4-5) stays human + measured subject-height ratio, with the
  "relative to copy" qualifier; camera movement counts only above ~10°.

**R0 GATE: CLOSED 2026-12-07.** Every proposal source is verified first-hand
or carries a recorded failure + fallback; every named tool has a recorded
pass/fail with its plan-named fallback engaged; the corpus audit and the
librosa sensitivity verdict are filed. V4-1 may start next run.
