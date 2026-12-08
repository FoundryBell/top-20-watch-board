# URL repair (a) — field-guide verification pass 3 — 2026-12-07

Research date: 2026-12-07 (late run, America/Chicago). Method: for each of
the 13 URL-less "awaiting verification" rows left by pass 2 in
`data/field-guide-index.csv`, description-search by the account's name +
the guide's own distinguishing details, then open the resulting page
first-hand. A URL is added only from a page actually opened this run. No
URL was constructed from a handle. Where the opened page is an identifying
document rather than the account profile itself, the CSV `url_source`
says so explicitly.

## Resolved this pass: 3 rows (verified URLs 45 → 48 of 63; URL-less 18 → 15)

| Account | URL added | What the opened page establishes |
|---|---|---|
| @human_science_hub | https://www.tiktok.com/@human_science_hub/video/7579361611316481294 | TikTok video page opened this run: `author_username: human_science_hub` confirmed on the page; the video (found by description-search) is its "what happens when you eat garlic inside your body" post — matching the guide's garlic-through-the-digestive-tract entry. URL path taken verbatim from the opened page; tracking parameters dropped. |
| Lexi Noel | https://lexinoelv.substack.com/p/boycott-the-yuka-app | Substack post opened this run: "Boycott the Yuka App — Lexi Noel", arguing Yuka's single score is misleading / oversimplified and recommending an ingredient-first scanner instead — matching the guide's "reviewing and criticising the Yuka app (oversimplification critique)". Identifying document; profile URL not constructed. Note: this resolves the Lexi **Noel** row only; the separate Category A "Lexi S." row stays URL-less (the guide itself gives it no distinct handle). |
| Gıda Dedektifi | https://www.turkishminute.com/2025/06/17/turkey-blocks-access-to-widely-followed-food-safety-platforms-social-media-accounts/ | Turkish Minute article opened this run: Gıda Dedektifi ("Food Detective"), a food-safety platform that gained popularity analysing food labels and ingredient transparency, whose accounts were blocked / restricted in Turkey — matching the guide's "independent food-literacy creator … (recently restricted)". Identifying document; profile URL not constructed. |

## Searched, not resolved this pass (10 rows stay URL-less)

Description-searches run this run, no page identifiable as the guide's
account — no similar account's URL was substituted in any case:

- **3DBioScience** — searched again (pass 2 also failed): garlic/allicin
  3D-animation results are other channels (e.g. EkoVerse, Gyan Ka Pitara).
- **Ben Cavanie** — garlic/allicin 3D-animation search returned no page
  naming Ben Cavanie.
- **Health Mantra Ai** — Snapchat anthropomorphic-food-superhero search
  returned no matching account or post.
- **Emine Nur ERDEM (@nour.aistudio)** — name + dietitian + AI-creator
  search returned unrelated "Nour" dietitian/app pages; none is her.
- **Deivison** — Brazilian-nutritionist search returned several unrelated
  Deivisons (Rodrigues, Alves de Souza, Davyson); none identifiable as
  the guide's nutritionist / fitness coach.
- **Dr. Tang Lizhi (唐黎之博士)** — Sichuan endocrinologist / fatty-liver /
  Douyin search returned no page identifying her.
- **National Dietitian Pengpeng (国家营养师彭彭)** — 211-diet search
  returned generic 211-method pages, none hers.
- **Yawei Health (亚维健康)** — metabolic / anti-inflammatory / fasting
  search returned generic topic pages, none hers.
- **Alyona Hangri (Алёна Хангри)** — Russian recipe / "what I eat" search
  returned other Alyona recipe accounts; none identifiable as hers.
- **Lexi S.** — not separately searched to resolution: the guide gives
  no handle distinct from Lexi Noel, and the one Lexi document opened
  this run belongs to the Noel row; applying it here would merge two
  entries the guide keeps separate.

## Still URL-less: 15 rows

- Structural / no single account URL exists (3): The 250-Profile Network,
  Fake Doctors on YouTube, Japanese Food Technologist list.
- Guide-barred UNCONFIRMED, handle-built links prohibited by the guide
  itself (2): Brittany Towers, Rafa Carbajal.
- Awaiting a first-hand verification pass (10): 3DBioScience, Dr. Tang
  Lizhi, National Dietitian Pengpeng, Yawei Health, Deivison, Alyona
  Hangri, Lexi S., Ben Cavanie, Health Mantra Ai, Emine Nur ERDEM.

## Standing blocker (unchanged)

GitHub-side PR listing still cannot be performed from this shell:
`gh auth status` this run returns "You are not logged into any GitHub
hosts." Branches are pushed via the authenticated clone remote; PR
creation/listing remains unauthenticated. This is recorded, not worked
around.
