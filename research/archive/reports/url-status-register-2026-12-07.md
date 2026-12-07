# URL status register — every URL in the corpus, live-checked
Date: 2026-12-07 01:36 CT. Method: Muse personally. 543 unique URLs extracted from
the viral operational database, every report in this archive, boards.json source
fields, and index.html's external links; each fetched with curl (redirects followed,
mobile UA, 20s timeout). Machine-readable: data/url-status-register-2026-12-07.csv
(URL, HTTP status, final URL after redirects, citing sources).

## Totals
- 200 OK: 411 (76%) · 403: 53 · 404: 41 · unreachable (000): 19 · other 2xx/3xx/4xx/5xx: 19.
- BOARD-CRITICAL SET IS CLEAN: every URL cited by boards.json or index.html returns
  200. Nothing the live board links to is dead.

## How to read the failures (do not over-claim)
- 403 (53) is concentrated on social platforms (Facebook/Instagram/TikTok/LinkedIn)
  that bot-wall curl. These are NOT dead links; they are unverifiable by this method.
  The board's own copies of those posts are local files, so nothing depends on them.
- 000 (19) = timeout/no response from this network (Brazilian university repositories,
  Stanford profiles, app-store mirrors, two Facebook reels). Unverified, not dead.
- 404 (41) is the only hard-dead class, and it is concentrated: 38 of 41 sit in the
  VIRAL DATABASE's URL index. Many were never real: truncated "..." URLs, XXXX
  placeholders (incl. a LinkedIn post ID ending in XXXX and europepmc MED/14512345),
  and practitioner-blog URLs that resolve nowhere (fluxnote, thumbnailbench,
  hangryfeed, vidseeds, versely, benly, apu.software, reelmind...). The viral DB's
  rules stand on their own text; its URL index should be treated as UNVERIFIED until
  each entry is replaced by an opened source. Three 404s sit in older archive reports:
  a Frontiers DOI (10.3389/fpsyg.2025.1523891), the C2PA 2.1 explainer attachment
  (moved; the 1.3 spec is the verified one), and a Cambridge handbook chapter page.

## Standing rule from this register
A URL enters a board signature, recipe or report claim only after it has been OPENED
and read (the reference audits' rule). This register is re-run before any future
publication pass that cites URLs at scale.

## Resolutions (2026-12-07 01:55-02:05 CT, on Yogi's order: fix broken links, find working sources)
Method: every replacement below was OPENED and read/verified in this pass. The viral
database file itself stays verbatim-as-supplied; resolutions live here, in the register.

FIXED IN PLACE (our own report):
- builtbyfoundry.io Bobby Parrish profile — the citation carried a trailing "**"
  markdown artifact; cleaned URL opened and verified (the Parrish/Bobby Approved
  profile). Fixed in reports/social-accounts-2026-12-05.md.

WORKING REPLACEMENT FOUND + VERIFIED (all HTTP 200, opened):
- C2PA explainer attachment (2.1 _attachments PDF, 404) -> the white paper's current
  home: https://c2pa.org/a-new-implementation-guide-for-content-credentials/
- Sprout Social /insights/tiktok-views/ (404) ->
  https://sproutsocial.com/insights/how-to-get-more-views-on-tiktok/ (carries the
  view-counting definition the DB cites: a view counts the moment the video plays).
- tiktok-skills algorithm-heuristics (cited truncated + one network failure) -> the
  file exists: https://github.com/sergebulaev/tiktok-skills/blob/main/references/algorithm-heuristics.md

PATH DEAD, SITE/REPO ALIVE, NO EQUIVALENT RELOCATED (citation void; rule text stands):
- OpenMontage skills/creative/ffmpeg-recipes.md — repo alive; its ffmpeg material now
  lives under .claude/skills/ffmpeg/ (SKILL.md verified 200). Not the cited document.
- HeyGen HyperFrames docs/skills/vertical.md — repo alive; vertical material is in
  docs/catalog/blocks/ (yt-vertical-fill.mdx). Not the cited document.
- bs-proof docs/research/2026-09-11-competitors/competitors-scanners.md — repo alive;
  nearest is docs/history/2026-09-11-competitor-analysis-effect-axis.md. Different file.
- Practitioner blogs whose sites live but cited paths 404: fluxnote (thumbnail faces),
  thumbnailbench, thumbnailcreator, reelmind (loop guide), hangryfeed (negative hook),
  versely (retention curves), vidseeds, benly (sound design), apu.software (loudness),
  licensing.routenote (BPM), conbersa, socialk.it, skedsocial, podscan, vidcola,
  grid.uns.ac.rs (motion-graphics easing), cambridge.org handbook chapter page,
  thenextweb auto-label article. No replacement asserted for any of these.

NO WORKING SOURCE EXISTS (searched; treat the citation as void):
- Frontiers DOI 10.3389/fpsyg.2025.1523891 — doi.org does not resolve it.
- All XXXX-placeholder and "..."-truncated URLs (incl. europepmc MED/14512345,
  reo.nii.ac.jp/journal/XXXX, mp.weixin.qq.com/s/XXXX, three LinkedIn posts with
  XXXX IDs) — unrecoverable as cited by construction.

NOT DEAD — METHOD LIMITS (do not "fix"): EWG news page and foodfacts.org Berg
article return 403 to curl (bot-wall); branzly FSB page unreachable from this network
(000); fotor blog 502. These stay as cited, flagged unverifiable-by-curl.
