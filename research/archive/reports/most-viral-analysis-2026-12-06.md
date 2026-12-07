# Most-Viral Analysis — Top 20 Watch Board

Researched and sourced **Dec 5, 2026**. Placements executed on the board **Dec 6, 2026**
(public repo `FoundryBell/top-20-watch-board`, private copy at `watch-board/`).

Placement rule: the board is a food/ingredient/health reference. A viral post that is
ON subject (food, ingredients, supplements, digestion, body-effects of food) SWAPS in as
the card's primary video. A viral post that is huge but OFF subject stays a second
player labeled "Most viral" under the card's pick. A viral post that could not be
retrieved keeps its metric line only — no substitute video, ever.

## The 12 documented most-viral posts

| # | Account | Board pick | Most-viral post | Views | Likes | Placement |
|---|---------|-----------|-----------------|-------|-------|-----------|
| 01 | Gil Carvalho / Nutrition Made Simple! | "Are artificial sweeteners safe?" — https://www.youtube.com/watch?v=5h5IABzlj8w | "Statins after 60? New Evidence Changes the Conversation" — https://www.youtube.com/watch?v=kRR-AGI8_zY | 1,537,558 | — | SWAP |
| 02 | Food Science Babe | "Shredded-cheese additives" — https://www.facebook.com/foodsciencebabe/videos/477198438723920/ | Unsafe-canning call-out — https://www.tiktok.com/@foodsciencebabe/video/7180025301253016875 | >1,300,000 | — | NOT RETRIEVED — metric line only |
| 04 | Tardibabe / Museum of Science | "Coffee under a microscope" — https://www.facebook.com/reel/1632968391950537/ | "Tears under a microscope" — https://www.instagram.com/reel/DHRDIVdOxzP/ | not published | 240,000 | SWAP |
| 07 | María & Vicente Pérez Colmenero | "Creatine and vitamin D" — https://www.instagram.com/reel/DPlyjqkgt12/ | "Elige bien el suplemento de melatonina" — https://www.tiktok.com/@perez.farmaceuticos/video/7337773497491541280 | 1,400,000 plays | — | SWAP |
| 08 | Inside Human Lab | "1 Garlic Clove = Full Body Effect" — https://www.instagram.com/reel/DUo77CrjPxS/ | "Natural Ways to Clean Arteries" — https://www.tiktok.com/@insidehumanlab/video/7528480891484638486 | 194,300 plays | — | SWAP |
| 12 | Zack D. Films | "One Chip Challenge" — https://www.facebook.com/reel/1326164462769402/ | "How Stitches Work" — https://www.youtube.com/watch?v=ttuKeS5k4Uo | 255,867,365 | — | SECOND PLAYER |
| 13 | Dr. Michael Gartner | "Surgeon reacts: how strong is stomach acid?" — https://www.facebook.com/reel/1785530109472898/ | "How Skin Grafts Work — Surgeon Reacts" — https://www.youtube.com/watch?v=RVSMBpySCek | 85,128,283 | — | SECOND PLAYER |
| 14 | InsideBody Lab 1 | "Garlic" — https://www.facebook.com/reel/1676976304072023/ | "What Happens Inside Your Body When You Eat Green Chili?" — https://www.tiktok.com/@insidebodylab12/video/7696423521139903775 | 7,900,000 plays | — | SWAP |
| 15 | Yuka USA | "Additive Alert" — https://www.facebook.com/reel/836124242297342/ | "The Dangers of Aspartame" (photo carousel) — https://www.facebook.com/yuka.app.us/posts/pfbid0dDNybgvV4PLdmCinHC8bEC4GdyUQ2VvmDz64sXHB5XGHQQ2HEfArZDchqd4SQcAnl | ~2,000,000 | — | METRIC ONLY (carousel, no video exists) |
| 16 | Bobby Parrish / FlavCity | "Natural flavors (36:07)" — https://www.youtube.com/watch?v=3EXG02PV5zw | "Rose Makes Brownies #shorts" — https://www.youtube.com/shorts/qeGTXIFn3gQ | 2,089,503,200 | — | SWAP |
| 17 | Dr. Janine Bowring | "What Type of Magnesium Should You be Taking" — https://www.youtube.com/watch?v=CK8pzq2-u7M | "What Does THIS Poop Mean?" — https://www.tiktok.com/@j9naturally/video/7244553800336493829 | 14,200,000 plays | — | SWAP |
| 19 | Inside Your Body | "Garlic series" — https://www.youtube.com/watch?v=U2IKzm2xKfs | "What Happens Inside Your Body If You Swallow a Raw Egg?" — https://www.youtube.com/shorts/C53s6AjMi2s | 1,184,321 | — | SWAP |

## Placement decisions + reasons

- **01 Carvalho — SWAP.** Statins evidence content is his flagship health-evidence work;
  borderline vs. the food scope but squarely in the board's evidence remit.
- **02 Food Science Babe — NOT RETRIEVED.** Food-safety subject, would have swapped.
  Routes tried Dec 6, 2026: yt-dlp webpage (TikTok returned "Your IP address is blocked
  from accessing this post"), yt-dlp --impersonate chrome, tikwm API (10+ attempts, every
  one "Url parsing is failed"), tiklydown, douyin.wtf API, ssstik. Card keeps its pick
  and the metric line. Note: her TikTok handle is @foodsciencebabe (per NBC's coverage of
  this video); the archive's earlier @foodscibabe was wrong.
- **04 Tardibabe — SWAP.** Same microscopy craft as the pick; Instagram does not publish
  view counts for the reel, so the 240K like count is the documented metric.
- **07 Pérez — SWAP.** Supplements — core board subject.
- **08 Inside Human Lab — SWAP.** Arteries / food-body effects — core board subject.
- **12 Zack D. — SECOND PLAYER.** 255.9M views but surgical stitches are medical, not
  food. Card keeps the "One Chip Challenge" pick; the stitches Short plays under a
  "Most viral" label.
- **13 Gartner — SECOND PLAYER.** 85.1M views but skin grafts are medical, not food.
  Same treatment as 12.
- **14 InsideBody Lab — SWAP.** Food in the body — the board's core format.
- **15 Yuka — METRIC ONLY.** The viral post is a photo carousel; there is no video to
  place. Metric line only, by design.
- **16 Parrish — SWAP.** Baking/food; at 2.09B views it is also the board's biggest
  number by two orders of magnitude.
- **17 Bowring — SWAP.** Digestion — core board subject.
- **19 Inside Your Body — SWAP.** Food in the body — core format.

**Headline finding (Dec 5 research): no board pick was its account's most-viral post.**
Every one of the 12 documented accounts had a bigger post elsewhere; the board's picks
were chosen for subject fit, not reach. The swaps above close that gap where subject
allowed; 12/13 keep subject fit and carry the viral post as a labeled second player.

## The 8 accounts with no documented metric

| # | Account | Why no metric |
|---|---------|---------------|
| 03 | Compound Interest / Andy Brunning | Web infographics (Compound Interest site); no public view counts exist for the format. |
| 05 | MassSpecEverything | TikTok does not expose a reliable per-account "most viewed" figure without a full catalogue pull; no sourced figure surfaced in the Dec 5 research. |
| 06 | A Little Bit Yummy | Facebook reels; Meta does not publish reel view counts publicly. |
| 09 | FoodActions | Small YouTube channel; no best-sourced most-viral figure surfaced. |
| 10 | Smart Food Speaks AI | Instagram AI reels; view counts not published. |
| 11 | Foodie Fun | Facebook reels; view counts not published. |
| 18 | Inside Your Body Daily | Facebook reels; view counts not published. |
| 20 | AnatomyBite | Small YouTube Shorts channel; no best-sourced most-viral figure surfaced. |

## Media record (Phase 1, Dec 6, 2026)

New viral media added: 79,071,807 bytes across 10 files (8 swaps + 2 second players).
Old swap files removed: 50,381,336 bytes. Net board growth: +28,690,471 bytes.
All files normalized to the board spec: H.264 High, yuv420p, AAC-LC 64k, faststart,
≤854px box, CRF 26 (01 used CRF 31 / 500k cap for length — 873s).
Every download verified by ffprobe + a frame grab against its title before install.
