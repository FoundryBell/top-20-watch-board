# Practice audit — the real audit (2026-12-06, by Muse personally)

Run from the Practice Workbook (reports/practice-workbook-2026-12-06.md);
findings cite its sections. The earlier same-day audit was clerical
(sums, files, links — all passed); this one audits the ANALYSIS against
professional practice and the footage itself.

## Finding 1 — identity inversion (Workbook F4) — FIXED
My breakdown of the A Little Bit Yummy interview named "Chloe Valentine
(host, left) interviewing a Monash dietitian (right)". The video's own
opening caption — "Today I'm talking to Chloe Valentine" — and the
archive's top-5 dossier both establish the truth: host is **Alana Scott**;
**Chloe Valentine is the guest — she IS the Monash FODMAP dietitian**.
Fixed in: my breakdowns (local + archive copy), the board's form line.
The board's shot records themselves were role-safe ("the host introduces
her guest") and needed no change.

## Finding 2 — ANGLE field polluted with non-angles (A1) — FIXED
47 of 113 ANGLE values named a medium or composite instead of an angle:
"Frontal (CGI)", "Frontal (AI animation)", "Split-screen", "Inset/PiP",
"— (still photo)". All normalized to Mascelli vocabulary (viewpoint /
height); composites moved to SIZE where they belong; stills with no
filmic angle now read n/d. ANGLE vocabulary after the fix: Frontal 64 ·
Eye level 27 · Eye level (child height) 6 · n/d 5 · composites-in-size.
The boards page's ANGLE definition was updated to state the rule.

## Finding 3 — transition data didn't hold the standard's codes (C5) — FIXED
Data used prose ("Continuous", "Jump cut") while the standard defines
CUT · CONT · JUMP CUT · DISS · END. All 113 transitions normalized to the
codes. Distribution: CUT 55 · CONT 19 · CONT (section beat) 7 · CONT
(overlay beat) 5 · JUMP CUT 5 · DISS 3 · END 19.

## Finding 4 — SIZE values that weren't sizes (A3/F3) — FIXED
"Graphic card + stock" (Bowring SH06), "Overhead insert" (Bowring SH04),
"Split screen + inserts" (Gartner SH03), and two end/title cards logged
n/d (Tardibabe SH06, IYBDaily SH4). A full-frame card is FS on the scale;
Gartner SH03 is now "MS + FS (inserts)". One redundant camera value
("Static / Static (CGI)", FoodActions SH04) cleaned. Total field
normalizations this audit: 200.

## Finding 5 — panel-vs-label verification (A2/A3/D1) — PASS
Panel sheets for boards 01, 04, 19, 18, 06, 11 read against their size
labels: Carvalho's MS/FS alternation, Tardibabe's ECU microscopy run,
IYB's MS→CU→ECU descent, IYBDaily's CU/ECU stills, ALBY's unbroken
split-screen MCU, Foodie Fun's MS/CU pattern — all labels accurate.
Panel-visible captions corroborate the logged beats (ALBY's captions are
what caught Finding 1).

## Standing items the audit confirms as honest
- CONT usage (B4): continuous-transition boards are the genuinely uncut
  ones (Zack, Pérez, ALBY, the template descents); slideshow board 18
  correctly uses DISS; jump-cut board 16 correctly spends Murch #6 (C2/C4).
- Cutaway/insert usage (C3): Carvalho's documents logged as cutaways,
  FSB/Yuka document and UI beats as inserts — correct per the distinction.
- n/d discipline (F3): after Finding 4's fix, n/d remains only where the
  footage genuinely doesn't support a value (9 boards' view metrics,
  sound on silent-evidence shots, stills' angles).
