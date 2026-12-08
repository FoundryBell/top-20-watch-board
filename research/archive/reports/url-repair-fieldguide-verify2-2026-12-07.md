# URL repair (a) — field-guide verification pass 2 — 2026-12-07

Research date: 2026-12-07 (evening run, America/Chicago). Method: for each
URL-less row in `data/field-guide-index.csv`, description-search by the
account's name + the guide's own distinguishing details, then open the
resulting page first-hand. A URL is added only from a page actually opened
this run. No URL was constructed from a handle. Where the opened page is an
identifying document rather than the account profile itself, the CSV
`url_source` says so explicitly.

## Resolved this pass: 6 rows (verified URLs 39 → 45 of 63; URL-less 24 → 18)

| Account | URL added | What the opened page establishes |
|---|---|---|
| Cuina Lab | https://www.cuinalab.com/ | Official site, reached via the Fundación Innovación Bankinter profile of Alegría Serna (opened this run), which describes Cuina Lab as her food-science visual project born from the "gluten-free" label anecdote — matching the guide. The site's About names Alegría Serna as behind Cuina Lab. |
| Giulia Biondi | https://www.mdpi.com/2072-6643/16/16/2730 | MDPI *Nutrients* 2024 article, opened this run: participants were recruited "with the free collaboration of three Italian influencers: … @bilanciamo (Giulia Biondi, nutritionist influencer)". Identifying document; the Instagram profile URL was not constructed from the handle. |
| Stephanie Grasso | https://www.healthdigest.com/1121545/tiktok-dietitian-stephanie-grasso-gives-her-best-healthy-eating-tips-exclusive-interview/ | Health Digest exclusive interview, opened this run: Stephanie Grasso, "your TikTok dietitian", 2.1 million followers / 27.7 million likes, explaining nutrition-label reading — matching the guide's "~2.1M followers, interpreting nutrition labels". Identifying document. |
| Violette Babocsay | https://www.doctissimo.co.uk/nutrition/anti-inflammatory-diet-should-gluten-and-dairy-really-be-banned-dietitian-violette-babocsay-responds-8244.html | Doctissimo article, opened this run: Violette Babocsay, dietitian and author of *Grand Guide de la nutrition et de la perte de poids* (Marabout), giving evidence-based answers — matching the guide's evidence-based dietitian entry. Identifying document. |
| Andrea Filipponi | https://www.youtube.com/watch?v=9wwJClgWhcI | His own YouTube video, opened this run: the description states "I'm Andrea Filipponi, a nutrition biologist" and lists his Instagram/TikTok/Facebook handles in text. The video URL is taken verbatim from the opened page; the handles were not converted into URLs. |
| Hervé This | https://app.ckbk.com/people/herve-this | ckbk profile, opened this run: Hervé This, Director of the AgroParisTech-INRA International Centre for Molecular Gastronomy, who created molecular gastronomy in 1988 — matching the guide. Identifying document; his blog URL was not constructed. |

## Searched, not resolved this pass

- **3DBioScience** — description-search on the guide's caffeine/brain/gut
  sequence returned many similar 3D medical-animation coffee videos from
  other channels; none was identifiable as 3DBioScience. Row stays URL-less;
  no similar channel's URL was substituted.

## Still URL-less: 18 rows

- Structural / no single account URL exists (3): The 250-Profile Network,
  Fake Doctors on YouTube, Japanese Food Technologist list.
- Guide-barred UNCONFIRMED, handle-built links prohibited by the guide
  itself (2): Brittany Towers, Rafa Carbajal.
- Awaiting a first-hand verification pass (13): 3DBioScience, Dr. Tang
  Lizhi, National Dietitian Pengpeng, Yawei Health, Deivison, Alyona
  Hangri, Lexi S., @human_science_hub, Ben Cavanie, Health Mantra Ai,
  Emine Nur ERDEM, Lexi Noel, Gıda Dedektifi.

## Standing blocker (unchanged)

GitHub-side PR listing still cannot be performed from this shell:
`gh auth status` this run returns "You are not logged into any GitHub
hosts." Branches are pushed via the authenticated clone remote; PR
creation/listing remains unauthenticated. This is recorded, not worked
around.
