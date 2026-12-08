# URL repair queue item (a) — field-guide verification pass 5

Research date: 2026-12-07 (19:36 CT run). Method: description-search per row
against the guide's own identifying details, first-hand opening of any
candidate page, no URL ever constructed from a handle. This pass re-searched
all 10 remaining searchable URL-less rows in `data/field-guide-index.csv`
with new angles (native-language queries for the three Chinese Douyin rows;
description-verbatim queries for the rest). Result: **0 of 10 resolved.**
Verified URLs stay **48/63**; URL-less stay **15** (3 structural, 2
guide-barred UNCONFIRMED, 10 awaiting). CSV unchanged this pass.

## Per-row record

- **3DBioScience** — description search surfaced a YouTube Short whose
  description matches the guide's sequence point for point (caffeine through
  the digestive system, bloodstream, brain, adenosine receptors blocked;
  "AI-generated medical visualization"). The page was opened first-hand;
  the fetched page carries **no channel attribution**, so the identity
  match cannot be confirmed from the opened page. NOT counted, URL not
  recorded — a description match without an attributable channel is not a
  verification.
- **Ben Cavanie** — quoted-name + allicin-animation search returned only
  garlic-science literature and an unrelated garlic-dance animation; no
  document identifies this creator or the 59-second allicin animation.
- **Health Mantra Ai** — quoted-name + Snapchat + food-superhero search
  returned unrelated nutrition apps/services (MantraFit etc.); no document
  matching the anthropomorphic-food-superhero description.
- **Emine Nur ERDEM (@nour.aistudio)** — name + handle + dietitian/AI-brand
  search returned unrelated "Nour"-branded services and a different
  dietetics-AI paper's authors; no page identifies her or the studio.
- **Deivison** — Brazilian nutritionist / TikTok coach description search
  returned generic coaching forms and other named trainers (Deivid Braz,
  Deividas, Devin) — none matches the guide's single-name entry.
- **Alyona Hangri (Алёна Хангри)** — bilingual name + recipe/WIEIAD search
  returned generic what-I-eat-in-a-day content by other creators; no
  identity-matching document.
- **Lexi S.** — description search again surfaced only Lexi Noel material
  (Real Food by Lexi / Divine Eats / MAHA Girls), a distinct person already
  rowed separately in pass 3. Kept distinct; not reused, per passes 3–4.
- **唐黎之博士 (Dr. Tang Lizhi)** — Chinese-language Douyin/endocrinology/
  fatty-liver search returned other fatty-liver creators (Dr. Lyien Ho,
  HealthyImmuneDoc, Dr. Berg) and hospital press releases; no document
  identifies a Sichuan endocrinologist of this name with 3.58M followers.
- **国家营养师彭彭 (Pengpeng)** — Chinese-language search returned generic
  211-plate-method pages (Weibo, Guangdong CDC) with no attribution to this
  dietitian; no identity-matching document.
- **亚维健康 (Yawei Health)** — Chinese-language search returned generic
  intermittent-fasting / anti-inflammatory explainers (Mayo Clinic zh,
  Beijing gov); no document identifies this creator.

## Standing state after pass 5

Five documented passes (indexing + passes 2–5) have now searched the 10
searchable rows; passes 4 and 5 both returned 0/10 with disjoint query
angles (English description, quoted-name, native-language). The rows stay
URL-less with reasons in the CSV — under the queue's rule a URL is added
only from a page actually opened that identifies the account, and no such
page has been found for these 10. The 3 structural rows (250-Profile
Network, Fake Doctors pattern, Japanese list) and 2 guide-barred rows
(Brittany Towers, Rafa Carbajal — guide states handle-built links
UNCONFIRMED) are not searchable items.

## GitHub-side PR listing — partial check via git protocol

`gh` CLI remains unauthenticated in shell ("You are not logged into any
GitHub hosts"), so PR open/closed state is still not directly listable.
What was checked this run: `git ls-remote` on the archive remote lists
`refs/pull/*/head` for PRs **#1–#6 only** — no PR #7 or higher exists, so
there are no new PRs to shepherd. PRs #1/#4/#5/#6 merged and #2/#3 closed
as superseded were established in earlier runs (authenticated clone +
public INDEX Layer 5). The url-repair passes 1–5 still sit on branch
`url-repair-fieldguide-verify2-2026-12-07`, not archive main — a branch
does not count as integrated until merged, and that merge remains the
outstanding integration step for this queue item.
