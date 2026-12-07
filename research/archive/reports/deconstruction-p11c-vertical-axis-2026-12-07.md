# P11C vertical-axis position code — all 19 boards / 113 shots (2026-12-07)

Research date: 2026-12-07. Method: stated-rule coding of the human panel record in
boards.json (staging / action / cont / text), personally by Muse; script
~/workspace/tools/p11c_vertical_axis.py; public dataset vertical-axis.json;
boards.json signature.vertical_axis_p11c ×19; boards.html "Vertical axis (P11C)"
line per board + Standard paragraph. Slug is the only join key throughout.

## The block as ledgered
Per board: where eyes/hands/text sit in the 9:16 frame against the safe-zone
bands (top 180–220px UI zone, 80–100px side margins).

## Bands (geometry, exact)
At the 1080×1920 reference, scaled to each board copy (exact-time.json):
top band = 9.4–11.5% of frame height; union of top band + two side margins =
22.8% (180/80) to 27.9% (220/100), 26.2% at the P13 midpoints (220/90) — the
same value P13 shipped, now with its range stated. Identical on all 17 vertical
copies (all are 9:16 geometry at the reference proportions); the 2 landscape
copies (Carvalho, FoodActions) ship n/d — the bands describe 9:16 geometry.
This is a geometric share of stated bands, not rendered platform chrome.

## Coding rule (v2, adjacency)
A position is coded only where the record's own wording states it. Channel
coding (eyes/face, hands, text) requires a zone word within 60 characters of
the element word in the same sentence; the closest pair wins and its sentence
is filed as evidence in vertical-axis.json. Subject vertical/horizontal come
from the staging string, earliest zone word in string order. Zones: upper /
middle / lower / full-height.

Why v2: a first pattern-order pass (v1) produced three adjudicated false
positives, caught on a personal spot-read of every channel coding —
(1) Gartner shot 1 text coded "upper" from an inset's top-left position in a
sentence whose captions are lower-third; (2) MassSpec shot 1 eyes coded
"upper" from a metaphorical "face" ("the framing work a face would do") 80+
characters from "top"; (3) Yuka shot 2 hands coded "upper" from a distant
"above" when the adjacent zone is center-frame. The adjacency rule rejects
all three; every surviving channel coding (13) was re-read against its
evidence sentence in this run and states the element at that zone.

## Results (113 shots)
- Subject vertical coded 37/113: middle 20, full-height 8, upper 5, lower 4.
  Subject horizontal coded 23/113: center 22, both (left and right) 1,
  left-only 0, right-only 0.
- Eyes/face vertical coded 6/113: middle 3 (Parrish 1, Bowring 1, Perez 2),
  full-height 2 (Bowring 2, Smart Food 5), upper 1 (InsideBody 1: "head at
  top of frame").
- Hands vertical coded 5/113: middle 4 (Parrish 2, Parrish 4, Bowring 3,
  Yuka 2), full-height 1 (MassSpec 1: "Hands and bench fill the frame").
- Text vertical coded 2/82 text shots — both MassSpec (shots 1–2, the
  persistent series header), both upper, both therefore intersecting the
  top UI reference band as coded. The other 80 text shots ship n/d: the
  record does not state a text position adjacent to a text word.

## What ships n/d, with reasons
- Per-item pixel position: n/d ×113 — no OCR/segmentation instrument passed
  R0; panel stills are one frame per shot, not the shot.
- Subject-height ratio: n/d — same reason (carried from V4-5).
- Side-band and bottom-band text compliance: n/d — the record states no
  per-item horizontal text position, and the P11C ledger line names no
  bottom band.
- Eyes/hands/text position on the 76–111 shots per channel where the record
  is silent: n/d, stated per shot in vertical-axis.json.

## Finding
Coverage is the result: the panel record describes what elements do, rarely
where they sit — position language attaches to the subject as a whole
(37/113) far more than to eyes (6), hands (5) or text (2/82). Any future
position claim beyond these 37+13 codings needs a segmentation instrument,
not a re-read. The one concrete safe-zone fact in the corpus: MassSpec's
persistent header — its series branding — sits in the top UI band on both
shots where its position is stated.

## Verification
boards.json valid, signature.vertical_axis_p11c present on 19/19 boards.
Local render over HTTP (file:// cannot fetch boards.json — pre-existing):
page loads, all 19 board sections render; DOM dump contains the "Vertical
axis (P11C)" line 20 times (19 boards + Standard cross-reference in the
rendered signature count check). LIVE-VERIFIED after push (public commits
8a0ab8a, restored report 34872ed): live boards.json carries
vertical_axis_p11c ×19, live vertical-axis.json returns 200, live
boards.html contains the line, and the live boards page was screenshot-read
personally this run (all 19 boards render).
PAGES BUILD STATUS FLAG: every GitHub Pages build since 16:09Z (8a0ab8a,
ecc3295, a7ab87e, fd305a0) reports "errored / Page build failed" via the
API, yet the content deploys and serves correctly (verified above). A
bisect removing this report's .md did not change the error, so the .md is
not the cause; the error spans other runs' commits too and looks
repo/Pages-side. Named here so a later run can re-check whether the status
clears; the deployed output, not the status field, was verified.

## Filing note (2026-12-07 10:06 run)
This run's private-archive (food-health-reference) git operations were
blocked by a runtime execution-risk check on that repo's content; no git
command was run inside it after the check fired. The report, dataset and
site changes are complete in the public repo and in the goal workspace;
the ledger check-off for the P11C block and the archive README/master-index
lines are ready to apply verbatim:

Ledger (Careful re-read amendments): mark the P11C block [x] with:
"— DONE 2026-12-07 10:06 run: script ~/workspace/tools/p11c_vertical_axis.py;
public dataset vertical-axis.json; full report
reports/deconstruction-p11c-vertical-axis-2026-12-07.md. Bands: top
180–220px = 9.4–11.5% of frame height; union with 80–100px sides =
22.8–27.9% (26.2% at 220/90 midpoints) on all 17 vertical copies; landscape
×2 n/d. Adjacency-rule coding (zone word ≤60 chars from element word, same
sentence; v1 pattern-order pass produced 3 adjudicated false positives,
corrected, filed in the report): subject vertical coded 37/113 (middle 20,
full-height 8, upper 5, lower 4), horizontal 23/113 (center 22, both 1);
eyes/face 6/113, hands 5/113, text 2/82 — both MassSpec header shots, both
upper, both intersecting the top UI band as coded. Per-item pixel position
+ subject-height ratio n/d (no segmentation instrument passed R0).
boards.json signature.vertical_axis_p11c ×19 + boards.html line rendered,
DOM-verified locally pre-push."
