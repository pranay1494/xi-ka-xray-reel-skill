# Photos

1. `python3 scripts/photos.py find "Name cricketer" ...` lists free photos. Then `get <folder> key="File.jpg"` downloads them and writes `credits.json`. Keep to one request at a time. Wikimedia blocks fast scripts and may ask for a 10 minute wait, which the script does by itself. Start this first, before the script is even written: 12 photos can take over half an hour. Build and check everything else with drawn figures meanwhile.
   When search says "too busy", use `photos.py cat "Ben Stokes" "Sunil Narine" ...` instead: it lists the files in each player's category, which keeps working. A failed search is not the same as "no free photo exists".
2. **Look at every photo.** Names repeat: "David Miller" is mostly a Toronto mayor. Categories are wrong too: a photo filed under Ryan Rickelton shows Mitchell Starc, with the name on the shirt. Check the face, the page description and the date.
3. Good photos: one person, facing the camera, head at least 250 px tall. Prime Minister's Office portraits (GODL-India) of India players match each other well. Public domain and CC BY are easiest. CC BY-SA is fine with credit and the licence name.
4. `cut.py` removes the background. Use the box to keep one person or to crop out a crest or sponsor. Leave the full width of the shoulders in, or the big hook photo shows a hard vertical edge.
5. `grid.py <team> grid.png key ...` draws a grid to read positions from, and `grid.py <team> set key=cx,top,chin` saves them. In `team.json` they are fractions of the cut image: `cx` middle of the face, `top` top of the hair, `chin` bottom of the chin. Every face then gets the same size on its card. `zk` makes one slightly bigger or smaller.
6. No free photo? Leave out `img` and the kit draws a figure: `k` is `bat`, `ball` or `keep`. Mixing drawn figures and photos in one row is fine and is part of the look.
7. Write `PHOTO-CREDITS.md` (person, author, licence, link) and a short `credit` line in `team.json` for the last scene. The full credit goes in the post caption.
8. Reels with player photos are not for sponsored posts: Indian courts protect players' publicity rights, and a photo licence does not cover that.
