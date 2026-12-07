# Watch Board — food & health posts (149 accounts)

**Start here: the live board → https://foundrybell.github.io/top-20-watch-board/**

149 food & health accounts watched closely: 46 posts you can play in the page, every one transcribed word for word, 19 of them taken apart as professional storyboards. The biggest post on the board is a toddler baking brownies — 2.09 billion views.

## The three pages

| Page | What it is |
|---|---|
| `index.html` — **Watch Board** | Every account as a card: play the post in the page, read its transcript, jump to its storyboard. Search covers account names, foods, and the actual spoken words. Views: All · Most Viral · Evidence · Non-English · Transparent AI · Craft · Scanner · Persona · Swarm · More · Table. |
| `boards.html` — **Boards** | The 19 storyboards, panel by panel, with the format recipes ("Make them exactly") and the v2.0 standard they are documented against. Every board links back to its card. |
| `megapicture.html` — **Megapicture** | All 19 storyboarded posts side by side: first frames aligned at t=0, timing lanes, hook comparison. For seeing the pattern across posts instead of opening them one by one. |

## The data files (what each one is)

The pages are built from these files. None of them needs opening by hand — this table exists so the folder explains itself.

| File | What it holds |
|---|---|
| `boards.json` | The 19 storyboards: panels, timings, dialogue, fields per shot. |
| `tiers.json` | The board's tier/category data behind the index views. |
| `transcripts.json` | Full word-for-word transcripts of the 46 playable posts (Whisper, local). |
| `word-align.json` | Word-level timing alignment for the transcripts (tap a line, jump to that second). |
| `megapicture.json` / `megapicture-audit.json` | The megapicture's per-post strips and lanes / the field-by-field trace behind them. |
| `cinemetrics.json` | Salt-style measurements per post (shot lengths, scales, camera). |
| `cut-scores.json` · `motion-jumpcut.json` · `exact-time.json` | Cut detection scores · motion/jump-cut analysis · frame-exact timing checks. |
| `hooks-gaps.json` | Hook analysis: what the first seconds do, and where the gaps are. |
| `hooks-audience.json` | Hook survival read + audience/comment-readability test per post (P22/P26). |
| `recipes-17.json` | The 9 format recipes, each carrying all 17 schema sections (P30). |
| `loop-metrics.json` | How each post loops (end-to-start fit) and its measured loop stats. |
| `sound-tier.json` · `text-tier.json` · `typography.json` | Sound layer · on-screen text layer · caption/typography analysis, per post. |
| `sound-structure.json` | P14B sound structure per post: audio tags, stream fingerprints and measured hook descriptors for the 19 storyboarded posts. |
| `pitch-register.json` | P15 pitch register per post: measured voice pitch (median F0) and prosodic variability for the 19 storyboarded posts — 16 measured, 3 n/d with reasons. |
| `cover-p29.json` | P29 cover coding per post: human visual coding of the 19 poster images — face presence, cover text, concreteness, sentiment and safe-zone. |
| `redundancy-p23.json` | P23 three-channel redundancy + working-memory load coding for the 113 boarded shots. |
| `recipe-honesty.json` | Recipe honesty pass: per-element tiering (observed / replicated / tested / n/d) for all nine recipes' elements, plus the P16 survival-method verdict. |
| `vertical-axis.json` | Where subjects, eyes, hands and text sit vertically in each shot (P11C position coding against the platform UI bands). |
| `claims-cta.json` | The health claim and the call-to-action in each post, extracted. |
| `predicted-effects.json` | Per-board predicted effects: 117 rule-derived hypothesis lines drawn from the measured signature fields, scope-labelled. |
| `seo-cultural-lifecycle.json` | Counted SEO keyword inventories, cultural coding and lifecycle fields per board (P16/P18/P21/P24/P25/P27). |
| `provenance-drift-comparability.json` | Where each measurement came from and whether posts can be fairly compared. |
| `synthetic-inventory.json` | Inventory of the synthetic/AI accounts and posts on the board. |
| `shot-analysis-remaining.json` | Shot analysis for the posts not covered by the first passes. |
| `accessibility-p20.json` | Accessibility audit data for the pages. |

Folders: `videos/` the playable posts · `posters/` + `ai-posters/` card stills · `panels/` storyboard frames · `icons/` the view-strip and board icons.

## Research (public, 2026-12-07)
- `research/INDEX.md` — the master index of every gathered resource, organized in five layers, with the triple-check record.
- `viral-operational-checklist.md` — the MC-01/02/03 measurement gate for every post and recipe.
- `research/viral-informational-content-operational-database-2026-12-07.md` — the full Viral Informational Content Operational Database: 52 coded rules with the complete 150-item URL index, verbatim as supplied (integrity notes at the top, incl. placeholder URLs flagged unverified).
- `research/viral-operational-integration-2026-12-07.md` — how the database maps onto this board (Phase V5) and where every health / food / AI / influencer resource lives.
- `research/viral-operational-rules-index.csv` — the 52 rules, machine-readable.
- `research/archive/` — the complete research archive mirrored byte-identical: reports + dataset CSVs + taxonomy.
