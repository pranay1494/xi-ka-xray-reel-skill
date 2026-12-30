---
name: xi-ka-xray
description: Makes the next reel in the "XI ka X-Ray" series for a cricket Instagram page, start to finish - a 50 to 65 second vertical video that scans one IPL team's probable XI, gaps, impact sub, backups, overseas slots and coaches, with a natural Hinglish voice, X-ray motion, word captions, music and a cover. Use it whenever someone asks for a team reel or X-Ray reel ("make the MI one", "next X-Ray for GT", "do RCB now", "probable eleven reel for KKR"), wants to change one that exists, or asks for squad gap analysis meant for this page. Use it even if they only name a team.
---

# XI ka X-Ray

One reel per IPL team. The idea never changes: put the squad under an X-ray, strong parts light up in team colour, and the one real gap breaks like a bone. Keeping the voice, moves and order the same is what makes ten reels feel like one series, so the look lives in shared code (`assets/engine`) and each team only supplies facts, a script and a scene list.

## What you make

In `<series folder>/<NN>-<team>/` (in the repo this is `source/xi-ka-xray/`):
`script.json`, `team.json`, `scenes.js`, `PHOTO-CREDITS.md`, then `out.mp4` and `cover.png`, delivered as `final/xi-ka-xray/<team>-xi-ka-xray.mp4` and `<team>-cover.png`, with the post caption added to `CAPTIONS.md`.

## Order of work

The voice takes the longest (about 6 minutes per take on 4 cores), so get facts and script settled first, start the voice, and do photos and scenes while it runs.

1. **Setup, once per machine.** `bash scripts/setup.sh <work>` (about 6 GB). Copy `assets/engine` next to the team folders as `engine/`. Its `build.sh` installs the one npm package.
2. **Facts.** Read `references/facts.md`. If the person sends videos to analyse, start there with "Reference videos" in the same file. Take the person's own read of the team as the spine, check each claim, and tell them where the facts differ.
3. **Script.** Read `references/script-and-voice.md`. Write `script.json`, then start three takes in one run, split in two halves.
4. **Photos.** Read `references/photos.md`. `scripts/photos.py` finds and downloads free ones, `scripts/cut.py` removes backgrounds. Look at every face yourself before using it.
5. **Scenes.** Read `references/scenes.md`. Copy `assets/template/` (the Delhi reel) and change it. `scripts/draft_timing.py <team folder>` makes temporary timings, so you can preview every scene before the voice is ready. It also checks the word counts.
6. **Pick the take, time it.** `scripts/transcribe.py` on every take, then `scripts/pace.py` evens out the pace line by line and writes the word timings.
7. **Sound, build, cover.** With `TEAM_DIR` set to the team folder: `node engine/cues.js`, `python engine/audio.py <team folder>`, `bash engine/build.sh <team folder>`, `node engine/cover.js`.
8. **Check** with the list below, then deliver.

## Checks before anyone sees it

- `node engine/still.js sheet.png auto 7 .3` draws two moments of every scene. Look for text over faces, stamps over numbers, words cut at the edges, a face cropped at the chin, and anything below y = 1610 (Instagram's own buttons cover that area).
- Every number on screen and in the voice matches the facts list. A wrong price is the first thing cricket fans comment on.
- `ffmpeg -i out.mp4 -af ebur128 -f null -` reads about -14 LUFS, peak under -1 dBFS. `blackdetect` and `silencedetect` find nothing before the fade out.
- Run `transcribe.py` on the audio of the finished video. If a word is lost, a sound effect is usually sitting on it: move or soften that cue.
- Every spoken slam (`stamp`, `ZERO`, `ADHOORI`) stays up for at least half a second. If not, add `"hold": 0.45` to that line in `script.json` and align again.
- Every line runs at 2.9 words a second or faster and no pause is over 0.3 s, except the planned "hold" ones. `pace.py` prints both. The Mumbai reel was sent back for slow lines that its average had hidden.
- Say plainly that nobody has listened by ear, and name the words the checker misheard.

## Lines not to cross

- No player or coach photo without a licence that allows commercial use, credited on screen and in the caption. "Other pages use it" and "found on Google" are not licences: the page earns money and team and agency photos get accounts struck.
- Never change a real person's face, body or kit, and never put them in a scene that did not happen. Background removal, cropping and black and white are fine.
- No team, IPL or sponsor logos, and no match footage.
- Predictions are labelled as our own analysis. Criticise the squad, not the person.
- Posting is a separate step. Making a reel is not permission to publish it.
