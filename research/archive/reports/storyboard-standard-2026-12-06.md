# Storyboard & Edit-Board Standard — Top 20 Watch Board

Version 1.0 · 2026-12-06 · Applies to: `boards.html` / `boards.json` in FoundryBell/top-20-watch-board
Source material: published professional practice, researched 2026-12-06. Every convention below names the tradition it comes from. Where a professional form does not fit a 30-second vertical post, the adaptation is stated explicitly and the reason given.

---

## 1. What this document is

Studios do not have one board format; they have four related ones, each answering a different question:

| Document | Question it answers | Tradition |
|---|---|---|
| **Storyboard** | What will each shot look like, in order? | Film/TV pre-production |
| **Layout** | Exactly where is everything in the shot — camera position, scale, eyelines, staging? | Animation production |
| **Exposure sheet (X-sheet / dope sheet)** | What is on screen on *every frame*, and for how long? | Cel/2D animation |
| **Edit decision list (EDL)** | Which pieces of source, in what order, joined how, at what timecodes? | Post-production (CMX 3600) |

A short-form vertical post is a finished film, not a plan for one — so these boards are **descriptive boards**: a storyboard's panels and fields, an EDL's timecode discipline, an X-sheet's timing honesty, and layout's staging vocabulary, applied after the fact to document how a published post is actually built. The closest editorial analogue is the **paper edit / selects log**: a written, timecoded record of chosen material from which structure can be studied and rebuilt (editorial practice: logging → selects → paper edit → assembly; see §9 sources).

## 2. Panel and numbering conventions

- **One panel per shot.** A new panel begins wherever the audience is shown something new: a cut, a new framing, a new speaker, a reaction, a detail, or a camera move that changes what we see. (Film storyboard practice — a panel per shot or per important moment inside a long shot.)
- **Continuous shots get panels per beat.** Where a single uncut shot contains distinct staged beats (a CGI morph, a locked-off take with changing overlay cards), each beat is panelled and the TRANSITION field reads `CONT` (continuous), so the board never pretends a cut exists. This follows the storyboard rule that a long shot may need several panels, and the X-sheet rule that timing beats inside a shot are still written down.
- **Numbering:** `SC` (scene) is always 1 for these single-sequence posts; `SH` numbers run in story order across the post (01, 02, 03…). A shot inserted later takes a letter suffix (03A) rather than renumbering the board — the same convention shot lists use (12-2A for an added shot).
- **Panel image:** one representative frame per shot, extracted from the actual video file at the shot's midpoint. In production boards the panel is a drawing at delivery aspect ratio; here the frame *is* the drawing, at the delivered 9:16.

## 3. Fields — definitions and rationale

Every panel carries the fields below, in this order. A field is populated only where the footage supports it; otherwise it reads **n/d** (not documented / not derivable). No field is ever filled decoratively — that rule is the whole point of a board as evidence.

| # | Field | Definition | Source tradition |
|---|---|---|---|
| 1 | **SH / SC** | Scene and shot number (§2). | Storyboard + shot list |
| 2 | **TC IN–OUT** | The shot's in and out points on the finished post's timeline, `M:SS–M:SS`. | EDL record timecode |
| 3 | **DUR** | Duration in seconds, plus frame count at the delivery frame rate (§7). | Storyboard duration column; X-sheet frame counts |
| 4 | **TRANS** | How this shot joins the *next*: `CUT`, `CONT`, `DISS`, `END`. EDL codes (C, D, W) are the origin; words are used because boards are read by humans first. | EDL (CMX 3600) |
| 5 | **SIZE** | Shot size on the standard scale (§4), judged on the subject's share of the frame. | Storyboard / shot list |
| 6 | **ANGLE** | Camera position relative to subject: eye level, high, low, overhead/top-down, POV, OTS, inset/PiP, split-screen. Stated only when not plain eye level, or when the composite layout is the point. | Storyboard template practice |
| 7 | **CAMERA** | Movement notation (§5). In CGI, the virtual camera's move. | Storyboard camera notes; X-sheet camera column |
| 8 | **ACTION** | What happens in the shot, present tense, one or two lines, only what can be seen. | Storyboard description field |
| 9 | **STAGING / BLOCKING** | Where subjects and props sit in the frame, what moves where, eyelines, and what the arrangement makes the viewer read first. In animation panels, also the **key pose** — the extreme, story-telling pose of the beat. | Layout + staging principle (§6) |
| 10 | **DIALOGUE** | The exact spoken line or narration over this shot, quoted; "none" where there is none. | Storyboard audio row; X-sheet dialogue column |
| 11 | **TEXT** | Words that appear on screen, quoted exactly as spelled — captions, overlay cards, labels, end cards. Kept separate from DIALOGUE because in short-form posts the text is frequently a different (sometimes the only) script. | Commercial storyboard practice (line said vs on-screen text are separate fields) |
| 12 | **SOUND** | Music cue, sound effects, ambience, silence. Marked n/d where the viewing evidence does not establish it. | Storyboard audio row; commercial boards' sound field |

**Deliberately omitted, with reasons:**
- **Lens (mm).** StudioBinder's advanced templates carry lens length. For phone-shot and CGI vertical posts there is no lens metadata to report honestly, and an equivalent-millimetre guess would be decoration. Framing *feel* (tight/flat vs wide/deep) is noted inside STAGING where the image itself shows it.
- **INT./EXT. slug.** A screenplay convention carried into some templates; a 30-second post has one location beat at most, and location is stated in ACTION where it matters.
- **Source timecode (EDL).** An EDL carries source *and* record in/out because it conforms an edit from reels. These posts are single finished files; only the record (timeline) pair exists. Noted here so the omission is a decision, not an oversight.
- **Per-frame exposure data (full X-sheet).** A 59-second post at 30 fps is 1,779 rows. The board keeps the X-sheet's discipline — durations in frames, holds named as holds — without the row-per-frame bulk, which belongs to production, not documentation.

## 4. Shot-size scale

The industry scale, defined by where the frame cuts the subject (consistent across StudioBinder, MasterClass and standard references):

| Code | Name | Frame cuts at / shows |
|---|---|---|
| EWS | Extreme wide | Subject tiny in the environment; place, not person |
| WS | Wide / long shot | Whole subject plus substantial environment |
| FS | Full shot | Subject head-to-toe, nearly filling frame height |
| MLS | Medium long shot | Knees up |
| MS | Medium shot | Waist up |
| MCU | Medium close-up | Mid-chest up |
| CU | Close-up | Shoulders up; face dominates |
| BCU | Big close-up | Chin up; face fills the frame |
| ECU | Extreme close-up | A single detail — eyes, a mouth, a mechanism |

**Vertical adaptation.** The scale is defined on the subject, not the frame, so it survives rotation — but its *resting point* changes. On a phone screen a wide shot of a room reads as a small rectangle; short-form practice rests at **MCU** (chest-to-forehead) for talking subjects, uses **CU** for emotional beats and **ECU** for hooks and mechanisms, and cuts wide only to deliver information the close sizes can't (a location, a full body, a finished object) — typically returning within seconds. Boards here record the size actually used, and the header notes the account's resting size where a pattern exists. In 9:16, vertical subjects (a standing body, a digestive tract, a wound) can hold a FS where 16:9 would force a WS — the frame's height is the resource.

## 5. Camera-movement notation

Named in words next to the panel (studio practice also draws arrows; on a descriptive board of finished footage the word is the record):

- **Static / locked-off** — no movement; in animation terms a *hold*.
- **Push-in / pull-back** — camera (real or virtual) moves toward/away from subject. (Dolly in/out; a zoom is noted as zoom only where the image shows zoom, not dolly, character.)
- **Pan / tilt** — rotation left-right / up-down from a fixed position.
- **Tracking** — camera travels with or along the subject/path.
- **Handheld** — operated, with natural micro-movement; stated because in home-video posts the wobble is itself a style signal.
- **Composite** — no single camera: layered sources (animation + inset + stills). The layers are named in STAGING.

## 6. Blocking and staging vocabulary

From theatre/film staging and animation's staging principle (Thomas & Johnston, *The Illusion of Life*, 1981: staging is "the presentation of any idea so that it is completely and unmistakably clear"):

- **Blocking** — the planned placement and movement of subjects and props in the frame over the shot.
- **Key pose / extreme** — the strongest, most readable pose of an animated beat; the pose the beat would be drawn from. **Breakdown** — the pose that defines the path between two keys. Boards name the key pose in STAGING for animated shots.
- **Silhouette test** — a pose/staging reads if it still reads as a black shape. Used here as an analytic check on hooks (e.g. a tray of objects held to camera reads before any caption does).
- **One idea per frame** — staging's working rule: one mover, one read at a time. Boards note where a post obeys it and where it stacks reads.
- **Eyeline / screen direction** — where a subject looks or moves, and whether it stays consistent; in vertical posts, movement toward/away from camera and up/down the frame replaces the lateral screen direction of 16:9.
- **Levels** — in layered work (the X-sheet's cel levels; compositing), which element sits on which layer: character / inset / graphic card / background. Reaction and explainer posts are level stacks and are documented as such.

## 7. Timing conventions

- Durations are given in **seconds and frames**. The frame is animation's native unit ("cut two frames off the anticipation" is an X-sheet instruction in any software); seconds alone hide rhythm at this scale.
- These posts are delivered at ~30 fps (29.97), not film's 24. Frame counts here are computed at **30 fps nominal** from the shot's duration and marked **~**, because shot boundaries were logged on a 2–3 s viewing grid (see §8). X-sheet footage notation (feet+frames, 16 frames to a foot of 35 mm) is film-gauge bookkeeping and is not used.
- **Ones / twos / holds:** where animation holds a drawing or pose across frames, the board says so (a locked-off take is documented as one shot with beats, not chopped into fake shots).
- The board's durations must sum to the post's runtime; each video header states the runtime so the arithmetic can be checked — the commercial-board rule that a spot's shot durations add up to the spot's length.

## 8. Evidence rules (this site's addition, and its reason to exist)

Production boards are plans; these boards are records, so they carry three rules a plan doesn't need:

1. **Timings are approximate to the viewing grid.** Shots were logged from frame samples every 2–3 s of the actual files. TC values are stated to the second and marked approximate in the page note; no frame-accurate claim is made where the grid can't support it.
2. **n/d is a value, not a gap.** A field the evidence doesn't support reads n/d. An invented lens, an assumed music cue, or a guessed sound effect would make the board fiction.
3. **Quoted text is verbatim.** Captions and overlays are quoted as they appear, including hedges ("may", "known to") — in this subject matter the hedge *is* data.

## 9. How the traditions differ, and why this hybrid fits

- **Film/TV boards** assume a crew, a script, and scenes; their unit is the *setup*. A vertical post has no crew and no scene breaks — but its makers still choose sizes, moves and cuts, so the panel fields transfer intact.
- **Animation boards + layout + X-sheets** assume drawings and frames; their unit is the *pose and the frame*. Half the posts documented here are CGI or template animation, where key poses, levels and holds are literally how the work was made — this tradition contributes the most analytic vocabulary.
- **Editorial (logging/selects/paper edit/EDL)** assumes finished footage and judgement about it; its unit is the *event with timecodes*. That is exactly this site's position — finished posts, studied — so the EDL contributes the numbering and timecode spine, and the paper edit contributes the idea that a written, ordered, timecoded document is a legitimate way to understand a cut.
- **Commercial boards** assume 30 paid seconds and a client; their unit is the *second*, and they split "line said" from "on-screen text" and demand durations sum to the runtime. Short-form posts live under the same economy, so those two disciplines are adopted whole.

## 10. Sources

- StudioBinder — storyboard template & how to make a storyboard (panel fields: frame, notes, shot specs incl. shot size and lens, movement arrows): https://www.studiobinder.com/blog/how-to-use-a-storyboard-template/
- Vinc / storyboard-vs-shot-list lesson (StudioBinder panel contents; shot-size scale shared by boards and shot lists): https://vinc.ai/blog/storyboards-and-shot-lists
- Soundstripe — Storyboard Template: Complete Guide (five core fields incl. the audio row; scene/shot numbering): https://www.soundstripe.com/blogs/storyboard-template
- Scenaloom — storyboard template guide (per-panel fields; added-shot letter suffixes; vertical 9:16 template): https://scenaloom.com/guides/storyboard-template
- Shotblock — Storyboard & Shot Grammar Conventions (shot-size taxonomy by bottom-of-frame cut point, after StudioBinder/Wikipedia/MasterClass): https://github.com/shanghaicellcenter/shotblock/blob/HEAD/docs/research/storyboard-conventions.md
- Exposure sheet layout & conventions (columns: action, dialogue, frame numbers, levels, background, camera; keys circled, holds ruled down; feet+frames): https://exposure-sheet.badgergizmo.com/
- Anim.works — Animation X-Sheet (Wikipedia-based column breakdown; ones/twos/threes and holds; notes given in frames): https://anim.works/animation-timesheet-x-sheet/
- CG Academy Hub — Blocking, Spline and Polish (blocking = key poses + timing, stepped; key pose / extreme / breakdown / hold vocabulary; dope sheet as modern exposure sheet): https://cgiacademyhub.com/blog/animacion-3d-blocking-spline-polish
- Thomas & Johnston, *Disney Animation: The Illusion of Life* (1981) — staging defined; via Wikipedia, Twelve basic principles of animation: https://en.wikipedia.org/wiki/12_basic_principles_of_animation
- StoryFolder — Stringout, selects, assembly, radio cut (definitions and disagreements; Frame.io stringout definition; Shlisky on selects): https://storyfolder.com/blog/stringout-vs-selects-assembly-radio-cut
- Hanna Eng — From Logged Footage to the Rough Cut (paper edit between logging and assembly): https://hanna-eng.com/guides/du-derushage-au-premier-montage/
- Webiano / EDL reference — CMX 3600 event fields (event, reel, track, transition C/D/W, source & record timecodes, comment lines): https://webiano.digital/knowledge-base/video/video-editing/edit-decision-list/
- CutConvert — What Is an EDL File (CMX 3600 structure, TITLE/FCM header, 999-event and reel-name limits): https://cutconvert.com/guides/what-is-an-edl
- Custom Commercials — commercial storyboard template (eight fields; line said vs on-screen text; durations must sum to the ad's length): https://customcommercials.ai/blog/commercial-storyboard-template
- HSM University PHOT-101 — framing for vertical and horizontal (9:16 composition, safe zones, eyes a third down, hands/products in the middle third): https://www.hsmuniversity.org/us/course/cre-130-smartphone-photo-and-video/lesson-3-framing-for-vertical-and-horizontal
- Tone Production — Shooting Vertical Video (platform UI safe bands in 9:16): https://toneproduction.net/shooting-vertical-video-framing-9-16/
- Superdirector Learn — Shot Composition for Short-Form Video (MCU as short-form resting size; CU for beats, ECU for hooks; wide sizes as information inserts): https://superdirector.app/learn/shot-composition

*Standard v1.0 — filed 2026-12-06. Amend by versioning, not by silent edit.*
