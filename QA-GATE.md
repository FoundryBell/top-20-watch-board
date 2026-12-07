# QA Gate — Watch Board accuracy checklist

Created 2026-12-07 after the external audit & evaluation of this repository.
Every item is machine-checked by `qa_check.py` where a machine can check it;
the rest are human checks with the checker named. A release that fails any
item does not ship. Run: `python3 qa_check.py` (exit 0 = PASS).

## A. Structure & inventory (machine)
- A1. `index.html` tag balance: every `<section>`, `<div id="board">`,
  `<div id="leaderboard">`, `<article>` opens and closes in the right parent.
  Specifically: the hero `<section>` closes BEFORE `<div id="board">` opens,
  and `#board` contains exactly cards 01–28 as direct children.
  (Root cause of the 2026-12-07 audit's render failures: a stray `</section>`
  inside card 21 closed `#board` early and stranded cards 22–28 and the
  leaderboard outside it.)
- A2. Rendered-DOM count (headless): 28 cards inside `#board`; the AI tier
  header counts 8 accounts; every `#card-NN` anchor from the AI chip index
  and the leaderboard resolves to a card inside `#board`.
- A3. Header/footer stats equal the counted inventory: accounts table rows,
  distinct video files referenced, transcripts present, storyboards,
  AI personas. Numbers are counted, never typed from memory.
- A4. No literal `undefined`, `NaN`, or `[object` string anywhere in the
  rendered text of index.html, boards.html, megapicture.html.

## B. Card ↔ board ↔ video agreement (machine + human)
- B1. For every boarded account, card title, board title, video file and
  transcript describe the SAME post — or the card carries a visible
  "different post" note naming both posts (the Board 15 / Yuka pattern).
- B2. A card's view count belongs to the post its metric line names; if the
  playable video is a different post, the note says so in the same card.
- B3. Every panel still is read against its ACTION/STAGING text by a human
  who has opened the still. A still that contradicts the text fails the
  board until the text (or the still's timestamp) is corrected.

## C. Metrics discipline (machine)
- C1. No BPM, beat-cut alignment, or cut-to-beat figure appears in any
  front-facing copy (Patterns, signatures, recipes) while music provenance
  is n/d. Full-mix librosa values live only in the data files, labelled
  QUARANTINED — speech-contaminated, octave-ambiguous (R0 sensitivity
  re-run, 2026-12-07).
- C2. Corpus statistics are reported split: short-form boards (≤60 s)
  separately from long-form / uncut beat boards (>60 s). No pooled
  panel-duration mean is published without both splits beside it.
- C3. Panels are called beats where they are beats (CONT / overlay /
  section panels inside one take are counted and named as such).

## D. Recipes (machine)
- D1. "Make them exactly" contains only recipes whose exemplar is a
  boarded post. Unboarded exemplars sit in a separate, clearly labelled
  section and are never called exact recipes.
- D2. Every recipe states its element tiering (observed n=1 / replicated /
  n/d, tested 0) in the recipe itself, not only in fine print.

## E. Domain & claim accuracy (human, recorded in data)
- E1. Cross-domain craft benchmarks (posts with no food-health content:
  toddler brownies, surgical animations, tear microscopy) carry an
  explicit Cross-Domain tag on card, board and leaderboard wherever they
  are ranked by views.
- E2. Every boarded post and every card carries a claim-accuracy tag from
  the controlled vocabulary — Evidence-aligned / Overstated / Unsourced /
  Misleading / No health claim — with a one-line basis. Presentation
  quality scores (V4-10) are never presented as scientific correctness.
- E3. Transcripts: known ASR errors are normalised at source and the
  normalisation is noted on the board (precedent: alliinase/alliin,
  JECFA). Uncorrected ASR strings on the banned list in `qa_check.py`
  fail the gate.

## F. Release (human)
- F1. The publisher opens the live pages after deploy and reads the
  hero stats, one AI card, one board signature and the recipes section
  with their own eyes before calling the release done.
