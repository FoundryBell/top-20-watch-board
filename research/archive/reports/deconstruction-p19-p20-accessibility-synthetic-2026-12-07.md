# P19/P20 deepen + P20 recode — accessibility tiers (proposal 0–3) and synthetic-element inventory

Research date: 2026-12-07. Method: stated-rule coding over the existing measured
record (text-tier.json caption-of-speech classification, typography.json caption
reveal modes, panel TEXT/DIALOGUE/form scans) — no new detector; every field below
traces to that record or ships n/d with its reason. Script:
~/workspace/tools/p19_p20_deepen.py. Public datasets: accessibility-p20.json,
synthetic-inventory.json; boards.json signature.accessibility_p20 ×19 and
signature.synthetic_inventory ×9; boards.html render line screenshot-verified.

## P20 recode — definitions (the proposal's own, via the viral DB AC family)

Tier 0 = none (uncaptioned); Tier 1 = auto-captions only; Tier 2 = edited captions
WITH speaker IDs AND non-speech information (the WCAG 1.2.2 discriminators);
Tier 3 = captions + audio description or sign language.

Binding qualifier: a board copy cannot prove auto-vs-edited caption origin
(burned-in captions are in the file; platform auto-caption tracks are not in the
record, and platform auto-captions ship as n/d per board). Caption presence with
neither discriminator therefore codes Tier 1, labelled "caption presence only".

## Results (19 boards)

- Tier 1 ×11: Gartner, Bowring, Perez, IHL, Carvalho, InsideYourBody, FoodActions,
  FoodScienceBabe, ALBY, Smart Food, FoodieFun. Caption-of-speech items per board
  1–6 (text-tier) and/or karaoke/static-line-caption shots (typography).
- Tier 0 ×4: Parrish (panel dialogue logs speech on 3 shots; no captions),
  Zack (narration, zero on-screen text), MassSpec, IYB Daily.
  Two Phase 1 tiers were WRONG under the proposal definitions and are corrected
  here, not silently: MassSpec was "2 (open captions)" — its on-screen text is a
  persistent series header + instrument UI, 0 caption-of-speech items; IYB Daily
  was "1 (sparse captions)" — its form record states "no captions in any sampled
  frame", 0 caption items.
- n/a ×4 (no speech in copy): InsideBody, TardiBabe, AnatomyBite, Yuka.
  (TardiBabe/Yuka carry aligned song/UI vocals — the discrepancy filed in the
  shot-analysis-remaining report; speech presence here follows the panel dialogue
  record + coded voice provenance, per the V4-6 binding wording.)
- Tier 2 ×0, Tier 3 ×0. Speaker ID in captions: present on 0/19. The scan raised
  17 candidate "Label:" hits across two passes; every one was read and adjudicated
  — panel-record field labels (Caption:, Screen:, CFR text:), a "Coming up:"
  segment tag, a "Clinical Trial:" chart title, and brand names heading product
  panels (Yuka). ALBY, the one multi-speaker interview, introduces its guest in
  dialogue (shot 1), not as a caption speaker label. Non-speech information in
  captions (bracketed sound descriptions): 0/19. Audio description / sign
  language: 0/19.
- Old→new: every old "2 (open captions in the post)" board recodes to 1, because
  open captions alone do not meet the Tier 2 discriminator pair.

## P19 synthetic-element inventory (9 AI-involved boards)

Scope: V4-12 IPTC class ≠ digitalCapture/screenCapture (6 trainedAlgorithmicMedia,
2 compositeSynthetic, 1 algorithmicMedia).

- Visual: all shots synthetic on InsideBody (7), InsideYourBody (6), FoodActions
  (10), IYB Daily (4), AnatomyBite (5), Smart Food (6). IHL: 2/5 synthetic
  (CGI artery + stylised vessel); 3/5 human-captured stock photos (form record:
  "stock photos + one CGI insert"). Gartner: all 5 shots mixed — synthetic CGI
  animation in 5/5, human talking head in 3/5 (shots 2, 3, 5), stock/diagram
  insert in 1/5 (shot 3). Zack: 5/5 human-authored CGI.
- Voice: synthetic (TTS) on 5/9 — IHL, InsideYourBody, FoodActions, IYB Daily,
  Smart Food (character voices). Human on Zack (creator narration) and Gartner.
  No voice on InsideBody and AnatomyBite. Voice engine name: n/d on all 19 boards
  (voice_engine field is n/d in the record; no engine is named in the files).
- Music: synthetic = n/d on all 9 (and all 19). No panel log names a music source
  (Music: n/d was 113/113 shots at Phase 1) and no music detector passed R0
  feasibility — synthetic vs library vs original is not codable from the files.
- Graphics/insets: INSET-GRAPHIC items (V4-4 keyword rule) — FoodActions 6,
  Gartner 2, other AI boards 0. Per-item synthetic status n/d (no per-item
  provenance instrument). On-screen text's generation pipeline: n/d.

## What this closes

Ledger Phase 3 block "P19/P20 deepen" and triple-check block "P20 RECODE" —
both checked off with this report. The megapicture-audit.json open item naming
the P20 recode is superseded by this pass (the audit file itself is V4-15's
record and is not rewritten).
