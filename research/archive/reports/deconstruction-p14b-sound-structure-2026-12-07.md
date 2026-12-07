# P14B structural fit — hook musical section, sound provenance, cross-domain spread (2026-12-07)

Research date: 2026-12-07 (run started 10:36 CT). Method stated in full; no values invented.
Script: `~/workspace/tools/p14b_sound_structure.py` (librosa venv). Public dataset:
`sound-structure.json` in the public repo; `boards.json` gains
`signature.sound_structure_p14b` on all 19 boards; boards.html renders a
"Sound structure (P14B)" line per board.

## Source verification first-hand (R0 pattern)
- Chartmetric, "Songs Are Going Viral Faster Than Ever" (2025-11-07), read
  2026-12-07 via its TTSVibes republication
  (https://ttsvibes.com/statistics/tiktok-trending-sound-lifespan-statistics/):
  mean time for a song to reach 100,000 TikTok posts fell from ~340 days (2020)
  to 48 days (2025), 299 tracks (255 exact + 44 estimated crossing dates). The
  page itself states TikTok publishes no sound-level decay figure, and
  Chartmetric calls its findings "an early indication of broader shifts rather
  than a measure of cause and effect." Used as context for why sound provenance
  matters; NO board value derives from it.
- The framework's "waiting for the sound" item (36kr / ResearchGate) remains
  UNRESOLVED per reports/reference-audit-framework-2026-12-07.md (not located;
  the GloRilla "Wanna Be" bassline claim unverified). Not cited as evidence.

## Instruments
- ffprobe format+stream tags on each board copy (does the file itself name a track?).
- ffmpeg streamhash (MD5 of the decoded audio stream) — exact whole-track reuse check.
- librosa on the board copy's full mix (speech+music, not a stem; same caveat as
  P14A/V4-6): `onset_detect` times, RMS frames, `beat_track` default-prior grid
  (octave-ambiguous per the R0 sensitivity verdict; ~23 ms hop floor).
  Hook window = 0–3 s (the V4-8 hook window).

## Findings (measured)
- File tags: 9–10 tags per board copy (encoder/language metadata); track-identifying
  tags (title/artist/album/composer/performer) on **0/19** boards.
- Panel sound log names music on **0/113** panels — every panel reads "Music: n/d"
  (re-counted this run).
- Exact audio reuse: **19 unique decoded-audio MD5s across 19 boards** — no board
  copy reuses another's whole audio track. (Bounded claim: the same commercial
  track mixed under different speech is NOT excluded by this check.)
- Hook-window descriptors (full mix; speech onsets included — descriptors, not
  music labels): onsets in 0–3 s range 3 (TardiBabe) to 19 (Bowring); hook RMS
  vs rest ranges **−17.27 dB (InsideBody — a near-silent opening against its
  later mix)** and −7.90 dB (TardiBabe) to +3.40 dB (IHL) and +3.14 dB (MassSpec);
  first detected beat 0.070 s (5 boards) to 1.741 s (InsideBody).

## The three proposal fields — all ship n/d, with reasons (n/d over invention)
- **Hook's musical section (intro / drop / chorus): n/d ×19.** Semantic section
  labels require a music-structure or stem-separation instrument; none passed
  R0 feasibility (inaVAMOS and inaSpeechSegmenter both FAIL, 2026-12-07 R0 gate).
  The measured hook descriptors above are supplied in their place and are never
  relabelled as sections.
- **Sound provenance — music (original / licensed library / trending original
  sound): n/d ×19.** No panel names music, no file tag identifies a track, and
  no maker or platform sound-page record exists in the archive; the three
  classes cannot be distinguished from the local files. Speech provenance IS
  coded (carried from V4-6 `audio_source.speech` per board).
- **Cross-domain spread flag: n/d ×19.** The flag tracks a named sound's use
  across domains; with no sound identity (provenance n/d) it is undefined, and
  the boarded corpus is in any case a single domain (food/health).

## What would close these fields
A platform sound-page capture per post (sound title + linked sound ID) at scrape
time, or a passed music-segmentation instrument. Neither exists for these
historical posts; the fields stay n/d rather than being back-filled by ear.
