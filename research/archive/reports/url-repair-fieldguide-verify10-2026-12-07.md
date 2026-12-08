# URL repair queue item (a) — field-guide verification pass 10

Research date: 2026-12-07 (22:36 CT run). Method: Muse personally; one
fresh query per remaining searchable row, using combinations not used in
passes 2–9 (unquoted descriptive query for 3DBioScience; quoted name +
allicin for Ben Cavanie; quoted name + Snapchat + character elements for
Health Mantra Ai; quoted handle + name + role for Emine Nur ERDEM;
quoted "Lexi S" + TikTok + guide phrases for Lexi S.; simplified-Chinese
name + Douyin + specialty/book terms for Tang Lizhi; name + 211 Diet +
Douyin for Pengpeng; name + metabolic/fasting/blood-sugar for Yawei
Health). A row counts as resolved only when a page opened first-hand
carries identity matching the guide entry. No URL was constructed from
a handle; no search result was counted without an identity match.

## Result: 0 of 8 resolved — verified URLs stay 50 of 63; URL-less stay 13

### Searched, not resolved (8)
- **3DBioScience** — descriptive caffeine brain/gut query returned
  coffee 3D-animation videos by other channels only (Bodyverse,
  Dr.Inside, Fun Body Secrets, Animiotics, Versely NEURA workflow);
  none identifies itself as 3DBioScience. Not counted.
- **Ben Cavanie** — quoted-name + allicin search returned only
  Cavallito/Bailey allicin literature and an EkoVerse garlic animation;
  no document identifying a Ben Cavanie as its maker. Not counted.
- **Health Mantra Ai** — quoted-name + Snapchat + donut/apple superhero
  search returned unrelated health apps and a Snapchat-AI medical
  article; no document for this account. Not counted.
- **Emine Nur ERDEM (@nour.aistudio)** — handle + name + dietitian
  search returned unrelated nutrition influencers and Turkish dietetics
  pages; no page identifying her. The handle was not converted into a
  URL. Not counted.
- **Lexi S.** — quoted-name + TikTok + ingredient-quality/clean-living
  search surfaced Lexi Noel, Lexi Davidson (Lexi's Clean Living), Lexi
  Jacoby and Lexi Vrachalus material only; all kept distinct from the
  guide's Lexi S., none reused. Not counted.
- **Tang Lizhi (唐黎之博士)** — simplified-Chinese query (name, Douyin,
  endocrinology, fatty liver, fat-loss/sugar-control, bestseller)
  returned unrelated Taiwanese metabolic books; no identifying
  document. Douyin is not openly indexable from here. Not counted.
- **Pengpeng (国家营养师彭彭)** — Chinese query (name, Douyin, 211
  Diet, weight loss) returned generic 211-method coverage by other
  creators only; no identifying document. Not counted.
- **Yawei Health (亚维健康)** — Chinese query (name, Douyin,
  metabolic, intermittent fasting, blood sugar) returned generic
  fasting coverage only. Not counted.

## State after pass 10
- data/field-guide-index.csv unchanged: 63 rows, 50 with verified URLs,
  13 URL-less = 3 structural (250-Profile Network, Fake Doctors pattern,
  Japanese Food Technologist list — no single URL exists) + 2 guide-barred
  UNCONFIRMED (Brittany Towers, Rafa Carbajal) + 8 awaiting. Ten passes
  (2–10: +6, +3, 0, 0, +1, +1, 0, 0, 0) — the remaining 8 are at the
  opened-source evidence limit from this environment; the 3 Douyin rows
  in particular need a Douyin-native session.
- GitHub-side PR listing: `git ls-remote` this run again shows
  refs/pull heads for PRs #1–#6 only — no new PRs exist. gh CLI still
  unauthenticated in shell, so PR state (open/merged) remains
  unverifiable from here; that is the last open item on the Final audit
  block besides these 13 rows.
