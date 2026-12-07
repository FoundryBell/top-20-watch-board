# P15 DEEPEN — pitch register + prosodic variability (2026-12-07)

Research date: 2026-12-07. Method: Muse personally, no delegation. Script
`~/workspace/tools/p15_pitch.py` (librosa-venv); public dataset
`pitch-register.json` in the public repo (mine-public); per-board values in
`boards.json` as `signature.pitch_register_p15` ×19; rendered as a Pitch
register line per board on boards.html (DOM-verified locally pre-push:
20 renderings of the line — 19 boards + the Standard paragraph; 16 measured
F0 lines).

## Instrument (stated, no invention)
- Audio: ffmpeg decode of each board copy to mono 22050 Hz wav (same decode
  as the P14A BPM pass).
- F0: librosa 1.0.1 `pyin`, fmin 50 Hz, fmax 500 Hz, frame_length 2048,
  hop_length 512 (~23.2 ms hop at 22050 Hz — the R0 quantisation floor).
- Speech restriction: a pyin frame counts only if its centre time falls
  inside an aligned word interval from `word-align.json` (the V4-6
  faster-whisper word-level alignment). No word-probability filtering.
  Limit, carried not hidden: pyin tracks the dominant periodic source in the
  full mix inside a word interval, so a loud accompaniment can be tracked
  instead of the voice on music-bed boards.
- Gate (stated rule): measured values ship only with ≥20 aligned words AND
  ≥50 voiced in-speech frames. Otherwise pitch ships n/d with both counts.
- Statistics over voiced in-speech frames: median Hz (the register), mean Hz,
  register band by stated bins of the median (<105 low / 105–145 mid-low /
  145–185 mid-high / ≥185 high — descriptive bins, no normative claim), and
  prosodic variability as dispersion in semitones against the board's own
  median (SD, IQR, p90–p10 range).
- Registers aggregate ALL aligned voices in a copy. No speaker attribute is
  inferred from F0. `voice_engine` stays n/d on all 19: pyin measures pitch;
  it cannot identify a TTS engine or a human speaker.

## Results — measured, 16/19 boards
Median F0 range 89.1 Hz (04-tardibabe, low) to 259.4 Hz (17-bowring, high).
Bands: low ×1 (TardiBabe 89.1), mid-low ×4 (MassSpec 109.7, IHL 112.9,
Gartner 129.7, InsideYourBody 142.2), mid-high ×5 (Parrish 154.2, Zack 156.0,
Carvalho 176.1, IYB Daily 180.3, FoodActions 182.3), high ×6 (ALBY 201.2,
Smart Food 225.8, FoodScienceBabe 232.4, Perez 246.2, FoodieFun 250.5,
Bowring 259.4).

Prosodic variability (semitone SD vs own median): single-voice boards run
2.38 st (IHL, TTS) to 5.66 st (Gartner). Voiced share of speech-interval
frames 43.5% (Smart Food) to 84.4% (Perez); voiced frames counted from 321
(Parrish) to 28,865 (Carvalho).

Group descriptives (descriptive only, no effect claimed): human-voice boards
median-of-medians 201.2 Hz (n=9, range 109.7–259.4); TTS boards 180.3 Hz
(n=5, range 112.9–225.8); semitone-SD medians 4.10 st (human) vs 4.41 st
(TTS) — the TTS figure includes Smart Food's between-character dispersion.

## Channel cautions (filed per board, not hidden in the averages)
- 04-tardibabe (SD 12.07 st): its aligned words are sung song vocals — the
  shot-analysis discrepancy filed 2026-12-07 (panel sound log reads no
  speech). Register/dispersion describe the sung line, not spoken prosody.
- 16-parrish (SD 12.94 st): ambient family audio, several speakers — the
  register is an aggregate and dispersion is inflated by speaker changes.
- 10-smartfood (SD 10.28 st): TTS character voices, plural — dispersion
  includes between-character pitch differences.
- 06-alittlebityummy: interview board — register aggregates all speakers.

## n/d — 3/19 boards, counts stated
- 14-insidebody: 13 aligned tokens in word-align.json, 0 voiced in-speech
  pyin frames (its V4-6 record is a single garbage token; the 13 are the
  excluded-token count carried in that file — either way, no register).
- 20-anatomybite: 0 aligned words, 0 voiced frames (no speech in copy).
- 15-yuka: 8 aligned words (under the word gate), 134 voiced in-speech
  frames — voice provenance is "none (UI only)"; too sparse to register.

## What this closes and what it does not
Closes the ledger's P15 DEEPEN block: pitch register + prosodic variability
now fill the voice fields computationally on every board where the stated
gate passes. It does not identify any voice engine, speaker, or speaker
attribute, and it makes no claim that register or dispersion causes any
outcome (corpus scope: n=19 boards, mechanisms described only).
