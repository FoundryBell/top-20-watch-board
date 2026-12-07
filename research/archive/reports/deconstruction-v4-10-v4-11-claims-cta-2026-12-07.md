# V4-10/V4-11 — claim instruments (garlic set) + CTA as fields
Date: 2026-12-07 (04:36 CT run). Method: Muse personally, no delegation.
Script: ~/workspace/tools/v4_10_11_claims_cta.py. Public dataset: claims-cta.json.
Health claims are reported, never endorsed. All scores are presentation-quality
instruments, NOT judgements of scientific correctness.

## Instruments (verified first-hand this run, R0 pattern)
Item wordings read from published scoring tables: mDISCERN = 5 binary items
(clear/concise/understandable; valid sources cited; balanced and unbiased;
additional sources listed; uncertainty mentioned), GQS = 1–5 flow/usefulness
scale, JAMA = 4 binary benchmarks (authorship, attribution, disclosure,
currency) — tables in PMC13593152 (glioma short-video study) and PMC13600497.
PEMAT-A/V is applied as an adapted item subset (8 understandability items,
4 actionability items; percentages over applicable items — "numbers clear"
is n/a where a post states no numbers) and is labelled an adaptation wherever
it renders.

## Two raters
A = strict (a source counts only if named/cited in the copy). B = lenient
(a generic research/trial mention counts as a source mention). Both coded
from the full transcripts + panel records of the board copies.
Krippendorff α (nominal) = 0.843 over 69 paired items (mDISCERN 20, JAMA 16,
GQS 4, PEMAT-U applicable 29). PEMAT-A was consensus-coded in one pass and is
excluded from α. The 5 disagreements: IHL balanced (A0/B1 — the doctor-check),
IHL GQS (2/3), FoodActions sources (A0/B1 — the unnamed "Clinical Trial"
chart), FoodActions terms-defined (A0/B1), FoodActions GQS (3/4),
AnatomyBite summary card (A0/B1).

## Results (A/B)
| Board | mDISCERN /5 | GQS /5 | JAMA /4 | PEMAT-U % | PEMAT-A % |
|---|---|---|---|---|---|
| 08-ihl (Inside Human Lab, 30.7 s) | 2 / 3 | 2 / 3 | 0 | 85.7 / 85.7 | 25.0 |
| 09-foodactions (FoodActions, 251 s) | 3 / 4 | 3 / 4 | 0 | 62.5 / 75.0 | 75.0 |
| 18-iybdaily (IYB Daily, 46.5 s) | 3 / 3 | 3 / 3 | 0 | 71.4 / 71.4 | 0.0 |
| 20-anatomybite (AnatomyBite, 33 s, text-only) | 1 / 1 | 2 / 2 | 0 | 71.4 / 85.7 | 0.0 |

Measured findings:
- JAMA is 0/4 on all four — scored on the video copies themselves: no
  credentials, no reference list, no disclosure, no date appears in any copy.
  (Post dates/platform metadata are V4-14's field and were not counted here.)
- No garlic board names a source. The only evidence artefact in the set is
  FoodActions' on-screen bar chart ("Clinical Trial: Systolic Blood
  Pressure — Baseline vs Post-Trial", −11.2 mmHg as drawn) with no trial,
  author or journal named anywhere in the copy.
- Risk disclosure splits the set: IHL carries a doctor-check but no
  garlic-specific risks; FoodActions carries specific risks (bleeding with
  anticoagulants, reflux/stomach aggravation) in its final section; IYB Daily
  carries an anti-overclaim disclaimer ("not a miracle cure") but no risks;
  AnatomyBite carries neither.
- Hedging splits the set the same way: IYB Daily hedges throughout and states
  no absolute; AnatomyBite's five text claims are all unhedged; FoodActions
  mixes hedges ("in some clinical trials", "up to") with absolutes ("zero
  active medicine", "zero cardiovascular benefit"); IHL mixes "may" hedges
  with one unhedged "is known to reduce…" assertion.
- Actionability is bimodal: FoodActions 75% (crush → wait 10 minutes → cook,
  shown on screen) vs 0% for IYB Daily and AnatomyBite, which describe an
  effect but instruct no action. IHL 25% (eat/add garlic, no dose or steps).
- Engagement correlation: n/d, stated — views exist for 1 of 4 garlic boards
  (IHL 194,300 plays) and comment counts for 0 of 19 boards, so no correlation
  can be computed here. The proposals' two cited literature values (none;
  r = 0.732 in another corpus) are recorded in claims-cta.json as cited
  context, neither assumed.

Copy limits recorded in the dataset: the IHL board-copy transcript truncates
mid-sentence at 30.667 s and the FoodActions transcript ends mid-sentence
("Cardiologists calculate hypertension control as a") — both coded as absent
beyond the copy, never reconstructed.

## V4-11 — CTA as fields (all 19 boards)
Field coding (type / keyword / delivery / offer / timestamp) over every
boarded transcript + panel text record, resolving the V4-4 candidate list:
- Present: 1 of 19 — 11-foodiefun, type follow, delivery platform-native
  follow button (spoken), offer a channel promise ("cook smarter, eat safer,
  and save so much time in the kitchen"), timestamp 29.92 s, verbatim
  "Smash that follow button on FoodieFun right now". No keyword.
- Absent: 18 of 19, each with its keyword-scan record in claims-cta.json.
- Keyword funnels: n/d for the boarded set — the plan's examples (Yang Mun /
  Ken Remedie / Mother Satori) are AI-card posts outside the 19 boarded
  posts; no keyword/DM/bio-link CTA exists in any boarded record.
- Baseline carried with the contrast, per the quadruple-check: median
  3 comments per post (proposal-supplied corpus baseline). Per-board comment
  counts are n/d in the local files, so the single CTA is reported WITH the
  baseline and no CTA effect is claimed.
tiers.json CTA items are now status field-coded-V4-11 with the coded fields;
boards.json carries signature.claims (garlic set) + signature.cta (all 19);
boards.html renders a "Claims & CTA" line per board.

## Next
V4-12/13/14 (C2PA + IPTC provenance; similarity-dip seam location + hand
drift log; comparability fields + recipe element tiering).
