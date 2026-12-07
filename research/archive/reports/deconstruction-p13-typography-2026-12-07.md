# P13 typography — per-shot text coding, all 19 boards (2026-12-07)

Research date: 2026-12-07. Method: stated-rule coding of the human panel
text record (`boards.json` shots[].text, the record V4-7 classified),
script `~/workspace/tools/p13_typography.py`; public dataset
`typography.json`; `signature.typography` on all 19 boards; rendered line
on boards.html, screenshot-verified locally pre-push and on the live
site post-push. This closes the Phase 3 P13 block and the careful-re-read
P13 full-text amendment (word count, reveal mode, karaoke vs static,
reading time, safe-zone geometry) — with the amendment's contrast /
stroke / violation fields shipped as n/d-with-reason, per discipline.

## Rules (stated before counting)

- Segments = quoted strings in the panel text; a shot with no quoted
  string whose record is display text (not "None.", not a process note)
  contributes its pre-parenthetical string as one unquoted segment.
- Word/char counts count segment text only; ellipses dropped. A shot
  whose record is only a process note ("Word-by-word captions
  throughout/continue", "Captions throughout") has verbatim wording
  n/d for that shot — counted, never filled in.
- Reveal mode, first match from the record's own wording: word-by-word
  stated → karaoke; header/title-card persistence stated → persistent
  static; "Caption:" line → static line caption; screen/UI/document/
  chart stated → embedded UI/document text; ≥2 segments → sequential
  static segments; 1 segment → static single segment; "None." → none.
- Reading time: segment characters at a stated 20 characters/second
  against the shot-duration upper bound (V4-1 exact frames ÷ fps).
  Exceeding the upper bound is a hard bound; staying within it is
  necessary, not sufficient (text may show for less than the shot).
- Safe-zone geometry (P11C): reference bands top 220px + side 90px at
  1080×1920, scaled to the board copy; % = union area of the bands /
  frame area, from exact-time.json width/height. Vertical copies only.

## Findings (numbers)

- 113 shots: 82 carry text, 31 none. 136 verbatim segments, 572
  verbatim words. Word count n/d on 6 shots (Bowring 1, FoodScienceBabe
  3, ALBY 1, Smart Food 1) — process notes only.
- Reveal modes (shots): sequential static segments 24, static single
  segment 27, static line caption 13, embedded UI/document text 8,
  karaoke (word-by-word, as logged) 7, persistent static 3, none 31.
  Karaoke shots are on Bowring, FoodScienceBabe, Smart Food and
  FoodieFun — every one of them stated in the record, none inferred.
- Reading bound: exactly 1 of 113 shots exceeds even the dwell upper
  bound at 20 cps — Yuka shot 2 (2 segments, 142 characters of
  ingredient lists across two product panels; 6.0 s shot, 7.1 s needed).
  No other shot's logged wording is
  too long for its shot at that rate.
- UI-chrome reference bands cover 26.2% of the frame on every vertical
  board copy (aspect-ratio arithmetic: top band 11.5% + side bands
  14.8% of the remainder) — a geometric share of the stated bands,
  not a measurement of rendered platform chrome. The 2 landscape
  copies (Carvalho 854×480, FoodActions 854×480) ship n/d for this
  geometry; the P11C bands describe 9:16.
- Per-board extremes: InsideYourBody most verbatim words (80 in 21
  segments over 6 shots); Carvalho 83 words in 21 segments (incl.
  unquoted numeric outcome rows); Parrish, Zack and InsideBody carry
  no panel text at all (0/6, 0/5, 0/7 shots).

## n/d fields (with reasons, shipped in the dataset per shot)

- Line count: n/d — the panel record does not log line breaks; a
  segment is not a line.
- Contrast: n/d — no OCR/segmentation instrument passed R0
  feasibility; text pixels are not segmented in the panel stills
  (one frame per shot).
- Stroke presence: n/d — not logged in the panel record; no local
  instrument segments text from background.
- Safe-zone violation per item: n/d — text position per item is not
  in the panel record; OCR n/d (R0). The geometric band share above
  is the only safe-zone quantity the local files support.

Health claims in the coded text are reported as logged, never endorsed.
