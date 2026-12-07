# Deconstruction V5-5 — Narrative & motion (NS-01…05, MF-01…03) — 2026-12-07

Research date: 2026-12-07. Method: fielding pass over existing coded records
(shot functions from shot-analysis v3 + the remaining-boards pass, in
boards.json `analysis_data`; V4-9 gap ledger; V4-11 CTA fields; V4-5 Salt
movement coding; V4-6 aligned words; V4-1 exact fps). No new measurement.
Script: `~/workspace/tools/v5_5_narrative_motion.py`; public dataset:
`narrative-motion-v5.json`; `signature.narrative_motion_v5` on all 19 boards;
boards.html line rendered, DOM-verified locally pre-push (19 lines, no
undefined values).

## Source verification (first-hand, this run + extraction register)
- NS-01/NS-02 (Sallam et al., ACM): UNVERIFIED — ACM bot-walled across nine
  attempts (EX-6). Only the component definitions are used; the supplied
  shares (32.5% / 30%, Linker 20%/17%) and decay predictions are NOT carried.
- NS-03: verified at abstract+response level in EX-19 (Georgakopoulou,
  Narrative Works 13(2):11–34 — formatted authenticity; the travelling unit
  is the template). The database's ScienceDirect URL was not re-opened.
- NS-04: verified first-hand in EX-5 (Frede et al. 2026, DOI 10.5334/joc.501;
  illustrating the gap is the active ingredient; peak at 33% prior knowledge).
- NS-05: source read in full in EX-11 and reclassified PR→OBS
  (self-published Zenodo review). Descriptive coding only.
- MF-01: DEAD at the cited URL — grid.uns.ac.rs/learning/motion-graphics-easing
  returned HTTP 404 on text fetch this run (2026-12-07). PG text as supplied.
- MF-02: DEAD at the cited URL — fotor.com/blog/do-you-need-motion-graphics/
  returned HTTP 404 on text fetch this run. PG text as supplied.
- MF-03: SAMVIQ / ITU-R BT.1788 method verified in EX-20; Zenodo record not
  re-opened this run.

## NS-01/NS-02 — E/I/P/R + Linker (interpretive, stated mapping)
Mapping: E = first HOOK/ESTABLISH shot; I = first INSTRUCT/DEMONSTRATE/
EVIDENCE shot; P = first PAYOFF/REVEAL shot; R = first PAYOFF/AMBIENT/REACT
shot after P. Results: full arc E+I+P+R+ on exactly 2/19 (InsideYourBody,
IYB Daily); E+I+R+ ("No Tension") on 0/19; chain on 0/19; the other 17 are
partial — 15 are E+I+P+ (R absent because the PAYOFF shot is the final shot:
under this mapping R needs a distinct post-peak shot), Bowring/IHL/TardiBabe
are E+P+I+R+ (a PAYOFF/REVEAL-coded shot precedes the first I shot), Parrish
is E+P+, Smart Food E+P+R+. Linker present on 1/19 (FoodieFun, the corpus's
single coded CTA, 29.92 s).

## NS-03 — Small stories (interpretive, two passes)
Audience awareness: Pass A (panel record: you/your in dialogue or eyeline-to-
lens in action/cont) yes on 13/19; Pass B (aligned speech: you/your) yes on
14/19; Krippendorff α (nominal) = 0.471 — the disagreements are structural
(Parrish/AnatomyBite: gaze without "you" in speech; TardiBabe/Yuka: "you" in
sung/aligned speech without a panel-record marker), filed per board.
Situational-embeddedness keywords found on a minority of boards (full lists
per board in the dataset). Temporal openness from the gap ledger: resolved
on 17 boards, open on InsideBody (open-at-end gap), n/a on Parrish (no gap).

## NS-04 — Gap size + close deadline (joins V4-9's 21 gaps)
Opened within 3 s: 11/21 (the rest have opened_at null in the ledger —
implied gaps). Size (stated interpretive rule, anchored at Frede's 33%
peak): moderate-solvable on the explicit specific gaps, large on implied
gaps, small on explicit-generic. Close-by-80% deadline: evaluable on only
4/21 gaps — the gap ledger stores outcomes, not close timestamps; a close
time is coded only where the ledger's own evidence states one. All other
gaps ship the deadline as n/d with that reason.

## NS-05 — Reward schedule (descriptive only)
Within-post cadence: PAYOFF shots 1 on 18/19 boards, 0 on Smart Food;
gap payoffs counted per board in the dataset. Account-level reward schedule
ships n/d ×19: a schedule is a property of a post series and the corpus
boards n=1 post per account. No virality mechanism is claimed (OBS source).

## MF-01…03 — Motion & frame rate
- MF-01 easing: n/d ×19 — no animation-track/optical-flow instrument in the
  local files and the panel record does not code easing per element.
- MF-02 decorative motion: stated proxy only — Salt-counted camera movement
  on AMBIENT-function shots = 0 across the corpus (18 Salt-counted movement
  shots exist; none falls on an AMBIENT shot). The retention claim is PG
  with a dead source and is NOT evaluated as an effect.
- MF-03: exact fps carried per board from V4-1 (24.0 IYB Daily to 30.0;
  most 29.97/30). The 60 fps / 30 fps lines ship as production rules for
  future fleet content (integration map), not judgements on these copies.

Health claims are reported, never endorsed. All interpretive codes ship
labelled with their codebook; nothing here is a measured effect.
