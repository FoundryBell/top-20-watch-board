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
