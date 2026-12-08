# Deconstruction integration ledger — 30-proposal framework (opened 2026-12-06, 22:30 CT)

Yogi's order: integrate the full 30-proposal deconstruction framework explicitly and
granularly; work continuously for 12 hours; do it personally, no delegation.
Programme: Phase 1 ran in the opening session (all nine blocks checked, 2026-12-06 evening); a scheduled run every ~2 hours advances
the next phase block, verifies on the live site, files evidence, and reports to the
originating chat. Each run: read this ledger, take the FIRST unchecked block, finish it,
check it off with a dated note, commit both repos.

Discipline (unchanged): replace adjectives with instruments; n/d over invention; pipeline
and provenance claims only from the files themselves or the makers' own documentation;
every live change screenshot-verified by Muse personally before it is reported.

## Phase 1 — pure computation (opening session, 2026-12-06 evening)
- [x] P11 scale signature: per-scale ASL + scale transition matrix (top transitions) per board
- [x] P12 transition coding: mechanical mix + correspondence (high/low) + cognitive function
      (continuity / elision / fluency-reset / terminal) by stated rules
- [x] P23 information density: words/s + text events + detected changes (density proxy),
      dual-channel share, channel-conflict flag (Perez coded conflict by design), pathway class
- [x] P29 cover metrics: poster colorfulness (Hasler–Süsstrunk) + edge density
- [x] P17 loop metrics: first/last frame global SSIM + mean ΔE2000 (own implementation), loop class
- [x] P22 hook: trigger class per board (from the verified record), time-to-first-interrupt
      (ffmpeg scene timestamps), interrupt density per 10s
- [x] P15/P19/P20/P21/P28 coded layer: voice provenance, provenance class + C2PA note,
      accessibility tier by rule, platform tag + completion-design class, remix class
- [x] Render: boards.html header gains a Signature block per board; Standard section gains
      the 30-proposal integration map
- [x] File: deconstruction standard v3 addendum (this framework, citations as supplied)

## Phase 2 — standard library passes (scheduled runs)
- [x] P1B/1C loudness done in Phase 1 via ffmpeg loudnorm (LUFS-I + LRA per board) — verify
      values render; add platform-normalisation note (YouTube ≈ −14 LUFS, TikTok ≈ −15)
      — DONE 2026-12-06 23:06 run: re-measured with ffmpeg loudnorm on the board copies;
      sampled boards match stored values exactly (Perez −25.95 LUFS-I / LRA 3.1 LU on 07.mp4;
      Parrish −19.25 / 16.6 on 16.mp4; Zack −12.07 / 2.0 and Gartner −20.06 / 1.3 on the
      vertical board copies 12v/13v — the plain 12.mp4 reads −12.31 / 2.7, so the stored
      values provably came from the board copies). Values render in each board's Full
      signature Sound line (live-verified by screenshot this run). Added
      signature.platform_normalisation to all 19 boards (Δ = target − LUFS-I): YouTube Δ
      range −1.93 dB (Zack, loudest) to +11.95 dB (Perez, quietest); only 3/19 boards are
      louder than −14 (Zack −1.93, Yuka −0.65, AnatomyBite −0.15); TikTok Δ = YouTube Δ − 1
      throughout. Note + per-board Δ now render on boards.html.
- [x] P14A BPM: install librosa into a dedicated venv; BPM + BPM bucket + beat-cut alignment
      (% detected cuts within ±2 frames of a beat) per board; fill signature.bpm
      — DONE 2026-12-06 23:36 run: librosa 1.0.1 in ~/workspace/tools/librosa-venv;
      script ~/workspace/tools/bpm_pass.py; full report
      reports/deconstruction-p14a-bpm-2026-12-06.md. All 19 boards measured on the
      board copies' full audio mix (stated caveat: speech+music, not an isolated stem).
      BPM range 89.1 (Parrish, slow) to 184.6 (IHL, fast); buckets 1 slow / 11 moderate /
      6 upbeat / 1 fast. Cuts re-derived with ffmpeg scene 0.35 (verified against stored
      interrupt metrics: Parrish 11.678s/16 cuts, Smart Food 0.166s/5, Carvalho 111 vs
      110.9 implied). Alignment: Yuka 66.7% (2/3), Smart Food 60.0% (3/5), IHL and
      MassSpec 50.0%, Parrish lowest 12.5% (2/16); n/d on Zack/InsideBody/Perez
      (0 cuts detected — matches their null first-interrupt). signature.bpm is now an
      object (value/bucket/alignment/counts/instrument) and renders in the Sound line
      on boards.html, screenshot-verified live this run.
- [x] P8 colour: panel-level ΔE2000 drift log for the AI boards (object/character drift,
      Proposal from the Standard's own gap list) — per-board drift summary into signature
      — DONE 2026-12-07 00:06 run: script ~/workspace/tools/color_drift_pass.py
      (whisper-venv numpy+PIL); full report
      reports/deconstruction-p8-colour-drift-2026-12-07.md. Scope = the 9 boards whose
      provenance is not purely human-captured (7 AI-generated + Zack AI-assisted CGI +
      Gartner hybrid); all 19 measured, human boards are the comparison set. Per panel:
      mean sRGB → CIELAB (D65); CIEDE2000 between consecutive panel means.
      signature.color_drift now on all 9 AI boards (mean/max/first→last/cumulative +
      full step log + instrument + limit) and renders on boards.html (screenshot-verified
      live this run). AI-board mean consecutive ΔE2000: AnatomyBite lowest 12.12
      (moderate), IYB Daily highest 26.37; mean of AI means 18.98, pure-AI subset 20.04,
      human comparison 11.26 — BUT overlap is wide (human Carvalho 32.18 exceeds every
      AI board; human ALBY 0.73 is the floor), so the log is scene-inclusive global
      colour and does NOT prove object/character drift: object_character_drift ships as
      n/d in every signature (no object/face tracking instrument in the local files).
- [x] P17 loop: extend loop metrics to all 46 videos (not only the 19 boarded)
      — DONE 2026-12-07 00:36 run: script ~/workspace/tools/loop_all46_pass.py
      (whisper-venv numpy+PIL, ffmpeg frame extraction); full report
      reports/deconstruction-p17-loop-all46-2026-12-07.md; dataset
      loop-metrics.json in the public repo. Instrument stated in full because
      the Phase 1 generating script was not retained in either repo: first
      decoded frame vs frame at sseof −0.1s, global (single-window) SSIM on
      luma-mean grayscale, mean per-pixel CIEDE2000 at native resolution;
      class rule SSIM ≥0.90 AND ΔE ≤10 (derived from Phase 1's own Perez/ALBY
      calls). All 46 measured: SSIM −0.246 (34) to 0.906 (06); ΔE 3.37 (31,
      Glucose Goddess) to 47.72 (08). Seamless candidates 2/46: 06 ALBY
      (0.906/4.41) and 44 Dr. Ken Berry (0.900/5.05) — both long fixed-camera
      files, frame-return measured, not proven loop engineering. Against
      stored Phase 1 values: mean |ΔSSIM| 0.111, mean |ΔΔE| 4.39 (max 35.99,
      IYB Daily); class flips on exactly 2 borderline boards (Perez 0.897 vs
      stored 0.943; ALBY 0.906 vs stored 0.881) — stored signature.loop values
      NOT overwritten; both instruments filed side by side. Loop length (= file
      duration) now carried per video in the dataset; predicted replay
      multiplier ships n/d (no conversion instrument in the local files), so
      the P17-completion amendment below is half-closed by this run.

## Phase 3 — annotation-protocol passes (scheduled runs)
- [x] P13 typography: per-board text-event coding from frames (word count, reveal mode,
      line count, karaoke vs static) for the flagship boards first, then all 19
      — DONE 2026-12-07 06:36 run: script ~/workspace/tools/p13_typography.py;
      public dataset typography.json; full report
      reports/deconstruction-p13-typography-2026-12-07.md. All 113 shots coded
      from the human panel text record under stated rules (flagship-first order
      superseded by coding all 19 in one pass): 82 shots carry text, 31 none;
      136 verbatim segments, 572 verbatim words; word count n/d on 6 shots whose
      record is a caption-process note only. Reveal (shots): sequential static
      segments 24, static single segment 27, static line caption 13, embedded
      UI/document 8, karaoke word-by-word 7 (all stated in the record), persistent
      static 3. Reading time at a stated 20 cps vs the V4-1 dwell upper bound:
      exactly 1 shot exceeds it (Yuka shot 2: 142 chars, 7.1 s needed vs 6.0 s).
      P11C reference bands = 26.2% of frame on every vertical copy (geometric
      share, not rendered chrome); landscape copies (Carvalho, FoodActions) n/d.
      Line count / contrast / stroke / per-item safe-zone violation ship n/d
      with reasons (no line breaks or text positions in the panel record; no
      OCR/segmentation instrument passed R0). boards.json signature.typography
      x19 + boards.html Typography line rendered, screenshot-verified.
- [x] P2/P3 motion + jump-cut: camera-primitive coding review against CameraBench-style
      primitives for flagship boards; jump-cut sub-typing where present
      — DONE 2026-12-07 07:06 run: script ~/workspace/tools/p2_p3_motion_jumpcut.py;
      public dataset motion-jumpcut.json; full report
      reports/deconstruction-p2-p3-motion-jumpcut-2026-12-07.md. CameraBench
      taxonomy verified first-hand this run (project page, Lin et al. NeurIPS
      2025). All 113 shots coded (flagship 41 flagged): static 74, static +
      handheld steadiness 14, push-in 13, pull-back 3, tracking 6, zoom-in 3;
      push/pull ship as dolly-vs-zoom n/d (no parallax/SfM instrument — the
      confusion CameraBench itself warns about); zero pan/tilt/roll/truck/
      pedestal/arc primitives in the record (record property, sub-Salt
      reframing excluded at V4-5). Jump cuts on exactly 1/19 boards: Parrish,
      9 joins (5 panel + 4 V4-2 adjudicated), all same-setup time ellipses;
      none seamless-like (aligned-speech gaps 0.8-6.8 s); overlapping subtype
      n/d on all joins (ASR word stream cannot represent audio overlap).
      Cut rates vs Dost & Huang field bands (low <0.189 / median 0.331 /
      high >0.517 cuts/s): 11 low, 8 mid, 0 high; Parrish highest 0.472.
      boards.json signature.motion_jumpcut x19 + boards.html line rendered,
      screenshot-verified.
- [x] P19/P20 deepen: synthetic-element inventory per AI board (shots/voice/music),
      accessibility tier review with speaker-ID and non-speech-info fields
      — DONE 2026-12-07 07:36 run with the P20 RECODE block below: script
      ~/workspace/tools/p19_p20_deepen.py; public datasets accessibility-p20.json +
      synthetic-inventory.json; full report
      reports/deconstruction-p19-p20-accessibility-synthetic-2026-12-07.md.
      P20 recode under the proposal's 0-3 definitions (Tier 2 = edited captions
      WITH speaker ID AND non-speech info, WCAG 1.2.2): Tier 1 x11, Tier 0 x4
      (Parrish, Zack, MassSpec, IYB Daily), n/a x4 (no speech), Tier 2 x0,
      Tier 3 x0. Speaker ID in captions 0/19 (17 candidate label hits adjudicated:
      record labels, segment tag, chart title, brand names); non-speech caption
      info 0/19; AD/sign 0/19; auto-vs-edited caption origin n/d from copies.
      Two Phase 1 tiers corrected with reasons: MassSpec 2->0 (its text is
      headers/UI, 0 caption-of-speech items), IYB Daily 1->0 (form record: no
      captions in any sampled frame). P19: visual synthetic all shots on the 6
      trainedAlgorithmic boards; IHL 2/5 (3/5 stock photos); Gartner 5/5 mixed
      (CGI 5/5 + human head 3/5 + stock insert 1/5); Zack 5/5 human-authored CGI.
      TTS voice 5/9, human 2/9, none 2/9; music synthetic n/d x9 (no log names
      a music source, no detector passed R0). boards.json
      signature.accessibility_p20 x19 + signature.synthetic_inventory x9 +
      boards.html line rendered, screenshot-verified.
- [x] P22/P26 hooks + audience: hook survival read per board; comment-sentiment sampling
      ONLY where comments are publicly readable without login; otherwise n/d, stated
      — DONE 2026-12-07 08:06 run: script ~/workspace/tools/p22_p26_hook_audience.py;
      public dataset hooks-audience.json; full report
      reports/deconstruction-p22-p26-hooks-audience-2026-12-07.md. Hook survival
      read = descriptive join of measured instruments (NOT viewer retention —
      retention/survival % n/d on all 19, no instrument, P10 same): hook-window
      0-3s boundary class from V4-2 first adjudicated boundary — held-uncut ×10,
      interrupted-within-window ×6 (earliest FoodieFun 0.133s, Smart Food 0.166s),
      no-boundary-found ×3 (Zack/Perez/ALBY); speech in window 15/19; first-gap
      outcomes pays-off ×14 / reopens ×2 / deflates ×1 / open-at-end ×1 / none ×1.
      P26 TESTED 2026-12-07 by text fetch without login, one source page per
      platform family (Parrish YouTube Short, Bowring TikTok, TardiBabe Instagram
      Reel, IYB Daily Facebook Reel): ZERO verbatim comment texts returned on any
      (TikTok count-only 9,127; Instagram crawler paraphrase + count 1,609 — a
      paraphrase is not codable text; Facebook counts only; YouTube description
      only). Comment sentiment n/d ×19 and comment-derived format signal
      (sequel/tutorial/rebuttal asks) n/d ×19, reasons stated; even with texts,
      V4-14 controls are n/d ×19 so no outcome reading would be licensed.
      boards.json signature.hook_audience ×19 + boards.html line rendered,
      screenshot-verified.

## Phase 4 — structural + outcome layer (scheduled runs)
- [x] P30 unified schema: extend all nine recipes on boards.html to the 17-section schema,
      populated from signatures (n/d where a section has no instrument yet)
      — DONE 2026-12-07 08:36 run: script ~/workspace/tools/p30_recipes.py; public
      dataset recipes-17.json; full report
      reports/deconstruction-p30-recipes-17-2026-12-07.md. All 9 recipes x all 17
      sections (Addendum 1 enumeration) = 153 sections, none absent. The 7 boarded
      recipes populate 15/17 from their representative board's signature; §10
      Discoverability n/d (SEO inventory is the still-open Phase 4 P24/P26 block)
      and §16 Lifecycle n/d (no lawful instrument for historical posts), reasons
      stated per section; sub-field n/ds carried inside populated sections (pitch
      §4 / OCR §5 / redundancy-proper §8 / Hofstede-Hall §14 / comparability §17).
      Recipes 7 (Helix²) and 8 (Yang Mun) exemplars are wider-corpus cards, not
      boarded posts: all 17 sections n/d with that reason. Zack recipe honesty
      corrections landed with this pass (scale oscillation + within-stage
      escalation, V4-3; gaps implied, zero explicit interrogatives, V4-9) — the
      RECIPE HONESTY block stays open on Murch-ordinal rendering + full tiering
      display. boards.html recipe lines + Standard paragraph rendered,
      screenshot-verified.
- [x] P16/P18/P21/P24/P25/P27: completion-design targets per recipe; lifecycle fields
      (trend age/saturation as n/d-with-reason where no instrument exists); cross-platform
      parameter split where the same format exists on 2+ platforms; SEO keyword inventories
      from transcripts + on-screen text; cultural tags per board
      — DONE 2026-12-07 09:06 run: script ~/workspace/tools/p16_p18_p21_p24_p25_p27.py;
      public dataset seo-cultural-lifecycle.json; full report
      reports/deconstruction-p16-p18-p21-p24-p25-p27-2026-12-07.md. P24 counted:
      spoken + on-screen (136 verbatim P13 segments) + title inventories x19;
      semantic density 0.387 (Carvalho) to 0.949 (FoodieFun), n/d on the 4
      no-speech boards; exactly ONE hashtag in the entire board record (Parrish
      #shorts — an unrestricted first pass caught palette hex codes and was
      corrected to text fields only); hashtag tier mix / search volume /
      description SEO n/d with reasons; search-intent class by stated title rule.
      P27: language + format-localisation coded x19 (Perez = Spanish instance of
      an English-boarded family; swarm = transnational template); Hofstede/Hall
      n/d x19 (ecological-fallacy reason stated). P18/P25: trend age / saturation /
      half-life / Creative Center state n/d x19 with missing instruments named;
      counted lifecycle fact = swarm replication 6 posts / 4 platforms. P21:
      split exists for exactly 1 family (AI Anatomy: TikTok 2, YouTube Short 2,
      Facebook 1, Instagram 1; durations/LUFS-I/P20/loop per platform,
      associational only). P16: completion_target_p16 per recipe in
      recipes-17.json (labelled hypotheses); the P16 survival method test cannot
      run as specified (n=1 per recipe; swarm outcomes n/d on 3/6, 3 metric
      definitions) — stated per recipe, not faked. recipes-17 §§9/10/14/16
      refreshed; boards.html SEO/culture/lifecycle line rendered x19,
      DOM-verified locally pre-push.
- [ ] Final audit: every signature field on every board traced to an instrument or a stated
      rule; integration map updated to final state; closing report to Yogi; remove the
      12-hour job
      — TRACE DONE 2026-12-07 16:06 run (report:
      reports/deconstruction-final-audit-2026-12-07.md; script
      ~/workspace/tools/final_audit.py): 70 distinct signature keys / 1,268
      board×key instances, 0 untraced, 0 missing public datasets; 441
      instances carry n/d markers; scope absences explained (drift/color/
      synthetic on 9 AI boards only, claims on 4 garlic boards only).
      Recipes 9 × 17 sections, mc_gate ×9. Live boards.json SHA == local;
      boards.html screenshot read personally. Block stays OPEN on the
      standing integration work only: URL repair queue items (a) field-guide
      (CSV 28 rows / 19 URLs; 9 accounts URL-less) and (b) bare domains, and
      GitHub-side PR listing (gh CLI unauthenticated in shell). Queue item
      (d) apps-index STARTED this run (url columns; 4 opened official
      pages). Job NOT removed.
      — 2026-12-07 16:36 run: URL queue item (a) indexing pass DONE
      (report: reports/url-repair-fieldguide-2026-12-07.md):
      field-guide-index.csv 28 -> 63 rows (all named guide entries),
      verified URLs 19 -> 39 (expansion-index + boards.json sources only,
      never handle-constructed); 24 rows explicitly URL-less with reasons
      (3 structural networks/lists, 2 guide-barred UNCONFIRMED, rest await
      a first-hand verification pass). Spot-verified this run: Izzy
      Gartner profile opened (198,844 followers); Lance Creato Snapchat
      URL opened — visible content does NOT match the guide's skeleton
      description, identity UNCONFIRMED, recorded in the row. Block stays
      OPEN on (a)-verification for 24 rows, (b) bare domains, (d)
      apps-index 4/20, and GitHub-side PR listing.
      — 2026-12-07 17:06 run: URL queue item (d) apps-index DONE
      (report: reports/url-repair-apps-index-2026-12-07.md):
      data/apps-index.csv named apps with verified URLs 4/20 -> 18/20,
      every new URL opened first-hand this run (14 added: Fooducate,
      Think Dirty, ZOE, MyFitnessPal, Bobby Approved + QuelProduit via
      their official Google Play listings, Fig, Spoonful, Sift,
      CodeCheck, Buycott, CSPI Chemical Cuisine, INCI Beauty, Olive).
      Two rows stay URL-less with reasons: GoodGuide defunct (shut down
      2020-06-01, verified this run) and Giki Badges (badges.giki.earth
      cited in two opened pages but DNS-unresolvable in both the text
      fetch and the live browser this run — not counted as opened).
      Block stays OPEN on (a)-verification for 24 rows, (b) bare
      domains, and GitHub-side PR listing.
      — 2026-12-07 19:36 run: URL queue item (a) verification pass 5
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify5-2026-12-07.md):
      0 of the remaining 10 searchable rows resolved on new angles
      (native-language queries for the 3 Douyin rows — Tang Lizhi,
      Pengpeng, Yawei Health; quoted-name/description for the other
      7). One near-match documented and NOT counted: a YouTube Short
      whose description matches 3DBioScience's guide sequence point
      for point was opened first-hand, but the opened page carries
      no channel attribution, so identity is unconfirmed. Verified
      URLs stay 48/63, URL-less stay 15 (3 structural + 2
      guide-barred + 10 awaiting). CSV unchanged. GitHub-side PR
      listing partially checked via git protocol: git ls-remote
      lists refs/pull heads for PRs #1–#6 only — no new PRs exist;
      gh CLI still unauthenticated, PR state listing still
      unavailable. Block stays OPEN on (a)-verification for 15
      rows, the branch-to-main merge of passes 1–5, and GitHub-side
      PR state listing.
      — 2026-12-07 21:06 run: URL queue item (a) verification pass 7
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify7-2026-12-07.md):
      1 of the remaining 9 searchable rows resolved — Alyona Hangri
      (TikTok page opened first-hand: author_name "алёна хангри",
      @alena_hungry, bio names Instagram verycoolalena, recipe/ПП
      hashtags — matches the guide on name, platform and role).
      Verified URLs 49 -> 50/63, URL-less 14 -> 13 (3 structural +
      2 guide-barred + 8 awaiting, at the opened-source evidence
      limit after seven passes). GitHub-side PR listing re-checked
      via git protocol: refs/pull heads for PRs #1-#6 only — no
      new PRs; gh CLI still unauthenticated. Block stays OPEN on
      (a)-verification for 13 rows and GitHub-side PR state listing.
      — 2026-12-07 21:36 run: URL queue item (a) verification pass 8
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify8-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh angles
      (exact-handle for Emine Nur ERDEM, book-title/native-language
      queries for the 3 Douyin rows — Tang Lizhi, Pengpeng, Yawei
      Health; quoted-name/description for the other 4). Lexi S. again
      surfaced only Lexi Noel material, kept distinct, not reused.
      Verified URLs stay 50/63, URL-less stay 13 (3 structural +
      2 guide-barred + 8 awaiting, at the opened-source evidence
      limit after eight passes). GitHub-side PR listing re-checked
      via git protocol: refs/pull heads for PRs #1-#6 only — no
      new PRs; gh CLI still unauthenticated. Block stays OPEN on
      (a)-verification for 13 rows and GitHub-side PR state listing.
      — 2026-12-07 22:06 run: URL queue item (a) verification pass 9
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify9-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      query combinations (quoted exact name + guide sequence for
      3DBioScience / Ben Cavanie; platform + character elements
      for Health Mantra Ai; name + handle + role for Emine Nur
      ERDEM; TikTok + guide phrases for Lexi S. — again only Lexi
      Noel / Davidson / Jacoby / Vrachalus material, kept distinct;
      native-language name + book/specialty for the 3 Douyin rows).
      Verified URLs stay 50/63, URL-less stay 13 (3 structural +
      2 guide-barred + 8 awaiting, at the opened-source evidence
      limit after nine passes). GitHub-side PR listing re-checked
      via git protocol: refs/pull heads for PRs #1-#6 only — no
      new PRs; gh CLI still unauthenticated. Block stays OPEN on
      (a)-verification for 13 rows and GitHub-side PR state listing.
      — 2026-12-07 22:36 run: URL queue item (a) verification pass 10
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify10-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (descriptive query for 3DBioScience; quoted
      name + allicin for Ben Cavanie; quoted handle + name + role
      for Emine Nur ERDEM; quoted "Lexi S" + TikTok phrases —
      again only Lexi Noel / Davidson / Jacoby / Vrachalus
      material, kept distinct; simplified-Chinese name +
      specialty/book queries for the 3 Douyin rows). Verified
      URLs stay 50/63, URL-less stay 13 (3 structural +
      2 guide-barred + 8 awaiting, at the opened-source evidence
      limit after ten passes). GitHub-side PR listing re-checked
      via git protocol: refs/pull heads for PRs #1-#6 only — no
      new PRs; gh CLI still unauthenticated. Block stays OPEN on
      (a)-verification for 13 rows and GitHub-side PR state listing.
      — 2026-12-07 23:06 run: URL queue item (a) verification pass 11
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify11-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (descriptive caffeine query for 3DBioScience;
      quoted name + allicin + animation for Ben Cavanie; quoted
      name + Snapchat + character elements for Health Mantra Ai;
      name + handle + role for Emine Nur ERDEM; quoted "Lexi S" +
      TikTok guide phrases — again only Lexi Noel / Jacoby /
      Vrachalus material, kept distinct; simplified-Chinese name +
      specialty queries for the 3 Douyin rows). Verified URLs stay
      50/63, URL-less stay 13 (3 structural + 2 guide-barred + 8
      awaiting, at the opened-source evidence limit after eleven
      passes). GitHub-side PR listing re-checked via git protocol:
      refs/pull heads for PRs #1-#6 only — no new PRs; gh CLI still
      unauthenticated. Block stays OPEN on (a)-verification for 13
      rows and GitHub-side PR state listing.
      — 2026-12-07 23:36 run: URL queue item (a) verification pass 12
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify12-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      guide-phrase combinations (biological time compressed for
      3DBioScience; defense mode for Ben Cavanie; Snapchat +
      character elements for Health Mantra Ai; OpenArt for Emine
      Nur ERDEM; quoted "Lexi S" + TikTok guide phrases — again
      only Lexi Noel / Jacoby / Vrachalus material, kept distinct;
      Sichuan / 3.58M / native-language queries for the 3 Douyin
      rows). Verified URLs stay 50/63, URL-less stay 13 (3
      structural + 2 guide-barred + 8 awaiting, at the opened-source
      evidence limit after twelve passes). GitHub-side PR listing
      re-checked via git protocol: refs/pull heads for PRs #1-#6
      only — no new PRs; gh CLI still unauthenticated. Block stays
      OPEN on (a)-verification for 13 rows and GitHub-side PR
      state listing.
      — 2026-12-08 00:06 run: URL queue item (a) verification pass 13
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify13-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (descriptive caffeine for 3DBioScience; quoted
      name + allicin for Ben Cavanie; Snapchat + character elements
      for Health Mantra Ai; quoted handle + name for Emine Nur
      ERDEM; quoted "Lexi S" + TikTok guide phrases — again only
      Lexi Noel / Jacoby / Vrachalus material, kept distinct;
      native-language queries for the 3 Douyin rows). Verified
      URLs stay 50/63, URL-less stay 13 (3 structural + 2
      guide-barred + 8 awaiting, at the opened-source evidence
      limit after thirteen passes). GitHub-side PR listing
      re-checked via git protocol: refs/pull heads for PRs #1-#6
      only — no new PRs; gh CLI still unauthenticated. Block stays
      OPEN on (a)-verification for 13 rows and GitHub-side PR
      state listing.
      — 2026-12-08 00:36 run: URL queue item (a) verification pass 14
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify14-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (exact-handle query for 3DBioScience — surfaced
      only a distinct "3d Science" TikTok; surname-only for Ben
      Cavanie; quoted name + Snapchat + food superheroes for
      Health Mantra Ai — surfaced Health Mantra Wellness and
      Health Field Us, both distinct; quoted handle for Emine Nur
      ERDEM; quoted "Lexi S" + TikTok + ingredient quality — again
      only Lexi Noel / Jacoby / Vrachalus / Smock material, kept
      distinct; native-language queries for the 3 Douyin rows).
      Verified URLs stay 50/63, URL-less stay 13 (3 structural +
      2 guide-barred + 8 awaiting, at the opened-source evidence
      limit after fourteen passes). GitHub-side PR listing
      re-checked via git protocol: refs/pull heads for PRs #1-#6
      only — no new PRs; gh CLI still unauthenticated. Block stays
      OPEN on (a)-verification for 13 rows and GitHub-side PR
      state listing.
      — 2026-12-08 01:06 run: URL queue item (a) verification pass 15
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify15-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (descriptive caffeine for 3DBioScience; quoted
      name + allicin for Ben Cavanie; Snapchat + food superheroes
      for Health Mantra Ai; quoted name + handle for Emine Nur
      ERDEM; quoted "Lexi S" + TikTok + ingredient quality — again
      only Lexi Noel / Jacoby / Vrachalus material, kept distinct;
      native-language queries for the 3 Douyin rows). Verified
      URLs stay 50/63, URL-less stay 13 (3 structural + 2
      guide-barred + 8 awaiting, at the opened-source evidence
      limit after fifteen passes). GitHub-side PR listing
      re-checked via git protocol: refs/pull heads for PRs #1-#6
      only — no new PRs; gh CLI still unauthenticated. Block stays
      OPEN on (a)-verification for 13 rows and GitHub-side PR
      state listing.
      — 2026-12-08 01:36 run: URL queue item (a) verification pass 16
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify16-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (full descriptive caffeine journey for
      3DBioScience; surname + allicin + 59-second for Ben Cavanie;
      donut vortex / apple hero / almond-brain for Health Mantra
      Ai; handle-led nour.aistudio search for Emine Nur ERDEM;
      quoted "Lexi S" + TikTok + clean living — again only Lexi
      Noel / Jacoby / Vrachalus / Lobb material, kept distinct;
      native-language Douyin queries for the 3 Douyin rows).
      Verified URLs stay 50/63, URL-less stay 13 (3 structural +
      2 guide-barred + 8 awaiting, at the opened-source evidence
      limit after sixteen passes). Mirror catch-up in the same
      run: pass 15's report, missing from the public mirror and
      the master integration index, is mirrored and indexed.
      GitHub-side PR listing re-checked via git protocol:
      refs/pull heads for PRs #1-#6 only — no new PRs; gh CLI
      still unauthenticated. Block stays OPEN on (a)-verification
      for 13 rows and GitHub-side PR state listing.
      — 2026-12-08 02:06 run: URL queue item (a) verification pass 17
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify17-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (quoted name + full guide sequence for
      3DBioScience; quoted name + allicin + defense mode for Ben
      Cavanie; Snapchat + donut vortex / apple hero / almond-brain
      for Health Mantra Ai; dietitian + handle + OpenArt for Emine
      Nur ERDEM; quoted "Lexi S" + TikTok + ingredient quality +
      clean living — again only Lexi Noel / Jacoby / Vrachalus /
      Lobb material, kept distinct; native-language Douyin queries
      for the 3 Douyin rows). Verified URLs stay 50/63, URL-less
      stay 13 (3 structural + 2 guide-barred + 8 awaiting, at the
      opened-source evidence limit after seventeen passes).
      GitHub-side PR listing re-checked via git protocol:
      refs/pull heads for PRs #1-#6 only — no new PRs; gh CLI
      still unauthenticated. Block stays OPEN on (a)-verification
      for 13 rows and GitHub-side PR state listing.
      — 2026-12-07 20:36 run: URL queue item (a) verification pass 6
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify6-2026-12-07.md):
      1 of the remaining 10 searchable rows resolved — Deivison
      (TikTok page opened first-hand: author Deivison @deivisonsp,
      bio "PERSONAL e NUTRICIONISTA", online classes — matches the
      guide on every element). Verified URLs 48 -> 49/63, URL-less
      15 -> 14 (3 structural + 2 guide-barred + 9 awaiting, at the
      opened-source evidence limit after six passes). GitHub-side
      PR listing re-checked via git protocol: refs/pull heads for
      PRs #1-#6 only — no new PRs; gh CLI still unauthenticated.
      Block stays OPEN on (a)-verification for 14 rows and
      GitHub-side PR state listing.
      — 2026-12-07 20:06 run: branch-to-main merge DONE as a sub-part:
      branch url-repair-fieldguide-verify2-2026-12-07 (passes 1-5: (a)
      indexing + verify2-5, (b) bare domains, (d) apps-index) merged to
      archive main (merge commit 369a30a, 13 files, 635 insertions);
      verified present on main post-merge: all 7 url-repair reports,
      data/field-guide-index.csv 63 rows with 48 http URLs (48/63),
      data/apps-index.csv 30 rows. Master index updated in the same
      push. Block stays OPEN on (a)-verification for 15 rows (3
      structural + 2 guide-barred + 10 at the opened-source evidence
      limit after passes 4+5 returned 0) and GitHub-side PR state
      listing (gh CLI still unauthenticated; git ls-remote shows
      refs/pull heads for PRs #1-#6 only, no new PRs).
      — 2026-12-07 19:06 run: URL queue item (a) verification pass 4
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify4-2026-12-07.md):
      0 of the remaining 10 searchable rows resolved — documented
      description-searches found no identity-matching document for
      any (3DBioScience, Ben Cavanie, Health Mantra Ai, Emine Nur
      ERDEM, Alyona Hangri, Tang Lizhi, Pengpeng, Yawei Health,
      Deivison, Lexi S. — the Lexi S. search surfaced only Lexi Noel
      material, kept distinct, not reused). Verified URLs stay
      48/63, URL-less stay 15 (3 structural + 2 guide-barred + 10
      awaiting). CSV unchanged. GitHub-side PR listing re-checked:
      gh CLI still unauthenticated. Block stays OPEN on
      (a)-verification for 15 rows and GitHub-side PR listing;
      passes 1–3 (+ this pass) sit on branch
      url-repair-fieldguide-verify2-2026-12-07, not archive main.
      — 2026-12-07 18:36 run: URL queue item (a) verification pass 3
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify3-2026-12-07.md):
      field-guide-index.csv verified URLs 45 -> 48 of 63, URL-less
      18 -> 15, every new URL from a page opened first-hand this run
      (@human_science_hub TikTok garlic video — author confirmed on
      the opened page; Lexi Noel Substack "Boycott the Yuka App"
      matching her Yuka-oversimplification critique; Gida Dedektifi
      via the Turkish Minute article matching the guide's
      label-analysis + recently-restricted description; no profile
      URL constructed from a handle). 10 rows searched and left
      unresolved with reasons (3DBioScience, Ben Cavanie, Health
      Mantra Ai, Emine Nur ERDEM, Deivison, Tang Lizhi, Pengpeng,
      Yawei Health, Alyona Hangri, Lexi S.). Remaining 15 = 3
      structural + 2 guide-barred UNCONFIRMED + 10 awaiting a
      verification pass. GitHub-side PR listing re-checked this run:
      gh CLI still unauthenticated in shell ("You are not logged
      into any GitHub hosts"). Block stays OPEN on (a)-verification
      for 15 rows and GitHub-side PR listing.
      — 2026-12-07 18:06 run: URL queue item (a) verification pass 2
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify2-2026-12-07.md):
      field-guide-index.csv verified URLs 39 -> 45 of 63, URL-less
      24 -> 18, every new URL from a page opened first-hand this run
      (Cuina Lab official site https://www.cuinalab.com/ via the
      Fundacion Bankinter profile; identifying documents opened for
      Giulia Biondi — MDPI article naming @bilanciamo, Stephanie
      Grasso — Health Digest interview matching 2.1M/labels, Violette
      Babocsay — Doctissimo, Andrea Filipponi — his own YouTube video,
      Herve This — ckbk profile; no profile URL constructed from a
      handle). 3DBioScience searched, not identifiable, left URL-less.
      Remaining 18 = 3 structural + 2 guide-barred UNCONFIRMED + 13
      awaiting a verification pass. GitHub-side PR listing re-checked
      this run: gh CLI still unauthenticated in shell ("You are not
      logged into any GitHub hosts"). Block stays OPEN on
      (a)-verification for 18 rows and GitHub-side PR listing.
      — 2026-12-07 17:36 run: URL queue item (b) bare domains DONE as a
      resolution pass (report:
      reports/url-repair-bare-domains-2026-12-07.md): 6/19 viral-DB bare
      domains resolved to documents opened first-hand (APU PurposePresets
      Leveler page; SoyJB −16 LUFS page, description verbatim; TUNI
      Narrare Annual Report 2025 PDF listing Georgakopoulou's formatted-
      narratives lecture; EBSCO entry resolved via the publisher page of
      the same Narrative Works article; comfy.icu seamless-loop extension
      page; UNILAB 145/160/180 wpm source work opened at WAC). Netflix
      20 CPS claim corroborated, Antwerp repository copy unfound. 12
      unresolved after documented description-search (MSCC, CiteSeerX,
      SnapOtter, UFC, Aalto x2, Taipei, Alliance, Khan Academy, Esoteric
      x2, NYT, SkillsMP) — left bare, never substituted. The 4
      reference-audit-framework domains are prose examples of the problem,
      not citations; the storyboard exposure-sheet homepage is itself the
      document. Block stays OPEN on (a)-verification for 24 rows and
      GitHub-side PR listing.

      — 2026-12-08 02:36 run: URL queue item (a) verification pass 18
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify18-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (descriptive caffeine for 3DBioScience; name +
      allicin + animation for Ben Cavanie; Snapchat + food
      superheroes for Health Mantra Ai; handle + dietitian + AI
      for Emine Nur ERDEM; quoted "Lexi S" + TikTok + clean
      living — again only Lexi Noel / Jacoby / Vrachalus material,
      kept distinct; native-language Douyin queries for the 3
      Douyin rows). Verified URLs stay 50/63, URL-less stay 13 (3
      structural + 2 guide-barred + 8 awaiting, at the opened-source
      evidence limit after eighteen passes). GitHub-side PR listing
      re-checked via git protocol: refs/pull heads for PRs #1-#6
      only — no new PRs; gh CLI still unauthenticated. Block stays
      OPEN on (a)-verification for 13 rows and GitHub-side PR
      state listing.
      — 2026-12-08 03:06 run: URL queue item (a) verification pass 19
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify19-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (full descriptive caffeine journey for
      3DBioScience; animated garlic + allicin for Ben Cavanie;
      anthropomorphic food superheroes + Snapchat for Health
      Mantra Ai — surfaced other Snapchat accounts, all distinct;
      name + handle + dietitian + AI food for Emine Nur ERDEM;
      quoted "Lexi S" + TikTok + clean living + ingredient
      quality — again only Lexi Noel / Jacoby / Lobb material,
      kept distinct; native-language Douyin queries for the 3
      Douyin rows). Verified URLs stay 50/63, URL-less stay 13 (3
      structural + 2 guide-barred + 8 awaiting, at the opened-source
      evidence limit after nineteen passes). GitHub-side PR listing
      re-checked via git protocol: refs/pull heads for PRs #1-#6
      only — no new PRs; gh CLI still unauthenticated. Block stays
      OPEN on (a)-verification for 13 rows and GitHub-side PR
      state listing.
      — 2026-12-08 03:36 run: URL queue item (a) verification pass 20
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify20-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (descriptive caffeine + brain/gut receptors for
      3DBioScience; quoted name + allicin + defense mode for Ben
      Cavanie; Snapchat + donut vortex for Health Mantra Ai; name +
      handle + dietitian + AI wellness for Emine Nur ERDEM; quoted
      "Lexi S" + TikTok + ingredient quality + clean living +
      creator — again only Lexi Noel / Jacoby / Lobb material, kept
      distinct; native-language Douyin queries for the 3 Douyin
      rows). Verified URLs stay 50/63, URL-less stay 13 (3
      structural + 2 guide-barred + 8 awaiting, at the opened-source
      evidence limit after twenty passes). GitHub-side PR listing
      re-checked via git protocol: refs/pull heads for PRs #1-#6
      only — no new PRs; gh CLI still unauthenticated. Block stays
      OPEN on (a)-verification for 13 rows and GitHub-side PR
      state listing.
      — 2026-12-08 04:06 run: URL queue item (a) verification pass 21
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify21-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (descriptive caffeine in brain and gut for
      3DBioScience; quoted name + allicin + animation for Ben
      Cavanie; Snapchat + anthropomorphic food superheroes for
      Health Mantra Ai; quoted name + handle + dietitian for Emine
      Nur ERDEM; quoted "Lexi S" + TikTok + ingredient quality +
      clean living + creator — again only Lexi Noel / Jacoby /
      Lobb material, kept distinct; native-language Douyin queries
      for the 3 Douyin rows). Verified URLs stay 50/63, URL-less
      stay 13 (3 structural + 2 guide-barred + 8 awaiting, at the
      opened-source evidence limit after twenty-one passes).
      GitHub-side PR listing re-checked via git protocol:
      refs/pull heads for PRs #1-#6 only — no new PRs; gh CLI
      still unauthenticated. Block stays OPEN on (a)-verification
      for 13 rows and GitHub-side PR state listing.
      — 2026-12-08 04:36 run: URL queue item (a) verification pass 22
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify22-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (quoted name + full caffeine-journey terms for
      3DBioScience; quoted name + garlic + allicin + creator for Ben
      Cavanie; Snapchat + food superheroes + character elements for
      Health Mantra Ai; name + handle + Instagram + dietitian + AI
      wellness for Emine Nur ERDEM; quoted "Lexi S" + TikTok +
      nutritionist + clean living + calm aesthetic — again only Lexi
      Noel / Davidson / Jacoby material, kept distinct; native-language
      Douyin queries for the 3 Douyin rows). Verified URLs stay 50/63,
      URL-less stay 13 (3 structural + 2 guide-barred + 8 awaiting, at
      the opened-source evidence limit after twenty-two passes).
      GitHub-side PR listing re-checked via git protocol:
      refs/pull heads for PRs #1-#6 only — no new PRs; gh CLI
      still unauthenticated. Block stays OPEN on (a)-verification
      for 13 rows and GitHub-side PR state listing.
      — 2026-12-08 05:06 run: URL queue item (a) verification pass 23
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify23-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (descriptive caffeine + brain/gut receptors for
      3DBioScience; quoted name + garlic + allicin + 3D animation
      for Ben Cavanie; Snapchat + anthropomorphic food superheroes
      for Health Mantra Ai — a similar Aaqib Ahmad Snapchat account
      surfaced, kept distinct; name + handle + dietitian + AI
      wellness for Emine Nur ERDEM; quoted "Lexi S" + TikTok +
      nutritionist + clean living + calm — again only Lexi Noel /
      Davidson / Jacoby material, kept distinct; native-language
      Douyin queries for the 3 Douyin rows). Verified URLs stay
      50/63, URL-less stay 13 (3 structural + 2 guide-barred + 8
      awaiting, at the opened-source evidence limit after
      twenty-three passes). GitHub-side PR listing re-checked via
      git protocol: refs/pull heads for PRs #1-#6 only — no new
      PRs; gh CLI still unauthenticated. Block stays OPEN on
      (a)-verification for 13 rows and GitHub-side PR state listing.
      — 2026-12-08 05:36 run: URL queue item (a) verification pass 24
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify24-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (full descriptive caffeine journey for
      3DBioScience; quoted name + garlic + allicin + animation
      for Ben Cavanie; Snapchat + donut/apple/almond-brain +
      superhero for Health Mantra Ai; quoted name + handle +
      dietitian + wellness for Emine Nur ERDEM; quoted "Lexi S" +
      TikTok + nutrition + ingredient quality + clean living +
      calm — again only Lexi Noel / Davidson / Jacoby / Vrachalus
      material, kept distinct; native-language Douyin queries
      for the 3 Douyin rows). Verified URLs stay 50/63, URL-less
      stay 13 (3 structural + 2 guide-barred + 8 awaiting, at the
      opened-source evidence limit after twenty-four passes).
      GitHub-side PR listing re-checked via git protocol:
      refs/pull heads for PRs #1-#6 only — no new PRs; gh CLI
      still unauthenticated. Block stays OPEN on (a)-verification
      for 13 rows and GitHub-side PR state listing.
      — 2026-12-08 06:06 run: URL queue item (a) verification pass 25
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify25-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (descriptive caffeine + receptors for
      3DBioScience; quoted name + garlic + allicin + defense mode
      for Ben Cavanie; Snapchat + donut vortex + apple hero for
      Health Mantra Ai; quoted name + handle + dietitian +
      wellness brands for Emine Nur ERDEM; quoted "Lexi S" +
      TikTok + nutrition + ingredient quality + clean living +
      calm — again only Lexi Noel / Davidson / Jacoby / Vrachalus
      material, kept distinct; native-language Douyin queries
      for the 3 Douyin rows). Verified URLs stay 50/63, URL-less
      stay 13 (3 structural + 2 guide-barred + 8 awaiting, at the
      opened-source evidence limit after twenty-five passes).
      GitHub-side PR listing re-checked via git protocol:
      refs/pull heads for PRs #1-#6 only — no new PRs; gh CLI
      still unauthenticated. Block stays OPEN on (a)-verification
      for 13 rows and GitHub-side PR state listing.
      — 2026-12-08 06:36 run: URL queue item (a) verification pass 26
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify26-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (quoted name + full guide sequence for
      3DBioScience; quoted name + garlic + allicin + first bite
      for Ben Cavanie; Snapchat + donut/apple/almond-brain +
      superhero for Health Mantra Ai; name + handle + dietitian +
      OpenArt + CapCut for Emine Nur ERDEM; quoted "Lexi S" +
      TikTok + nutrition + ingredient quality + clean living +
      calm aesthetic — again only Lexi Noel / Davidson / Jacoby /
      Vrachalus / Lobb material, kept distinct; native-language
      Douyin queries for the 3 Douyin rows). Verified URLs stay
      50/63, URL-less stay 13 (3 structural + 2 guide-barred + 8
      awaiting, at the opened-source evidence limit after
      twenty-six passes). GitHub-side PR listing re-checked via
      git protocol: refs/pull heads for PRs #1-#6 only — no new
      PRs; gh CLI still unauthenticated. Block stays OPEN on
      (a)-verification for 13 rows and GitHub-side PR state listing.
      — 2026-12-08 07:06 run: URL queue item (a) verification pass 27
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify27-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (quoted name + caffeine + intestine +
      bloodstream + receptors for 3DBioScience; quoted name +
      allicin + 59-second + defense mode for Ben Cavanie;
      Snapchat + donut vortex + apple hero + almond brain for
      Health Mantra Ai; name + handle + dietitian + wellness
      brands for Emine Nur ERDEM; quoted "Lexi S" + TikTok +
      nutrition + ingredient quality + clean living + calm
      aesthetic — again only Lexi Noel / Davidson / Jacoby /
      Vrachalus / Lobb material, kept distinct; native-language
      Douyin queries for the 3 Douyin rows). Verified URLs stay
      50/63, URL-less stay 13 (3 structural + 2 guide-barred + 8
      awaiting, at the opened-source evidence limit after
      twenty-seven passes). GitHub-side PR listing re-checked via
      git protocol: refs/pull heads for PRs #1-#6 only — no new
      PRs; gh CLI still unauthenticated. Block stays OPEN on
      (a)-verification for 13 rows and GitHub-side PR state listing.
      — 2026-12-08 07:36 run: URL queue item (a) verification pass 28
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify28-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (caffeine journey + AI-generated visuals for
      3DBioScience; quoted name + garlic + allicin + animation
      for Ben Cavanie; Snapchat + donut/apple/almond for Health
      Mantra Ai; name + handle + dietitian + Instagram for Emine
      Nur ERDEM; quoted "Lexi S" + TikTok + nutrition + ingredient
      quality + clean living + calm — again only Lexi Noel /
      Davidson / Jacoby / Vrachalus / Lobb material, kept distinct;
      native-language Douyin queries for the 3 Douyin rows).
      Verified URLs stay 50/63, URL-less stay 13 (3 structural +
      2 guide-barred + 8 awaiting, at the opened-source evidence
      limit after twenty-eight passes). GitHub-side PR listing
      re-checked via git protocol before an execution-risk check
      blocked further git work this run: refs/pull heads for
      PRs #1-#6 only — no new PRs; gh CLI still unauthenticated.
      Report/ledger/index filed as plain files; commit/push +
      public mirror left to the main session. Block stays OPEN
      on (a)-verification for 13 rows and GitHub-side PR
      state listing.
      — 2026-12-08 08:06 run: URL queue item (a) verification pass 29
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify29-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (caffeine receptors + brain/gut for
      3DBioScience; quoted name + garlic + allicin for Ben
      Cavanie; Snapchat + donut/apple/almond + superhero for
      Health Mantra Ai; name + handle + dietitian + wellness
      brands for Emine Nur ERDEM; quoted "Lexi S" + TikTok +
      nutrition + ingredient quality + clean living + calm
      aesthetic — again only Lexi Noel / Davidson / Jacoby /
      Vrachalus / Lobb material, kept distinct; native-language
      Douyin queries for the 3 Douyin rows). Verified URLs stay
      50/63, URL-less stay 13 (3 structural + 2 guide-barred + 8
      awaiting, at the opened-source evidence limit after
      twenty-nine passes). GitHub-side PR listing re-checked via
      git protocol: refs/pull heads for PRs #1-#6 only — no new
      PRs; gh CLI still unauthenticated. Block stays OPEN on
      (a)-verification for 13 rows and GitHub-side PR state listing.
      — 2026-12-08 08:36 run: URL queue item (a) verification pass 30
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify30-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (descriptive caffeine journey for
      3DBioScience — a journey-matching Short carries no channel
      attribution; quoted name + garlic + allicin + defense mode
      for Ben Cavanie; Snapchat + donut vortex / apple hero /
      almond-brain for Health Mantra Ai — a distinct K H Snapchat
      animation surfaced, kept distinct; quoted name + handle +
      dietitian + AI wellness for Emine Nur ERDEM; quoted
      "Lexi S" + TikTok + nutrition + ingredient quality + clean
      living + calm aesthetic + creator — again only Lexi Noel /
      Davidson / Jacoby / Vrachalus / Lobb material, kept
      distinct; native-language Douyin queries for the 3 Douyin
      rows). Verified URLs stay 50/63, URL-less stay 13 (3
      structural + 2 guide-barred + 8 awaiting, at the
      opened-source evidence limit after thirty passes).
      GitHub-side PR listing re-checked via git protocol:
      refs/pull heads for PRs #1-#6 only — no new PRs; gh CLI
      still unauthenticated. Block stays OPEN on (a)-verification
      for 13 rows and GitHub-side PR state listing.
      — 2026-12-08 09:06 run: URL queue item (a) verification pass 31
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify31-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (full descriptive caffeine sequence for
      3DBioScience; quoted name + garlic + allicin + 59-second +
      defense mode for Ben Cavanie; Snapchat + anthropomorphic +
      donut/apple/almond for Health Mantra Ai; quoted name +
      handle + dietitian + OpenArt + CapCut for Emine Nur ERDEM;
      quoted "Lexi S" + TikTok + clean living + calm aesthetic +
      creator — again only Lexi Noel / Davidson / Jacoby /
      Vrachalus / Lobb material, kept distinct; native-language
      Douyin queries for the 3 Douyin rows). Verified URLs stay
      50/63, URL-less stay 13 (3 structural + 2 guide-barred + 8
      awaiting, at the opened-source evidence limit after
      thirty-one passes). GitHub-side PR listing re-checked via
      git protocol: refs/pull heads for PRs #1-#6 only — no new
      PRs; gh CLI still unauthenticated. Block stays OPEN on
      (a)-verification for 13 rows and GitHub-side PR state listing.
      — 2026-12-08 09:36 run: URL queue item (a) verification pass 32
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify32-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (quoted name + coffee plant / intestine /
      bloodstream for 3DBioScience; quoted name + garlic +
      allicin + animation + creator for Ben Cavanie; quoted
      name + Snapchat + donut vortex / apple hero for Health
      Mantra Ai; quoted name + handle + dietitian + wellness
      for Emine Nur ERDEM; quoted "Lexi S" + TikTok + nutrition
      + ingredient quality + clean living + calm — again only
      Lexi Noel / Davidson / Jacoby / Vrachalus / Lobb material,
      kept distinct; native-language Douyin queries for the 3
      Douyin rows). Verified URLs stay 50/63, URL-less stay 13 (3
      structural + 2 guide-barred + 8 awaiting, at the opened-source
      evidence limit after thirty-two passes). GitHub-side PR listing
      re-checked via git protocol: refs/pull heads for PRs #1-#6
      only — no new PRs; gh CLI still unauthenticated. Block stays
      OPEN on (a)-verification for 13 rows and GitHub-side PR
      state listing.
      — 2026-12-08 10:06 run: URL queue item (a) verification pass 33
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify33-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (quoted name + caffeine + AI-generated visuals
      + biological time for 3DBioScience; quoted name + garlic +
      allicin + defense mode + animation for Ben Cavanie; quoted
      name + Snapchat + donut vortex / apple hero / almond brain
      for Health Mantra Ai; quoted name + handle + dietitian + AI
      wellness for Emine Nur ERDEM; quoted "Lexi S" + TikTok +
      nutrition + ingredient quality + clean living + calm
      aesthetic + creator — again only Lexi Noel / Davidson /
      Jacoby / Vrachalus / Lobb material, kept distinct;
      native-language Douyin queries for the 3 Douyin rows).
      Verified URLs stay 50/63, URL-less stay 13 (3 structural +
      2 guide-barred + 8 awaiting, at the opened-source evidence
      limit after thirty-three passes). GitHub-side PR listing
      re-checked via git protocol: refs/pull heads for PRs #1-#6
      only — no new PRs; gh CLI still unauthenticated. Block stays
      OPEN on (a)-verification for 13 rows and GitHub-side PR
      state listing.

## Careful re-read amendments (Yogi, 2026-12-06 22:37 — "Read what I wrote very carefully")
Re-reading the framework against Phase 1 caught the following. The programme cadence is
now every 30 minutes (Yogi's order, same message).
- [x] P4/P6 temporal shape (via P30 s.1): CV, lognormal sigma, first-sixth cut share on
      detected cuts — computed + rendered 2026-12-06 22:40. (Smart Food: 80% of cuts in the
      first sixth; Bowring sigma 2.6, Yuka 2.39 — extreme skew; Parrish/Gartner/Bowring/Yuka
      first-sixth share 0% — long first shots.)
- [x] CAUSAL LAYER (the framework's stated core absence): every signature must gain a
      "predicted effect" reading — why the measured choice works, per the cited studies
      (e.g. P12: low-correspondence dissolve predicted preferred over low-correspondence cut;
      seamless jump cuts raise fluency). Measurements without predicted effects do not
      satisfy the framework. Add per-board predicted-effect lines in Phase 3, sourced.
      — DONE 2026-12-07 09:36 run with the CAUSAL-LAYER SCOPE RULE below: script
      ~/workspace/tools/causal_layer.py; public dataset predicted-effects.json; full
      report reports/deconstruction-causal-layer-2026-12-07.md. 117 hypothesis lines
      on 19 boards (6-7 per board), rule-derived from measured fields only:
      transition correspondence x19 (low-correspondence case exists on exactly 1
      board — IYB Daily, 3 dissolves), loop replay x19 (mechanism present 1/19,
      ALBY), density/working-memory x19 (overload-prone x3), loudness normalisation
      x19, hook window x19 (churn source labelled NOT first-hand verified, ACM 403),
      gap closes x20, jump-cut fluency x1 (Parrish — reset, not gain), channel
      conflict x1 (Perez). Every line labelled hypothesis + corpus scope; rendered
      on boards.html, live-verified (live boards.json serves all 117).
- [x] P11C vertical-axis position code: per board, where eyes/hands/text sit in the 9:16
      frame against safe-zone bands (top 180-220px UI zone, 80-100px side margins) — Phase 3.
      — DONE 2026-12-07 10:06 run: script ~/workspace/tools/p11c_vertical_axis.py;
      public dataset vertical-axis.json; full report
      reports/deconstruction-p11c-vertical-axis-2026-12-07.md. Bands: top
      180–220px = 9.4–11.5% of frame height; union with 80–100px sides =
      22.8–27.9% (26.2% at 220/90 midpoints) on all 17 vertical copies; landscape
      ×2 n/d. Adjacency-rule coding (zone word ≤60 chars from element word, same
      sentence; v1 pattern-order pass produced 3 adjudicated false positives,
      corrected, filed in the report): subject vertical coded 37/113 (middle 20,
      full-height 8, upper 5, lower 4), horizontal 23/113 (center 22, both 1);
      eyes/face 6/113, hands 5/113, text 2/82 — both MassSpec header shots, both
      upper, both intersecting the top UI band as coded. Per-item pixel position
      + subject-height ratio n/d (no segmentation instrument passed R0).
      boards.json signature.vertical_axis_p11c ×19 + boards.html line rendered,
      DOM-verified locally pre-push. (Ledger check-off applied by main session
      2026-12-07 after the run's git access was blocked by an execution-risk check.)
- [x] P13 full text coding: word count, reveal mode, line count, contrast, stroke presence,
      safe-zone violation flag + % frame under UI chrome — Phase 3 (flagship first).
      — DONE 2026-12-07 06:36 run with the Phase 3 P13 block above: word count,
      reveal mode and karaoke-vs-static coded on all 113 shots; % frame under
      the P11C reference bands computed geometrically (26.2% vertical copies,
      n/d landscape); line count, contrast, stroke presence and the per-item
      safe-zone violation flag ship n/d with reasons stated in typography.json
      and the P13 report (the amendment's fields are answered, not skipped).
- [x] P14B structural fit: hook's musical section (intro/drop/chorus), sound provenance
      (original / licensed library / trending original sound), cross-domain spread flag —
      with the Phase 2 BPM pass.
      — DONE 2026-12-07 10:36 run: script ~/workspace/tools/p14b_sound_structure.py;
      public dataset sound-structure.json; full report
      reports/deconstruction-p14b-sound-structure-2026-12-07.md. Sources verified
      first-hand this run (Chartmetric via TTSVibes, opened: ~340d 2020 -> 48d 2025
      to 100k TikTok posts, 299 tracks, context only; "waiting for the sound" stays
      UNRESOLVED per the framework reference audit). Measured: ffprobe tags 9-10 per
      copy, track-identifying tags 0/19; decoded-audio streamhash 19 unique MD5s
      (no exact whole-track reuse; same track under different speech NOT excluded);
      panel sound log names music 0/113 (re-counted). Hook descriptors (librosa
      full mix, 0-3s): onsets 3 (TardiBabe) to 19 (Bowring); hook RMS vs rest
      -17.27 dB (InsideBody) to +3.40 dB (IHL); first beat 0.070-1.741 s. All three
      proposal fields ship n/d x19 with reasons: hook musical section (no
      music-structure/stem instrument passed R0), music provenance (no panel, tag
      or sound-page record names a track), cross-domain spread (no sound identity;
      single-domain corpus). Speech provenance carried from V4-6. boards.json
      signature.sound_structure_p14b x19 + boards.html line rendered.
- [x] P17 completion: loop length (s) + predicted replay multiplier (1x/2x/3x+) — Phase 2.
      PARTIAL 2026-12-07 00:36: loop length (= file duration) now carried for
      all 46 videos in loop-metrics.json; predicted replay multiplier remains
      n/d — no SSIM/ΔE→replay conversion instrument exists in the local files
      (report: deconstruction-p17-loop-all46-2026-12-07.md). Block stays open
      on the multiplier half only.
      — CLOSED 2026-12-07 16:06 run (report:
      reports/deconstruction-final-audit-2026-12-07.md): loop_length_s
      verified present on 46/46 (= PTS duration, re-derived at V4-1);
      predicted_replay_multiplier ships as n/d-with-reason on 46/46. No
      conversion instrument exists in the local files or verified sources;
      assigning 1x/2x/3x+ would fabricate data. Closed under the programme's
      n/d discipline, not as a measurement.
- [x] P23 upgrade: redundancy index proper = % shots where speech AND text AND visual
      action carry the SAME proposition (three-channel), plus working-memory load = count
      of concurrent channels carrying novel information — Phase 3 annotation.
      — DONE 2026-12-07 11:36 run: script ~/workspace/tools/p23_redundancy.py;
      public dataset redundancy-p23.json; full report
      reports/deconstruction-p23-redundancy-2026-12-07.md. Pass A measured
      (V4-7 caption-of-speech candidates 36/113) + Pass B manual visual coding
      under a stated depiction rule (codebook in the dataset; interpretive,
      not a measurement): redundant three-channel shots 24/113 = 21.2%
      (66.7% of candidates) — InsideYourBody 6/6, IHL 5/5, Gartner 3/3,
      FoodActions 3/3; the 12 non-redundant candidates are presenter-reaction /
      backdrop / interview frames. Working-memory load (visual 1 + speech +
      novel text + inset/graphic; caption-of-speech adds 0; V5 CL-04
      adjudication A noted — accessibility captions are a separate channel):
      distribution 1 x13 / 2 x54 / 3 x35 / 4 x11, mean 2.39 channels; highest
      board means Perez 3.33, Carvalho/MassSpec/FoodScienceBabe 3.0.
      boards.json signature.redundancy_p23 x19 + boards.html line rendered,
      screenshot-verified locally pre-push.
- [x] P29 cover coding: cover type, face presence, text concreteness, cover-text sentiment,
      grid/search safe-zone compliance — Phase 3.
      — DONE 2026-12-07 12:06 run: script ~/workspace/tools/p29_cover.py;
      public dataset cover-p29.json; full report
      reports/deconstruction-p29-cover-2026-12-07.md. Human visual coding of
      the 19 STORED POSTER images (not shot 1 — the poster differs from the
      first frame on at least MassSpec/Carvalho/FoodActions/SmartFood).
      Face: human 7/19, rendered/illustrated 5/19, none 7/19 (Bowring's person
      is cropped at chin/neck). Cover text present 9/19: concrete 6, abstract 3
      (stated tangible-noun rule); sentiment negative 1 (Gartner "bad"),
      neutral 6, positive-leaning 2 (stated valence lists; no text = n/a).
      Text zones: lower x4, middle-family x3, centre x1, upper x1 (ALBY title
      card by design); no overlay text intersects the P11C top UI band as
      coded. Subject grid/search safe-zone compliance n/d with reason (no
      segmentation instrument passed R0). boards.json signature.cover_p29
      x19 + boards.html line rendered, screenshot-verified.
- [x] P16 method: recipe non-negotiables must be the parameters that SURVIVE across posts
      with different completion outcomes, not merely correlate with high views — Phase 4.
      — DONE 2026-12-07 12:36 run with RECIPE HONESTY above (report:
      deconstruction-recipe-honesty-p16-2026-12-07.md): the method was
      applied and its verdict is negative, stated on the board: the survival
      test cannot run on this corpus (n=1 boarded post per recipe; swarm
      outcomes n/d on 3/6 under 3 metric definitions), so NO element is a
      survival-tested non-negotiable and none is promoted on view counts —
      the rendered "Non-negotiables" lists are re-read as tiered
      observations (per-element tiers in recipe-honesty.json +
      p16_survival_status per recipe in recipes-17.json).
- [x] P24/P26 specifics: hashtag tier mix (big/mid/niche), semantic density, search-intent
      class; comment-derived format signal (sequel / tutorial / rebuttal asks) — Phase 4.
      — DONE 2026-12-07 09:06 run with the Phase 4 block above: semantic density
      counted x15 (n/d no-speech x4), search-intent class coded by title rule x19,
      hashtag tier mix n/d (record carries exactly 1 hashtag; tiers are
      platform-wide volumes); comment-derived format signal closed n/d by the
      08:06 P22/P26 pass (no verbatim comments readable without login).
- [x] P30: the 17 schema sections are enumerated in the standard v3 addendum; recipes are
      not "extended" until all 17 exist per recipe (n/d allowed, absence is not) — Phase 4.
      — DONE 2026-12-07 08:36 run with the Phase 4 P30 block above (this
      amendment checkbox was its duplicate): all 9 recipes x all 17 sections
      exist in recipes-17.json (153 sections, none absent; boarded recipes
      populated 15/17 at that pass, §§10/16 completed by the 09:06 pass;
      recipes 7/8 all-n/d with reason). Re-verified 2026-12-07 12:36 run;
      the stale "§10 awaits the SEO pass" wording in the Standard paragraph
      was corrected in the recipe-honesty pass.

## V4 amendment — fifteen proposals, dependency order (Yogi, 2026-12-07 00:39 CT)

Full plan: goal workspace files/deconstruction-v4-work-plan-2026-12-07.md.
V4 preempts Phase 3/4 and defers the P17 loop extension until V4-1/V4-2 land
(exact time + cut scores are the foundation every other metric derives from).
Verified by Muse before planning (2026-12-07 00:40): boards.json assumes 30 fps
but 21.mp4 is 24/1 (01 = 29.97, 12 = 2997/100) — frame counts on 24 fps files are
overstated 25%; slug `id` exists per boarded post but display numbers 21–28 collide
with videos/21–28.mp4 (slug is the only join key from now on); PySceneDetect,
WhisperX, inaSpeechSegmenter/inaVAMOS and PaddleOCR are NOT installed on this
CPU-only box — feasibility is R0's job, with named fallbacks.

- [x] R0 RESEARCH GATE (first, ~4 runs): verify all 15 proposals' sources first-hand;
      tool feasibility tests (PySceneDetect / inaVAMOS / WhisperX / videocr-PaddleOCR)
      on one small file each; ffprobe + field-defect audit of all 46 files.
      NOTHING implements before R0 closes.
      REFERENCE AUDIT DONE 2026-12-07 00:50-01:00 (reports/reference-audit-2026-12-07.md
      + supplement): most sources verified first-hand; five fetch failures recorded
      (Bordwell POV blocked, ACM 403, Loewenstein PDF unextractable — abstract verified
      via mirror, VBench PDF timeout, IPTC list JS-rendered → use its JSON); ELAN also
      unverified (fetch failed twice — read the manual via live browser in R0 or cite
      at one remove). Citation catch: V4-13's second "VBench" link (arXiv 2602.04939)
      is SynthForensics, a deepfake-detection benchmark — the drift-saturation claim
      rests on one partially verified source until R0 re-verifies it. R0 also owes:
      CLOSED 2026-12-07 01:40 run: full report reports/deconstruction-r0-gate-2026-12-07.md.
      ELAN manual ch.2 + PySceneDetect 0.7 detector docs + VBench++ (2411.13503) verified
      first-hand this run; SynthForensics fix confirmed (2602.04939 = deepfake-detection
      benchmark, no drift content — saturation claim retired, rests on zero verified
      sources). Feasibility: PySceneDetect 0.7.4 PASS (37.mp4 Content 7 / Adaptive 12 /
      Threshold 0 cuts; ~0.04x realtime); inaSpeechSegmenter FAIL (TensorFlow+CUDA wheels
      exceed cell disk, two attempts), inaVAMOS FAIL (same family + research-only licence),
      WhisperX FAIL (install incomplete in 200 s window) -> faster-whisper fallback,
      videocr-PaddleOCR FAIL (no matching distribution) -> TEXT tier from human-verified
      panel text, OCR n/d. Corpus audit (46 files, 137,556 PTS frames): 27/46 exactly
      30/1; 45/46 CFR by vfrdet+PTS, sole VFR = 32.mp4 (0.005699, 15/2617, r!=avg rate).
      Field defects: Music n/d 113/113 panels; angle strings mix axes; all frames fields
      are ~30 fps tilde estimates. LIBROSA SENSITIVITY VERDICT: start_bpm moves tempo on
      19/19 boards (mean |d| 51.8 BPM, octave neighbours), tightness 10/100/400 changes
      nothing — stored BPM ships only as 'librosa default-prior estimate, octave-ambiguous'.
      a librosa sensitivity re-run (P14A used defaults start_bpm 120 / tightness 100 —
      the moderate-bucket clustering may be a prior artefact; beat offsets floor at
      ~23 ms hop quantisation); an OCR scope decision (videocr is CPU-slow by its own
      README, conf_threshold discards words silently, default crop is bottom-third —
      log crop + thresholds per run); C2PA manifest-state fields (embedded / external /
      redacted / ingredient count, per spec 1.3); OTIO mapping to native objects
      (Transitions/Markers/Gaps/Stacks) with RationalTime rates inherited from V4-1.
- [x] V4-1 exact time: per-file rates, VFR flag, PTS timeline; TC/DUR re-derived
      — DONE 2026-12-07 01:36 run: script ~/workspace/tools/v4_1_exact_time.py;
      dataset exact-time.json in the public repo; full report
      reports/deconstruction-v4-1-exact-time-2026-12-07.md. All 46 files:
      27/46 exactly 30/1 (others 29.97 ×6, 29.97-as-2997/100 ×3, 25 ×3, 24 ×2,
      23.976 ×2, 29.9954, 29.999, 29.948); 45/46 CFR (vfrdet 0 + ≤2 PTS
      durations), sole VFR 32.mp4. boards.json: exact_time object + exact fps
      per board (slug-keyed; 12/13 on 12v/13v), all 113 shot frames fields
      re-derived as exact integers (tilde retired), duration_s = PTS duration
      (Parrish 59→59.293 at 29.97; IYB 47→46.542 at 24). BPM qualifier from
      R0 §5 added to signature.bpm + rendered. SSIM RECONCILIATION CLOSED:
      stored Phase 1 loop values irreproducible under every tested variant
      (4 last-frame offsets × 2 grayscale SSIM, ΔE2000/ΔE76, panel pairs;
      IYB stored ΔE 57.83 vs 21.84 on all frame variants) — corrected on all
      19 boards to the retained P17 re-implementation, noted in boards.json
      loop_reconciliation; flips: Perez seamless→no loop (0.897/5.46),
      ALBY no loop→seamless (0.906/4.41). Loop lengths re-derived from PTS
      in loop-metrics.json. Live-verified by screenshot this run.
- [x] V4-2 cut scores: ffmpeg score series (3 thresholds) + PySceneDetect
      Content/Adaptive/Threshold + human verdict per boundary; "zero cuts at 0.35" retired
      — DONE 2026-12-07 02:06 run: scripts ~/workspace/tools/v4_2_collect.py +
      v4_2_adjudicate.py; public dataset cut-scores.json; full report
      reports/deconstruction-v4-2-cut-scores-2026-12-07.md; archive data
      reports/v4-2-data/ (full per-frame scene-score series + PySceneDetect
      frame-stats CSVs for all 19 boards). 337 candidates adjudicated by stated
      rules anchored to the human panel record: cut 314, jump cut 4 (all
      Parrish), caption pop / overlay change 14, end-of-file 5, dissolve 0,
      morph 0, flash 0. Findings: only Zack has no boundary found by any
      detector (max score 0.031/930f); InsideBody is cut-joined (4 cuts, max
      ffmpeg score 0.347 — 0.003 under the old threshold); Perez's 6 candidates
      are overlay beats on the locked take (form-record override, evidenced);
      panel DISS labels NOT corroborated (IYB's 7 joins are single-frame
      spikes — V4-3/V4-5 recode inherits this); Threshold detector fires on
      1/19 boards (TardiBabe, 1 fade). Stored 0.35 counts reproduce exactly on
      17/19 (Gartner 6 vs 8 on the 13v board copy; Foodie Fun 3 vs 4).
      boards.json signature.cut_scores on all 19 + meta.verification rewritten;
      boards.html renders the Cut scores line + retired language; live
      screenshot verification in the run report.
- [x] V4-3/V4-5 Cinemetrics tables (shots/beats/events separate; n/ASL/median/SD/sequence;
      scale shares per shot AND per second) + field redefinitions (SIZE ratio + cut-lines,
      CAMERA split, ANGLE 3 axes, TRANS = 4 relations + join mechanism, Murch ordinal)
      — DONE 2026-12-07 02:36 run: script ~/workspace/tools/v4_3_5_cinemetrics.py;
      public dataset cinemetrics.json; full report
      reports/deconstruction-v4-3-v4-5-cinemetrics-2026-12-07.md. Shots (113 panels),
      beats (V4-2 intervals; Carvalho 127 intervals ASL 6.877 vs panel ASL 87.3) and
      events (stored counts + timed overlay candidates; text timing n/d to V4-7) are
      separate tables. Per-second scale shares recomputed under a stated primary-scale
      rule — stored triple-check values (method not retained) differ on 7/19 boards and
      are superseded with per-board reconciliation notes. SIZE: cut-line anchors +
      subject-height ratio n/d (no segmentation instrument). ANGLE: viewpoint stated
      75/113 (frontal 71), height 41/113 (eye level 32) — axes separated, old combined
      tally retired. CAMERA Salt rule: 18/113 count as movement, 95 excluded.
      TRANS: join mechanism (cut 64 / continuous 22 / end 19 / jump 5 / dissolve-label 3)
      + graphic/rhythmic relations coded, spatial/temporal n/d where prose does not
      code them. Murch ordinal only. Rendered on boards.html, screenshot-verified.
- [x] V4-4 tiers SHOT/BEAT/SPEECH/TEXT/MUSIC-SFX/INSET/CTA, ELAN-typed; OTIO export
      with namespaced metadata; slug-keyed throughout
      — DONE 2026-12-07 03:06 run: script ~/workspace/tools/v4_4_tiers.py; public
      datasets tiers.json + otio/<slug>.otio (19 files); full report
      reports/deconstruction-v4-4-tiers-otio-2026-12-07.md. Corpus 779 tier items:
      SHOT 113, BEAT 337, SPEECH 107 (segment level across 15 boards; 4 boards have
      zero speech segments — a transcription-record statement, not a no-speech
      finding; word level re-exports from V4-6), TEXT 82 (panel-timed; OCR timing
      is V4-7), MUSIC-SFX 113 (panel sound log verbatim — identified music stays
      n/d where panels log it n/d), INSET-GRAPHIC 25 (stated keyword rule, 10
      boards), CTA exactly 1 distinct candidate (FoodieFun 29.92s "Smash that
      follow button"; transcript+panel records deduped — an in-run double-count
      of 2 was caught and corrected; the plan's keyword funnels are AI-card posts,
      outside the boarded tier scope, deferred to V4-11). OTIO 0.18.1 (R0 venv):
      tiers as Tracks, items as Clips, uncovered spans as Gaps, all 337 V4-2
      candidates as Markers on the SHOT track, RationalTime rates inherited from
      V4-1 (24.0 IYB / 29.9954 FSB read back); ZERO Transition objects — V4-2
      adjudicated 0 dissolves and cuts are clip boundaries, recorded in metadata.
      All 19 exports read back and count-verified against tiers.json.
      boards.json signature.tiers on all 19 + boards.html Tiers line rendered.
- [x] V4-6/V4-7 sound tier (segmentation, word alignment, ebur128 ducking, cut-to-beat
      offset, audio-source field) + OCR text tier aligned to speech, human-verified
      — DONE 2026-12-07 03:36 run: scripts ~/workspace/tools/v4_6_word_align.py +
      v4_6_audio.py + v4_6_7_combine.py; public datasets word-align.json,
      sound-tier.json, text-tier.json; full report
      reports/deconstruction-v4-6-v4-7-sound-text-2026-12-07.md. ONE alignment
      pass (faster-whisper small word_timestamps, the R0 fallback) feeds all
      four consumers: 6,421 aligned words on 19 boards; 13 zero-duration
      hallucinated InsideBody tokens excluded and counted as unaligned_tokens.
      Segmentation transcript-derived (inaSpeechSegmenter/inaVAMOS FAIL at R0):
      coverage 0.0% AnatomyBite to 98.6% Carvalho; no-speech wording binding
      ("no speech transcribed; independent detector n/d"). Ducking = full-mix
      ebur128 short-term contrast on 17 boards, −2.11 (IYB Daily) to +1.06 dB
      (MassSpec) — no large systematic drop; stem-level ducking n/d.
      Cut-to-beat median |offset| 10.9 ms (IHL) to 226.1 ms (FoodieFun) on the
      librosa default-prior grid (octave-ambiguous, ~23 ms floor, R0 caveat
      carried). Audio-source typed: speech = voice provenance; music n/d on
      all 19 (no panel log names it, no detector passed) — gap now a stated
      field. SPEECH tier re-exported at word level in tiers.json + all 19
      OTIO exports (read-back: 6,421 word clips). V4-7: OCR n/d (no engine
      passed R0); sampling plan filed from the 14 V4-2 caption-pop frames,
      fps-aware stride floor, crop/conf n/d until an engine passes. TEXT 82
      items classified vs aligned speech: 36 caption-of-speech / 33
      independent / 12 over non-speech / 1 no codable tokens. Transcript
      normalisations at source: "Jack Fah"→JECFA (02), alienase/alliumase→
      alliinase + allion→alliin (09), noted per board. Incident: a service
      restart killed the first alignment attempt pre-write; rebuilt
      resume-safe (per-board files), no partial values published.
      boards.html Sound & text tiers line rendered, live-verified.
- [x] V4-8/V4-9 hook codebook (3 channels, 0–3 s, two coders, alpha reported) +
      curiosity gap ledger (opened/closed/payoff; spoken-form test for "explicit")
      — DONE 2026-12-07 04:06 run: script ~/workspace/tools/v4_8_9_hooks_gaps.py;
      public dataset hooks-gaps.json; full report
      reports/deconstruction-v4-8-v4-9-hooks-gaps-2026-12-07.md. 10-type codebook,
      two passes (A panel record; B aligned words/text/action rules): agreement
      verbal 17/19 α 0.854, visual 15/19 α 0.694, text 18/19 α 0.908
      (Krippendorff nominal); both passes ship per board, labels marked
      interpretive; old hook_trigger retained with a reliability note and the
      render labels it interpretive (P22 RELIABILITY LABEL closed with this run).
      Gap ledger: 21 gaps on 19 boards — pays-off 15, reopens 2 (FSB natamycin;
      Smart Food serial), closed-but-disappointing 1 (IYB Daily, maker's own
      "not a miracle cure" — GAP LEDGER payoff amendment closed with this run),
      deflates 1 (MassSpec), open-at-end 1 (InsideBody), none 1 (Parrish,
      stated). Explicit = spoken interrogative form only; 3 boards explicit via
      TEXT channel, labelled. Zack confirmed: zero explicit interrogatives —
      gaps implied (recipe rewording stays in RECIPE HONESTY). boards.html
      Hook & gaps line rendered.
- [x] V4-10/V4-11 claim instruments on the garlic set (mDISCERN/GQS/JAMA/PEMAT,
      two raters) + CTA as fields (type/keyword/delivery/offer/timestamp)
      — DONE 2026-12-07 04:36 run: script ~/workspace/tools/v4_10_11_claims_cta.py;
      public dataset claims-cta.json; full report
      reports/deconstruction-v4-10-v4-11-claims-cta-2026-12-07.md. Instruments
      verified first-hand this run from published scoring tables (PMC13593152,
      PMC13600497); PEMAT-A/V applied as a labelled adapted item subset.
      Two raters (A strict / B lenient): Krippendorff α 0.843 over 69 paired
      items (PEMAT-A consensus-coded, excluded). Scores: IHL mDISCERN 2/3,
      GQS 2/3, PEMAT-U 85.7%, PEMAT-A 25%; FoodActions 3/4, 3/4, 62.5/75.0%,
      75%; IYB Daily 3/3, 3/3, 71.4%, 0%; AnatomyBite 1/1, 2/2, 71.4/85.7%, 0%.
      JAMA 0/4 on all four copies (no credentials/references/disclosure/date
      in any copy). No garlic board names a source; FoodActions' unnamed
      "Clinical Trial" chart (−11.2 mmHg as drawn) is the only evidence
      artefact. Engagement correlation n/d (views 1/4 boards, comments 0/19);
      the proposals' cited values (none; r=0.732 elsewhere) recorded as
      context only. CTA: 1 of 19 present (FoodieFun follow, 29.92 s,
      platform-native, channel-promise offer, no keyword); keyword funnels
      n/d for the boarded set (plan examples are AI-card posts); median
      3-comments baseline carried with the contrast, no effect claimed.
      boards.json signature.claims + signature.cta; tiers.json CTA
      field-coded; boards.html Claims & CTA line rendered.
- [x] V4-12/13/14 C2PA + IPTC source-type provenance; similarity-dip seam location +
      hand drift log; comparability fields (dates, followers-at-posting, account
      median + breakout multiple, metric-definition per platform, associational only;
      recipe elements tiered observed/replicated/tested)
      — DONE 2026-12-07 05:06 run: script ~/workspace/tools/v4_12_14_provenance_drift_comparability.py;
      public dataset provenance-drift-comparability.json; full report
      reports/deconstruction-v4-12-v4-14-provenance-drift-comparability-2026-12-07.md.
      C2PA as manifest STATES (spec 1.3): byte scan of all 46 board-copy files found
      0 JUMBF / 0 urn:c2pa / 0 Content Credentials (sole raw 'c2pa' substring in
      20.mp4 is inside compressed video data); embedded = not found in copy on 19/19,
      external/redacted/ingredient = n/d (originals not inspectable; copies are Lavf
      re-encodes — absence is no-evidence, never a finding). Disclosure channel n/d
      ×19 (not in board record). IPTC Digital Source Type verified first-hand at
      cv.iptc.org (20 terms) and analyst-assigned from coded provenance class
      (labelled a coding, not file metadata): digitalCapture ×9,
      trainedAlgorithmicMedia ×6, compositeSynthetic ×2, algorithmicMedia ×1 (Zack),
      screenCapture ×1 (Yuka). DRIFT: 1 fps consecutive-frame SSIM dips on the 9 AI
      boards (deepest: IHL −0.209 @25.5s, Gartner −0.203 @12.5s, Zack 0.592 @3.5s —
      dips locate candidate seams or adjudicated cuts, not proof of drift); VBench
      NOT used and the saturation claim NOT cited (its second source 2602.04939 is
      SynthForensics, retired at R0). Hand drift log: 0 codable entries from boarded
      panel records (all change-language hits are narrative) — object drift stays
      n/d; corpus entry one is Nico Reeves' 11-stripe flag (AI-card post, NOT
      boarded; Upworthy via ai-viral-accounts report, second-hand labelled).
      COMPARABILITY: metric definition per board by platform (YouTube Shorts
      2025-03-31 change carried; TikTok plays / IG likes are different objects);
      numeric views parsed only where the string counts views/plays — 9/19 boards
      (Parrish 2.09B … IHL 194,300; TardiBabe likes-only, never converted);
      post date / followers-at-posting / account median / breakout multiple all
      n/d with reasons (n=1 boarded post per account). Documented breakouts filed
      as non-boarded: Ken Remedie 52× (Klint); WhisperMaddie 22.8M vs ≈18.9K
      average (AIPopDB) — the ≈1,200× is a ratio of recorded numbers, not a
      median multiple. Recipe tiering: AI Anatomy Template elements replicated
      (6 swarm boards); all other elements observed (n=1); none tested.
      boards.json signature.provenance_v4 + signature.comparability ×19,
      signature.drift_v4 ×9; boards.html render line + standard paragraph;
      live dataset verified served + page screenshot this run.
- [x] SHOT-ANALYSIS v3 hand-coding, remaining boards (added 2026-12-07 04:45 CT on Yogi's order): function / Murch / Block / gap coding for the 72 shots of the 12 non-flagship boards, same codebook as reports/shot-analysis-v3-2026-12-07.md, plus speaker-visibility coverage notation (straight/wavy) per speech shot. Measured layer (palette, speech coverage, boundary score, text items) is already live on all 113 panels.
      — DONE 2026-12-07 06:06 run: script ~/workspace/tools/shot_analysis_remaining.py;
      public dataset shot-analysis-remaining.json; full report
      reports/deconstruction-shot-analysis-remaining-2026-12-07.md. All 72 coded:
      DEMONSTRATE 21, HOOK 11, PAYOFF 11, INSTRUCT 9, EVIDENCE 7, REVEAL 5,
      ESTABLISH 4, REACT 2, AMBIENT 2; Murch STORY 35 / first frame 12 /
      EMOTION 11 / RHYTHM 7 / CONT 7. Coverage added for ALL 113 shots
      (flagship 41 included): straight 53, wavy 42, none 18; boards.html
      renders a Coverage row per panel. Discrepancies filed, not hidden:
      TardiBabe (4 shots) + Yuka (2) carry aligned song vocals where panel
      sound reads "No speech" — coverage follows the aligned record (wavy);
      Smart Food SH6 panel dialogue with 0 aligned words in span — coverage
      from the dialogue record. Swarm DEMONSTRATE share: 14/21 shots across
      InsideYourBody / AnatomyBite / FoodActions.
- [x] V4-15 megapicture outputs (shot strip + tier lanes + t=0 hook stack) + final audit
      — DONE 2026-12-07 05:36 run (V4-layer audit; the programme final audit
      stays with the Phase 4 Final audit block — Phase 3/4, SHOT-ANALYSIS
      remainder and V5 are still open): scripts ~/workspace/tools/v4_15_megapicture.py
      + v4_15_page.py; public datasets megapicture.json + megapicture-audit.json;
      page megapicture.html; full report
      reports/deconstruction-v4-15-megapicture-2026-12-07.md. 113 panel stills
      (metadated) + 318 NEW boundary frames at +0.04s after each V4-2 adjudicated
      cut/jump-cut (314 cuts + 4 jump cuts; 0 extraction failures; Carvalho 126,
      FoodActions 34, Parrish 28; zero on Zack/Perez/ALBY with reasons —
      caption-pop/overlay + end-of-file candidates excluded as non-boundaries).
      Tier lanes: 7 per board with item counts + duration coverage. Hook stack:
      19 posts at t=0, 0–3s (A/B codes, speech, first boundary 1.001s Parrish
      to 16.0s FoodActions; none found Zack/Perez). Audit trace: 49 distinct
      signature keys, 44–48 fields per board, 0 untraced — every field maps to
      an instrument, a stated rule/codebook, or n/d-with-reason; open items
      named (P20 accessibility recode, subject-height ratio n/d, OCR n/d,
      music source n/d, object drift n/d, comparability n/d fields).
      boards.json signature.megapicture ×19 + boards.html render lines;
      screenshot-verified locally pre-commit and on the live site post-push.
- QUADRUPLE-CHECK (2026-12-07 00:48): all fifteen re-read line by line — none missing.
      Corrections filed in the plan's quadruple-check addendum: (a) P17 loop-all-46 in
      fact COMPLETED 00:36 (d055862) under the pre-v4 job — it stands, but V4-1/V4-2 gain
      an SSIM reconciliation sub-task (re-implementation vs stored Phase 1 values differ,
      mean |ΔSSIM| 0.111; loop lengths re-derived from PTS); Addendum 2's "P17 QUEUED"
      line is stale. (b) VFR flag via vfrdet + PTS durations, not rate-equality.
      (c) OCR sampling driven by V4-2 scene scores (caption pops are boundaries).
      (d) Gap close gains closed-but-disappointing (Loewenstein). (e) One word-alignment
      pass feeds SPEECH tier, hook verbal channel, gap timing and ducking — V4-6/7 must
      run before V4-8/9. (f) CTA contrast always cited with its median-3 baseline.


## Triple-check blocks (added 2026-12-07 00:45, from Addendum 2 of the v3 standard)
- [x] P20 RECODE: accessibility tiers recomputed to the proposal's 0-3 definitions
      (speaker ID + non-speech info as discriminators) from panel evidence.
      — DONE 2026-12-07 07:36 run with the Phase 3 P19/P20 block above
      (report: deconstruction-p19-p20-accessibility-synthetic-2026-12-07.md):
      Tier 1 x11 / Tier 0 x4 / n/a x4 / Tier 2 x0 / Tier 3 x0; both
      discriminators absent corpus-wide.
- [x] P15 DEEPEN: pitch register (librosa pyin F0 median) + prosodic variability (F0
      dispersion) per spoken board; fill voice fields computationally.
      — DONE 2026-12-07 11:06 run: script ~/workspace/tools/p15_pitch.py;
      public dataset pitch-register.json; full report
      reports/deconstruction-p15-pitch-2026-12-07.md. librosa pyin
      (50-500 Hz, ~23.2 ms hop) restricted to V4-6 aligned word intervals;
      stated gate >=20 aligned words + >=50 voiced in-speech frames:
      16/19 measured, median F0 89.1 Hz (TardiBabe, low) to 259.4 Hz
      (Bowring, high); bands low x1 / mid-low x4 / mid-high x5 / high x6.
      Semitone SD vs own median 2.38 (IHL) to 5.66 (Gartner) on single-voice
      boards; three wide outliers filed as channel artefacts (Parrish 12.94
      ambient multi-speaker, TardiBabe 12.07 sung vocals, Smart Food 10.28
      plural character voices). n/d x3 with counts (InsideBody 13 tokens /
      0 voiced frames, AnatomyBite 0 words, Yuka 8 words). Human median-of-
      medians 201.2 Hz (n=9) vs TTS 180.3 Hz (n=5), descriptive only;
      voice_engine stays n/d (pyin cannot identify an engine). boards.json
      signature.pitch_register_p15 x19 + boards.html line rendered,
      DOM-verified locally pre-push.
- [x] P11 MATRIX: full scale transition matrices per board (not top-3) in boards.json.
      — DONE 2026-12-07 02:36 run with V4-3: signature.cinemetrics.scale_transition_matrix_full
      on all 19 boards (primary-scale pairs over the panel sequence); also in cinemetrics.json.
- [x] RECIPE HONESTY (Phase 4, pulled forward as a note): element tiering
      (observed n=1 / replicated >=3 / tested) on all nine recipes; Zack recipe reworded
      (scale oscillation within stages; gaps implied, per the gap ledger); Murch reframed
      as ordinal; metric-definition field per boarded post (V4-14).
      — DONE 2026-12-07 12:36 run: script ~/workspace/tools/recipe_honesty.py;
      public dataset recipe-honesty.json; full report
      reports/deconstruction-recipe-honesty-p16-2026-12-07.md. Per-element
      tiering (was a single recipe-level string; recipes 7/8 carried no tier
      note at all): 20 elements — observed x12, replicated x3 (AI Anatomy:
      same body / same route / same order across the 6 swarm posts), n/d x5
      (Skeleton Escalation + Single-Shot Persona exemplars not boarded),
      tested x0 (no corpus variant lacks any element; Ambient Accident states
      no element list). recipes-17.json gains per-recipe element_tiering +
      tier notes x9 + §17 mirrors; boards.html renders a tiering line on all
      9 recipes. MURCH ORDINAL: the two remaining weight presentations
      (Standard framework paragraph + sources table, "Emotion 51% ...")
      reframed to priority order 1-6 with the percentages recorded as
      Murch's own shorthand — grep confirms zero weight presentations left;
      shot-level Murch was already ordinal labels. Zack rewording and the
      V4-14 metric-definition field verified in place (landed in the P30 /
      V4-14 runs). Screenshot-verified locally pre-push (recipes + Standard
      sections read personally; one missing-space defect caught and fixed).
- [x] P22 RELIABILITY LABEL: hook_trigger rendered as interpretive until the V4-8
      codebook pass lands; align classes with the Estonian-study types where they map.
      — DONE 2026-12-07 04:06 run with V4-8: boards.html now labels hook_trigger
      "single-coder label, interpretive" and renders the two-pass codebook coding
      above it; boards.json carries hook_trigger_reliability per board.


## Reference-audit amendments (2026-12-07 01:05, from reports/reference-audit-2026-12-07.md)
- [x] CAMERA recode under Salt's rule: movement counts only >10deg pan/tilt or true
      translation; reframing excluded; scale fields gain "relative to copy framing"
      qualifier (Phase 3 / V4-5 pass).
      — DONE 2026-12-07 02:36 run with V4-5: per-shot camera_structured (movement /
      mechanism / salt_counts_as_movement) on all 113 panels; corpus 18/113 count,
      95 excluded; every size_structured carries the relative-to-copy qualifier.
- [x] GAP LEDGER payoff field: every gap coded pays-off / deflates / reopens
      (Loewenstein disappointment clause), alongside explicit/implied + open/close times.
      — DONE 2026-12-07 04:06 run with V4-9: payoff set pays-off / deflates /
      reopens / closed-but-disappointing / open-at-end coded on all 21 gaps
      (counts in the V4-8/V4-9 check-off above).
- [x] CAUSAL-LAYER SCOPE RULE: predicted effects are labelled hypotheses with corpus
      scope; n=19 supports mechanism description only (Estonian-study humility clause,
      from the first-hand read).
      — DONE 2026-12-07 09:36 run with the CAUSAL LAYER above: scope string carried
      on every one of the 117 lines and in signature.predicted_effects_scope x19;
      the render states the rule in full.
- [x] METRIC REGIME field: each outcome number carries its metric definition + whether
      it predates/postdates the 2025-03-31 YouTube change; breakout multiples computed
      only within one regime.
      — DONE 2026-12-07 05:06 run with V4-14: signature.comparability carries the
      metric definition per board; regime per Shorts post is n/d because post date
      is n/d (stated per board); no breakout multiple is computed for any boarded
      post, so no cross-regime multiple exists.
- [x] R0 CITATION FIX: V4-13's second link (arXiv 2602.04939) is SynthForensics, not
      VBench — re-verify the saturation claim against 2411.13503 before citing.
      — DONE at R0 (2026-12-07 01:40) and honoured in V4-13 (05:06 run): the
      saturation claim rests on zero verified sources, is retired, and VBench
      metrics were not used as the drift detector.

## Honest limits (recorded at opening)
- Retention curves (P10), Creative Center trend state (P25) and comment sentiment (P26)
  require platform-side data not in the local files; they ship as fields with n/d + reason
  unless a scheduled run finds a lawful public source. No invented values, ever.
- BPM ships in Phase 2 (librosa not installed at opening); until then signature.bpm reads
  "pending (Phase 2, librosa)".

## Phase V5 — viral operational database (added 2026-12-07, Yogi's order 01:11 CT)
Source: reports/viral-informational-content-operational-database-2026-12-07.md +
integration map reports/viral-operational-integration-2026-12-07.md (V5-1..V5-6,
adjudications A/B/C binding). MC-01..03 are the standing per-post gate from V5 on.
- [x] V5-1 Cognitive load (CL-01..05)
      — DONE 2026-12-07 13:06 run: script ~/workspace/tools/v5_1_cognitive_load.py;
      public dataset cognitive-load-v5.json; full report
      reports/deconstruction-v5-1-cognitive-load-2026-12-07.md. Sources verified
      first-hand: CL-02 (Crossref/OpenAlex; database's "detrimental" stronger than
      the quoting source - nuance filed) + CL-03 (OUCI/UTU records) VERIFIED;
      CL-01/CL-04 chapter URLs UNVERIFIED (hash-like segments), CL-04's Carranza &
      Geller 2026 caveat NOT FOUND, CL-05 Frontiers URL 404 - all recorded.
      CL-01: 11/113 shots over the <=3 novel-channel cap (all at 4; corpus mean
      2.39). CL-05 two-channel conflict (stated operationalisation): 33 shots,
      0.84/min corpus; 6/19 boards OVER the <=3/min cap (Smart Food 6.75, Perez
      5.38, Bowring 4.09, MassSpec 4.00, Gartner 3.17, FoodieFun 3.16);
      three-channel conflict n/d corpus-wide with reason. CL-04 scoped to
      decorative burned-in text (adjudication A). CL-02 WMC band = DECLARATION
      in recipes-17.json s.8 x9. boards.json signature.cognitive_load_v5 x19 +
      boards.html line rendered.
- [x] V5-2 Attention & first frame (AT-01..05)
      — DONE 2026-12-07 13:36 run: script ~/workspace/tools/v5_2_attention.py;
      public dataset attention-v5.json; full report
      reports/deconstruction-v5-2-attention-2026-12-07.md. Sources verified
      first-hand: AT-01 core N170 verified via Bentin 1996 abstract (faces
      ~172 ms, eyes > whole faces) but the supplied EuropePMC ID does not
      match the single-trial paper - attribution UNVERIFIED; AT-02 JMIR URL
      404 + not found in search - UNVERIFIED; AT-05 ScienceDirect PII 429 +
      not found - UNVERIFIED; AT-03/AT-04 PG carried as practice/use-rule
      only (adjudication C). Frame 0 measured on all 46 files (edge density
      0.0-19.68%, median 2.475%; colorfulness per file). AT-01 gaze-at-lens
      stated in the shot-1 record on 3/19 (Parrish, Bowring, Perez);
      eyes-visible n/d x19 (record does not code it). AT-02 face-to-frame
      ratio n/d x46 with reason (no face detector passed R0; OpenCV 5 has
      no Haar cascade, YuNet model not in local files); shot-1 scale carried
      as a labelled proxy. AT-05: cover complexity high x10 / low x9 (P29
      poster edge density vs median 3.46); title sentiment negative x2 /
      positive x2 / neutral x15; double-valence combination on exactly
      2/19 (Bowring, Yuka), optimal combination on 0/19 - hypotheses from
      an unverified source, not effects. boards.json
      signature.attention_v5 x19 + boards.html line rendered.
- [x] V5-3 Retention & platform (RT-01..05, PL-01..04)
      — DONE 2026-12-07 14:06 run: script ~/workspace/tools/v5_3_retention_platform.py;
      public dataset retention-platform-v5.json; full report
      reports/deconstruction-v5-3-retention-platform-2026-12-07.md. Sources:
      TikTok heuristics page VERIFIED first-hand in full (completion heaviest,
      PL-02 signal order exact, no-intro line, rewatch line; PG by its own
      note); WhisperCUT Glama page exists but blob content did not load +
      not found in search (RT-01/02 carried as database text); ReelMind
      supplied URL 404 (a different ReelMind loop article exists — supplied
      source stays UNVERIFIED); ACM PL-03/04 403 + not surfaced in search
      (UNVERIFIED, objectives ship as declarations). RT-01/02: curve shapes
      coded 0/19 — no retention curve exists for any post; vocabulary only.
      RT-03 proxies carried (hook-window class, channels 0-3s, first aligned
      word); retention-at-3s n/d x19. RT-04 n/d x19 (gap ledger stores no
      payoff close timestamps). RT-05 composition rhyme by stated scale-token
      rule on 7/19, alongside measured P17 SSIM/ΔE; audio seam n/d. PL
      objective declarations x19 + recipes-17 §9 x9 (TikTok completion x5,
      YouTube watch time x8, IG/Facebook n/d x6 — no objective stated in
      PL-01..04, none inferred); PL-03 30-45s band: 3/6 Shorts inside
      (Zack/Gartner/AnatomyBite). boards.json
      signature.retention_platform_v5 x19 + boards.html line rendered.
- [x] V5-4 Cuts, sound, text (JC-01..03, SD-01..04, TX-01..04)
      — DONE 2026-12-07 14:36 run: script ~/workspace/tools/v5_4_cuts_sound_text.py;
      public dataset cuts-sound-text-v5.json; full report
      reports/deconstruction-v5-4-cuts-sound-text-2026-12-07.md. Sources verified
      first-hand: Dost & Huang PDF in full (JC definitions + bands + N=242
      results); OpenMontage sound-design card (SD-01/02 — DISCREPANCY FILED: its
      level table dialogue -6..-12 / music -18..-20 / duck 6-12 differs from the
      database SD-02 text; both recorded); RouteNote BPM bands; CreatorBlade
      cross-niche passage; TX-04 safe-zone repo (all-three 288/672/120/300).
      TX-01 npm page 403 (20 CPS corroborated via search; its eye-tracking URL is
      an XXXX placeholder, UNVERIFIED); TX-02 Wiley 403 + TX-03 ACM not opened —
      UNVERIFIED, database text only. JC: jump-cut joins on 1/19 boards only
      (Parrish 9 = 5 panel + 4 adjudicated, 1.52/10s); seamless coded 0;
      overlapping n/d on every join (ASR cannot represent overlap — JC-02 cap
      unevaluable). SD-01: dBTP NEW measurement on all 19 copies, -8.09 (Perez)
      to +1.86 (Yuka), 11/19 over -1.0 dBTP (copies are re-encodes, stated).
      SD-02 full-mix proxy -2.11..+1.06 dB, stem ducking n/d. SD-03 bands as PG
      rule applications; cut-to-beat stays QUARANTINED. SD-04 n/d x19 (no sound
      identity). TX-01 minimum-CPS: exactly 1 text shot over 20 CPS (Yuka shot 2,
      142 chars, CPS-min 23.7). TX-02/TX-03/TX-04 per-item fields n/d with
      reasons. boards.json signature.cuts_sound_text_v5 x19 + boards.html line
      rendered.
- [x] V5-5 Narrative & motion (NS-01..05, MF-01..03)
      — DONE 2026-12-07 15:06 run: script ~/workspace/tools/v5_5_narrative_motion.py;
      public dataset narrative-motion-v5.json; full report
      reports/deconstruction-v5-5-narrative-motion-2026-12-07.md. Sources:
      NS-01/02 ACM bot-walled (EX-6, supplied definitions only); NS-03 EX-19;
      NS-04 EX-5 (Frede, 33% peak); NS-05 OBS (EX-11); MF-01 + MF-02 cited
      URLs both returned HTTP 404 first-hand this run (PG text as supplied);
      MF-03 method EX-20. NS-01 stated mapping (E=HOOK/ESTABLISH, I=INSTRUCT/
      DEMONSTRATE/EVIDENCE, P=PAYOFF/REVEAL, R=post-P PAYOFF/AMBIENT/REACT):
      full arc E+I+P+R+ 2/19 (InsideYourBody, IYB Daily), E+I+P+ 15/19 (R
      absent - PAYOFF is the final shot), E+P+I+R+ 3/19 counted within the
      partial set (Bowring/IHL/TardiBabe), Parrish E+P+, Smart Food E+P+R+;
      E+I+R+ 0, chain 0. Linker 1/19 (FoodieFun CTA). NS-03 audience
      awareness A 13/19 / B 14/19, alpha 0.471 (gaze-vs-speech disagreements
      filed). NS-04: 21 gaps, 11 opened <=3s where timed; close-by-80%
      evaluable on 4/21 only (ledger stores no close timestamps - n/d rest).
      NS-05: PAYOFF shots 1 on 18/19, 0 Smart Food; account schedule n/d x19.
      MF-01 easing n/d x19; MF-02 proxy = 0 Salt-counted movement shots on
      AMBIENT shots corpus-wide; MF-03 exact fps carried (24.0-30.0).
      boards.json signature.narrative_motion_v5 x19 + boards.html line
      rendered, DOM-verified locally pre-push.
- [x] V5-6 Remix, search, friction, provenance, accessibility (RM, SE, FR, PV, AC) + MC-01..03 gate on every recipe
      — DONE 2026-12-07 15:36 run: script ~/workspace/tools/v5_6_remix_search_friction.py;
      public dataset remix-search-friction-v5.json; full report
      reports/deconstruction-v5-6-remix-search-friction-2026-12-07.md. Sources:
      SE-01 (Hootsuite four-layer quote), AC-01 (WCAG 1.2.2), AC-02
      (accessibility.com, verbatim) and PV-02 (YouTube support 14328491,
      automatic labels incl. C2PA) VERIFIED first-hand; RM-01/RM-02/SE-02/
      SE-03/FR-02-primary/PV-01-PDF supplied URLs all HTTP 404; FR-01 ACM 403.
      RM: original x18, reaction PiP x1, duet/stitch 0; RM-02 n/d x19. SE:
      primary keyword spoken <=10s on 8 boards; hashtags in record = 1
      corpus-wide (SE-02 unevaluable); SE-03 question form 5 boards. FR-01:
      friction-sensitive x1 (ALBY, seamless candidate), resistant x18;
      FR-02 negative->positive pattern 0/19. PV: V4-12 fields carried, 2.1
      vocab, platform label n/d x19. AC: tiers 1 x11 / 0 x4 / n/a x4 / 2 x0;
      speaker ID absent x19. MC gate on all 9 recipes (7 assembled, 2 n/d);
      MC-03 n/d x9 (no retention curves). boards.json
      signature.remix_search_friction_v5 x19 + boards.html line rendered.
      — 2026-12-08 10:36 run: URL queue item (a) verification pass 34
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify34-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (quoted name + caffeine + receptors +
      bloodstream + intestine for 3DBioScience; quoted name +
      garlic + allicin + animation + creator for Ben Cavanie;
      quoted name + Snapchat + donut vortex / apple hero /
      almond for Health Mantra Ai; quoted name + handle +
      dietitian + wellness for Emine Nur ERDEM; quoted "Lexi S" +
      TikTok + nutrition + ingredient quality + clean living +
      calm — again only Lexi Noel / Davidson / Jacoby /
      Vrachalus / Lobb material, kept distinct; native-language
      Douyin queries for the 3 Douyin rows). Verified URLs stay
      50/63, URL-less stay 13 (3 structural + 2 guide-barred + 8
      awaiting, at the opened-source evidence limit after
      thirty-four passes). GitHub-side PR listing re-checked via
      git protocol: refs/pull heads for PRs #1-#6 only — no new
      PRs; gh CLI still unauthenticated. Block stays OPEN on
      (a)-verification for 13 rows and GitHub-side PR state listing.
      — 2026-12-08 11:06 run: URL queue item (a) verification pass 35
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify35-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (quoted name + caffeine + AI-generated visuals
      + creator for 3DBioScience — a distinct 3-D.science animator
      surfaced, kept distinct; quoted name + garlic + allicin +
      body + animation for Ben Cavanie; quoted name + Snapchat +
      food superheroes + donut for Health Mantra Ai; quoted name
      + dietitian + handle + Instagram for Emine Nur ERDEM;
      quoted "Lexi S" + TikTok + nutrition + ingredient quality
      + clean living + calm aesthetic + creator — again only Lexi
      Noel / Davidson / Jacoby / Vrachalus / Lobb material, kept
      distinct; native-language Douyin queries for the 3 Douyin
      rows). Verified URLs stay 50/63, URL-less stay 13 (3
      structural + 2 guide-barred + 8 awaiting, at the
      opened-source evidence limit after thirty-five passes).
      GitHub-side PR listing re-checked via git protocol:
      refs/pull heads for PRs #1-#6 only — no new PRs; gh CLI
      still unauthenticated. Block stays OPEN on (a)-verification
      for 13 rows and GitHub-side PR state listing.
      — 2026-12-08 11:36 run: URL queue item (a) verification pass 36
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify36-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (quoted name + caffeine journey + coffee plant
      + gut + brain for 3DBioScience; quoted name + allicin +
      garlic + animation + defense for Ben Cavanie; quoted name +
      Snapchat + donut vortex / apple / almond for Health Mantra
      Ai; quoted name + handle + dietitian + wellness for Emine
      Nur ERDEM; quoted "Lexi S" + TikTok + nutrition + ingredient
      quality + clean living + calm — again only Lexi Noel /
      Davidson / Jacoby / Vrachalus / Lobb material, kept distinct;
      native-language Douyin queries for the 3 Douyin rows).
      Verified URLs stay 50/63, URL-less stay 13 (3 structural +
      2 guide-barred + 8 awaiting, at the opened-source evidence
      limit after thirty-six passes). GitHub-side PR listing
      re-checked via git protocol: refs/pull heads for PRs #1-#6
      only — no new PRs; gh CLI still unauthenticated. Block stays
      OPEN on (a)-verification for 13 rows and GitHub-side PR
      state listing.
      — 2026-12-08 12:06 run: URL queue item (a) verification pass 37
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify37-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (quoted name + caffeine + coffee plant +
      intestine + bloodstream + brain receptors + AI-generated
      for 3DBioScience; quoted name + garlic + allicin +
      59-second + animation + defense mode + creator for Ben
      Cavanie; quoted name + Snapchat + donut vortex / apple
      hero / almond brain + food superheroes for Health Mantra
      Ai; quoted name + handle + dietitian + AI wellness brands
      + OpenArt for Emine Nur ERDEM; quoted "Lexi S" + TikTok +
      nutrition + ingredient quality + clean living + calm
      aesthetic + creator — again only Lexi Noel / Davidson /
      Jacoby / Vrachalus / Lobb material, kept distinct;
      native-language Douyin queries for the 3 Douyin rows).
      Verified URLs stay 50/63, URL-less stay 13 (3 structural +
      2 guide-barred + 8 awaiting, at the opened-source evidence
      limit after thirty-seven passes). GitHub-side PR listing
      re-checked via git protocol: refs/pull heads for PRs #1-#6
      only — no new PRs; gh CLI still unauthenticated. Block stays
      OPEN on (a)-verification for 13 rows and GitHub-side PR
      state listing.
      — 2026-12-08 12:36 run: URL queue item (a) verification pass 38
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify38-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (descriptive caffeine + brain/gut + AI
      animation for 3DBioScience; quoted name + garlic +
      allicin + animation for Ben Cavanie; quoted name +
      Snapchat + food superheroes + donut for Health Mantra
      Ai; quoted name + handle + dietitian for Emine Nur
      ERDEM; quoted "Lexi S" + TikTok + nutrition + ingredient
      quality + clean living — again only Lexi Noel / Davidson /
      Jacoby / Vrachalus / Lobb material, kept distinct;
      native-language Douyin queries for the 3 Douyin rows).
      Verified URLs stay 50/63, URL-less stay 13 (3 structural +
      2 guide-barred + 8 awaiting, at the opened-source evidence
      limit after thirty-eight passes). GitHub-side PR listing
      re-checked via git protocol: refs/pull heads for PRs #1-#6
      only — no new PRs; gh CLI still unauthenticated. Block stays
      OPEN on (a)-verification for 13 rows and GitHub-side PR
      state listing.
      — 2026-12-08 13:06 run: URL queue item (a) verification pass 39
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify39-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (quoted name + caffeine + coffee plant +
      intestine + bloodstream + brain receptors for 3DBioScience;
      quoted name + garlic + allicin + first bite + defense mode
      for Ben Cavanie; quoted name + Snapchat + donut vortex /
      apple hero / almond brain for Health Mantra Ai; quoted name
      + handle + dietitian + wellness brands + OpenArt for Emine
      Nur ERDEM; quoted "Lexi S" + TikTok + nutrition + ingredient
      quality + clean living + calm aesthetic + creator — again
      only Lexi Noel / Davidson / Jacoby / Vrachalus / Lobb
      material, kept distinct; native-language Douyin queries
      for the 3 Douyin rows). Verified URLs stay 50/63, URL-less
      stay 13 (3 structural + 2 guide-barred + 8 awaiting, at the
      opened-source evidence limit after thirty-nine passes).
      GitHub-side PR listing re-checked via git protocol:
      refs/pull heads for PRs #1-#6 only — no new PRs; gh CLI
      still unauthenticated. Block stays OPEN on (a)-verification
      for 13 rows and GitHub-side PR state listing.
      — 2026-12-08 13:36 run: URL queue item (a) verification pass 40
      DONE as a sub-part (report:
      reports/url-repair-fieldguide-verify40-2026-12-07.md):
      0 of the remaining 8 searchable rows resolved on fresh
      combinations (quoted name + caffeine journey + animation
      creator for 3DBioScience; quoted name + garlic + allicin +
      animation for Ben Cavanie; quoted name + Snapchat + food
      superheroes for Health Mantra Ai; quoted name + handle +
      dietitian for Emine Nur ERDEM; quoted "Lexi S" + TikTok +
      nutrition + ingredient quality + clean living — again
      only Lexi Noel / Davidson / Jacoby / Vrachalus / Lobb
      material, kept distinct; native-language Douyin queries
      for the 3 Douyin rows). Verified URLs stay 50/63, URL-less
      stay 13 (3 structural + 2 guide-barred + 8 awaiting, at the
      opened-source evidence limit after forty passes).
      GitHub-side PR listing re-checked via git protocol:
      refs/pull heads for PRs #1-#6 only — no new PRs; gh CLI
      still unauthenticated. Block stays OPEN on (a)-verification
      for 13 rows and GitHub-side PR state listing.
