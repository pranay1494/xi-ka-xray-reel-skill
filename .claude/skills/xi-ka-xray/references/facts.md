# Facts

Search results contradict each other after an auction, and squad pages get copied with old mistakes. Build one list first, with a source beside each line, and only script from that list.

**Best sources, in order**
1. Wikipedia raw text (`https://en.wikipedia.org/w/index.php?title=<page>&action=raw`), because it copies the official lists: `List_of_<year>_Indian_Premier_League_personnel_changes` (retained, traded, bought, with prices, plus coaching changes) and `<last year>_<Team>_season` (top run scorer, top wicket taker, finish).
2. ESPNcricinfo, Cricbuzz and the BCCI lists, through search.
3. Two or more post-auction probable XIs, to see where people agree. Where they disagree is usually the story.

**Collect**
- Squad size, money left, all buys with prices. Add up the prices and check them against the purse.
- Overseas players: how many of 8, and which 4 start.
- Captain, coaches, who left and who came.
- Last season: top scorer, top wicket taker, one striking record.
- For every doubtful spot: who is next in line, and what they did last season.

**Reference videos**
Use them to learn what fans argue about, never to copy words, clips or pictures. Note the first 3 seconds, the XI in batting order, where the videos disagree with each other, and the top comments. The disagreement is usually the best hook: for Kolkata one video had Stokes opening, another had Stokes at 4, and the comments wanted Narine. Numbers and "the coach confirmed it" in videos or comments are leads, so check them like any other claim. YouTube shows cloud sessions a "not a bot" page. Do not try to get round it: ask a session with a real browser, or the person, for notes.

**Traps seen so far**
- Similar numbers for career and season. If a "season" total beats the team's top scorer, it is a career total.
- "Never played", "none", "only": check the player's match count before saying it. A bought all-rounder may also open, so "no overseas opener" can be false.
- "Biggest", "most expensive", "first": compare with the whole league, not only this team, and with our earlier reels. The Delhi draft called Sonny Baker (24 crore) the auction's costliest player, while our own Reel 1 was about Pathirana at 28.
- Text drawn in the scenes escapes the script check. Before rendering, list every on-screen line and check each against the fact list: `grep -o "\(tx\|stamp\|pill\)(c,'[^']*'" scenes.js | sort -u`. The source shown at the bottom must be the one really used.
- A question hook ("where will this player bat?") dies if the team has already answered it. Search for coach and captain quotes, and for what the player is doing in the league being played right now.
- Captain and coach change in December. Search for them separately.
- Something true in April may not be true for the full season.

**When the person's view and the facts differ**, keep their angle and correct the detail, and say so in the reply. Add gaps they missed (for Delhi, Kuldeep Yadav had also left).
