# Deconstruction V5-4 — cuts, sound, text (JC-01..03, SD-01..04, TX-01..04) (2026-12-07)

Research date: 2026-12-07 · Method: Muse personally, no delegation. Sources verified
first-hand before coding (R0 pattern); coding is a fielding pass over existing
instruments (V4-2 adjudicated cuts, P2/P3 jump-cut pass, Phase 1 loudnorm LUFS-I,
V4-6 sound tier, P13 typography dwell bounds) plus one new measurement: true peak
(dBTP) per board copy via ffmpeg loudnorm analysis. Public dataset:
cuts-sound-text-v5.json; boards.json signature.cuts_sound_text_v5 x19; boards.html
"Cuts, sound & text (V5-4)" line per board.

## Source verification (2026-12-07, first-hand)
- JC-01..03 VERIFIED: Dost & Huang PDF opened in full — seamless = removing silence
  while preserving continuity; overlapping = slight audio overlaps creating track
  disruptions; field bands mean 0.37 cuts/s, low/median/high 0.189/0.331/0.517;
  N=242, 2x3+control; seamless raised liking, overlapping raised sustained
  engagement (attenuating as frequency rose).
- SD-01/SD-02 VERIFIED with a filed discrepancy: OpenMontage sound-design.md at the
  supplied commit states -14 LUFS (YouTube/TikTok/IG), TikTok true peak -1 dBTP,
  dialogue -6..-12 dB peak, music -18..-20 dB during speech, duck 6-12 dB (up to
  22 dB complex educational). The database's SD-02 text (narration -14..-12 peak;
  music -24..-20, duck -6..-8) is NOT the card's figures. Both recorded; neither
  silently preferred.
- SD-03 VERIFIED via RouteNote tempo page: 90-110 BPM Natural/Conversational
  (tutorials, "feels human at walking pace"), 120-140 Energetic (short-form).
- SD-04 VERIFIED: CreatorBlade cross-niche passage verbatim (single-niche peaks
  fast and fades; crossing niches = longer runway, 2-3 more days of boost). PG.
- TX-01 PARTIAL: supplied npm URL returned 403 (page UNVERIFIED); Netflix 20 CPS
  adult / 17 children / 42 chars / 2 lines corroborated via search-surfaced
  summaries of the Netflix Timed Text Style Guide. TX-01's eye-tracking evidence
  URL is a literal XXXX placeholder — UNVERIFIED, never guessed.
- TX-02 UNVERIFIED: Wiley DOI returned 403; two-line finding carried as database
  text only. TX-03 UNVERIFIED: ACM page not opened (standing ACM 403 pattern).
- TX-04 VERIFIED: developeron29/vertical-safe-zones README in full — TikTok
  240/660/120/300-beside-buttons, Reels 270/670/65/65, Shorts 288/672/48/192,
  all-three 288/672/120/300 (safe area 660x960 = 30.6% of frame); the repo notes
  the apps publish no exact numbers for regular posts (template-derived, PG).

## JC — jump cuts
Jump-cut joins exist on exactly 1/19 boards: Parrish, 9 joins total (5 panel +
4 V4-2 adjudicated) = 1.52 joins/10s at 59.293s; all other boards 0. Seamless
subtype coded on 0 joins (P2/P3: none seamless-like; Parrish aligned-speech gaps
at joins are 0.8-6.8s). Overlapping subtype n/d on every join — an ASR word
stream cannot represent audio overlap, so JC-02's ≤1/10s overlapping cap cannot
be evaluated on this corpus. JC-01's outcome claims are Dost & Huang's
experiment's, never effects claimed here.

## SD — sound
- SD-01: LUFS-I (Phase 1) -25.95 (Perez) to -12.07 (Zack). dBTP measured this
  run on all 19 board copies: -8.09 (Perez) to +1.86 (Yuka); 11/19 copies exceed
  -1.0 dBTP. Board copies are Lavf re-encodes — these are copy measurements, not
  the makers' masters. Adjudication B honoured: the -14/-1.0 maker target and
  the index's ≈-16 LUFS platform figures are both recorded per board; no
  platform target is claimed that a platform has not published.
- SD-02: full-mix short-term contrast (V4-6 proxy) -2.11..+1.06 dB corpus-wide —
  reaches neither source's ducking depth; stem-level ducking n/d (no stems).
- SD-03: BPM bands applied as PG rule applications on librosa default-prior
  estimates (R0: octave-ambiguous). Cut-to-beat figures stay QUARANTINED
  (2026-12-07 audit; speech-contaminated grid, ~23 ms hop floor) — stored, not cited.
- SD-04: n/d x19 — no sound identity exists in any local record (panel log names
  music on 0/113 shots; ffprobe tags name no track; streamhashes all unique).

## TX — text
- TX-01: minimum-CPS method (verbatim chars / P13 dwell upper bound): exactly
  1 text shot over the 20 CPS cap — Yuka shot 2 (142 chars, CPS-min 23.7), the
  same shot P13 flagged. All other text shots ≤20 on the bound.
- TX-02 line count n/d x19 (no line breaks in the panel record; a segment is not
  a line). TX-03 font sizing n/d x19 (no font-size record). TX-04 per-item
  violation n/d (no text positions; the 2 coded text positions corpus-wide are
  MassSpec's upper-zone headers, intersecting the smaller P11C top band).

Health claims: none made or endorsed. PG rules appear as rule applications /
apparent practice only (adjudication C).
