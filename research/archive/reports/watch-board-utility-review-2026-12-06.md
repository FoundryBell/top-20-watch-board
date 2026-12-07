# Watch board utility review — 2026-12-06 (evening)

Top-to-bottom review of the live site after the theater/screening-room pass. Method: read both
pages' code end to end, anticipate failure modes per feature, fix, screenshot-verify live.

## Fixed in this pass
- Theater could double-play audio: a card video kept playing behind the viewer. Opening the
  theater now pauses all card videos.
- iOS gesture rules: transcripts.json (72 KB) now preloads at idle, so tapping Watch runs
  play() inside the tap handler instead of after a fetch.
- Transcript lines in the theater were clickable divs; they are now real <button>s
  (keyboard/screen-reader operable).
- Boards had no route back to the original posts: boards.json gained a verified `source`
  URL per board (12/13 point at the boarded viral posts, not the card picks) and every
  board header now prints it.
- Boards page had no one-video-at-a-time rule; added (19 players).
- Panel seek scrolled unconditionally, throwing the reader to the player; now scrolls only
  when the player is off-screen. Seek badges are real buttons with aria-labels.
- Search silently searched full transcripts (a feature) but said "accounts, foods,
  platforms"; placeholder/label now say spoken words too.

## Checked, held
- Playlist integrity: 43 videos in the DOM = 43 theater entries = 43 transcripts.
- Card 03 (static graphic) correctly has no Watch button and no board.
- Hero statistics re-derived from the data (43 videos, 43/43 transcribed, 19 boards).
- Pause-others on index, hash deep links (#card-NN, #watch-NN, board ids), scroll margins,
  no-speech disclosures: all re-verified live by screenshot (theater #watch-16, board 16).
