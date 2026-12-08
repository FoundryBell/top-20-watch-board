# URL repair queue item (a) — field-guide verification pass 6

Research date: 2026-12-07 (20:36 CT run). Method: Muse personally; one
description/handle search per remaining searchable row, in the row's own
language where applicable; a row counts as resolved only when a page opened
first-hand carries identity matching the guide entry (name + role + platform).
No URL was constructed from a handle.

## Result: 1 of 10 resolved — verified URLs 48 → 49 of 63; URL-less 15 → 14

### Resolved
- **Deivison** — search surfaced TikTok videos by @deivisonsp; the video page
  opened first-hand (https://www.tiktok.com/@deivisonsp/video/7475125795896315141)
  shows author_name "Deivison", author_username deivisonsp, and bio
  "PERSONAL e NUTRICIONISTA / 🔥Vem para o Batalhão🔥 / AULAS ON LINE" —
  a Brazilian personal trainer + nutritionist offering online classes on
  TikTok, matching the guide entry ("Brazilian nutritionist and online
  fitness coach using TikTok to promote fitness, nutrition advice, and his
  training program") on every element. Video stats on the opened page are a
  dated snapshot only (671,500 plays at crawl, 2026-12-08 02:37 UTC) and are
  not entered as a follower count. The video URL is recorded verbatim from
  the opened page in data/field-guide-index.csv.

### Searched, not resolved (9)
- **3DBioScience** — caffeine gut–brain description search returned coffee
  gut–brain science coverage, no document identifying the account.
- **Ben Cavanie** — quoted-name + allicin search returned a different person
  (Ben G., Blender artist, CadCrowd) and unrelated garlic 3D animations
  (EkoVerse); neither matches the guide's 59-second allicin animation
  attribution. Not counted.
- **Health Mantra Ai** — Snapchat + food-superhero description search
  returned no matching document.
- **Emine Nur ERDEM (@nour.aistudio)** — handle + name search returned no
  page identifying her; the handle was not converted into a URL.
- **Alyona Hangri** — name/Cyrillic + protein-recipe search returned
  unrelated TikTok recipe accounts only.
- **Lexi S.** — search again surfaced only Lexi Noel / Lexi Lobb / Lexi
  Jacoby / Lexi Vrachalus material; the guide gives no handle distinct from
  Lexi Noel, so Lexi S. stays distinct and unresolved (passes 3–5 same).
- **Tang Lizhi (唐黎之博士)** — Chinese query (Sichuan endocrinologist,
  fatty liver, 3.58M) returned unrelated fatty-liver creators; Douyin is not
  openly indexable from here.
- **Pengpeng (国家营养师彭彭)** — Chinese query (national dietitian, 211 Diet)
  returned generic 211-method coverage, no identifying document.
- **Yawei Health (亚维健康)** — Chinese query (metabolic, anti-inflammatory,
  intermittent fasting) returned generic fasting coverage only.

## State after pass 6
- data/field-guide-index.csv: 63 rows, 49 with verified URLs, 14 URL-less =
  3 structural (250-Profile Network, Fake Doctors pattern, Japanese Food
  Technologist list — no single URL exists) + 2 guide-barred UNCONFIRMED
  (Brittany Towers, Rafa Carbajal) + 9 awaiting (the 9 above). Six passes
  (2–6 productive/flat: +6, +3, 0, 0, +1) — the remaining 9 are at the
  opened-source evidence limit from this environment; Douyin rows in
  particular need a Douyin-native session.
- GitHub-side PR listing: `git ls-remote` again shows refs/pull heads for
  PRs #1–#6 only — no new PRs. gh CLI still unauthenticated in shell, so
  PR state (open/merged) remains unverifiable from here; that is the last
  open item on the Final audit block besides these 14 rows.
