# Shot analysis v3 — the breakdowns use the researched systems (2026-12-07)

Yogi's order (2026-12-07 04:32 CT): "Make shot by shot breakdowns use the
knowledge and systems researched. Deeply research this."

## Research pulled and read for this pass
- Script-supervisor continuity system (Cinewright continuity report +
  editor's log templates; DFI Rentals' lined-script explainer): per-setup
  log = setup id, camera, size, lens, movement, screen direction, TC
  in/out, duration, status; facing pages carry the shot description in
  shorthand plus the reason notes; the lined script maps COVERAGE — which
  span of the script each setup covers, straight line = speaker on camera,
  wavy = covered but off camera. getcinewright.com template PDF;
  dfirentals.com/news/what-does-a-script-supervisor-do (both opened
  2026-12-07).
- VIAN / FilmColors protocol (Halter et al., Computer Graphics Forum
  38(3), 2019, DOI 10.1111/cgf.13676; Flückiger & Halter, DHQ 14(4),
  2020): tier-based annotation over segments with a controlled vocabulary
  (~1,200 concepts in the FilmColors database protocol) PLUS per-segment
  colour analysis — dominant colours and palettes measured from the
  frames, figure-ground aware. Opened via diglib.eg.org record, DHQ full
  text, filmcolors.org (2026-12-07).
- pyCinemetrics (U Toronto cultural-analytics guide) — noted as the
  automated shot-typing route; not adopted (V4-5 already ruled automated
  scale classifiers weakest at close-up; scale stays human-coded).

## What changed on the boards (live, screenshot-verified)
Every one of the 113 panels now carries an ANALYSIS line joining the
researched systems at shot level, in two layers:

MEASURED (all 113 shots, computed from the files and the retained
instruments):
- Palette — 3 dominant colours (hex + share) quantised from the panel
  frame itself (VIAN/FilmColors per-segment colour protocol, applied at
  panel scale).
- Speech coverage — aligned words inside the shot's span + words/sec
  (the lined-script coverage question, answered from the V4-6 alignment).
- Boundary score — the V4-2 ffmpeg scene score at the shot's in-point
  (from the ≥0.35 candidate series; reads "<0.35 (no candidate at
  in-point)" where no candidate exists — Bowring's joins are this class).
- Text items — TEXT-tier items overlapping the shot's span (V4-4/V4-7).

HAND-CODED (the 41 shots of the 7 flagship boards; Muse, from the
frame-verified panel record; interpretive, codebook below):
- Function — controlled vocabulary: HOOK, ESTABLISH, DEMONSTRATE,
  EVIDENCE, REVEAL, REACT, INSTRUCT, PAYOFF, AMBIENT.
- Cut serves — the Murch Rule-of-Six priority the cut INTO the shot
  primarily serves (EMOTION / STORY / RHYTHM / EYE-TRACE / PLANARITY /
  SPACE); "first frame" for shot 1; "n/a — uncut (CONT)" inside oners.
- Dominant — the Block visual component carrying the shot (SPACE, LINE,
  SHAPE, TONE, COLOR, MOVEMENT, RHYTHM).
- Gap events — any V4-9 curiosity gap opened inside the shot, with its
  form and outcome (e.g. Bowring SH1 opens "What does this poop mean?"
  [explicit → pays-off]).

## Findings from the coding itself
- Pérez's three INSTRUCT branches all code Dominant LINE — the release
  curves are the visual argument; the figure never changes. The board's
  "the caption is the edit" now has a per-shot form: the overlay system
  carries every function change.
- InsideBody's template codes DEMONSTRATE ×5 between ESTABLISH and
  PAYOFF — zero REACT/EVIDENCE/INSTRUCT shots; the template's flatness
  is now a countable property, comparable across the swarm.
- Gartner's board is the only flagship with an EVIDENCE shot outranking
  DEMONSTRATE (the real dermatome photo against the animation) — the
  reaction-harvest recipe's credibility beat, located at shot level.
- Parrish codes AMBIENT ×4 of 6 — the absence of function pressure is
  the format, consistent with its no-gap ledger entry.

## Remaining (ledger block added)
- Hand-coding (function / Murch / Block / gap) for the other 72 shots
  (12 boards) — same codebook, Muse personally, inside the programme.
- Speaker-visibility coverage notation (straight/wavy) per shot: needs
  a visibility judgement per speech shot; ships with the same block.
