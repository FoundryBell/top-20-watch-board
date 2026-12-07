# Deconstruction V5-6 — Remix, search, friction, provenance, accessibility (RM/SE/FR/PV/AC) + MC gate — 2026-12-07

Research date: 2026-12-07. Method: fielding pass over existing coded records
(P28 remix class, P24 SEO inventories, V4-6 aligned words, P13 verbatim text
panel-timed, shot functions, P17 loop class, P20 accessibility recode, V4-12
provenance, P19 synthetic inventory). No new measurement. Script:
`~/workspace/tools/v5_6_remix_search_friction.py`; public dataset:
`remix-search-friction-v5.json`; `signature.remix_search_friction_v5` on all
19 boards; `mc_gate` on all 9 recipes in `recipes-17.json`; boards.html line
rendered, DOM-verified locally pre-push.

## Source verification (first-hand, this run)
- SE-01 VERIFIED: Hootsuite TikTok SEO guide — the top-ranked example
  incorporates keywords "in the caption, on-screen text, hashtags, and in the
  video's audio" (the four-layer stack as coded).
- AC-01 VERIFIED: WCAG Understanding 1.2.2 — captions identify who is
  speaking and include non-speech information conveyed through sound.
- AC-02 VERIFIED verbatim: accessibility.com checklist — speaker must be
  identified when the speaker changes, even if visually obvious.
- PV-02 VERIFIED at the ST source: YouTube support 14328491 — automatic AI
  labels for YouTube GenAI tools, C2PA metadata, or internal detection.
- DEAD at supplied URLs (HTTP 404, text fetch 2026-12-07): RM-01 (conbersa),
  RM-02 (socialk.it), SE-02 (skedsocial), SE-03 (podscan), FR-02 primary
  (hangryfeed; its second citation is a LinkedIn XXXX placeholder), PV-01's
  C2PA 2.1 explainer PDF. PG text stands as supplied in each case.
- FR-01 UNVERIFIED: ACM returned 403 (standing bot-wall, EX-6); the local
  classification uses a stated rule, not the CHI finding.

## RM — Remix
Remix classes corpus-wide: original ×18, reaction (source inset, PiP) ×1.
No boarded post is a duet or stitch; RM-01's distinction is carried as fleet
guidance only. RM-02 audience overlap ships n/d ×19 (verbatim comments are
not readable without login — P22/P26 pass).

## SE — Search (PG rules, coded against the record)
Primary keyword = top P24 spoken content term. Spoken within 10 s on 8
boards (of 15 with a spoken inventory; 4 boards have none). On-screen ≤5 s
is panel-timed and mostly no-hit — the record's text timing is shot-level,
stated. Caption layer is checkable only against title keywords (the original
caption text is not in the board record). Hashtags in the entire record: 1
(Parrish #shorts) — SE-02's 3–5 discipline is unevaluable corpus-wide.
SE-03 first-sentence question form: 5 boards.

## FR — Friction (interpretive, stated rules)
FR-01: friction-sensitive ×1 (ALBY — seamless-loop candidate, P17);
friction-resistant ×18 (PAYOFF shot present, no seamless loop). FR-02
valence (stated word lists): the negative-hook → positive-payoff pattern
occurs on 0/19 boards; hook valences negative ×3 / mixed ×2 / neutral ×14;
payoff valences positive ×2 / negative ×3 / mixed ×1 / neutral ×12 / n/a ×1.
The PG pattern is not a corpus finding.

## PV — Provenance
IPTC digitalSourceType carried per board from V4-12 (2.1 vocabulary; the
2.1 explainer PDF itself is dead at the supplied URL); C2PA manifest states
per spec 1.3 (not found in any board copy; external/redacted/ingredients
n/d). Platform AI label n/d ×19 (disclosure channel not in the record).
Synthetic-element inventory: signature.synthetic_inventory on the 9
AI/hybrid boards.

## AC — Accessibility
AC-01 tiers = the P20 recode (identical definitions): Tier 1 ×11, Tier 0
×4, n/a ×4, Tier 2 ×0, Tier 3 ×0. AC-02: speaker ID in captions absent on
all 19 — no board reaches Tier 2.

## MC-01…03 — Standing gate on every recipe
`mc_gate` added to all 9 recipes in recipes-17.json: 7 assembled from their
representative board's coded declarations/measurements (WMC band, platform
objective, narrative pattern, gap ledger, friction class; LUFS-I/dBTP, cut
rate, channel-conflict/min, CPS pointer; face ratio / overlap / safe-zone
n/d with reasons); 2 ship n/d (exemplars are wider-corpus cards, not
boarded posts). MC-03 diagnosis ships n/d ×9 — no retention curve exists
for any boarded post (V5-3); the six-shape vocabulary is the instrument
when a curve is supplied. The public checklist
(viral-operational-checklist.md) already carries MC-01…03 verbatim in
structure; no threshold changed in this pass, so no checklist edit is owed.

Health claims are reported, never endorsed. PG rules appear only as maker
practice or heuristic (adjudication C), never as measured effects.
