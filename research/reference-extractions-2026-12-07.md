# Reference extractions — the critically helpful content, pulled out (2026-12-07)

Extracted by Muse personally on Yogi's order (2026-12-07): read the
operational database's key references first-hand and pull out the content
that changes what we measure or make — numbers, bands, recipes and
caveats the database itself did not carry — integrated here so future
work starts from the substance, not from a link list.

Method: each card states what I actually read today, the extracted
content, and the strategic change it makes to the board / programme.
Short verbatim quotes only. Sources that could not be re-read are
listed honestly at the end — nothing is extracted from a source I did
not open.

---

## EX-1 — Dost & Huang (2026), jump-cut experiment → JC-01…03
Read: the full conference paper (PDF, 421 lines).
**What the database didn't carry — the field benchmark:** 50 best-practice
informative TikToks, PySceneDetect: mean cut rate **0.37 cuts/s
(SD 0.17, range 0.13–0.82)**; percentile bands **low 0.189 / median
0.331 / high 0.517 cuts/s**. The experiment (N=242, 2×3 + unedited
control, one 20 s talking-head clip, CapCut, sound on):
- Seamless cuts raised *liking* only at medium (+0.83) and high (+0.84)
  frequency vs unedited — **not at low** (−0.38, n.s.). There is a
  minimum-frequency threshold for the fluency benefit.
- Overlapping cuts raised *sustained engagement* at low (+1.40) and
  medium (+1.60), eroding at high (+0.33, n.s.).
- Higher pacing reduced sustained engagement overall.
**Strategic change:** the boards' cut-rate field (V4-2/V4-3) is now
classifiable against real bands (low <0.19, mid ≈0.33, high >0.52
cuts/s) instead of our own adjectives; every format recipe states its
KPI first (likes → seamless/medium; completion → overlapping/low),
because the two outcomes diverge within the same stimulus.

## EX-2 — OpenMontage sound-design card → SD-01…03
Read: the full card at the database's pinned commit.
**Extracted working numbers:** dialogue −12 dB peak / **−16 to −14 LUFS
integrated**; music bed −30…−20 dB (18–20 dB below dialogue); SFX
−18…−12 dB; true peak never exceed −1.5 dBTP on the card's quick
reference (platform table: TikTok/Reels −14 LUFS / −1 dBTP, "normalizes
down, not up"); **W3C rule: music 20 dB below foreground speech; BBC:
drop music a further 4 dB from where it sounds right**; duck 6–12 dB
under narration, **up to 22 dB for complex educational topics**; cut
2–4 kHz on the music bed to clear the intelligibility band; whooshes
start **10–20 ms before** the visual, 400–500 ms long; instrumental
only under voice; AI-TTS chain: HPF 80–100 Hz, cut ~500 Hz, boost
2–5 kHz, cut 6–8 kHz, compression 3:1 / 1–5 ms attack, de-esser
6–8 kHz, limiter −1.5 dBTP; always test on phone speakers.
**Strategic change:** adjudication B sharpens — the maker's own card
gives dialogue a **band (−16…−14 LUFS)**, so V4-6/V5-4 report each
file's LUFS-I against the band, and the ducking measure gains three
reference depths (6–12 standard / 20 W3C / 22 educational-max). The
AI-TTS chain is the standing recipe for any fleet synthetic voice.

## EX-3 — TikTok algorithm heuristics (sergebulaev) → PL-01/02, RT-03/04, SE-02
Read: the full heuristics file (282 lines).
**Beyond the database's extraction:** reach *suppressors* — competing-app
watermarks (reported suppression), engagement bait downranked,
near-duplicate reposts penalised, long dead stretches mid-video;
sound timing — a trending sound's lift lives in its **first 1–3 days**
of climbing; original audio as a compounding niche asset; muted-first
viewing is common, so on-screen text must carry the promise sound-off;
the pre-publish checklist's load-bearing line — **"spoken hook and
on-screen text differ and both carry the promise"** (CL-04 in
practitioner form); one specific number in the hook; one clear ask,
not five; posting windows (US general Tue–Thu 6–9 AM / 7–10 PM local)
labelled as heuristics; API caps (caption 2,200 chars, 15–20 posts/day).
**Strategic change:** the suppressor list joins the MC gate as a
negative checklist for any fleet post; the sound-timing window (1–3
days) is the actionable form of SD-04's cross-niche durability test —
check both before riding a sound.

## EX-4 — vertical-safe-zones repo → TX-04
Read: the full repo README + data description.
**Exact table (1080×1920):** TikTok 240 / 660 / 120 / **300 beside the
buttons, 120 above them** → safe 660×1020; Reels 270 / 670 / 65 / 65;
Shorts 288 / 672 / 48 / 192; **all-three 288 / 672 / 120 / 300 →
660×960**. The repo's own caveat, which the database under-weighted:
"the apps don't publish exact numbers for regular posts… treat these
as **minimums**", and a long caption pushes the bottom zone higher.
The repo ships `zones.json` + a tiny JS API (`safeArea`, `isSafe`,
`coveredAreas`) and PNG/SVG overlays, MIT licensed.
**Strategic change:** TX-04's "right-edge discrepancy" is resolved by
the source itself (300 beside buttons / 120 above). The board's
safe-zone violation flag (V5-4) should consume `zones.json` directly
instead of hand-copied numbers, and report violations as
"below the template minimum", never as platform fact.

## EX-5 — Frede et al. (2026), curiosity gaps → NS-04
Read: the paper's abstract + online supplement via PubMed Central
(the publisher PDF link in the database returned 403 today; the
correct DOI is **10.5334/joc.501**, J Cogn 9(1):28 — the database's
PDF filename hash does not match the live one, flagged for the URL
register).
**Extracted:** two preregistered experiments (n=501, n=511). The active
ingredient is **illustrating** the gap — showing people their own
pretest score — not merely having a gap. Reading probability peaks at
**33% prior knowledge** (inverted-U, interaction β=21.26, p<.001);
with no illustration, the control group shows only a weak linear
trend. In Exp 2, illustrated moderate gaps also produced greater
posttest gains when a posttest was expected.
**Strategic change:** the hook codebook (V4-8/V5-5) gains a concrete
device class — *gap illustration*: the video shows the viewer their
gap (a 2-of-5 score, a before-state, "most people get this one
wrong") rather than merely posing a question. Gap-size coding keeps
its three bands, anchored now at the measured 33% peak: aim content
at the viewer who knows roughly a third of the answer.

## EX-6 — Not re-read this pass (extraction register, honest)
- **JMIR 2025 e65432 (AT-02)** — fetch failed today; the database's
  quoted line stands as supplied, not verified by me. Adjacent PACIS
  work on health-short-video instructor movement exists but is a
  *different source* and was not substituted.
- **Sallam et al., E/I/P/R (NS-01/02)** — ACM is bot-walled to
  this agent: nine Cloudflare verify-then-reset rounds across two
  browsers and four routes (article, home page, reload, DOI
  resolver), plus two web searches that found no abstract mirror.
  Exhausted for now; the database's percentages (32.5% / 30% /
  Linker 20%/17%) stand as supplied, and the paper stays
  unverified until a readable copy is reached.
- **WhisperCUT retention analyzer (RT-01/02)** — the glama.ai blob
  did not render its content today; the database's quoted tables
  stand as supplied.
- **Frontiers channel-conflict article (CL-05)** and the **C2PA 2.1
  explainer (PV-01)** — both already recorded as hard 404s in the
  URL status register (543 URLs, 2026-12-07); the verified C2PA
  text is the **1.3 spec**. CL-05 and PV-01 rest on those citations
  until working sources are re-filed — never quote them as read.

## What this changes, in one place
1. Cut-rate fields get real-world bands (EX-1); recipes declare KPI first.
2. Loudness adjudication becomes a band + three ducking references (EX-2).
3. The MC gate gains a negative checklist + a 1–3-day sound window (EX-3).
4. Safe-zone checks consume `zones.json`; violations are minimums, not facts (EX-4).
5. "Gap illustration" enters the hook codebook, anchored at 33% (EX-5).
6. Four citations are marked *supplied, not re-read* wherever they are used (EX-6).

---

# Part 2 — the exhaustive pass (2026-12-07, 01:50 CT order)

## EX-7 — OpenMontage short-form card → RT, PL, TX, SD-03
Read: the full card at the database's pinned commit. Its stated sources
include OpusClip retention data and a Shortimize 35B-view Shorts
analysis — practitioner data, labelled PG throughout.
**Extracted tables the database didn't carry:**
- Duration vs average completion: 0–15 s **92%** / 16–30 s **84%** /
  31–60 s **68%** / 60 s+ **48%**. Sweet spots: TikTok 21–34 s for
  completion, 60–180 s for total watch time; Shorts bimodal (~13 s or
  full 60 s). "A 45 s video at 70% completion beats a 15 s video at
  40% — total watch time is what the algorithm rewards."
- 3-second retention → view multiplier: <60% **1.0×** / 60–70% **1.6×**
  / 70–85% **2.2×** / 85%+ **2.8×**. Decision point averages **1.7 s**.
  Retention checkpoints: 3 s ≥70%, 15 s ≥60%, 30 s ≥50%.
- Pacing: visual change every 1–3 s; 20–40 cuts/min; no static hold
  >3 s; pattern interrupts every 2–4 s → 58% average retention vs
  41% for a static talking head. Script word counts: 15 s = 35–40
  words, 30 s = 70–80, 60 s = 125–150; voiceover 180–200 WPM.
- Captions: 80–85% watch muted; captioned videos average **+12%
  retention**; text 42 px+ bold, ≤30 chars/line, ≤2 lines.
- Three structure templates (15 s quick tip / 30 s explainer / 60 s
  tutorial) with second-by-second blocks — direct recipe skeletons
  for the board's format recipes.
**Conflict flagged:** this card's safe zones (universal 900×1400;
TikTok top dead zone 108 px) contradict the vertical-safe-zones repo
(EX-4: TikTok top 240). The repo is template-derived, dated and
per-platform — **EX-4 governs TX-04**; this card's zones are recorded
as the weaker source.

## EX-8 — WCAG 1.2.2 + the caption-quality audit checklist → AC-01/02
Read: the full W3C Understanding page and the full audit checklist.
**Extracted:** the standard's own failure list — **F8: captions
omitting dialogue or important sound effects is a conformance
failure**; captions "should not obscure or obstruct relevant
information" (the standards root of caption placement vs TX-04).
The checklist turns the tiers into an 8-item audit instrument:
zero substantive errors (numbers, names, technical terms exact);
speaker ID at every change, consistent labels; every meaningful
non-speech sound bracketed; reading speed **160–180 WPM**; lines
**32–42 characters**, broken at phrase boundaries; placement never
over faces or on-screen text; consistent formatting; closed captions
preferred (viewer-adjustable) over burned-in. Its sharpest line:
automated tools "rarely identify speakers or capture non-speech
audio — always audit the final result", i.e. audit output, not method.
**Strategic change:** AC tier coding (V5-6) now has a pass/fail
instrument, not a judgement call — a boarded post's caption tier is
scored against these 8 items from its transcript + text tier.

## EX-9 — YouTube's AI-disclosure page (primary source) → PV-02
Read: the full support page.
**Extracted:** disclosure is required for AI content that *seems
realistic* — a real person appearing to say/do something they didn't,
altered footage of a real event or place, a generated realistic
scene, **AI music that is the main focus**. Not required: non-realistic
content, minor aesthetic edits, and production assistance explicitly
including **caption creation, script/thumbnail/title assistance, and
cloning your own voice**. Labels: in-player for photorealistic/music,
description for the rest. **Automatic labels** are applied for
YouTube-tool content, **content containing C2PA metadata**, and
internally detected content — and C2PA/tool/manual-review labels
cannot be removed by the creator. Non-disclosure risks manual labels,
removal, or Partner Program suspension. Disclosure alone does not
limit audience or monetisation.
**Strategic change:** PV coding gains the platform's own decision
list — for the board's AI-persona posts, "realistic AI person giving
advice" is squarely in the must-disclose class; for fleet uploads,
the disclosure decision is made at upload from this list, not by feel.

## EX-10 — Hootsuite TikTok SEO guide → SE-01…03
Read: the full guide.
**Extracted:** TikTok's three ranking factor groups in weight order —
**user interactions > content information > user information** — and
**follower count is not a ranking factor**. Keywords belong in title,
description, on-screen text, hashtags, **spoken audio, and replies to
comments** (the comment-reply channel is the piece the database
missed). Front-load the caption: "TikTok only shows a small amount of
text." Keyword research method: TikTok search-bar autocomplete =
live demand data.
**Strategic change:** SE coding (V5-6) gains a sixth channel
(comment replies), and the board's keyword check for each post now
records whether the maker's own replies carry the keyword.

## EX-11 — Drobyshev et al. (2026), short-form review → NS-05 ⚠ reclassified
Read: the full text (Zenodo deposit, 62 studies synthesised).
**Provenance catch:** the authors list themselves as "Independent
Researchers" and the deposit is a self-published Zenodo PDF — **this
is not journal peer review, and the database's PR label overstates
it. NS-05's source is reclassified OBS** in our records.
**Extracted (consumption-side, not creator-side):** heavy use
(>60 min/day) associates with sustained-attention decrements
(d = −0.35…−0.58), depressive symptoms r = 0.15–0.24, sleep
d = −0.31…−0.45 — mostly cross-sectional, causation not established
(the review says so itself). Its AFRH model separates **passive
scrolling (the costly pathway) from active engagement** — the one
creator-relevant distinction, and it maps exactly onto FR-01's
friction-sensitive vs friction-resistant classes.
**Strategic change:** NS-05 stays descriptive-only, now with its
evidence class corrected; nothing from this review may be cited as
a virality mechanism or as PR in any board line or recipe.

## EX-12 — Dead or unreachable this pass (register additions)
- OpenMontage `ffmpeg-recipes.md` at `main` → **404 today**. The
  database cited the sidechain recipe from the unpinned `main` URL;
  the pinned-commit files (sound-design, short-form) read fine.
  Lesson filed: pin commits — the database mostly did; this one
  slipped. SD-02's recipe stands as supplied, source currently
  unreachable at the cited URL.
- N170 paper (AT-01) via europepmc → 403 through this route; the
  abstract was not re-read. AT-01 stands as supplied.
- `caption-style-check` npm page → fetch failed today; TX-01's
  Netflix 20 CPS / BBC 17 CPS figures stand as supplied.
- JMIR e65432 (AT-02) and Sallam et al. E/I/P/R (NS-01/02):
  extraction attempted through the live browser; cards follow as
  EX-13/EX-14 when those reads land, or stay in EX-6 if they fail.

## EX-13 — JMIR 2025 e65432 (AT-02) ⚠ SOURCE DOES NOT EXIST
Verified 2026-12-07 through the live browser, six independent ways:
the article URL returns JMIR's own 404 page; JMIR site search for
"e65432" returns 0 results; **doi.org/10.2196/65432 returns "DOI Not
Found"**; Crossref has no record for that DOI; PubMed has no match;
the PDF variant redirects to the JMIR home page. This is not a
paywall and not a dead link to a real paper — **no article with this
identifier exists in JMIR, Crossref or PubMed.**
**Consequence:** AT-02 ("presenter face + upper body raises
engagement, social proximity") rests on a citation that cannot be
produced. The rule is downgraded in our records to **UNVERIFIED —
citation nonexistent**, and no board line, recipe or claim may cite
it until a real, opened source replaces it. The PACIS health-video
studies found nearby (instructor movement, emotional/rational
appeals) are different papers and were NOT substituted.

---

# Part 3 — the methodical pass continues (2026-12-07, 01:54 CT order)

## EX-14 — Pinelli & Cojean (2025) → CL-02 ⚠ one word corrected
Abstract read (ERIC/HAL records). N=47 children, WMC test, 7-minute
instructional video, imposed pauses vs none. Result: pauses improved
learning for **low-WMC** children and had **no effect** on high-WMC
children. The database's "may even be detrimental" is the *literature's
hypothesis* the paper set out to test — in this experiment the
high-WMC effect was null, not negative. CL-02 stands with that one
word corrected: declare the WMC band; expect benefit at the low end,
no measured harm at the high end from this source.

## EX-15 — Haavisto, Lepola & Jaakkola (2025) + the 2026 follow-up → CL-03
Abstracts read (university research portals). N=109, grades 5–6,
within-subjects: video beat illustrated text on **delayed retention**
and **cognitive load**, **no difference in transfer**; the video
advantage was **larger for weaker readers**. A critical blog reading
notes the effect sizes are small (R²mar ≈ .016 for retention) — the
direction is solid, the magnitude modest; file both.
The follow-up (Haavisto & Jaakkola, Instructional Science 2026,
N=97 screen recordings) is the creator-relevant one: children studied
video **faster**, almost never used navigation, and watched
**linearly at the designed rate** — pacing is author-controlled, and
slower readers benefit most. For short-form: the viewer will not
scrub to fix your pacing; the designed rate *is* the experience.

## EX-16 — The CL-04 caveat, resolved to a real boundary paper
Carranza & Geller (2026) could not be located through search today —
it stays "cited, not verified". The verified boundary evidence is
**Désiron, Endres & Schneider (2026, Frontiers in Psychology)**:
in a software tutorial, *increasing* spatially-integrated visual
signalling (a form of redundancy) **raised retention and transfer
and lowered extraneous load**. So the redundancy rule's real shape:
verbatim *duplication* of narration as prose text hurts; *integrated
signalling* that points at the thing being explained helps. CL-04's
adjudication (EX-6 in the integration map: labels/numbers/contrast
are a different proposition) is exactly this boundary — now with a
peer-reviewed carrier.

## EX-17 — Li (2026), one-line vs two-line subtitles → TX-02
Paper verified (Applied Cognitive Psychology, July 2026; read via
the journal-linked summary + study report). N=211 (155 analysed),
front-camera eye-tracking on phones, one 73 s TikTok, same text as
66 one-line vs 33 two-line subtitles. Per subtitle: dwell **357 ms
vs 733 ms**; skipped without a look **34.8% vs 11.5%**. The decisive
detail: **37 of 66 one-line subtitles were on screen under 1 second
("ghost subtitles") vs 2 of 33 two-line** — and once character count
is controlled, only the longer dwell survives. Creator rule: the
enemy is the sub-second caption, not the line count; two lines buy
dwell and readability at the cost of picture attention.

## EX-18 — CHI 2026 friction papers → FR-01/02
Both located and read at abstract level. **Alin, Eck & Suoranta,
"Effects of Adding Friction to Attention-Capture Patterns in
TikTok" (CHI '26, DOI 10.1145/3772318.3791716), N=48 with
eye-tracking:** disabling autoplay and adding scroll friction
reduced compulsive engagement but *worsened* user experience with
limited or negative effect on agency; obstructing social
investments did almost nothing. **Kim et al. (CHI EA '26), N=84:**
self-related cues (live camera, selfie, name, black screen)
interrupt mindless scrolling — and the black-screen control was the
most preferred cue. Creator inversion, stated as ours not theirs:
hooks and pattern interrupts work by the same mechanism these
papers measure — a cue that breaks the scroll trance. Friction
itself is a consumption-side intervention; nothing here licenses
adding friction to content.

## EX-19 — Georgakopoulou (2025), formatted authenticity → NS-03
Article verified (Narrative Works 13(2):11–34) and read at abstract
+ response level. TikTok storytelling runs on **formatted
authenticity**: conventionalised, replicable tale formats (her case:
the "when your/my mum…" caption series) where the value moved from
teller-based truth to **tale-based relatability**. A published
response sharpens it: TikTok's primary product is now *shareable
story templates* with replicable plots, characters and moral
positioning. Creator rule for the board's story coding: code the
**template** a post instantiates (and its variation), not just the
teller's authenticity performance — templates are the unit that
travels.

## EX-20 — SAMVIQ / ITU-R BT.1788 → MF-03
Method read via the standards' own descriptions and test plans that
implement it. SAMVIQ = multi-stimulus subjective assessment: the
rater sees all variants of a scene together with a **hidden
reference** and anchors, may **re-view freely** before scoring, and
rates each on a **0–100 continuous scale** (Bad/Poor/Fair/Good/
Excellent bands). Raters are **screened**: anyone whose scores don't
correlate with the panel (Pearson + Spearman criteria in BT.1788
Annex 2) is rejected. Designed for short clips (10–20 s in the 3D
test plans) — exactly our format's duration.
**Strategic change:** this is the defensible way to run the board's
own quality judgements (storyboard variants, recipe candidates):
blind multi-stimulus presentation with a reference hidden in the
set, free re-viewing, 0–100 scores, and a correlation screen before
any rater's scores (including a model's) are trusted. Ad-hoc
"rate this 1–10" panels are retired by this standard.

## EX-21 — Two more cited URLs dead at the cited address
- C2PA 1.3 spec at the database's spec.c2pa.org path → **404 today**
  (the spec site has restructured; the sibling register's "1.3 is
  the verified text" was established against a working copy — I did
  not re-read the spec text itself this pass, and PV-01's manifest
  vocabulary should be re-pulled from the current spec site before
  any implementation use).
- RouteNote "best BPM for virality" at the cited URL → **404
  today**. SD-04's tempo claims rest on it plus the TikTok
  heuristics file (EX-3, alive); the RouteNote half is now
  source-less and SD-04 drops to the heuristics file alone.

## Coverage ledger — where the 52 rules stand after Parts 1–3
- **Extracted first-hand (operative content in this file):**
  CL-02, CL-03, CL-04 (+boundary), JC-01…03, SD-01…03, PL-01/02,
  RT-03/04 (heuristics), SE-01…03, TX-02, TX-04, NS-03, NS-04,
  NS-05 (reclassified), FR-01/02, PV-02, AC-01/02, MF-03.
- **Downgraded on evidence:** AT-02 (citation nonexistent, EX-13);
  NS-05 PR→OBS (EX-11); SD-04 (RouteNote dead, EX-21).
- **Still supplied-not-reread:** CL-01/CL-05 (Cambridge paywalled;
  CL-05's link a known 404), AT-01 (403 via this route), AT-05,
  PL-03/04, RT-01/02/05, SD-02's recipe (source 404 at main),
  TX-01 (npm fetch failed), TX-03, NS-01/02 (ACM bot-walled, EX-6),
  MF-01/02, RM-01/02, MC-01…03 (practice-derived, no single source),
  PV-01 (spec re-pull owed). Each stays usable only at the strength
  the integration map already assigns it — PG/OBS rules were never
  load-bearing, and now the PR tier is audited too.

---

# Part 5 — remaining reachable sources (2026-12-07, 04:13 CT)

## EX-22 — caption-style-check, read in full → TX-01 ⚠ now machine-runnable
The npm page fetch failed, so the package README was read via the
unpkg CDN mirror instead — full text. Profiles, exactly:
**Netflix — 42 chars/line, ≤2 lines, ≤20 CPS, min duration 833 ms,
max 7 s. BBC — 37 chars/line, ≤2 lines, ≤17 CPS, min ~300 ms/word
floored at 1,000 ms, max 8 s.** It also flags overlapping cues, runs
from the CLI with `--json`, and exits 0/1 — built for CI.
**Strategic change:** TX-01 stops being a guideline we cite and
becomes a check we run: every boarded post's caption file can be
scored against both profiles mechanically in V5, and the BBC
profile's 1-second floor is the standards-side twin of Li's ghost
subtitles (EX-17). Note the BBC numbers are the package's
"commonly cited middle-ground values", its own caveat — Netflix's
are from the Timed Text Style Guide directly.

## EX-23 — The JBR thumbnail/title evidence → AT-05
The database's citation is ambiguous between two Journal of
Business Research papers; both were read at abstract level, and
what each establishes is different — recorded separately so neither
is over-claimed:
- **Cui, Chung, Peng & Wang (2024), "Clicks for money"** — 16,215
  YouTube covers, AI sentiment analysis. **Strong sentiment in the
  thumbnail (either valence) → more views; strong sentiment in
  captions → the opposite;** positive titles beat negative ones;
  punctuation, capitals and emoticons in titles → more clicks;
  faces, vibrant colour and higher thumbnail resolution → more
  views; question titles and negative-emotion titles → fewer.
- **Xie & Shan (2027), video-cover features** — 13,037 tourism
  covers, ML + generative AI. Title readability → more clicks;
  **thumbnail–title fit is U-shaped** (very low and very high fit
  both beat the middle); colourfulness, complexity and negative
  sentiment → more views; within a cover, aesthetic/emotional
  features condition the cognitive ones via attention transfer.
**Creator rule (ours, from these):** the thumbnail carries the
emotion, the title carries the clarity — and the mushy middle of
thumbnail–title fit is the worst place to be: either match tightly
or contrast deliberately.

## Coverage ledger — updated after Part 5
Newly extracted first-hand: TX-01 (EX-22), AT-05 (EX-23, two-paper
split). Still supplied-not-reread, with the reason on file for each:
CL-01/CL-05 (Cambridge paywall; CL-05's link a known 404), AT-01
(403 via this route), PL-03/04 + NS-01/02 (ACM bot-wall, EX-6),
RT-01/02 (WhisperCUT page did not render), RT-05 (source not
reached), SD-02's recipe (404 at the cited URL), TX-03, MF-01/02
(VBench++ itself was verified first-hand by the programme's R0
gate; the drift-saturation citation was retired there), RM-01/02,
MC-01…03 (practice-derived by design), PV-01 (spec re-pull owed,
EX-21).
