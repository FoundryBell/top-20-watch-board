# URL repair queue item (a) — field-guide verification pass 8

Research date: 2026-12-07 (21:36 CT run). Method: Muse personally; fresh
search angles for each of the 8 remaining searchable rows (exact-handle,
book-title and native-language queries); a row counts as resolved only when
a page opened first-hand carries identity matching the guide entry (name +
role + platform). No URL was constructed from a handle.

## Result: 0 of 8 resolved — verified URLs stay 50 of 63; URL-less stay 13

### Searched, not resolved (8)
- **3DBioScience** — exact-name + caffeine gut–brain search returned coffee
  3D-animation videos by other channels (Bodyverse, Dr.Inside, Baleem
  Medicos, BODY DECODED, Fun Body Secrets and others); none identifies
  itself as 3DBioScience. Not counted (passes 4–7 same).
- **Ben Cavanie** — quoted-name + allicin search again returned only the
  EkoVerse garlic animation and garlic-chemistry literature; no document
  identifying a Ben Cavanie as its maker. Not counted.
- **Health Mantra Ai** — Snapchat + food-superhero / donut-vortex search
  returned Snapchat-AI health articles and unrelated apps; no matching
  document. Not counted.
- **Emine Nur ERDEM (@nour.aistudio)** — exact-handle + name search returned
  nutrition-influencer lists and unrelated dietitians; no page identifying
  her. The handle was not converted into a URL. Not counted.
- **Lexi S.** — TikTok + "ingredient quality" / clean-living search again
  surfaced only Lexi Noel, Lexi Jacoby and Lexi's Clean Kitchen material;
  the guide gives no handle distinct from Lexi Noel, so Lexi S. stays
  distinct and unresolved. Not counted.
- **Tang Lizhi (唐黎之博士)** — Chinese query built from the guide's own
  distinctive elements (her book topic 减脂控糖, fatty liver, Sichuan,
  endocrinology, Douyin) returned unrelated fatty-liver creators and
  generic coverage; Douyin is not openly indexable from here. Not counted.
- **Pengpeng (国家营养师彭彭)** — Chinese query (national dietitian, 211
  Diet, Douyin) returned generic 211-method coverage by other creators
  (incl. a Weibo post by 营养师张淋琳), no identifying document. Not counted.
- **Yawei Health (亚维健康)** — Chinese query (metabolic, anti-inflammatory,
  intermittent fasting, Douyin) returned generic fasting coverage only.
  Not counted.

## State after pass 8
- data/field-guide-index.csv unchanged: 63 rows, 50 with verified URLs,
  13 URL-less = 3 structural (250-Profile Network, Fake Doctors pattern,
  Japanese Food Technologist list — no single URL exists) + 2 guide-barred
  UNCONFIRMED (Brittany Towers, Rafa Carbajal) + 8 awaiting. Eight passes
  (2–8: +6, +3, 0, 0, +1, +1, 0) — the remaining 8 are at the
  opened-source evidence limit from this environment; the 3 Douyin rows
  in particular need a Douyin-native session.
- GitHub-side PR listing: `git ls-remote` again shows refs/pull heads for
  PRs #1–#6 only — no new PRs. gh CLI still unauthenticated in shell, so
  PR state (open/merged) remains unverifiable from here; that is the last
  open item on the Final audit block besides these 13 rows.
