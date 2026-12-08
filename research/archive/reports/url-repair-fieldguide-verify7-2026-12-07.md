# URL repair queue item (a) — field-guide verification pass 7

Research date: 2026-12-07 (21:06 CT run). Method: Muse personally; fresh
search angles for each of the 9 remaining searchable rows (platform/name
queries in the row's own language where applicable); a row counts as
resolved only when a page opened first-hand carries identity matching the
guide entry (name + role + platform). No URL was constructed from a handle.

## Result: 1 of 9 resolved — verified URLs 49 → 50 of 63; URL-less 14 → 13

### Resolved
- **Alyona Hangri (Алёна Хангри)** — a Russian-language search surfaced a
  TikTok result titled "алёна хангри"; the video page opened first-hand
  (https://www.tiktok.com/@alena_hungry/video/7026339846356569345) shows
  author_name "алёна хангри", author_username alena_hungry, and bio lines
  naming her Telegram channel "алёна хангри" and Instagram "verycoolalena".
  The opened video's hashtags are recipe / proper-nutrition tags
  (#пп, #ппрецепты, #простойрецепт, #еданакамеру) and its description is a
  "what I eat"-style food video — matching the guide entry ("Russian-language
  creator focusing on recipe videos, 'what I eat in a day' formats, and
  protein-focused meals on TikTok and Instagram") on name, platform (TikTok,
  with Instagram named in the bio) and role. Video stats on the opened page
  are a dated snapshot only (13,200,000 plays at crawl, 2026-12-08 03:07 UTC)
  and are not entered as a follower count. The video URL is recorded verbatim
  from the opened page in data/field-guide-index.csv. Passes 2–6 had searched
  this name and returned only unrelated recipe accounts; the exact-name
  Cyrillic query is the angle that surfaced the account.

### Searched, not resolved (8)
- **3DBioScience** — caffeine gut–brain description search returned coffee
  3D-animation videos by other channels (Dr.Inside, Bodyverse, Baleem
  Medicos, BODY DECODED and others); none identifies itself as 3DBioScience
  and none carries the guide's AI-disclosure/compression note. Not counted.
- **Ben Cavanie** — quoted-name + allicin search again returned the EkoVerse
  garlic animation and unrelated material; no document identifying a
  Ben Cavanie as its maker. Not counted (passes 4–6 same).
- **Health Mantra Ai** — Snapchat + food-superhero description search
  returned no matching document (results were Snapchat-AI health articles
  and unrelated apps).
- **Emine Nur ERDEM (@nour.aistudio)** — handle + name search returned no
  page identifying her; the handle was not converted into a URL.
- **Lexi S.** — search again surfaced only Lexi Noel / Lexi Lobb / Lexi
  Jacoby / Lexi Vrachalus material; the guide gives no handle distinct from
  Lexi Noel, so Lexi S. stays distinct and unresolved (passes 3–6 same).
- **Tang Lizhi (唐黎之博士)** — Chinese query (Sichuan endocrinologist,
  fatty liver, 3.58M) returned unrelated fatty-liver creators; Douyin is not
  openly indexable from here.
- **Pengpeng (国家营养师彭彭)** — Chinese query (national dietitian, 211 Diet)
  returned generic 211-method coverage by other creators, no identifying
  document.
- **Yawei Health (亚维健康)** — Chinese query (metabolic, anti-inflammatory,
  intermittent fasting) returned generic fasting coverage only.

## State after pass 7
- data/field-guide-index.csv: 63 rows, 50 with verified URLs, 13 URL-less =
  3 structural (250-Profile Network, Fake Doctors pattern, Japanese Food
  Technologist list — no single URL exists) + 2 guide-barred UNCONFIRMED
  (Brittany Towers, Rafa Carbajal) + 8 awaiting (the 8 above). Seven passes
  (2–7: +6, +3, 0, 0, +1, +1) — the remaining 8 are at the opened-source
  evidence limit from this environment; the 3 Douyin rows in particular need
  a Douyin-native session.
- GitHub-side PR listing: `git ls-remote` again shows refs/pull heads for
  PRs #1–#6 only — no new PRs. gh CLI still unauthenticated in shell, so
  PR state (open/merged) remains unverifiable from here; that is the last
  open item on the Final audit block besides these 13 rows.
