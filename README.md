# How to make an "XI ka X-Ray" cricket reel

Each reel takes one IPL team and "X-rays" its probable XI: what is strong, who is the impact sub, who is the backup, and the one real gap. It is about 65 seconds long, vertical, with a natural Hinglish voice, moving captions, music and a cover. No face, no camera and no match footage.

![Four moments from the sample reel](images/sample.png)

You do the cricket thinking. Claude does the research, script, voice, graphics and checks by following the skill file, `xi-ka-xray.skill`.

## The quick way

1. **Get Claude Code**, on a computer or in the Claude app. It has to be able to run programs, so an ordinary chat is not enough.
2. **Open this repo in Claude Code.** On a computer, clone it and start Claude Code inside the folder. In a cloud session, pick this repo. The skill is in `.claude/skills/`, so Claude finds it by itself. If you only want the skill, download `xi-ka-xray.skill` and upload it where you manage your skills.
3. **Ask for a team**, and add your own opinion. For example: *"Make the X-Ray reel for RCB. Batting is strong, death bowling worries me, and I am not sure who keeps wicket."*
4. **Watch it once with sound** before posting. The checks are done by software, so a person should always listen.

Your opinion matters most. The best reels started from a line like "where will Stokes bat?", not from a list of names.

## What you need

| | |
|---|---|
| Computer | Tested on Linux with 4 processor cores and 15 GB memory. Not tested on Mac or Windows. A Claude Code cloud session also works. |
| Free space | About 17 GB, mostly for the voice |
| Graphics card | Not needed |
| Installed first | Node.js 22, ffmpeg 6, git and uv. The skill's setup script installs the rest. |
| Paid tools or keys | None for the tools below. You only pay for Claude. |

**In a cloud session**, allow these sites in the network settings: `huggingface.co`, `us.aws.cdn.hf.co`, `cas-bridge.xethub.hf.co`, `github.com`, `en.wikipedia.org`, `commons.wikimedia.org` and `upload.wikimedia.org`.

## Every tool, and what it does

| Job | Tool | Licence |
|---|---|---|
| Research, script, scenes, running everything | Claude Code with this skill | Paid Claude plan |
| Squad, prices, last season's numbers | Wikipedia pages, then ESPNcricinfo, Cricbuzz and news through web search | Free to read |
| Voice | [Maya 2 Native](https://huggingface.co/maya-research/maya2-native), voice "Anirban", with the [Mimi](https://huggingface.co/kyutai/mimi) audio model | Apache 2.0, and CC BY 4.0 for Mimi |
| Checking what was said | Whisper large-v3 turbo, run with sherpa-onnx | MIT, Apache 2.0 |
| Timing every word | Vakyansh Hindi wav2vec2 | MIT |
| Running the voice models | Python with PyTorch, Transformers, NumPy, SciPy and SoundFile | Open source |
| Player photos | Wikimedia Commons | Different for every photo |
| Removing photo backgrounds | [BiRefNet portrait](https://github.com/ZhengPeng7/BiRefNet), run with ONNX Runtime. PyMatting cleans the hair edge. | MIT |
| Drawing every frame | Node.js with @napi-rs/canvas | MIT |
| Music and sound effects | Made by the skill's own `audio.py`. No downloaded songs. | Yours to use |
| Joining video and sound | ffmpeg | Open source |
| Fonts | Barlow Condensed, Hind, Rozha One | SIL Open Font Licence |

## The steps, one by one

1. **Set up, once.** Run `bash scripts/setup.sh work`. It downloads the voice and checking models.
2. **Facts.** Collect the squad, prices, captain, coaches and last season's top players, with a source for each. Check every number twice. Fans notice a wrong price first.
3. **Find the argument.** Look at what fans disagree about. That becomes the hook.
4. **Script.** 13 to 15 lines and 180 to 205 words. The hook is one name plus one question, in 14 words or fewer.
5. **Voice.** Record three takes. Write every spoken word in Devanagari, even English ones (प्लेयर, not "player"). Latin spelling is what causes an English accent.
6. **Pace.** `pace.py` picks the best take, shortens long pauses and speeds up slow lines. Aim for 2.9 words a second or faster on every line.
7. **Photos.** Search Wikimedia Commons and look at every face yourself. If there is no free photo, the skill shows an icon instead: a bat for a batter, a flying ball for a pacer, a revolving ball for a spinner. Then look at every cut-out close up with `edges.py`. A coloured rim around the hair or a missing shoulder makes the whole reel look cheap.
8. **Scenes.** Copy the template and hang each move on a spoken word. Something new should appear every 2 to 3 seconds.
9. **Sound, video and cover.** The skill mixes the sound, draws every frame and makes the cover.
10. **Check.** Look at every scene, listen once, and compare every number on screen with your facts.
11. **Post by hand** on Instagram with the cover and caption. Credit the photos and say the voice is AI.

**How long it takes:** on a 4-core machine, each voice take took about 8 minutes and drawing the video about 3. Photos can take over half an hour, because Wikimedia limits how fast you can download.

## Commands

Claude runs these for you. They are here in case you want to do a step by hand. Run them from inside `.claude/skills/xi-ka-xray`. `work` is the setup folder and `04-kkr` is an example team folder.

```
bash scripts/setup.sh work
cp -r assets/engine engine && (cd engine && npm install)
cp -r assets/template 04-kkr
python3 scripts/draft_timing.py 04-kkr
work/voice-env/bin/python scripts/maya_tts.py work 04-kkr/script.json take.wav --takes 1,2,3 --split 7
work/voice-env/bin/python scripts/pace.py work 04-kkr/script.json 04-kkr take_1.wav take_2.wav take_3.wav
export PHOTO_UA="YourPageReels/1.0 (https://www.instagram.com/your.page/)"
python3 scripts/photos.py cat "Ben Stokes"
python3 scripts/photos.py get photos stokes="File name.jpg"
work/check-env/bin/python scripts/cut.py work photos 04-kkr stokes
python3 scripts/grid.py 04-kkr grid.png stokes
python3 scripts/grid.py 04-kkr set stokes=0.485,0.055,0.575
work/check-env/bin/python scripts/edges.py 04-kkr edges.png
TEAM_DIR=04-kkr node engine/still.js sheet.png auto 7 0.3
TEAM_DIR=04-kkr node engine/cues.js
work/voice-env/bin/python engine/audio.py 04-kkr
bash engine/build.sh 04-kkr
TEAM_DIR=04-kkr node engine/cover.js
```

## Make it your own

Change these before your first reel, so your page does not look like a copy of someone else's:

- **Series name:** "XI KA X-RAY" is written in `engine/kit.js`.
- **Logo mark:** add `"logo":"AB"` to `team.json`. It shows in the top right corner.
- **Team colours:** `main` and `deep` in `team.json`.
- **Voice:** Maya 2 has other voices. Change the name with `--voice`.

## Rules that keep the page safe

- Use only photos whose licence allows commercial use, and credit them on screen and in the caption. "I found it on Google" is not a licence.
- No match footage, and no IPL, team or sponsor logos.
- Never change a real player's face, body or shirt.
- Write "Probable XI" and "hamara analysis", so nobody takes it as official.
- Do not use player photos in a paid or sponsored reel without legal advice. A photo licence does not cover a player's own publicity rights.

## Problems we hit, and the fixes

| Problem | Fix |
|---|---|
| Voice sounds English | Write everything in Devanagari |
| Voice drags in places | Join lists into one flowing sentence, then run `pace.py` |
| Last lines sound slurred | Scripts over 45 seconds are recorded in two halves with `--split` |
| Wikimedia says "too busy" | Use `photos.py cat` instead of `find`, or wait |
| Coloured rim around a player's hair | Download the largest version of the photo, cut it again, then check with `edges.py` |
| Photo shows the wrong player | It happens. One filed under Rickelton was really Starc. Check the shirt and the face. |
| "Biggest buy" turns out false | Compare with every team, not just this one |
