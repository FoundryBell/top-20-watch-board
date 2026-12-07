# V4-15 megapicture outputs + V4-layer audit — shot strips, tier lanes, t=0 hook stack (2026-12-07)

Research date: 2026-12-07 (05:36 CT run). Method: Muse personally; scripts
`~/workspace/tools/v4_15_megapicture.py` + `v4_15_page.py` (whisper-venv python,
ffmpeg frame extraction). Sources are the already-verified public datasets
(boards.json, tiers.json, cut-scores.json, hooks-gaps.json) — slug is the only
join key. Health claims are reported, never endorsed; hook codes are
interpretive, never measurements.

## What shipped (public repo, FoundryBell/top-20-watch-board)

- `megapicture.json` — per board (19): panel shot strip, boundary strip,
  tier lanes, hook stack entry; plus the cross-post hook stack.
- `megapicture.html` — the rendered megapicture page.
- `megapicture/<slug>/b-NNN.jpg` — 318 new boundary frames (2.2 MB total).
- `megapicture-audit.json` — the V4-layer field trace.
- boards.json: `signature.megapicture` on all 19 boards + `meta.megapicture`;
  boards.html: per-board Megapicture line + a V4-15 paragraph in the
  standard section.

## Measured findings (numbers)

- Panel shot strip: 113 verified midpoint stills (existing panels/), each
  metadated with its shot time span and scale.
- Boundary strip: frames extracted at +0.04 s after each V4-2 adjudicated
  cut/jump-cut candidate — 318 frames (314 cuts + 4 jump cuts), 0 extraction
  failures. Per board: Carvalho 126, FoodActions 34, Parrish 28, TardiBabe 20,
  FoodScienceBabe 16, MassSpec 15, Smart Food 13, Gartner 11, Bowring 10,
  AnatomyBite 9, Yuka 9, IYB Daily 7, InsideYourBody 7, IHL 5, InsideBody 4,
  FoodieFun 4; zero on Zack (no boundary found by any detector), Perez (its 6
  candidates are caption-pop/overlay beats on the locked take) and ALBY (its
  single candidate is not a cut/jump-cut verdict). Caption-pop/overlay (14)
  and end-of-file (5) candidates are excluded from the strip — they are not
  shot boundaries; they remain in the BEAT tier/markers.
- Tier lanes: 7 lanes per board (SHOT/BEAT/SPEECH/TEXT/MUSIC-SFX/
  INSET-GRAPHIC/CTA) with item counts and duration coverage (item durations
  clipped to the PTS duration). Full-coverage lanes are the norm for
  SHOT/BEAT/MUSIC-SFX; empty lanes (e.g. Zack TEXT/CTA 0 items) render as
  stated zeros, not blanks.
- Hook stack: all 19 posts aligned at t=0 over 0–3 s — t=0 panel frame,
  V4-8 two-pass codes (A/B) per channel, speech 0–3 s, first adjudicated
  cut/jump-cut time. Earliest first boundary: Parrish 1.001 s; latest:
  FoodActions 16.0 s; none found: Zack, Perez.

## V4-layer audit trace (megapicture-audit.json)

Every signature field on all 19 boards (44–48 fields per board, 49 distinct
keys incl. board-specific ones) is mapped to an instrument, a stated
rule/codebook, or n/d-with-reason: **0 untraced fields**. This is the audit
of the V4 layer only — it is NOT the programme final audit. Open items the
trace names explicitly: accessibility_tier still uses the Phase 1 rule
(P20 RECODE to the proposal's 0–3 definitions remains an open ledger block);
subject-height ratio n/d ×113 shots; OCR n/d; identified music/music source
n/d ×19; object/character drift n/d; post date / followers-at-posting /
account median / breakout multiple n/d per board (n=1 per account).

## Verification

Local screenshots read personally this run before commit: megapicture.html
hook stack (all rows, t=0 frames, A/B codes, speech, first boundaries) and
the Gartner per-board section (shot strip, 11 boundary frames with
metadates + verdicts + scores, tier lanes with coverage bars). Live-site
verification after push is recorded in the ledger check-off note.
