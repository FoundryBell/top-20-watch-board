# V4-8/V4-9 — Hook codebook + curiosity gap ledger (2026-12-07)

Research date: 2026-12-07 (04:06 CT run). Method: Muse personally, no delegation.
Script: ~/workspace/tools/v4_8_9_hooks_gaps.py. Public dataset: hooks-gaps.json;
per-board fields: boards.json signature.hook_codebook + signature.gap_ledger.

## V4-8 hook codebook
10 types (question / anomaly / claim / motion / face / text-led / character /
contrast / instruction / none), coded on three channels (verbal / visual / text)
over the 0–3 s window. Two passes: Coder A from the panel record (shot-1
action/text/dialogue as filed); Coder B independently from the V4-6 aligned
words in 0–3 s, panel text, and stated action-keyword rules. Both passes ship;
disagreements are kept, not resolved silently.

Reliability (Krippendorff alpha, nominal, two coders, n=19 boards):
- verbal: agreement 17/19, alpha 0.854
- visual: agreement 15/19, alpha 0.694 (weakest channel — visual typing from
  prose/action rules is the least determinate, consistent with the reference
  audit's reliability gradient)
- text: agreement 18/19, alpha 0.908

Coder A verbal distribution: claim 8, none 5, question 4, character 1,
instruction 1. All hook labels are INTERPRETIVE (codebook-coded), never
measurements; the old single-coder hook_trigger is retained in boards.json
with an explicit reliability note and the render now labels it interpretive.

Predicted-effect source carried per the quadruple-check: the TikTok-ads churn
finding (churn steepest at the start) is the hook block's causal-layer source;
at n=19 boards this stays a hypothesis with corpus scope, mechanism only.

## V4-9 gap ledger
21 gaps coded across 19 boards (every board has an entry; Parrish's entry
states the absence of a gap). Explicit/implied rule (binding): "explicit"
requires a spoken interrogative FORM in the aligned speech (wh-word /
aux-inversion / conditional premise) — Whisper punctuation alone never counts.
Three boards are explicit via the on-screen TEXT channel only (TardiBabe,
AnatomyBite, Yuka) and are labelled as such, spoken-form test n/a.

Outcomes (full payoff set incl. Loewenstein's disappointment clause):
pays-off 15 · reopens 2 (FoodScienceBabe natamycin reveal; Smart Food serial
"next episode") · closed-but-disappointing 1 (IYB Daily: "real biology, not a
miracle cure, just chemistry" — the maker's own closing words) · deflates 1
(MassSpec: the meat question never lands a clean named answer) · open-at-end 1
(InsideBody: visual premise only, no verbal payoff codable) · none 1 (Parrish).

Triple-check correction verified in the ledger: Zack's transcript contains
zero explicit interrogatives — its gaps are implied; the recipe rewording
that depends on this is filed under the RECIPE HONESTY block (Phase 4).

## Limits
Close times are coded from the speech/panel record, not re-timed frame-exact;
opened_at_s is 0.0 where the gap opens in the hook window and null where the
record does not time it. Coder B's visual channel falls back to Coder A's
value only where shot-1 action prose carries no codable signal — those boards
are identifiable in hooks-gaps.json by construction and the visual alpha
should be read with that caveat.
