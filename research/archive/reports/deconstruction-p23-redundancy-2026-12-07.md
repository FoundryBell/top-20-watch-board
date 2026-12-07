# P23 upgrade — three-channel redundancy proper + working-memory load (2026-12-07)

Research date: 2026-12-07. Method: two-pass coding over the 113 boarded shots.
Pass A is measured: the V4-7 text tier's token-overlap classification
(text-tier.json) — a shot is a candidate when a text item in it is classed
"caption-of-speech (matches aligned words)", i.e. speech and text carry the
same proposition. Pass B is manual coding by Muse (2026-12-07), reading each
candidate shot's panel action record against its dialogue under a stated
depiction rule. Interpretive coding, shipped with its codebook — not a raw
measurement. Health claims in the source posts are reported, never endorsed.

## Codebook (also in redundancy-p23.json)

- Candidate: text item classed caption-of-speech (36 of 113 shots).
- Visual-same: the panel action record states the visual depicts or enacts
  the central object/process named in the speech (object shown, process
  animated, evidence document/chart shown). Talking-head reaction, credential
  backdrops, decorative renders and in-world dramatic dialogue do not count.
- Redundant shot = candidate AND visual-same.
- Working-memory load (stated channel-count rule): 1 for the visual scene +
  1 if dialogue present + 1 if any text item in the shot is novel (independent
  / over-non-speech / no codable tokens) + 1 if an INSET-GRAPHIC tier item
  overlaps the shot. Caption-of-speech text adds 0 — it is redundant by
  definition. Per the V5 CL-04 adjudication (A), this index measures
  proposition duplication; accessibility captions are a separate CAPTION
  channel (P20) and are not penalised here.

## Findings

- Redundant three-channel shots: 24/113 = 21.2% of all shots; 24/36 = 66.7%
  of candidates. The other 12 candidates are speech+text duplicates whose
  visual channel does something else (presenter reaction, backdrop, or an
  interview frame the record does not state as a depiction).
- Per board (redundant / candidates): InsideYourBody 6/6, IHL 5/5, Gartner
  3/3, FoodActions 3/3, Bowring 3/5, Carvalho 2/4, ALBY 1/6, FoodieFun 1/2,
  Perez 0/1, Smart Food 0/1, all other boards 0/0. The swarm/animation boards
  are the redundancy carriers: their visuals animate exactly what the voice
  says while the captions repeat it.
- Working-memory load: distribution 1 channel ×13 shots, 2 ×54, 3 ×35,
  4 ×11; corpus mean 2.39 channels. Highest board means: Perez 3.33 (5 of 6
  shots at ≥3), Carvalho / MassSpec / FoodScienceBabe 3.0. Boards at load 2.0
  with zero ≥3 shots include IHL and InsideYourBody — high redundancy, low
  novel-channel load: the same proposition repeated is not new information.
- This supersedes the Phase 1 dual-channel co-presence proxy
  (dual_channel_share_pct) as the redundancy reading; the proxy counted
  speech+text co-presence only and could not see the visual channel.

## Deliverables

- Script: ~/workspace/tools/p23_redundancy.py (Pass B codes embedded, listed
  per shot in the dataset).
- Public dataset: redundancy-p23.json (per-shot coding for all 113 shots).
- boards.json: signature.redundancy_p23 on all 19 boards; boards.html renders
  a "Redundancy & working memory (P23 upgrade)" line per board,
  screenshot-verified locally pre-push (Board 1 renders fully post-edit).
