# Shot analysis v3 — remaining boards hand-coding (2026-12-07)

Research date: 2026-12-07. Method: Muse personally, single coder, same codebook as
reports/shot-analysis-v3-2026-12-07.md (function vocabulary HOOK / ESTABLISH /
DEMONSTRATE / EVIDENCE / REVEAL / REACT / INSTRUCT / PAYOFF / AMBIENT; Murch
Rule-of-Six priority for the cut INTO the shot, ordinal only; Block dominant
component SPACE / LINE / SHAPE / TONE / COLOR / MOVEMENT / RHYTHM; gap events
from the V4-9 ledger). Coded from the frame-verified panel record
(action / staging / dialogue / text) for every shot. Interpretive coding,
labelled as such — not a measurement. Script:
~/workspace/tools/shot_analysis_remaining.py; public dataset:
shot-analysis-remaining.json; boards.json analysis_data + analysis text on all shots.

## Scope closed
- 72 shots of the 12 non-flagship boards hand-coded (function / Murch / Block /
  gap): Carvalho 10, TardiBabe 6, InsideYourBody 6, MassSpec 4, FoodActions 10,
  IYB Daily 4, AnatomyBite 5, FoodScienceBabe 4, ALBY 8, Smart Food 6,
  FoodieFun 4, Yuka 5.
- Speaker-visibility coverage notation (script-supervisor lined-script:
  straight = speaker on camera, wavy = speech covered but speaker off camera,
  none = no speech in shot) added for ALL 113 shots — the 72 above plus the
  41 flagship shots, whose coverage had not been filed in the v3 pass.
  Corpus: straight 53, wavy 42, none 18 (of 113). Animated voiced characters
  in frame code straight (Smart Food, FoodieFun); a presenter in a circular
  inset or split screen codes straight (Gartner, ALBY, FoodScienceBabe);
  narration over CGI / graphics / hands-only lab work codes wavy.
- boards.html now renders a Coverage row per panel (screenshot-verified).

## Counts (72 newly coded shots)
Function: DEMONSTRATE 21, HOOK 11, PAYOFF 11, INSTRUCT 9, EVIDENCE 7,
REVEAL 5, ESTABLISH 4, REACT 2, AMBIENT 2.
Murch (cut into shot): STORY 35, first frame 12, EMOTION 11, RHYTHM 7,
n/a — uncut (CONT) 7 (all ALBY section beats of one split-screen take).
Coverage (72): wavy 34, straight 27, none 11.
Gap events placed on shots: 13 (12 opens + the IYB Daily closed-but-disappointing
close, filed in the analysis text; the renderer's gap line carries opens only,
matching the flagship convention).

## Findings from the coding itself
- DEMONSTRATE is the corpus's working function outside the flagships: 21/72.
  The AI anatomy swarm boards (InsideYourBody, AnatomyBite, FoodActions)
  code DEMONSTRATE on 14 of their 21 shots combined — the template's flatness
  found in the flagship InsideBody pass is the swarm's shared property, now
  counted on all three boarded swarm posts.
- Carvalho is the only non-flagship board with EVIDENCE as its modal function
  (5/10) — and the only board where coverage alternates by design: straight on
  the full-frame presenter shots (1, 4, 8, 9, 10), wavy on every graphic /
  pictogram / paper shot (2, 3, 5, 6, 7). The lined-script pattern IS the
  lecture's pulse named in its staging notes.
- Coverage discrepancy found and filed, not hidden: TardiBabe (4 shots) and
  Yuka (2 shots) carry aligned words in the V4-6 pass where their panel sound
  fields read "No speech (transcription-verified)". The aligned words are song
  vocals (TardiBabe: 53 words across the microscopy shots, e.g. at 5.7 s,
  probabilities 0.91–0.99). Coverage follows the aligned-word record (wavy —
  singer off camera); the panel field describes spoken dialogue. Both records
  stand, with this note as the reconciliation.
- Smart Food SH6 carries panel dialogue ("the villains are ready…") with 0
  aligned words inside the panel span in analysis_data — coverage coded
  straight from the panel dialogue record (Doc Broc on camera); the span
  mismatch is noted here, the word count is not altered.
- End cards code AMBIENT, not PAYOFF, where the card is the whole shot
  (TardiBabe SH6, IYB Daily SH4) — a brand card carries no payoff content.

## Limits
Single coder (Muse); no second-coder alpha for this pass — the flagship pass
was also single-coder, and the V4-8 two-pass alpha (0.694–0.908) applies to the
hook codebook, not to this function/Murch/Block coding. Values ship labelled
interpretive in the dataset's instrument field.
