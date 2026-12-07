# V4-6/V4-7 — Sound tier (segmentation, word alignment, ducking, cut-to-beat) + OCR text tier

Research date: 2026-12-07 (run 03:36 CT). Method: ONE word-alignment pass feeding
four consumers, per the quadruple-check confluence rule. Instruments:
faster-whisper 1.2.1 small (cached), word_timestamps=True, CPU int8 — the R0
fallback (WhisperX failed feasibility; inaSpeechSegmenter/inaVAMOS failed on
TensorFlow/CUDA disk weight + research licence, so segmentation is
transcript-derived and labelled as such). ebur128: ffmpeg filter, verbose
framelog, short-term (3 s) series. Beat grid: librosa beat_track at P14A
defaults (start_bpm 120, tightness 100). Scripts: tools/v4_6_word_align.py,
tools/v4_6_audio.py, tools/v4_6_7_combine.py. Public outputs: word-align.json,
sound-tier.json, text-tier.json, tiers.json (SPEECH re-exported at word level),
otio/<slug>.otio ×19 (SPEECH track rebuilt from words), transcripts.json
(normalised), signature.sound_tier / signature.text_tier on all 19 boards.

## Word alignment (the shared substrate)

6,421 aligned words across 19 boards (Carvalho 2,634; ALBY 1,162; FoodActions
641; FoodScienceBabe 741; Parrish 35). 13 tokens on InsideBody had
end == start (zero-duration, non-Latin hallucination strings at t = 30.0 s,
prob 0.10–0.70): excluded from the aligned set and counted as
`unaligned_tokens`, never silently dropped — the plan's unalignable-token
caveat in measured form. InsideBody's one remaining aligned token is a single
0.02 s replacement character (prob 0.17); the board is read as no-speech.
AnatomyBite: 0 words, 0 segments. Yuka: 8 words (26.5% coverage).

Speech coverage (% of duration inside faster-whisper segments): Carvalho
98.6, Perez 98.3, Zack 96.8, FoodScienceBabe 96.2, InsideYourBody 96.1,
MassSpec 95.6, Gartner 91.9, FoodActions 90.3, FoodieFun 88.0, ALBY 88.5,
Bowring 86.7, IHL 86.6, TardiBabe 72.9, IYB Daily 71.0, SmartFood 53.0,
Parrish 26.7, Yuka 26.5, InsideBody 0.1, AnatomyBite 0.0. Status wording is
binding: boards with no aligned words read "no speech transcribed
(faster-whisper); independent detector n/d" — never "no speech".

## Ducking (ebur128, full-mix proxy)

Short-term loudness mean in non-speech intervals minus speech intervals,
per board (dB): IYB Daily −2.11, TardiBabe −1.57, Carvalho −1.13, MassSpec
+1.06, Parrish +0.91, Perez +0.75, all others within ±1.0. No board shows a
large systematic full-mix drop under voice. This is a FULL-MIX contrast, not
music ducking: stem-level ducking ships n/d (no stem separation, no music
detector passed feasibility). n/d boards: InsideBody, AnatomyBite (no speech
intervals to contrast).

## Cut-to-beat offsets (librosa default-prior grid)

Median |offset| per board (ms): IHL 10.9, InsideBody 59.0, FoodScienceBabe
73.8, TardiBabe 87.4, Carvalho 88.8, AnatomyBite 104.7, FoodActions 111.6,
IYB Daily 125.0, SmartFood 125.7, Bowring 139.9, Yuka 144.1, MassSpec 146.0,
Parrish 182.9, InsideYourBody 183.5, Gartner 186.1, FoodieFun 226.1. n/d:
Zack, Perez, ALBY (no adjudicated cuts). Every value carries the R0 verdict:
the grid is a librosa default-prior estimate, octave-ambiguous (start_bpm
moves all 19 boards), and offsets floor at ~23 ms hop quantisation.

## Audio-source field (typed, from the record only)

Speech: each board's coded voice_provenance. Music: n/d on all 19 boards —
no panel sound log names a music source and no detector passed feasibility.
The 113/113 "Music: n/d" gap is now a stated typed field with its reason,
not a blank. Trending/library/original typing ships n/d for the same reason.

## V4-7 TEXT tier (OCR n/d, classification measured)

OCR: n/d — videocr-PaddleOCR has no distribution for this box and Tesseract
is absent (R0). Filed sampling plan per board: the 14 V4-2 caption-pop /
overlay-change frames corpus-wide are the sampling points (caption pops are
boundaries), fps-aware stride (0.5 s) as floor, crop + conf_threshold ship
n/d until an engine passes and must be logged per run (videocr's default
crop is bottom-third and its conf_threshold 75 discards words silently).

Classification of the 82 panel TEXT items against the aligned speech
(stated rule: token overlap of panel text with words spoken inside its
panel interval; ≥0.5 = caption-of-speech): **36 caption-of-speech,
33 independent text (not the spoken words), 12 over non-speech intervals,
1 no codable tokens.** TEXT ≠ DIALOGUE is now measured per item
(text-tier.json), and the SPEECH tier re-export carries the words the hook
verbal channel (V4-8) and gap timing (V4-9) will consume.

## Transcript normalisation at source (plan-named errors)

- 02 FoodScienceBabe @87.4 s: "Jack Fah" → "JECFA" (the additives-safety
  committee the segment is about).
- 09 FoodActions @29.54 s: "alliumase" → "alliinase", "allion" → "alliin";
  @177.84 s: "alienase" → "alliinase" (one garlic enzyme, two Whisper
  spellings). Each board's signature carries a transcript_normalisation
  note. DIALOGUE no longer claims "exact" for these boards without the note.

## Incident note

A service restart mid-run killed the first alignment attempt before it
wrote output (it wrote only at the end). The pass was rebuilt resume-safe
(per-board files in tools/v46_out/, cached on re-entry) and completed;
no data was lost beyond compute time, and no partial values were published.
