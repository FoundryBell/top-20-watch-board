# Reference audit — the 30-proposal framework (P11–P30), sources pulled and read first-hand
Date: 2026-12-07 (01:00–01:15 CT), on Yogi's 00:56 order ("Review all references and
links and pull them and read them"). Method: every URL in the framework message
(aa0ffee7, 2026-12-06 22:30 CT) was extracted mechanically, then each underlying
source was resolved by its description and read first-hand via search + page text.
This audit covers ONLY the 30-proposal framework. The 15-proposal (V4) set was
already audited in reports/reference-audit-2026-12-07.md — no overlap.

## Headline finding: the citations as delivered cannot be pulled
The framework states it is "cited with complete URLs at the point of use." It is
not. Mechanical extraction of the framework message: **123 URL mentions, 82 unique
— and ZERO carry a path.** Every one is a bare domain (https://github.com,
https://www.jstage.jst.go.jp, https://sage.cnpereading.com, https://arxiv.org …).
A bare domain is a pointer to a homepage, not a citation: it cannot be pulled, it
cannot be checked, and it cannot be re-found reliably, because several of these
domains host thousands of documents. The work below therefore resolves each claim
to its real document by description. Where resolution succeeded, the full URL is
recorded here so the ledger can cite it properly. Where it failed, that is
recorded as unresolved — not papered over.

## Read and verified (operative content extracted)
- P12A MPI study — Tompkin, Kim, Kim, Kautz & Theobalt, "Preference and artifact
  analysis for video transitions of places," ACM Trans. Applied Perception 10(3),
  Art. 13 (2013): seven transition types across five city scenes; preference varies
  with view change; dissolves comparable to less-sophisticated rendered transitions.
  Full text: http://vclab.kaist.ac.kr/sap2013/a13-tompkin_published.pdf
- P12A UPF thesis — Komine, "Image Transitions and Viewers' Emotion," Univ.
  Pompeu Fabra, 2025, n=25: joy elicited more by cut, then dissolve, then fade;
  sadness more by fade, then dissolve, then cut; positive valence highest with cut.
  https://repositori.upf.edu/items/3c860e73-df7b-4853-b1bc-17e7a8b39c89
- P13B two-line subtitles — Li, "Attention Allocation During Viewing of One-Line
  and Two-Line Subtitles in Vertical Videos," Applied Cognitive Psychology, 28 Jul
  2026: 211 viewers on own phones, 155 clean recordings; two-line 733 ms vs
  one-line 357 ms per subtitle, skipped 11.5% vs 34.8%. Summary:
  https://www.auk.video/blog/one-line-or-two-line-captions
- P14B Chartmetric — "Songs Are Going Viral Faster Than Ever," 7 Nov 2025: time
  to 100,000 TikTok posts fell from ~340 days (2020) to 48 days (2025), 299 tracks.
  https://ttsvibes.com/statistics/tiktok-trending-sound-lifespan-statistics/
- P15B Seed-TTS — Seed Team, ByteDance, arXiv:2406.02430 (Jun 2024), abstract
  verbatim: speech "virtually indistinguishable from human speech," speaker
  similarity and naturalness "matches ground truth human speech in both objective
  and subjective evaluations"; Seed-TTS_DiT is diffusion-based and skips
  pre-estimated phoneme durations. https://arxiv.org/html/2406.02430v1
- P16 completion rate — practitioner consensus, not a TikTok document: Hootsuite,
  Soundstripe, Sendible, Backstage all rank watch time / completion rate the
  strongest signal; re-watch stronger still. The framework's cited "heuristics
  document" (github.com, bare) is itself a synthesis of TikTok's published material
  — TikTok publishes no weights. https://blog.hootsuite.com/tiktok-algorithm/
- P17 Emplifi — 10,110 Facebook Reels, 704 brand Pages: micro-length (≤7 s)
  seamless loops: replay +18.7%, engagement +16.1%, reach +23.6%.
  https://emplifi.io/resources/facebook-reels-data/
- P18 Publicis — "Globalisation of TikTok Trends," Publicis Groupe APAC + TikTok:
  nearly half of trends disappear within five days; only 27% relevant beyond two
  weeks; ANZ median lifespan 3 days, 55.9% gone within a work week.
  https://www.marketing-interactive.com/only-a-fraction-of-tiktok-trends-last-beyond-two-weeks-publicis-groupe-finds
  https://missionmedia.asia/publicis-tiktok-trends-survival-rate-asia/
- P19 C2PA — TikTok newsroom, 9 May 2024: first video-sharing platform to
  implement C2PA Content Credentials; auto-labels AIGC from other platforms;
  3B+ videos labelled by Jul 2026, 5B+ by Nov 2026; Nov 2026 public checker.
  C2PA 2.4 (Apr 2026) adds a dedicated AI-disclosure assertion.
  https://newsroom.tiktok.com/advancing-ai-transparency-and-literacy?lang=en-ZA
- P20 d/DHH — Kozuh et al., "Digital Engagement of d/Deaf and Hard of Hearing
  TikTok Users," Information Society 2025 (Ljubljana): barriers = frequent absence
  of captions, deficient synchronisation, limited sign-language support; captions
  rated less usable when missing speaker identification or nonverbal sounds.
  TikTok auto-captions launched 2021. https://is.ijs.si/wp-content/uploads/2025/09/digin.14.pdf
- P23 speed-watching — Liu et al., "The dual cognitive pathways linking
  speed-watching short-form videos to self-efficacy and academic burnout among
  Chinese University Students," Scientific Reports (2026), DOI
  10.1038/s41598-026-78932-1, publ. 10 Nov 2026: 3,000 sampled, 2,372 retained;
  dual-pathway moderated mediation; lower extraneous load mediates knowledge gain,
  overload mediates burnout; cognitive failure is the boundary condition.
  https://www.nature.com/articles/s41598-026-78932-1
- P24 SEO stack — verified in substance across 2026 guides: four readable layers
  (spoken audio, on-screen text, caption, hashtags); keyword controls arrived Apr
  2026 (Social Media Today, 26 Apr 2026: "Manage keywords" panel, block/suggest,
  TikTok reviews suggestions, not on all accounts); hashtags capped at 5 since
  Aug 2025. https://scrollkite.de/blog/tiktok-seo-captions-keywords
- P25 Creative Center — free, public, no ad account needed for core sections;
  Top Ads shows only 5 ads when logged out; Trends carries hashtag analytics;
  Symphony AI tools; Commercial Music Library ~1M songs.
  https://www.creahive.com/guides/tiktok-creative-center/
- P26 sentiment gap — Garuda: 20,688 comments, 603 TikTok skincare videos, 10
  topics, fine-tuned IndoBERT; neutral dominated (72.5%); sentiment–engagement
  r = 0.2283 (significant but weak); Random Forest 65.27% balanced accuracy.
  Second study (Zenodo, ETJ Oct 2025): 301 posts, 39,615 comments, NRC EmoLex;
  Positive 33%, Joy 17%, Anticipation 16%, Surprise 12%.
  https://zenodo.org/records/17292376/files/08.pdf?download=1
- P27 Hofstede — UniSZA paper (Haidilao single-brand case study): Douyin higher
  engagement, linked to high-context/collectivist communication; TikTok humour /
  melody / casual looks = individualistic low-context. Authors flag the
  single-brand, small-sample limit themselves.
  https://journal.unisza.edu.my/apj/index.php/apj/article/view/827/version/1089
- P28 duet/stitch — Herring & Dainas, "Improbable Conversations," Discourse,
  Context & Media (2024): duet = simultaneous split-screen, stitch = snippet
  incorporated and responded to in sequence; stitch clips up to 5 seconds.
  https://homes.luddy.indiana.edu/herring/herring.dainas.2024.pdf
- P29 thumbnails — "Clicks for money," Journal of Business Research (Lingnan
  team): 16,215 YouTube covers; strong thumbnail sentiments (positive OR
  negative) → more views; POSITIVE titles → more views; strong caption
  sentiments → fewer views. Pew 79%/10% figure confirmed via this paper's cite
  (Kessel, Toor & Smith, 2019). https://www.sciencedirect.com/science/article/pii/S0148296324003539
- P15A AI voiceover — Wang, Zhang & Jiang, "The effectiveness of human vs. AI
  voice-over in short video advertisements," J. Retailing & Consumer Services 81
  (2024), four studies: human voice-over lowers cognitive load vs AI voice-over
  and raises purchase intention; subtitles moderate the effect (the gap attenuates
  when subtitles are present). https://ideas.repec.org/a/eee/joreco/v81y2024ics0969698924003011.html
- P13C safe zone — measured, not as the framework states: top 220 px (notch /
  Dynamic Island), bottom 480 px caption stack, right 140 px buttons, left 60 px;
  TikTok's own ad file: 240 top / 660 bottom / 120 sides at 1080x1920.
  https://www.revid.ai/tiktok-safe-zone
- P11 scale ladder — the codes themselves (CU head-to-shoulders, MS waist-up, FS
  head-to-toe) are standard textbook content, corroborated by multiple open
  textbooks. https://openbooks.fitchburgstate.edu/preproduction/chapter/the-shot-list/
- P14A BPM buckets — practitioner consensus only: 90–110 conversational /
  explainer, 120–135 energetic. No effect study behind the ranges; they are
  conventions. https://domer.io/blog/background-music-short-videos-guide

## Corrections — where the framework's claim does not survive its own source
1. P13B OVERSTATES the subtitle finding. Li 2026: after controlling for character
   count, ONLY the longer total fixation time survived. Extra revisits and slower
   first fixation came from the extra text; the skipping gap shrank to a
   non-significant trend. The framework claims "this effect survives statistical
   control for character count" for the whole bundle — false for revisits and
   skipping. Worse, a 2021 eye-tracking study (32 Iranian viewers, same-length
   subtitles, feature film) found the OPPOSITE: one-line subtitles got MORE
   attention than two-line. And Li's corpus is one 73-second English comedy with
   Chinese subtitles, native-Chinese viewers aged mostly 18–24 who needed the
   subtitles to follow the English. P13's line-count coding must carry: effect =
   dwell time only, confounded by text amount, contradicted at equal length,
   single-clip scope.
2. P29 gets the title-sentiment direction WRONG and the colourfulness claim is
   contradicted. The Lingnan paper: POSITIVE titles gain views; negative title
   sentiment does not help. The framework says "negative sentiment in titles and
   thumbnails are linked to more views" — half wrong. And an ASONAM 2024 study
   ("Beyond the Click") found colourfulness, brightness and image quality do NOT
   significantly influence engagement. P29's colourfulness/complexity metrics are
   therefore descriptive, not predictive; the recipe must not promise a CTR effect
   from them.
3. P13C UNDERSTATES the safe zone and omits the biggest band. The framework gives
   top 180–220 px and sides 80–100 px. Measured reality: right rail 140 px
   (180 px cross-platform worst case), and the BOTTOM 480 px caption stack — a
   quarter of the frame, the largest blind spot — is not mentioned at all. P13's
   safe-zone flag must code all four edges plus the bottom stack, per surface
   (feed / profile grid / search / share sheet), against the 1080x1920 bands above.
4. P12B's fluency prediction conflates two fluencies. Lee & Labroo (2004): it is
   CONCEPTUAL fluency that drives attitudes; perceptual fluency alone does not.
   Carmi & Itti (2005): jump-cuts update attention-guiding representations within
   <250 ms and perceptual continuity is unperturbed. The framework's "seamless
   jump cuts heighten perceptual and conceptual fluency" merges them into one
   predicted effect the sources do not support. Reframe: jump cuts → attentional
   synchrony (2025 JAMS study: scene cuts boost synchrony, visual complexity has
   a delayed negative effect), not fluency → liking. The marketing-trends-congress
   paper cited for the fluency claim did not surface — see unresolved.
5. P15A omits the DIRECTION of its own study. Wang et al. 2024 finds AI voiceover
   UNDERPERFORMS human voiceover on engagement in short video ads (higher
   cognitive load, lower purchase intention). The framework lists TTS virtues
   (consistency, accuracy, multilingual reach) without the cost. The causal layer
   must state it: synthetic voice trades warmth for consistency AND measurably
   costs engagement in ads — and the penalty attenuates when subtitles are
   present, which matters for our corpus because most boarded posts carry
   burned-in text.
6. P27's cultural tags rest on shifting ground. The UniSZA finding is a
   single-brand (Haidilao) case study; the companion De Gruyter study (Yang Yang
   2022, Chinese vs US users) found Chinese participants scoring HIGHER on
   individualism and LOWER on power distance than US participants — contradicting
   Hofstede's original national scores. P27 tags (high/low context,
   individualist/collectivist) are hypotheses about a format, not stable facts
   about its audience. The cultural signature must carry the scope label and the
   contradiction, and no recipe may claim validation in a cultural context from
   these two papers alone.
7. P18's "72-hour horizon" is ANZ, not global. The three-day median lifespan is
   the Australia/New Zealand figure (55.9% gone within a work week); globally the
   study says "nearly half within five days, 27% beyond two weeks." Socialinsider
   (6M posts, 72K accounts, Jan–Aug 2025) adds: videos collect their biggest surge
   in days 1–5 (~9.4K views), then a 20–30 day tail. P18's half-life field must
   record region + the surge/tail shape, not a single 72-hour number.
8. P28's remix coding must distinguish platform duet from downloaded reaction.
   Virlo's scan (3.5M TikToks, Sep–Nov 2026): 488 carried the duet flag, ~1 in
   7,200. Gartner's reaction videos are NOT duets — he reacts to downloaded Zack
   animations, not via the duet feature. The framework's remix class needs a
   "reaction-harvest (re-upload)" value distinct from duet/stitch, or Gartner will
   be miscoded.
9. P11's ratio table is unverifiable. The "frame-to-face-ratio table (ECU 1.4, CU
   5.57, MS 43.87)" surfaced nowhere — no source, no method, no definition of the
   ratio's denominator. The scale codes themselves are fine (standard); the numbers
   must not ship as a table until a source is produced. P11's scale-weighted ASL
   therefore rests on the anatomical cut-lines + measured subject-height ratio
   (the V4-5 proposal), not on the ratio table.

## Unresolved — searched, not found as stated (do not cite until resolved)
- P12A J-STAGE experiment ("impactful transitions disrupt prior scene retention
  and slow temporal attention shifts"): searches returned change-blindness work
  (Rensink et al.), not a J-STAGE transition-impressions experiment. The MPI and
  UPF findings above do NOT cover this claim. Unresolved.
- P12A Korean HCI study (immediate vs gradual UX transitions, time perception):
  not located. Unresolved.
- P13A WdKA page itself (ps.wdka.nl): the claims (1–5 words, high contrast,
  emphasis by size/colour/motion) are corroborated by practitioner guides, but
  the cited WdKA page was not reached. Cite as practitioner consensus, not as
  the WdKA source, until the page is produced.
- P11A UvA thesis (scripties.uba.uva.nl): not located as a document; the
  operational definitions are standard textbook content. The thesis citation
  itself is unverified.
- P11C vertical-axis study (inlibrary.uz): tilt-up = status elevation,
  tilt-down = distancing, camera movement as space-expander — not located.
  Unresolved; the vertical-axis position code is a proposal, not a sourced rule.
- P14B "waiting for the sound" (36kr / ResearchGate TikTok marketing research):
  not located. The GloRilla "Wanna Be" bassline claim is likewise unverified.
  Unresolved.
- P15C HUJI "algorithmic ventriloquism" paper (cris.huji.ac.il / cqvip.com):
  not located in this pass. Unresolved.
- P19 arXiv EU-law AI-labelling study (most provenance signals stripped except
  OpenAI/Google tools; TikTok only consistent embedder): not located. Unresolved.
  Note the counterweight found instead: most platforms STRIP C2PA metadata on
  upload even while using it to label — which already supports V4-12's rule that
  a missing manifest on a downloaded file is not evidence of anything.
- P20 ACM paper ("Caption It in an Accessible Way That Is Also Enjoyable,"
  dl.acm.org): not located in this pass. The Kozuh 2025 paper above covers the
  same ground; the ACM citation is unverified.
- P21 platform spec table (influencermarketinghub / multilogin / pypi): the
  specific numbers (TikTok max 10 min, sweet spot 15–60 s; Reels max 3 min,
  15–90 s; Shorts max 3 min, under 60 s) were not verified against a primary
  source in this pass. Treat as practitioner table until checked.
- P22 twelve-user interview study (four visual trigger categories): not located.
  What exists instead: iMotions eye-tracking (16 participants, three attention
  modes — stable / segmented / fragmented) and a large-scale arXiv multimodal
  study (162,965 TikToks: facial expressions outperform textual sentiment in
  predicting viewership). The four-category taxonomy is unresolved; hook coding
  stays interpretive with a codebook + reliability statement (per V4-8).
- P22 TikTok Shop eye-tracking/EEG study (Total Fixation Duration, Frontal Alpha
  Asymmetry, Cognitive Load indices): not located. Unresolved.
- P23 FIRST Scientific Reports study ("denser information flow … lower extraneous
  load … yet accelerated viewing correlates with greater input beyond working
  memory"): the paper located (Liu et al. 2026) matches the SECOND description
  (dual-pathway, 3,000 students). The first description may be the same paper
  split in two, or a second paper — unresolved as a separate citation.
- P26 TikTok Comment Insights tool (six modules, sentiment −100 to 100):
  not verified against a TikTok source in this pass. Unresolved.
- P27 Indonesian glocalisation study (75 viral videos, 15 interviews), 200-video
  Douyin/Kuaishou vs TikTok/Reels micro-film comparison, Indian vloggers study:
  not located in this pass. Unresolved.
- P29 Hanyang thesis (five visual factors vs CTR), AI-thumbnail CTR study
  (Garuda), Portuguese concreteness study (202.175.79.228): not located.
  Unresolved. P29's cover metrics ship as descriptive only (see correction 2).
- P17 "300% view-through" (skillhub.360.com) and "3-second loop, completion
  above 80%, share-through nearly doubled" (podscan.fm): practitioner/podcast
  claims, not studies. The Emplifi numbers above are the only verified loop
  figures — and they are Facebook Reels, BRAND pages, micro-length only. The
  predicted replay multiplier stays n/d (nothing local calibrates it), and P17
  must not cite 300% as a finding.
- P14A "production pipeline reference card" (raw.githubusercontent.com, bare):
  unresolvable as cited. The BPM buckets are practitioner consensus (see above).

## Dimensions needing more careful integration
1. CITATION HYGIENE IS NOW A BLOCKER, NOT A NICETY. 82 of 82 framework
   citations are bare domains. Every ledger block that cites a framework source
   must carry the resolved full URL from this audit (or from a later resolution),
   and no new claim may enter a board signature citing a bare domain. A
   "citation completeness" check belongs in the final audit: every cited source
   must resolve to a retrievable document.
2. EFFECT DIRECTION, NOT JUST EFFECT EXISTENCE. Three framework claims had the
   direction wrong or missing (P29 titles, P15A voiceover, P13B subtitles). The
   predicted-effect layer must record direction + scope + the study's own
   population, and any effect whose direction was not checked first-hand ships
   as n/d with the reason stated.
3. SCOPE LABELS ARE PART OF THE CODE. The verified studies are narrow: one
   Haidilao brand (P27), Indonesian skincare (P26), Chinese university students
   watching educational video (P23), one 73-second comedy with Chinese subtitles
   (P13B), Facebook brand Reels ≤7 s (P17), Estonian brand accounts (V4). The
   causal layer already carries corpus scope (audit #8); extend it: every
   predicted effect carries its source population next to the prediction.
4. CONTRADICTIONS ARE DATA. P13B (two-line wins on dwell, loses at equal length),
   P27 (Hofstede scores reversed in 2022 data), P29 (colourfulness: no effect in
   ASONAM 2024 vs claimed effect), P12B (conceptual, not perceptual, fluency).
   Where sources disagree, the signature records the disagreement — it does not
   pick the friendlier one.
5. PLATFORM-SPECIFICITY OF EVERY NUMBER. Emplifi is Facebook brand Reels;
   Publicis is TikTok trends; the thumbnail paper is YouTube covers; the subtitle
   study is a TikTok comedy. P30's platform signature must gate every other
   signature: a number measured on one platform does not travel to another
   without a comparability note.
6. THE BOTTOM OF THE FRAME IS THE BIGGEST UNCODED BAND. P13C's safe-zone
   coding missed the 480 px caption stack. The vertical-axis position code
   (P11C) and the text-geometry coding (P13) share one instrument: a per-frame
   safe-zone overlay map (top / bottom / right / left bands, per surface). Build
   it once, use it in both.
7. REMIX TAXONOMY NEEDS THE RE-UPLOAD CASE. The board's central example
   (Gartner reacting to Zack) is neither duet nor stitch. Add "reaction-harvest
   (re-upload)" as a first-class remix value before P28 coding runs, or the
   coding will misclassify the format the board exists to document.
8. THE LOOP LITERATURE DOES NOT SUPPORT A REPLAY MULTIPLIER. The only verified
   loop figures are relative lifts on ≤7 s brand Reels. No source calibrates a
   1x/2x/3x+ multiplier for our 25–90 s health posts. The multiplier stays n/d;
   the loop signature reports SSIM/ΔE + length + type only.

## Ledger amendments to apply (for the next programme run)
- R1 (new, before P13): replace every bare-domain framework citation in the
  ledger/standard with the resolved full URLs in this audit; add a citation-
  completeness check to the final audit. No signature ships citing a bare domain.
- P11: strike the frame-to-face-ratio table (1.4 / 5.57 / 43.87) until sourced;
  scale-weighted ASL rests on anatomical cut-lines + measured subject-height
  ratio. P11C vertical-axis code stays a proposal (source unresolved).
- P12B: reframe the jump-cut predicted effect as attentional synchrony, not
  fluency→liking; J-STAGE + Korean HCI claims stay unresolved, do not cite.
- P13: recode safe-zone flags on all four edges + bottom 480 px stack, per
  surface; line-count effect = dwell time only, with the equal-length
  contradiction recorded; WdKA page unresolved — cite practitioner consensus.
- P13B/P29/P15A: apply corrections 1, 2, 5 to the predicted-effect layer;
  P29 cover metrics are descriptive only.
- P17: replay multiplier stays n/d; do not cite 300% or the 80% podcast claim.
- P18: half-life field records region (ANZ 3-day median vs global 5-day /
  27%-beyond-two-weeks) + surge/tail shape.
- P19: use C2PA 2.4 AI-disclosure assertion; note Nov 2026 public checker.
- P22: four-category hook taxonomy stays unresolved; hook coding stays
  interpretive with codebook + reliability (V4-8). TikTok Shop EEG study
  unresolved.
- P26: sentiment coding carries the Indonesian-skincare scope + the weak
  r = 0.2283; neutral dominance (72.5%) is the base rate, not a finding about
  our posts.
- P27: cultural tags carry scope labels + the 2022 Hofstede-contradiction note.
- P28: add "reaction-harvest (re-upload)" remix value before coding; Gartner is
  its exemplar.
- P30 s.17 (outcome signature): every predicted effect carries its source
  population next to the prediction; contradictions recorded, not resolved by
  picking a side.

## Method note
Searches were run per claim-description (24 searches across P11–P30), and the
operative text was read from the search results' full pages. No bare-domain URL
was treated as read. Where a search returned a secondary summary rather than the
primary document (Li 2026 subtitles; Chartmetric via ttsvibes), that is stated
above. Nothing in this audit invents a URL: every full URL recorded here was
returned verbatim by the search tool.
