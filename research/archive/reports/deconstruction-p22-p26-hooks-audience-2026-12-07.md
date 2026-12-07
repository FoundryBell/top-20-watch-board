# P22/P26 hooks + audience — hook survival read + comment-sentiment test (2026-12-07)

Research date: 2026-12-07. Method: descriptive join of instruments already on file
(V4-15 hook stack, V4-2 adjudicated boundaries, V4-9 gap ledger, Phase 1 interrupt
metrics) + a comment-readability test by text fetch (browser.open, no login) of one
source page per platform family. Script: `~/workspace/tools/p22_p26_hook_audience.py`.
Public dataset: `hooks-audience.json`; `boards.json` signature.hook_audience ×19;
boards.html "Hook survival & audience (P22/P26)" line rendered.

## Hook survival read (P22) — what it is and is not

Viewer retention / survival is **n/d on all 19 boards**: no retention curve exists in
the local files (P10 ships n/d for the same reason) and none is publicly readable
without login. No survival percentage is inferred from views, likes or cuts.

The shipped read describes the file, not viewers, per board:

- Hook-window (0–3 s, V4-8) boundary class from the first V4-2 adjudicated boundary:
  **held-uncut-through-window ×10, interrupted-within-window ×6,
  no-boundary-found ×3** (Zack, Perez, ALBY — no adjudicated cut/jump cut in the file).
  Earliest interruptions: FoodieFun 0.133 s, Smart Food 0.166 s, Parrish 1.001 s,
  AnatomyBite 1.400 s, Yuka 2.433 s, InsideBody 2.767 s. Latest first boundaries:
  FoodScienceBabe 32.905 s, FoodActions 16.0 s, Gartner 10.933 s.
- Channels active in 0–3 s (tier items starting in window, V4-4/V4-15) and speech
  in window: **speech present in 15/19** hook windows (0–3 s speech field empty in
  the hook-stack record on 14-insidebody, 04-tardibabe, 20-anatomybite, 15-yuka).
- First-gap outcome (V4-9) joined as the hook promise's resolution: pays-off ×14,
  reopens ×2 (FoodScienceBabe, Smart Food), deflates ×1 (MassSpec), open-at-end ×1
  (InsideBody), none ×1 (Parrish, stated absence).

Any predicted-effect reading of these joins is a hypothesis with corpus scope
n=19 (mechanism description only) — CAUSAL-LAYER SCOPE RULE applies.

## Comment sentiment (P26) — tested, n/d with evidence

Test, 2026-12-07, text fetch without login, one source page per platform family:

| Board tested | Platform | Returned | Verbatim comment texts |
|---|---|---|---|
| 16-parrish | YouTube Short | description + keywords only | 0 |
| 17-bowring | TikTok | comment count 9,127 (dated snapshot) + post metadata | 0 |
| 04-tardibabe | Instagram Reel | crawler summary paraphrase + count 1,609 | 0 |
| 18-iybdaily | Facebook Reel | engagement counts only (0 comments on that copy) | 0 |

A crawler paraphrase is not comment text and cannot be sentiment-coded; counts are
not sentiment. Therefore **comment sentiment = n/d on all 19 boards**, and
**comment-derived format signal (sequel / tutorial / rebuttal asks, P24/P26) = n/d
on all 19**, same reason. Even with texts, P26 would need V4-14 controls — post
date / followers-at-posting / account median are n/d on all 19 boards — so no
sentiment-to-outcome reading is licensed either way.

Health claims in the fetched descriptions are reported, never endorsed; comment
and engagement counts above are dated snapshots of the 2026-12-07 fetch, not
board values.
