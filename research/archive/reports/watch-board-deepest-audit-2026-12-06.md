# Deepest audit — objective verification layer (2026-12-06, by Muse)

Third audit of the day, run because the first two were clerical and
vocabulary-level. This one tests the boards' claims against the footage
with instruments: ffmpeg scene-cut detection (threshold 0.35) on all 19
board videos, audio-stream/volume analysis, and caption corroboration.

## Finding 1 — two boards claimed continuity that isn't there (Workbook B4/F6)
- **19 Inside Your Body (raw egg):** logged CONT ×5 ("one continuous
  descent"). Detection finds hard joins at 7.8, 20.9, 36.2, 51.7, 59.7 s —
  at/near my logged boundaries, plus one (51.7) hidden inside SH 05, and
  the 0:44 boundary is a morph. The post is separately generated segments
  joined to *simulate* a tour. TRANS corrected to CUT ×5; Technique and
  Continuity rewritten to the true craft (continuity as an editing effect
  carried by affinity + caption stream).
- **20 AnatomyBite:** logged CONT ×4; detection finds 7 discontinuities in
  33 s, several inside logged beats. Same correction; board now labeled a
  caption-beat board.
- Root cause: my 2–4 s viewing grid cannot see 2–3-frame morph joins; the
  template's design intent (look continuous) became my logged claim.
  Workbook amended (B4) and extended (F6) so the failure can't recur:
  transitions are now detection-verified.

## Finding 2 — the genuinely uncut boards are now proven, not asserted
Detection returns ZERO cuts for: 12 Zack (the oner), 07 Pérez (locked
take), 14 InsideBody Lab (a true morph-render descent — unlike 19/20),
06 A Little Bit Yummy (one end-card artifact at 366.7 s of 367 s).
18 IYBDaily: exactly 3 joins, matching its DISS ×3. 08 IHL: 4 = CUT ×4.
10 Smart Food: 5 = CUT ×5. 11 Foodie Fun: 3 joins + start frame = CUT ×3.

## Finding 3 — six boards were beat boards without saying so (F2/F6)
Detection counts vs logged joins: 01 Carvalho 111 vs 9 · 05 MassSpec 8
vs 3 · 09 FoodActions 15 vs 9 · 02 FSB 7 vs 3 · 04 Tardibabe 7 vs 5 ·
16 Parrish 16 vs 5. These boards log argument sections/steps, not shots
— legitimate practice (a beat board) only when disclosed. Each board's
form line now carries the disclosure with its detection count, and the
public Standard page gained a "Beat boards & verified transitions"
section documenting the method and the two corrections.

## Finding 4 — audio layer (F3): no false claims
All 19 videos carry real audio (mean volume −15 to −29 dB). SOUND fields
assert content on only two boards (Parrish ambience; IHL synthetic voice —
both corroborated by their forms); everywhere else SOUND reads n/d, which
remains the honest state: my viewing was visual, and no board claims
music or narration it didn't establish.

## Net state after three audits
Clerical: clean. Vocabulary: normalized to the professional standard
(200 fields). Objective: transitions detection-verified on all 19 boards,
two continuity errors corrected, six beat boards disclosed, one identity
inversion corrected (practice audit). Remaining known limits, all
disclosed on the boards themselves: SOUND is n/d on 17 boards; two #1
posts (FSB canning, MassSpec vape) have no retrievable copies to board;
shot-level CONTINUITY is logged on the 7 flagship boards and summarized
on the other 12.
