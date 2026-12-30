# Scenes and motion

`scenes.js` numbers its scenes like the script lines, and every moment hangs on a spoken word: `w(4,'miller')` is when line 4 says a word starting with "miller". A word that is not in the line stops the build, so nothing goes silently out of time.

## Moves (kit.js)

| Call | Use |
|---|---|
| `hero(c,id,t,{hh,y,bw})` | Big photo for the hook. `bw:0` real colours, `1` black and white |
| `title(c,t,1)` | Series title. `gapSlot` in team.json is the slot that glows red |
| `row(c,t,ids,times,heading)` | Cards that resize as each player joins, up to 3. Id `'gap'` is the empty red slot |
| `card(...)` | One card. The scan bar turns the skeleton into the player |
| `ball(c,x,y,r,n)`, `bat(c,size)` | The icons on their own, for example two bats clashing in a hook or balls flying for sixes. Change `n`, the way the seam faces, with time to turn the ball |
| `stamp(c,text,x,y,size,colour,t,when,tilt)` | Rubber stamp. For a verdict, not for decoration |
| `impact`, `bench`, `slots`, `report`, `board`, `next` | Impact sub, backups, overseas, report card, full XI, next team strip |
| `fracture(...)` | The bone break. Once per reel, on the real gap |

## Rules that keep it one series

- Something new on screen about every 2 to 3 seconds. Peer reels never go longer.
- Colours mean things: team colour = in the XI, light blue = overseas or scanning, red = gap or bad news, green = settled, amber = risky. Pick a `main` that reads on near-black; if the team's own blue is dark, lighten it.
- Three or four big slams per reel. More, and none of them land.
- Stamps go below the card (y about 1370) or on empty space, never over a name or a number. Captions sit at y 1525 and the source line at 1600.
- Show the source or "hamara analysis" on every scene that makes a claim.

## Sound

Call `cue(kind,time)` beside the thing it belongs to: `hit`, `thud`, `crack`, `scan`, `count`, `ticks`, `sweep`, `ok`, `no`, `blip`, `riser`. Scene changes get theirs automatically. `music` at the bottom of `scenes.js` sets where the original 100 bpm dhol track goes thin (`half`), dark (`dark`) or silent for a beat (`mute`). Silence just before the hook question, the title and the fracture is what makes them hit.
Keep `crack` away from the first syllable of a word you need heard.
