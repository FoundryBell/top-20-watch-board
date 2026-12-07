# Storyboard & edit-board standard — v2.0 (2026-12-06)

Filed by Muse, 2026-12-06. Supersedes v1.0 (`storyboard-standard-2026-12-06.md`)
as the governing standard for the watch board's storyboard documentation
(live: foundrybell.github.io/top-20-watch-board/boards.html). Researched and
written by Muse personally from the professional literature; no delegation.

## 1. What changed in v2.0

v1.0 combined four document traditions (storyboard, layout/staging, exposure
sheet, EDL). v2.0 keeps that skeleton and rebuilds the analysis on the
professional literature of cinematography, editing and animation:

- The analytic spine is now **Mascelli's Five C's** (1965).
- Every board carries two new header lines: **Technique** (the named
  professional technique(s) the post actually uses) and **Continuity** (its
  axis/screen-direction/eyeline state, in Arijon's terms).
- A new panel field, **CONTINUITY**, is logged shot-by-shot on the seven
  flagship boards (41 shots) and summarized per board on the other twelve.
- The boards page publishes the framework, a 19-term professional glossary,
  and full citations — the integration is inspectable on the page itself.

## 2. The framework

**Mascelli — The Five C's of Cinematography (1965).** Camera Angles (by
viewpoint: objective / subjective / POV; and by height), Continuity (one
unbroken screen world), Cutting — divided into *continuity cutting* (story
carried by matched shots) and *compilation cutting* (story carried by
narration, shots illustrate) — Close-ups (the medium's native power, to be
rationed for vital spots), Composition (arrangement in space and time).

**Murch — the Rule of Six (In the Blink of an Eye, 1995, pp. 17–20).** An
ideal cut satisfies, in ranked order: 1) Emotion 51% · 2) Story 23% ·
3) Rhythm 10% · 4) Eye-trace 7% · 5) Two-dimensional plane of the screen
(planarity — stage line, screen direction) 5% · 6) Three-dimensional spatial
continuity 4%. Sacrifice from the bottom up, never emotion first. The boards
cite the rule where a format visibly spends a lower criterion to buy a
higher one (Parrish's jump cuts: #3/#1 kept, #6 spent).

**Block — The Visual Story (2001).** Seven visual components — space, line,
shape, tone, color, movement, rhythm — structured by contrast & affinity.
Affinity (sameness) unifies; contrast punctuates. The AI-anatomy templates
are affinity systems; the evidence accounts differentiate by contrast.

**Arijon — Grammar of the Film Language (1976).** The continuity law the
CONTINUITY field enforces: axis of action (the line), screen direction,
eyeline match, match on action; crossing the line reverses screen geography;
a neutral shot, a moving shot across the line, or a cutaway can reset it.

**Thomas & Johnston — The Illusion of Life (1981).** Staging: "the
presentation of any idea so that it is completely and unmistakably clear."
Pose-to-pose construction from key poses; a held key is a hold. The boards'
STAGING field and KEY POSE lines come from here.

**Exposure-sheet practice (Williams 2001; Toon Boom Harmony documentation).**
The X-sheet/dope sheet: one row per frame; dialogue broken down phonetically
by a track reader; action *slugged* (timed before production); bar sheets
carry the music/dialogue timing the animator works to. Source of this
standard's DUR-in-frames and of slugging discipline (durations sum to
runtime).

**Shot-list/board notation (Katz 1991; Hart 2008; Glebas 2009).** Scene/shot
identifiers with letter suffixes for added setups (never renumber); size
codes (EWS…ECU); subject-relationship codes (2S, OTS, POV, INS); movement
codes; commercial boards keep DIALOGUE and TEXT as separate fields — as do
these boards, because in short-form posts the burned-in text is the script.

## 3. Deep vocabulary (as used on the boards)

Axis of action · compilation cutting · continuity cutting · contrast &
affinity · coverage · cutaway (leaves the master) vs insert (detail inside
the master) · eye-trace · eyeline match · graphic match · jump cut · key
pose · layout · master shot · match on action · oner · planarity · screen
direction · shot/reverse shot · slugging · staging · two-shot · levels
(composite layers, from cel practice) · hold · beat board vs production
board · deep space / flat space (Block's space types).

## 4. Practice → source → where it appears on the site (proof of integration)

| Practice | Source | On the site |
|---|---|---|
| Five C's as the per-board read | Mascelli 1965 | Standard §"The professional framework"; every board's Technique line is a Five-C's read |
| Rule of Six weights, cited at the spend | Murch 1995, pp. 17–20 | Parrish board (header + SH03/SH06 continuity), Bowring SH06, IYB technique |
| Axis / screen direction / eyeline logging | Arijon 1976 | CONTINUITY field, 41 flagship shots; board-level line on all 19 |
| Compilation vs continuity cutting | Mascelli 1965 | IHL technique ("Compilation cutting"), Bowring SH04 note |
| Staging + key pose | Thomas & Johnston 1981 | STAGING field; KEY POSE lines on Zack/InsideBody boards |
| Frame counts + holds | X-sheet practice; Williams 2001 | DUR field (s + ~frames); "held key" logged on Zack SH03 |
| Letter suffixes, never renumber | Katz 1991 | SH field definition, Standard fields table |
| DIALOGUE ≠ TEXT | Hart 2008 (commercial boards) | Separate fields on every panel |
| Contrast & affinity | Block 2001 | InsideBody/Yuka/FSB technique lines; framework section |
| Cutaway ≠ insert | Craft distinction (Katz; editing handbooks) | Carvalho technique (documents = cutaways), FSB/Yuka inserts |
| The oner; locked-off master | Coverage craft (Kenworthy 2009) | Zack and Pérez technique lines |
| n/d for unsupported fields | This standard (honesty rule) | SOUND/TEXT/CONTINUITY across boards |

## 5. Method note

All Technique/Continuity text was written by Muse from his own viewing logs
(`reports/claude-breakdowns-2026-12-06.md`) and the boards' verified staging
records — no field asserts anything the logged evidence doesn't show. Where
shot-level continuity wasn't logged, the board carries the summary line only;
the fields table on the page says exactly that.

## 6. Sources consulted for v2.0 (2026-12-06)

- Murch, W. *In the Blink of an Eye*, Silman-James Press, 1995 — Rule of Six
  text transcribed from pp. 17–20 (UC Berkeley iSchool course page).
- Mascelli, J.V. *The Five C's of Cinematography*, Cine/Grafic, 1965 —
  framework and definitions via SceneOS Knowledge Hub's sourced summary and
  the academia.edu text of the Five C's.
- Block, B. *The Visual Story*, Focal Press 2001 / Routledge 3rd ed. 2020 —
  components list and chapter structure via the publisher's preview and the
  Stanford SearchWorks catalog record.
- Arijon, D. *Grammar of the Film Language*, Focal Press, 1976 — via the
  parker.mov Editologica 180-degree-rule entry's criteria and references.
- Thomas, F. & Johnston, O. *Disney Animation: The Illusion of Life*,
  Abbeville, 1981 — the twelve principles incl. staging (pp. 47–69), via the
  principles' published paraphrase and Wikipedia's sourced summary.
- Toon Boom Harmony 21 documentation, glossary — exposure sheet, slugging,
  bar-sheet and track-reading definitions.
- Williams, R. *The Animator's Survival Kit*, Faber & Faber, 2001 — X-sheet
  columns and slugging practice (via Character Animation: 2D Skills text).
- Katz, S.D. *Film Directing Shot by Shot*, Michael Wiese, 1991; Hart, J.
  *The Art of the Storyboard*, 2nd ed., Focal Press, 2008; Glebas, F.
  *Directing the Story*, Focal Press, 2009; Kenworthy, C. *Master Shots*,
  Michael Wiese, 2009 — notation and coverage conventions (via the shot-list
  notation references gathered 2026-12-06).
