# URL repair queue item (a) — field-guide backfill, expansion pass (2026-12-07)

Research date: 2026-12-07 (16:36 CT run). Method: Muse personally. Source of
truth is the field guide report itself; this pass extends its CSV index only.

## What changed

`data/field-guide-index.csv`: **28 rows → 63 rows; 19 URLs → 39 URLs.**

The 28 existing rows covered only the 11 "accounts to open first" and the 17
non-English experts. This pass rows every remaining named entry in the guide:

- Category A (Human Trusted Guide): Izzy Gartner, Dr. Janine Griesser, Lexi S.
  (Dr. Janine is the same person as the already-rowed Dr. Janine Bowring —
  not double-rowed.)
- Category B (AI Inside Body Visualizers): @lancecreato2026,
  @human_science_hub, Ben Cavanie, @nutricoachmaria, @BodyBitesAI, @abgrat.ai.
- Category C: Foodie Fun, Health Mantra Ai. (The "#aifood trend" is a trend,
  not an account — not rowed.)
- Category D: Emine Nur ERDEM (@nour.aistudio), Cuina Lab.
- Category E: The 250-Profile Network, Fake Doctors on YouTube (both are
  networks/patterns, rowed as such; neither has a single profile URL).
- Academic table: Brittany Towers, Ben Katz (MassSpecEverything),
  Dr. Dan Gubler, Abbey Thiel, Dr. Idrees Mughal (Dr Idz), Marion Nestle,
  Dr. Kevin Folta, Dana Alsalem. (Erin / Food Science Babe already rowed.)
- App-creators table: Lexi Noel, Food Pharmer, Kylie (@nutritionbykylie),
  Stephanie Grasso, Tasha Rosales, Liam Layton. (Bobby Parrish and Yuka
  already rowed as one combined entry.)
- International table: Rafa Carbajal, Heinz Wuth, Hervé This, Mathieu
  (@nutrastream), Gıda Dedektifi, Japanese Food Technologist list.

Count note: 63 rows vs the guide's "62 accounts" — the guide's own count
treats some combined entries as one (Bobby Parrish + Yuka) and counts
Dr. Janine once; the CSV rows named entries individually where the guide
names them individually in different sections (Lexi S. in Category A and
Lexi Noel in the app table are kept separate, as the guide keeps them).

## URL sourcing discipline (binding)

URLs were taken ONLY from pages/indexes already opened and verified in
fleet work — `data/accounts-expansion-index.csv` (verified Dec 2026) and
the watch board's `boards.json` source fields (Foodie Fun, MassSpec) —
never constructed from a handle. 20 new URLs added that way.

Spot-verification this run (pages opened 2026-12-07):
- Izzy Gartner — https://www.instagram.com/izzygartner/ opened: verified
  creator profile, 198,844 followers at open.
- @lancecreato2026 — https://www.snapchat.com/@lancecreato2026 opened: the
  page resolves to a "Lance" creator whose visible description is
  career-motivation content, NOT the guide's skeleton content. The URL is
  kept (it is the expansion index's carried URL) with the mismatch recorded
  in the row's `url_source`: identity match UNCONFIRMED.

## What remains URL-less, and why

24 of 63 rows carry no URL, each with the explicit note "no verified URL in
fleet sources — not constructed": the 9 from the previous pass (3DBioScience
— unverifiable per the guide itself — Dr. Tang Lizhi, Pengpeng, Yawei
Health, Deivison, Giulia Biondi, Andrea Filipponi, Violette Babocsay,
Alyona Hangri) plus 15 new ones. Three are structural (250-Profile Network,
Fake Doctors pattern, Japanese list — no single URL exists). Two are barred
by the guide's own header (Brittany Towers, Rafa Carbajal: handle-built
links flagged UNCONFIRMED in the guide). The rest await a verification-only
pass that opens each account's page first-hand; none will be backfilled
from a handle.

## Queue status

Item (a) is therefore CLOSED as an indexing pass (all named entries rowed,
all fleet-verified URLs carried) and OPEN only as a verification pass for
the 24 URL-less rows. Items (b) bare domains, (c) XXXX placeholders and
(d) apps-index (started, 4/20) remain as recorded in the final audit.
Health claims in the guide are reported, never endorsed.
