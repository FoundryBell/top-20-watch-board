# V4-4 — Tier timelines (SHOT/BEAT/SPEECH/TEXT/MUSIC-SFX/INSET/CTA) + OTIO export

Research date: 2026-12-07 (run 03:06 CT). Method: one slug-keyed timeline per boarded
post built entirely from retained datasets — boards.json panels, cut-scores.json
(V4-2 adjudicated candidates), transcripts.json (faster-whisper segments, keyed by
the board copy's file stem from exact_time), exact-time.json fps (V4-1). Script:
tools/v4_4_tiers.py. Public outputs: tiers.json + otio/<slug>.otio (19 files) +
signature.tiers on all 19 boards + a Tiers line on boards.html.

## Tier definitions (ELAN-typed)

| Tier | Linguistic type | Stereotype | Parent | Source |
|---|---|---|---|---|
| SHOT | Shot structure (independent) | None | — | human panels, tc_in/tc_out |
| BEAT | Beat segmentation (independent) | None | — | intervals between V4-2 adjudicated cut/jump-cut candidates |
| SPEECH | Speech transcription (segment level) | Time Subdivision | SHOT | transcripts.json segments; end = next start or PTS duration |
| TEXT | On-screen text (panel-timed) | Symbolic Association | SHOT | panel `text` over its shot interval |
| MUSIC-SFX | Music/SFX (panel-logged) | None | — | panel `sound` verbatim |
| INSET-GRAPHIC | Inset/graphic (keyword rule) | Symbolic Association | SHOT | keyword rule over panel text/action/staging |
| CTA | CTA candidates (pending V4-11) | Symbolic Association | SPEECH | stated keyword scan of transcript + panel dialogue |

ELAN specifics remain cited at one remove (R0: manual ch. 2 verified first-hand for
tier/linguistic-type concepts; the stereotype names above are the ELAN controlled
vocabulary as documented there).

## Corpus totals (779 items)

SHOT 113 · BEAT 337 · SPEECH 107 · TEXT 82 · MUSIC-SFX 113 · INSET-GRAPHIC 25 · CTA 1.

- BEAT extremes: Carvalho 127 beats vs 10 panels; Zack and Perez and ALBY 1 beat each
  (no adjudicated cut inside the file).
- SPEECH: 107 segments across 15 boards. Four boards have zero speech segments —
  14-insidebody, 04-tardibabe, 20-anatomybite, 15-yuka. This is a transcription-record
  statement, not a "no speech in the video" finding (V4-6's segmentation pass is the
  instrument that can make that claim; the plan's rule stands).
- TEXT: 82 panel-timed items on 17 boards (Parrish and InsideBody log no on-screen
  text). Timing is the panel interval — OCR-verified timing is V4-7, stated in the data.
- MUSIC-SFX: 113 items, one per panel, carrying the sound log verbatim. The tier
  exposes the standing defect instead of filling it: identified music remains n/d
  exactly where the panels log it n/d.
- INSET-GRAPHIC: 25 items on 10 boards under the stated keyword rule
  (icon/diagram/chart/graphic/logo/equation/infographic/picture-in-picture/
  split-screen/overlay graphic). Rule-based retrieval from the panel record, not a
  visual detection pass — labelled as such in tiers.json.
- CTA: exactly **1 distinct candidate** across the 19 boarded posts — FoodieFun
  (11-foodiefun) at 29.92 s: "Smash that follow button on FoodieFun right now…".
  The transcript segment and the panel dialogue record the same event; the builder
  dedupes them (an earlier pass double-counted it as 2 — corrected in this run).
  The keyword funnels named in the plan (Yang Mun / Ken Remedie / Mother Satori)
  are AI-card posts, not boarded videos, so they are not in this tier's scope;
  V4-11 codes CTA fields for the boarded set and will meet the funnels there if
  its scope extends. All other "follow/buy/comment" transcript hits are narrative
  uses, rejected by the narrow phrase pattern — the pattern is in the script.

## OTIO mapping (native objects before metadata)

OpenTimelineIO 0.18.1 (installed into the R0 venv this run; import + write + read-back
verified). Per board: Timeline → Stack of 7 Tracks (one per tier; SPEECH and
MUSIC-SFX as Audio kind, the rest Video); items as Clips with RationalTime
source_ranges at the file's exact fps (29.97 / 29.9954 / 30 / 24 inherited from V4-1);
uncovered spans as Gap objects so every track spans the full PTS duration; the 337
V4-2 adjudicated candidates as Markers on the SHOT track (colour by verdict: cut red,
jump cut orange, caption/overlay cyan, end-of-file gray), each carrying its sources,
ffmpeg score and adjudication basis in namespaced metadata. **No Transition objects
exist in any export**: V4-2 adjudicated 0 dissolves corpus-wide and a cut is a clip
boundary in OTIO — recorded in each timeline's metadata rather than faked. Board
fields (slug, account, platform, fps, duration, file) sit in the `foundrybell`
metadata namespace on the timeline; ELAN type/stereotype/parent on each track.
CONT/overlay-as-TRANS is retired by construction: overlays live on TEXT/INSET tiers
and timed overlay candidates are markers, never transitions.

## Read-back verification

All 19 .otio files re-opened with OTIO 0.18.1: track clip/gap counts match tiers.json
on every board (e.g. Carvalho SHOT 10c/1g, BEAT 127c/0g, SPEECH 38c/0g, 129 markers;
IYB Daily rate reads back 24.0; FoodScienceBabe 29.9954). Marker total across the
corpus = 337, equal to the V4-2 candidate count.

## Honest limits carried forward (stated in the data, not hidden)

- SPEECH is segment-level. The single word-alignment pass (V4-6) feeds this tier,
  the hook verbal channel, gap timing and ducking — the tier is re-exported then.
- TEXT timing is panel-timed until V4-7's OCR pass (sampling driven by V4-2 scores).
- CTA is candidates-only until V4-11 field coding, and its corpus baseline rule
  (median 3 comments) applies when V4-11 cites contrasts.
- P30's 17-section recipe schema now has its vehicle: recipes read from these
  tier timelines / OTIO metadata in Phase 4.
