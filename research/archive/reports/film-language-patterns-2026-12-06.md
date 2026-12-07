# Film language, editing patterns, and the documentation gaps — Dec 6, 2026

Research pass ordered by Yogi (Dec 6, 2026, late): add screenshots/images wherever a post
is listed; discover patterns of editing and shots across the boarded posts; identify
where film language and video-editing language need researching, and research how to
document these posts better.

Method: every candidate image was downloaded and read personally before use (two
rejected, §2); patterns were computed from boards.json (19 boards, 113 panels) with a
counting script, not estimated; film-language gaps were researched against published
film-studies and short-form craft sources (§5) and checked against the board's actual
field set in boards.json and its Standard.

## 1. Images — what was added, and the verification rule applied

Rule kept from the board's own standard: an image is used only when it is verified to
be the post (or the persona in a documented post) — read by Muse personally before use.
Misattribution is the failure mode this board has already caught once (the More-section
frame-check sweep), and it caught another one in this pass (below).

- **Most Viral leaderboard (index.html):** thumbnail added to every row whose post has a
  verified still on the board — 9 of 12 (the three without are AI posts with no verified
  still; see §2). Also fixed: 11 stray duplicate leaderboard rows (the pre-AI ranking)
  were sitting outside the leaderboard container, rendering as an orphan list — removed.
- **Accounts table (index.html):** thumbnail column added; 48 of 149 rows now carry the
  still of their listed post — the 20 flagship posts (posters/, card 3 = the garlic
  infographic itself), the 25 More-section posts (posters/ by video number, mapped by
  account name), and 3 AI accounts with verified stills. The remaining rows list posts
  for which the board holds no copy; no image was invented for them.
- **AI persona cards 21–28 (index.html):** previously text-only — the only post
  listings on the board with no image at all.
  - Card 21 Yang Mun: two stills via AIPopDB (temple-doorway saffron-robe shot;
    temple-hall blue-robe variant, Buddha statue behind) — both read and matched
    against the card's documented setups before use.
  - Card 24 Ken Remedie: the CreatorHouse thumbnail of the exact documented reel —
    the 0:02 beat, kettle over raw chicken, caption mid-sentence. Exact-post frame.
  - Card 28 Melanskia: two stills — an AIPopDB post frame (white covering, spectacles,
    torso-mannequin props) and Amish America's screen-grab of an actual post
    (herb-pantry shot, "it traps those toxins in fat cells", DM-guide reply visible).
  - Cards 22, 23, 25, 26, 27: a labelled "No verified still" note on each card, naming
    the documented shot and why no still is shown (see §2).
- **Boards page:** panels and board icons already carry frames; no change needed there.
  A "Patterns" section was added to boards.html (summary of §3–§4).

## 2. The five AI posts with no verified still — and a caught mis-scrape

- WellnessMaddie (22): AIPopDB publishes two "images from Instagram" for her. Read
  personally: one is a blank white door with a play button; the other is an unrelated
  car-wash reel ("I am your new neighbor next door"). Both rejected — the source's
  scrape is wrong, and using either would have put a wrong post on the board.
- Mother Satori (23): documenting sources (Tilbury video, VerifiedHer, post summaries)
  publish no still. A YouTube download route for the Tilbury segment was attempted
  (yt-dlp, three configurations) and blocked by YouTube's JS challenge — recorded as
  attempted and failed, not worked around.
- Vitality Sphere (25): Indicator/NDR embed a compilation video but publish no still.
- Emilio Vega (26): Maldita publishes no still of the ear post.
- Nico Reeves + Marlon Cade (27): Upworthy embeds the videos, publishes no stills.

## 3. Patterns measured across the 19 boards (boards.json, 113 panels)

Computed from the board data itself, Dec 6, 2026:

- **Shot size:** CU 32, MS 23, MCU 12, ECU 11, FS 11, split-screen MCU 8, CU→ECU 5, rest
  single digits. Close family (CU+ECU+MCU) = 55/113 (49%); WS = 1/113. The field is
  shot at arm's length; environment is nearly absent.
- **Angle:** Frontal 64, eye level 27 (81% combined); overhead 2, profile ~2, n/d 5.
- **Camera:** static family (static, locked-off, static CGI/graphic/still/video-call
  variants) is the majority; handheld 13 (concentrated in Parrish); CGI push-in ~8;
  slow zoom on AI stills 3. Subject/process motion substitutes for camera motion.
- **Transitions:** CUT 64, END 19 (one per board), CONT-family 27 (CONT 10, section
  beat 7, overlay beat 5, plus dissolves 3, jump cuts 5). The CONT share is the finding:
  over a fifth of "shots" are beats inside a continuous take or process.
- **Panel (beat) duration:** median 9 s, mean 20.9 s, range 2–120 s. Long-form boards
  (Carvalho 873 s/10, ALBY 367 s/8, FoodActions 251 s/10, FSB 216 s/4) drag the mean;
  short boards (≤60 s) run panel ASL 4.1 (Bowring) to 15 s (MassSpec).
- **Text:** 31/113 panels no on-screen text. Dominant text system in the AI/swarm tier:
  word-by-word burned captions with one-word highlight.
- **Dialogue:** 27/113 panels silent. **Sound: music n/d on 113/113 panels** — the
  largest single documentation hole on the boards.
- **Ten recurring forms:** CGI descent; talking head + prop hook; evidence lecture
  (document on screen); reaction stack; instrument beauty gallery; verdict walk;
  locked-off decision tree; split-screen interview; AI-image slideshow under narration;
  handheld home video with jump cuts between steps.

## 4. Where the film / video-editing language needs research — and what the research says

Researched Dec 6, 2026 (sources in §5). The board's current field set (size, angle,
camera, action, staging, dialogue, text, sound, transition, continuity) is a good
storyboard set. The gaps, in the order they should be closed:

1. **Shot vs beat vs take (measurement validity).** Salt/Cinemetrics: a shot is one
   uninterrupted take; ASL = runtime ÷ shot count, quoted with the median (MSL) and
   variation, because the mean hides rhythm (Kane ASL 11.4 s but median 4.8 s). Our
   panels mix shots and beats, so our durations are beat lengths. Fix: log true cut
   counts (discontinuities) per video — Parrish already has one (16 in 59 s) — and
   report ASL + MSL for the short boards separately from long-form.
2. **Editing relations and join taxonomy.** Bordwell's four relations (graphic,
   rhythmic, spatial, temporal) and the named joins — match on action, eyeline match,
   graphic match, cutaway, insert, reaction shot, crosscutting — replace the coarse
   CUT/JUMP/DISS/CONT field. Special case for this field: a CGI morph is not a cut,
   and a descent is a spatial construction, not coverage.
3. **Continuity system.** 180° axis, 30° rule, screen direction, eye trace, Murch's
   Rule of Six as a cut-quality ladder (emotion > story > rhythm > eye-trace > 2D >
   3D). Rarely load-bearing in single-subject vertical video; load-bearing in the
   interview and reaction-stack boards. For AI posts the question inverts — generator
   continuity: object permanence and drift (11-stripe flag, cabinet colours, tattoo
   designs) deserve a first-class drift log per account, not prose inside "the tell".
4. **Camera movement taxonomy.** Separate pan/tilt/truck/pedestal/arc (camera moves),
   zoom and digital punch-in / Ken Burns (lens or post moves), and subject/process
   motion. Salt tabulates movement per shot the same way as scale; we should too.
5. **Sound language.** Diegetic/non-diegetic, VO, music bed, SFX, silence, sound
   bridge, J/L cuts. Currently n/d on every panel — build this field first. Method
   question to research further: identifying music beds in short posts (platform
   audio-library IDs vs listening) so "music: n/d" can retire.
6. **Retention-editing grammar (the short-form dialect).** Craft sources converge:
   first frame is the hook (motion underway, face or result, ≤~8 words of text; no
   logo/title card); a visual change every 1–3 s; pattern interrupts every 3–5 s and
   a mode switch near the midpoint; captions as kinetic typography, 1–4 words timed
   to speech; cut on meaning, not on a metronome. Log per post: hook frame, visual-
   change rate, interrupt points — alongside, not instead of, the film fields.
7. **Composition and light.** Centre vs thirds, headroom/lead room, staging in depth;
   key/practical light and palette. Currently flagship-only staging notes, no lighting
   field at all.
8. **Documentation format.** Converge on (a) the two-column AV script (picture |
   sound) for script+shot documentation, and (b) the professional shot-list field set
   (shot no., scene, size, angle, movement, lens, description, notes, sound, duration,
   transition). Our boards map onto most of it; the missing columns are sound detail,
   lens/focal behaviour (mostly n/a for phone/CGI — log "n/a, phone/CGI" honestly),
   and true shot numbers distinct from beat numbers.

## 5. Sources

- Barry Salt, "Statistical Style Analysis" / Cinemetrics (Univ. of Chicago) —
  ASL definition and quoting, shot-scale categories, camera-movement tabulation.
  https://cinemetrics.uchicago.edu/article/9890e39c-ead0-49ff-a800-37d83723836a
- DFI Rentals, "Average Shot Length in Film" — ASL vs median vs variation; Cutting's
  samples; Bordwell's intensified continuity ranges.
  https://www.dfirentals.com/news/average-shot-length-in-film-citizen-kane-to-today
- HSM University FILM-101 Lesson 6, "Editing I: continuity editing" — the four
  relations, 180° system, eyeline match, analytical editing.
  https://hsmuniversity.org/us/course/film-101-introduction-to-film-studies/lesson-6-editing-i-continuity-editing
- HSM University FILM-220 Lesson 5, "Rhythm, pacing and timing" — ASL measurement,
  rhythm shape over a sequence.
  https://www.hsmuniversity.org/us/course/film-220-film-editing/lesson-5-rhythm-pacing-and-timing
- Tools for Film, "How to Write a Shot List That Your Crew Will Actually Use" —
  shot-list fields and size/angle/movement abbreviations.
  https://www.toolsforfilm.com/blog/how-to-write-a-shot-list
- High Standards (NZ), "Storyboards, scripts and shot lists" — storyboard panel
  contents; the two-column AV script.
  https://highstandards.co.nz/subjects/media-studies/2/design-and-plan-a-media-product/planning-documents/storyboards-scripts-and-shot-lists
- Komet Media, "Pacing and Cuts for High-Retention Short Video" — first-3-seconds
  drop-off, pattern interrupts every 3–5 s, cut frequency by length.
  https://www.kometmedia.com/tutorials/pacing-and-cuts-for-high-retention-short-video
- Lynx Media Group, "Short-Form Video Editing: What Keeps Viewers Watching" —
  retention editing, first frame, captions, b-roll as pattern interrupt.
  https://lynxmediagroup.org/short-form-video-editing.html
- HyperFrames research notes, "Short-Form Vertical Editing & Kinetic-Typography
  Rules" — energy-based pacing, midpoint interrupt, internal changes in held shots.
  https://github.com/rajan-grimbyte/hyperframes-video-agent/blob/HEAD/docs/research/scene-redesign/youtube-shortform-editing.md
- Image sources: AIPopDB (Yang Mun, Melanskia photos; WellnessMaddie images checked
  and rejected), CreatorHouse (Ken Remedie reel thumbnail), Amish America (Melanskia
  screen-grab). All downloaded into the watch-board repo under ai-posters/ with
  captions naming the source on the cards.
