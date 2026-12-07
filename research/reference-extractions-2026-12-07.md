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
- **Sallam et al., E/I/P/R (NS-01/02)** — ACM returned 403; the
  database's percentages (32.5% / 30% / Linker 20%/17%) stand as
  supplied.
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
