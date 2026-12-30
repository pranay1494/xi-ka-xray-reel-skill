# Script and voice

## Shape: 13 to 15 lines, 180 to 205 words, about 60 to 68 seconds

| Line | Job |
|---|---|
| 0 | Hook: one name with its price or title, then the question fans are arguing about. 14 words or fewer |
| 1 | "Chalo, karte hain <team> ka X-Ray!" |
| 2 | Coaches and captain, only when they changed |
| 3 to 7 | Top order, middle order, finishers, spin and pace, new big buy |
| 8 | Impact sub: two names |
| 9 | Backups, and where there is none |
| 10 | Overseas: 4 in the XI, how many of 8 |
| 11 | Fracture: the one real gap, once per reel |
| 12 | Report card: three words, best to worst |
| 13 | A question people can answer in one word in the comments |

Drop or merge lines that have no news for that team. The fracture should be the gap the hook asked about.

## How it should sound

Talk to one friend who watches cricket. Ask, react, answer: "Finisher? Axar aur Ashutosh. Yahan tension nahi, boss!" Reading out a list of names is what the first version did and it was called bad. One idea per line, said as one flowing sentence: a list broken up by full stops is what made the first Mumbai voice drag. Real nicknames help ("Killer Miller", "Dada").

## script.json

`[{"dev": "...", "cap": "...", "hold": 0.45}]`
- `dev` is what the voice reads. Write **every** word in Devanagari, English ones too: प्लेयर, इम्पैक्ट सब, एक्सरे. Latin spelling is what gave an English accent. Numbers as words. Commas and । make pauses.
- `cap` is the caption in Hinglish, `|` between phrases of 2 to 5 words.
- The two must have the same number of words. A figure spoken as several words carries `~n`: `152~3` for एक सौ बावन. `align.py` stops with the line number if they do not match.
- `hold` (optional) adds seconds after a line whose last graphic needs reading time.

## Voice

Maya 2 Native, voice "Anirban", picked after listening to several voices.

`<work>/voice-env/bin/python scripts/maya_tts.py <work> script.json take.wav --takes 1,2,3 --split 7`

Each take is read in as few pieces as possible, because joining separate lines made the tone jump. But the model starts to slur after about 45 seconds, always in the last lines, which is where the comment question is. So any script over about 45 seconds is read in two halves with `--split <line>`. Pick a line where the scene and the subject change, so the join sits under the scene cut. It needs about 12 GB of memory, so run one at a time. Then compare the takes:
`ASR_DIR=<work>/asr/sherpa-onnx-whisper-turbo <work>/check-env/bin/python scripts/transcribe.py take_1.wav script.json`

Check first that no take lost or slurred words, above all in the last line. Names spelled differently by the checker are normal, and it can skip a stretch around each 30-second mark: check that stretch on its own before blaming the voice. Then even out the pace:

`<work>/voice-env/bin/python scripts/pace.py <work> script.json <team folder> take_1.wav take_2.wav take_3.wav`

The first Mumbai voice was rejected as "very slow in between", although its average looked fine: single lines had dropped to 2.0 words a second. So judge pace line by line, never by the average. `pace.py` keeps one take for the whole reel, shortens silences inside lines to about 0.25 s and between lines to about 0.3 s, speeds up only the slow lines (1.2 at most), then runs `align.py`, which writes `vo_raw.wav` and `tl.json` and adds the "hold" pauses. What to look for in its report:

- every line at 2.9 words a second or faster. For a line marked SLOW, shorten it or record it again
- the average score above -0.4, so the timings can be trusted
- longest silences: only the "hold" pauses may be over 0.3 s
- if a line came from another take, compare its pitch with its neighbours. Mixed takes make the tone jump

What makes a line slow is the script: full stops and commas between single names. Write lists as one flowing sentence ("फिर सूर्या, तिलक और नमन धीर!"), and say each name once per line.
