# Recipe honesty + P16 method — per-element tiering, Murch ordinal, survival verdict (2026-12-07)

Research date: 2026-12-07. Method: elements copied verbatim from each recipe's
rendered "Non-negotiables" list on boards.html; tiering rules stated below;
Murch rendering checked against the reference audit (Murch's percentages are
his own shorthand, the list "slightly tongue-in-cheek" — a secondary-source
characterisation, UT Austin course wiki, carried as such). Script:
~/workspace/tools/recipe_honesty.py. Public datasets: recipe-honesty.json;
recipes-17.json (per-recipe element_tiering + §17 mirror + tier notes).

## Per-element tiering (closes the tiering half of RECIPE HONESTY)

Tiers: **observed** = present on the recipe's single boarded post (n=1);
**replicated** = present across ≥3 independent boarded posts; **tested** =
a corpus variant lacking the element exists (the FRAPA/C21 repeatability
reading, reference-audit dimension 16); **n/d** = element presence not
verifiable (exemplar not boarded).

20 elements across 9 recipes:

- Observed ×12 — Process Film 3 (single unbroken move; scale oscillation
  between stages with escalation inside each stage; ≤35s), Reaction Harvest 3
  (real credential; real-time reactions; source visible throughout), Prop
  Table 2, Decision Tree 2, Scanner Verdict 2.
- Replicated ×3 — AI Anatomy Template: same body / same route / same order,
  each present across the 6 boarded swarm posts (V4-14 tiering).
- n/d ×5 — Skeleton Escalation 2 + Single-Shot Persona 3: the exemplars are
  wider-corpus cards, not boarded posts; both recipes previously carried no
  tier note at all — they now carry one, with the reason.
- Tested ×0 — no boarded variant lacks any element, so no element is tested.
  Ambient Accident states no element list (its own text refuses replication);
  there is nothing to tier, recorded as such rather than filled in.

## P16 method verdict (closes the P16 method block)

The method requires recipe non-negotiables to be the parameters that
SURVIVE across posts with different completion outcomes — not parameters
that merely correlate with high views. That test cannot run on this corpus:
n=1 boarded post per recipe; for the one multi-post recipe (the swarm,
6 posts) outcomes are n/d on 3/6 posts and the three recorded outcomes use
three different metric definitions (V4-14). Verdict, stated on the board
rather than worked around: **no element in any recipe is a survival-tested
non-negotiable.** The rendered "Non-negotiables" lists are therefore
explicitly re-read as tiered observations (per-element tiers above), and no
element is promoted on view counts — that promotion is exactly the
correlation the method forbids. Each recipe's completion_target_p16 already
carried its per-recipe survival-test status; this pass adds the corpus-level
verdict (p16_survival_status in recipes-17.json) and the on-page note.

## Murch ordinal rendering (closes the rendering half of RECIPE HONESTY)

boards.html presented the Rule of Six as weights in two places (the
Standard's professional-framework paragraph and the sources table:
"Emotion 51% · Story 23% · …"). Both are reframed: the paragraph now gives
the priority order 1–6 and states that the percentages are Murch's own
shorthand, the boards using the order only, as an ordinal sacrifice record,
never as weights; the sources row records the figures as his, on the same
terms. Shot-level Murch coding was already ordinal labels (STORY / EMOTION /
RHYTHM / first frame / CONT) in the shot-analysis datasets. Grep after the
edit: zero remaining "Emotion 51%" / "emotion 51," weight presentations on
the site.

## Already-landed parts of the block (verified this run, not redone)

- Zack recipe rewording: rendered text reads "scale oscillates … and
  magnification escalates within each process stage — not monotonically
  (V4-3 correction)" and "the gaps are implied: the transcript carries zero
  explicit interrogatives (V4-9 gap ledger)"; its Non-negotiables list
  carries the same correction.
- Metric-definition field per boarded post: signature.comparability on all
  19 boards (V4-14, 2026-12-07 05:06 run).
- P30 amendment block: verified closed by the P30 run — all 9 recipes × all
  17 sections exist in recipes-17.json (153 sections; boarded recipes
  populated, 7/8 n/d with reason). The stale §10 wording in the Standard
  paragraph ("awaits the Phase 4 SEO pass") was corrected in this pass —
  §10 has carried the counted P24 inventory since 09:06.

## Verification

Local screenshots read by Muse personally before commit: the recipes
section (tiering lines render on all recipes; a missing-space defect in the
inserted text was caught and fixed, 9 occurrences) and the Standard section
with the details element forced open (Murch paragraph renders ordinally).
Live-site verification after push is recorded in the ledger note.
