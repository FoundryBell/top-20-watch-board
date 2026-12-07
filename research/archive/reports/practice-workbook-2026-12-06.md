# Practice Workbook — film & animation craft for board logging (2026-12-06)

Muse's working workbook: the professional practices compiled from the
literature, each stated as a rule I log by and a test I audit by. Companion
to the storyboard standard (v2.0). This workbook is USED: the practice audit
of 2026-12-06 (reports/watch-board-practice-audit-2026-12-06.md) was run
from these tests, and its findings cite section numbers below.

## A. Cinematography (Mascelli, The Five C's, 1965)

- **A1 Angles by viewpoint and height.** Every ANGLE value is a viewpoint
  (objective / subjective / POV; frontal and profile as objective variants)
  or a height (eye level, high, low, overhead) — or both. Medium, software,
  provenance and composites are NEVER angle values. *Test: scan all ANGLE
  values; any parenthetical naming a medium fails.*
- **A2 Close-up rationing.** The close-up is the medium's native power, spent
  at vital spots. *Test: a board whose sizes are all CU/ECU has spent its
  emphasis; check the hook is where the ECU sits.*
- **A3 Composition in space and time.** A frame is read for arrangement AND
  for what the arrangement becomes across the shot. *Test: STAGING names
  placement; if the shot reframes, SIZE records the move (MS → CU).*
- **A4 Master-scene discipline.** Know what the master is before naming
  coverage. A single-setup post has a master and no coverage; log it as such.

## B. Continuity (Arijon 1976; Mascelli C2; Murch #4–#6)

- **B1 The axis is a fact, not a vibe.** For every multi-shot board, state
  the axis (or that none exists) in the board's Continuity line.
- **B2 Screen direction is tracked.** Entrances, exits, flows and descents
  keep a direction; a reversal must be a deliberate, noted event.
- **B3 Eyelines are evidence.** A look is logged with its target (lens,
  off-axis, inset, composite partner). An unmatched eyeline is a finding,
  not a detail.
- **B4 Match on action hides cuts; CONT hides nothing.** TRANS reads CONT
  only inside one uncut shot. A morph or a matched cut is a CUT with the
  device named in CONTINUITY. *Amended 2026-12-06 (deepest audit): a
  template's claim to continuity is a hypothesis, not an observation —
  AI-segment joins hide below viewing-grid sampling and are caught only by
  detection (F6). Boards 19/20 were corrected on exactly this.*
- **B5 The composite has geography too.** Inset position, split halves and
  caption bands are screen geography; if they never move, say so — that
  stability IS the continuity system (eye-trace, Murch #4).

## C. Cutting (Mascelli C3; Murch 1995)

- **C1 Name the cutting kind.** Continuity cutting (matched shots carry the
  story) or compilation cutting (narration carries it, shots illustrate).
  Every board's Technique line names one.
- **C2 The Rule of Six is a budget.** Emotion 51 · Story 23 · Rhythm 10 ·
  Eye-trace 7 · Planarity 5 · Space 4. When a format spends a low criterion
  to buy a high one, the board says which and why.
- **C3 Cutaway ≠ insert.** Insert = detail already inside the master.
  Cutaway = material outside the master. Mislabeling either is an error.
- **C4 Jump cuts are spends, not accidents.** Log JUMP CUT where time is
  removed inside a setup; never soften it to CUT. Lineage: the device is
  as old as Méliès' stop-trick and was made modern grammar by Godard's
  *Breathless* (1960) — cite the lineage, not just the code.
- **C5 Transition codes are the standard's own.** CUT · CONT · JUMP CUT ·
  DISS · END — the data holds the codes, not prose variants.

## D. Visual structure (Block, The Visual Story, 2001)

- **D1 Seven components.** Space, line, shape, tone, color, movement,
  rhythm. A board's form read names the components doing the work.
- **D2 Contrast & affinity.** Sameness unifies (templates), difference
  punctuates (hooks, evidence). Name which one a post runs on.
- **D3 Space has types.** Deep, flat, limited, ambiguous. A slideshow of
  stills is flat space with graphic continuity — log it as that, not as
  camera movement it doesn't have. (A Ken Burns drift is logged as what it
  is: "slow zoom on stills".)

## E. Animation practice (Thomas & Johnston 1981; Williams 2001; X-sheet craft)

- **E1 Staging is clarity.** One idea per beat, unmistakably clear:
  placement, silhouette, levels before detail.
- **E2 Key poses carry beats.** In CGI/template work, name the key pose per
  station; a pose held while time passes is a HOLD and is logged as one.
- **E3 Levels are logged.** Composite layers (animation / inset / caption
  band) are listed in order, as cel levels were.
- **E4 Timing is counted in frames.** Durations in seconds AND frames at
  the delivery rate; panel durations sum to runtime (slugging in reverse).
- **E5 Dialogue is broken down, not summarized.** Where speech carries the
  post, the board quotes or precisely locates it; TEXT (burned-in) and
  DIALOGUE (spoken) never merge — in short-form, the text is often the script.

## F. Board craft (Katz 1991; Hart 2008; Glebas 2009)

- **F1 Never renumber.** Added shots take letter suffixes.
- **F2 One panel per shot; beats inside a shot are CONT panels.** A panel
  that secretly contains a cut is a logging error (flag it, as Bowring SH06
  does).
- **F3 Fields the footage doesn't support read n/d.** No decorative values,
  no equivalent-lens guesses, no angle for a still that has none.
- **F4 Identity is checked against the work itself.** Names, roles and
  ownership come from the video's own captions/credits and the archive's
  verified records — never from a plausible summary. (Audit finding 1,
  2026-12-06: a host/guest inversion caught exactly this way.)
- **F5 Provenance is part of the record.** A repost is logged as a repost,
  in the board, where a reader will see it.

- **F6 Transitions are verified, not eyeballed.** Every board's TRANS
  claims are checked against objective scene-cut detection (ffmpeg,
  threshold ~0.35). Zero detected cuts corroborates CONT; detected joins
  inside a "continuous" board force correction. Where panels mark beats
  rather than shots (long or dense posts), the board is labeled a BEAT
  BOARD in its form line with the detected discontinuity count — the
  disclosure is what makes the panel honest (extends F2).

## G. Terminology integrity (added by the apparatus audit, 2026-12-06)

- **Sourced terms** carry their literature with them (Mascelli, Murch,
  Block, Arijon, Thomas & Johnston, X-sheet craft). **Contemporary
  industry terms** are marked as such: *oner* is current production slang
  (post-2000s), not a classical term, however standard it now is on sets.
- **Fleet coinages are labeled coinages**, never dressed as sourced
  vocabulary: *swarm* (the AI-anatomy channel cluster and its shared
  template), *caption-beat board* (a beat board whose panels key to
  caption beats). *Beat board* itself is a genuine story-department form.
- **Near-collision pairs are policed**: inset (PiP overlay) ≠ insert
  (detail inside the master); levels (composite layers) ≠ layout.
- **Tools and their limits** (audited): ffmpeg scene detection at 0.35 is
  a flagging instrument, not a judge — dissolves double-count, animation
  movement inflates scores, similar-framing cuts hide; every flagged
  boundary gets human visual adjudication. The 16×16 luminance panel
  signature is color-blind and motion-sensitive — flags only, confirmed
  by eye (its two phantom flags, boards 12/13, came from my own wrong
  file mapping). Headless screenshots show renders, not console errors;
  a missing render is the error signal, and renders are always read.

## Sources
Mascelli (1965) · Arijon (1976) · Thomas & Johnston (1981) · Katz (1991) ·
Murch (1995, Rule of Six pp. 17–20) · Block (2001) · Williams (2001) ·
Hart (2008) · Glebas (2009) · Kenworthy (2009) · Toon Boom Harmony
documentation (X-sheet/slugging). Full citations: storyboard standard v2.0.
