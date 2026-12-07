# Paranoid audit — frame-level verification (2026-12-06, by Muse)

Fourth audit layer: every panel tested against the actual video frame at
its shot's midpoint (16×16 luminance signature), every file's true fps and
duration probed, caption-critical boards verified at 3-second sampling,
and the leaderboard diffed against the boards.

## Panel provenance — verified, with one wording correction
- Shot-level boards: panels are EXACT midpoint frames. Boards 12/13 test
  at signature diff 1–3 (identical) once compared against the correct
  files (the boards document the most-viral players 12v/13v, not the
  board-pick files 12/13 — the audit's first pass compared the wrong
  files and flagged phantom errors; the correction is recorded here as
  a warning about the method, not the boards).
- Most other shot boards pass at midpoint. Beat boards (01, 09, 20, 10)
  carry representative frames from within their sections — verified by
  eye where the metric flagged them (09 SH09: same market scene/section;
  10 SH01: midpoint lands mid-dissolve). The public Standard's blanket
  "midpoint" sentence was corrected to state this precisely.
- 10 Smart Food gains a beat-board disclosure (dissolve inside SH 01).

## fps truth
- Board 18's file is 24 fps, not 30: its frame counts overstated by 25%.
  Fixed (fps 24; frames recomputed). Four boards are 29.97 (NTSC) —
  inside the standard's "~" tolerance; checked and immaterial.

## Caption verification — Pérez board, verbatim
Ten frames at 3 s sampling read against the board's TEXT fields: title
card, the 1:30h line, all three symptom cards, and all three release
curves (INSTANTÁNEO / PROLONGADA / DIFERIDA, Chronobiane boxes) match
the board word for word, including the MAGNESIO twist structure.

## Cross-source diff — clean
Leaderboard data-views (12 values) match the boards' view figures and
the viral research exactly, incl. 0 for the likes-only Tardibabe entry.

## Audit-method note (for the workbook's sake)
Two of this layer's initial flags were artifacts of the audit itself
(wrong comparison files for 12/13). A paranoid audit must audit its own
instruments before convicting the work — recorded so the next run
checks its file mapping first.
