# Deconstruction standard — how the top posts were made, documented to remake them (2026-12-06)

## The research: four documentation sciences, combined
1. **Statistical style analysis** — Barry Salt (Cinemetrics, University of Chicago). Variables:
   ASL (runtime/shots, 1 decimal, 2 if <2s), median shot length, shot-scale distribution
   (Salt's definitions: BCU head only; CU head+shoulders; MCU waist-up; MS below hip; MLS
   knee-up; LS full body; VLS small in frame), camera-movement share, % reverse angles, % POV,
   % inserts. Salt's *Exact Remake* studies (Zenda 1937/1952, Psycho, The Omen) are the
   precedent: the same script shot twice, style measured so the difference is exact. Sources:
   cinemetrics.uchicago.edu (Salt, "Statistical Style Analysis"; "The Metrics in Cinemetrics").
2. **The format bible** — FRAPA / The Format People template (Justin Scroggie, 2021): a bible is
   a how-to manual + style guide + legal document; it must name which elements are ESSENTIAL
   (non-negotiable) vs flexible, and document pre/pro/post processes so an adapting producer can
   remake the format without the creator. Structure per industry practice: logline/DNA,
   repeatable mechanics, format structure (beats + timing), worked examples, production notes.
3. **Retention grammar** (practitioner sources, labelled as such): hook opens a loop in 0-2s;
   pattern interrupt every 2-4s (a cut, punch-in, text pop, SFX, zoom — anything that changes
   what eye or ear is processing); short-form explainer ASL 2-4s, interrupts every 4-6s; dead air
   cut at 0.3-0.5s; micro-loops resolve every 5-8s; payoff late; final frame loops to frame 0.
   Sources: ScientificDev pacing curriculum (scientificdev.net), Komet Media pacing guide,
   retention-video-build skill (GitHub, Skills-Locker).
4. **AI pipeline reconstruction** — the swarm's own public documentation: MakeViral's recipe
   (hook in 2s, 27-40s, word-by-word captions, "Brian" voice); the scene-to-shorts workflow
   (reference screenshot -> LLM writes 8-10 scene prompts -> image model, Dreamina-class ->
   image-to-video, Kling-class, 6-8s scenes with slow push-in + parallax + organ pulsing ->
   ElevenLabs-class TTS -> captions -> assembly); AITuber's skeleton generator documentation
   (escalation ladder: after 1 hour / 1 day / 1 week / 1 month; organ highlights per scene;
   documentary voice; word-synced captions); the zackd-director pipeline (curiosity-loop script,
   character consistency sheets, 3D keyframes, motion clips, cloned voiceover, zoom-ins).

## The instrument added to the boards
Every board in boards.json now carries a `fingerprint`: ASL logged vs ASL detected (ffmpeg
scene detection decides), median shot length, Salt scale mix %, camera-moving %, speech words
and words/sec from the verified transcripts. Rendered in each board header on boards.html.

## Fingerprint headlines (all 19 in boards.json)
- Zack (stitches): detected ASL = runtime (31s) — a single unbroken render; CU 60%.
- Perez: one shot, 100% MCU, 0% camera movement, 2.98 w/s — the caption is the edit.
- InsideBody Lab: one morph, 0 words — pure template.
- Bowring: fastest human ASL 4.1s, densest speech 3.66 w/s.
- Gartner: 0% camera movement, 3.11 w/s — talk over a locked frame.
- Yuka: 0 words, CU 80% — the app UI is the entire film.
- Carvalho: detected ASL 7.8s over 111 detected cuts inside 10 logged beats — a real edited
  lecture wearing a talking-head costume.
- Parrish (brownie): ASL 3.5s, 0.15 w/s, 9 words — the anti-format; see recipe 9.

## The nine format recipes (full text live on boards.html#recipes)
1. The Process Film (Zack) · 2. The Reaction Harvest (Gartner) · 3. The Prop Table (Bowring) ·
4. The Decision Tree (Perez) · 5. The Scanner Verdict (Yuka) · 6. The AI Anatomy Template
(InsideBody Lab / swarm) · 7. The Skeleton Escalation (Helix^2) · 8. The Single-Shot Persona
(Yang Mun) · 9. The Ambient Accident (Parrish — documented as unreproducible by design).

## Rule for future deconstructions
No recipe without a fingerprint; no fingerprint without detection; pipeline claims only from
the makers' own public documentation or the file itself — never from the look of a thing.
