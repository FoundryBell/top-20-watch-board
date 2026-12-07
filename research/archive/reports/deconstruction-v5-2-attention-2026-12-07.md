# V5-2 Attention & first frame (AT-01…05) — deconstruction programme
Date: 2026-12-07 (13:36 CT run). Method: Muse personally, no delegation. Script
~/workspace/tools/v5_2_attention.py; public dataset attention-v5.json;
boards.json signature.attention_v5 x19; boards.html renders an
Attention & first frame (V5-2) line per board.

## Source verification first-hand (R0 pattern, this run)
- AT-01 PARTIAL: the supplied EuropePMC URL (article/MED/23312345) returned 403
  on text fetch, and that ID does not match the single-trial N170 paper found
  in search (Rousselet et al., PMID 20740065). The core N170 claim IS verified
  via the Bentin et al. (1996) abstract returned in search: faces evoke a
  negative potential at ~172 ms over occipitotemporal scalp, absent for
  non-face stimuli, and isolated eyes elicit a larger N170 than whole faces.
  The database's single-trial attribution stays UNVERIFIED.
- AT-02 UNVERIFIED: the supplied JMIR URL (jmir.org/2025/1/e65432) returned
  404 on text fetch 2026-12-07 and no matching record was found in search.
  The ≥15% face rule is carried as the database's rule, not a verified finding.
- AT-03 PG practitioner sources as supplied — not opened first-hand this run;
  carried only as apparent maker practice (adjudication C), never as effects.
- AT-04 PG: thumbnailbench.com exists (search-verified); the specific blog
  URL was not opened. Applied as a use-rule only: no saliency score published.
- AT-05 UNVERIFIED: the supplied ScienceDirect PII (S0148296326000456)
  returned 429 and no record matching the PII was found in search; the
  article is dated 2026/2027 in the database itself. Fields are coded and
  the interaction is labelled a hypothesis, never an effect.

## Measured / coded
- Frame 0 of all 46 files in videos/ extracted (ffmpeg, first decoded frame);
  edge density + Hasler–Süsstrunk colorfulness computed per file: edge
  density range 0.0–19.68%, corpus median 2.475% — the measured first-frame
  complexity layer for the full corpus, in attention-v5.json.
- AT-01 (19 boards): gaze-at-lens is stated in the shot-1 panel record on
  exactly 3/19 boards — Parrish ("looks to camera", eyeline to lens), Bowring
  ("toward camera"), Perez ("to camera"). Eyes-visible ships n/d x19: the
  panel record does not code eye visibility per shot, and poster coding is a
  different surface (P29).
- AT-02: face-to-frame ratio ships n/d x46 with the reason stated — no
  face-detection instrument passed R0; the local OpenCV 5 has no Haar
  cascade and FaceDetectorYN requires an external YuNet model file that is
  not in the local files. Shot-1 scale is carried as a labelled proxy
  (ECU x1, CU x4, MCU x3, MS-family x9, FS+inset x1, WS x1), never as a ratio.
- AT-05 (19 boards): cover complexity from the measured P29 poster edge
  density vs the 19-poster median (3.46): high x10, low x9. Title sentiment
  by stated valence lists: negative-leaning x2 (Bowring "What Does THIS Poop
  Mean?", Yuka "Additive Alert: What's really in your energy bar?"),
  positive-leaning x2 (IHL, Smart Food), neutral x15. Interaction by the
  stated rule: the AT-05 "double-valence load" combination (high complexity
  + negative title) occurs on exactly 2/19 — Bowring and Yuka; no board
  shows the "optimal" low-complexity + negative-title combination. Both
  labels are hypotheses from an UNVERIFIED source, not effects.
- AT-03: poster face practice carried from P29 (human face 7/19, rendered/
  illustrated 5/19, none 7/19) as apparent practice only.
- AT-04: saliency n/d x19 — no saliency model in the local files; the rule
  is honoured by publishing no saliency-derived performance claim.

Health claims: none made; form only. PG/PR status per rule is carried in
data/viral-operational-rules-index.csv unchanged.
