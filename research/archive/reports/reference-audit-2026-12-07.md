# Reference audit — both frameworks' sources, pulled and read first-hand
Date: 2026-12-07 (00:50-01:05 CT), on Yogi's order. Method: browser.open on the supplied
URLs themselves. Verdicts below are from the pages, not from the proposals' summaries.

## Read and verified (operative content extracted)
- Shotstack VFR guide: r_frame_rate vs avg_frame_rate quick check (>1% divergence =
  variable); frame-duration counting = sure check; vfrdet counts CHANGES (a low count
  still means VFR); a timestamp-ignoring tool played a 12s clip in 9.33s with audio
  2.67s adrift — the cost of grid assumptions, quantified.
- Salt, Statistical Style Analysis (Cinemetrics): ASL to 1 decimal (2 if <2s); reverse
  angles = camera-direction changes >90deg, as % of shots; POV as % of transitions;
  inserts as % of shots; scale + movement normalized to a 500-shot film; movement counts
  only pans/tilts >10deg (reframing excluded); transfer-cropping shifts scale categories
  (Deep Blue Sea Super-35 case) — copy framing is an analytic variable.
- Tsivian/Redfern/Salt, "Median or Mean": the mean is outlier-sensitive; the median alone
  also misleads (two films, MSL 5.1, different distributions); Salt: long takes can be
  "the very thing that makes this film special". Resolution: report distributions;
  outliers are candidate signatures, not noise.
- Grzenkowicz & Wildfeuer (DSH 40(4), 2025; corpus = 20 TikToks): multi-level scheme,
  formal + functional tiers; the premise is that semiotic modes change OUT OF SYNC.
- MovieShots (Rao et al.): scale = amount of subject figure in frame; movement decided
  from BACKGROUND motion (subject motion separated); 5 scales/4 movements; even so,
  close-up is the least reliable class (~84.5% per V4's reading of the supplement).
- inaVAMOS (PyPI, read in full): independent speech/music detectors every 20ms ->
  speech / music / speech+music / other; VAD F1 97.1, music F1 92.9 (held-out sets);
  ~30x realtime on laptop CPU; models ~80MB; Pantagruel RESEARCH-ONLY license — a real
  constraint the R0 gate must record. inaSpeechSegmenter labels speech-over-music as
  speech only, which depresses its music recall — the two tools are not interchangeable.
- WhisperX (readme, read in full): utterance timestamps "can be inaccurate by several
  seconds"; tokens without dictionary characters ("2014.", "GBP13.60") CANNOT be aligned
  and get no timing; overlapping speech handled poorly; diarization needs an HF token
  and a gated pyannote model (user agreement) — speaker ID has a licensing gate, not
  just a compute cost. Alignment models are language-specific.
- Estonian study (Paekivi & Karjus, arXiv 2606.16053, read at length): 9,654 videos,
  30 accounts, 77 variables/11 blocks; engagement counts are cumulative snapshots;
  controls = followers (scrape-time snapshot) + video age; MOST variables not associated
  with success; gains over baselines "modest but consistent"; reliability gradient is
  the finding (perceptual variables reliable; deeper constructs hard for humans AND
  machines). Corpus = Estonian BRAND accounts — scope limit for health-creator claims.
- Tubefilter (2025-03-26): from 2025-03-31 YouTube Shorts views count any start/replay,
  no minimum watch time; the old metric survives as "engaged views" (Partner Program).
- Murch Rule of Six (UT Austin course wiki, secondary): the six + percentages + sacrifice
  order confirmed as transcribed; still a secondary source for a primary-text claim.
- FRAPA services page: the bible is "a cross between a DIY manual, passport and style
  guide"; forensic detail standard; bibles used to establish formats as dramatic works
  (UK High Court 2016) — the bible is a legal instrument, not only a how-to.
- Metapicture (UvA DARE record): enrichment principles = metadating, disaggregation and
  reaggregation, readability; outputs = megapicture, scene-by-scene timeline, video stack.
- Loewenstein 1994 (abstract via Stafforini, verbatim APA record): curiosity =
  cognitively induced deprivation from a perceived knowledge gap; salient traits =
  intensity, transience, impulsivity, and TENDENCY TO DISAPPOINT WHEN SATISFIED.
- IPTC Digital Source Type: scheme exists, 20 terms, QCodes + downloadable JSON/LD;
  the term list itself is JS-rendered and did not enumerate in text fetch — use the
  JSON download for term-level work, not the web page.

## Fetch failures / partial verification (recorded, not papered over)
- Bordwell POV article (pov.imv.au.dk): domain blocked to the text fetcher.
- ACM hook/churn study: 403.
- Loewenstein CMU PDF: no extractable text (abstract verified via the supplied mirror).
- VBench (arXiv 2411.13503): fetch timed out. AND a citation catch: V4-13's second link
  (arXiv 2602.04939) resolves to SynthForensics, a deepfake-DETECTION benchmark — not a
  VBench/drift paper. The saturation claim therefore rests on one partially-verified
  source; R0 must re-verify before the drift block cites it.
- PySceneDetect docs landing page: version index only; detector specifics rest on the
  GitHub/docs deeper pages (queued for R0).

## Dimensions needing more careful integration (the audit's conclusions)
1. COPY FRAMING: every scale/movement code describes a re-encoded, sometimes excerpted
   copy. Salt's transfer caution + his >10deg movement threshold must govern CAMERA
   coding; scale fields carry a "relative to copy" qualifier. (Affects P11, V4-5.)
2. DISTRIBUTIONS, NOT POINTS: extend the temporal-shape treatment (CV/sigma/shape) to
   speech rate and scale dwell; treat outliers as candidate signatures. (P4/P11/P15.)
3. TIER ASYNCHRONY: modes change out of sync (Perez: 1 shot, dozens of text events).
   Per-shot attribute tables structurally cannot hold this; tiers must become
   independent timelines (ELAN/OTIO). This is the deepest remaining structural gap.
   (V4-4 supersedes the per-shot model; P13/P22 inherit it.)
4. DETECTOR EPISTEMICS: scene scores as graded evidence (max score, counts at three
   thresholds, two detectors, human adjudication labels) — retire binary "uncut".
   (V4-2; corrects deepest-audit language.)
5. SEGMENTATION BEFORE TRANSCRIPTION CLAIMS: "no speech" currently = Whisper silence.
   inaVAMOS gives an independent speech/music/other timeline; its research-only
   license and CPU cost are now known quantities for the R0 feasibility gate. (V4-6.)
6. WORD-TIMING LIMITS ARE BINDING HERE: numeral-heavy scripts (Perez doses, Carvalho
   statistics) hit WhisperX's unalignable-token limit exactly; overlap (Gartner reaction
   audio) hits the other. Word-level claims must carry the limit. (V4-6/V4-7, P20.)
7. GAP QUALITY: closure is not success — Loewenstein's disappointment clause requires
   a payoff field (pays off / deflates / reopens), not just open/close times. (V4-9.)
8. OUTCOME HUMILITY: the one large-N study read first-hand found most formal variables
   carry no engagement signal and only modest gains over size/age baselines. Our
   causal layer (predicted effects) is therefore HYPOTHESES with corpus scope, and at
   n=19 boards it can describe mechanisms only — never effects. (P16/P26/P30 s.17.)
9. METRIC ONTOLOGY: views/plays/likes are different objects, and YouTube's own
   definition changed 2025-03-31. Breakout multiples and outcome signatures are only
   valid within one metric definition + one date regime. (V4-14, P30 s.17.)
10. PRESENTATION AS ANALYSIS: megapicture + t=0 video stack are analytic instruments
    (hook comparison), not display garnish; metadating (every visual carries its
    timestamps) is a board-design rule. (V4-15, P29.)
