# Read the Glass

Padel tactics as puzzles: look at a match situation, choose the play, see why it works. Installs on a phone from the browser, reads aloud, works offline, and keeps each person's progress on their own phone.

## Add a language

Copy a file in `lang/`, translate the right-hand side of each line, then add the language to `LANGS` and `REG` in `index.html` and to the file list in `docs/sw.js`.

## Add a puzzle

1. Add an entry to `puzzles.json`.
2. Run `python3 build.py`, which checks every puzzle and updates `docs/`. It lists any text that still needs translating; add those to the files in `lang/`. Until then the app shows English.
3. Commit and push. Everyone gets the new puzzle the next time they open the app online.

The court is 20 by 10 metres, seen from above, with the net at x = 10 and your team at x 0 to 10. The app draws it upright, with your team at the bottom.

| Field | Meaning |
| --- | --- |
| `id` | Unique. Never change or reuse one: progress is saved against it. |
| `skill` | The tactic it belongs to, such as `lob` or `bandeja`. |
| `level` | Rough difficulty, 800 to 1200. |
| `players` | x, y for you, your partner and the two opponents. |
| `ball` | Path of the incoming ball as x, y pairs, or `null`. |
| `from` | Where your shot or movement starts. |
| `options` | Three of `[label, x, y, reason]`, best answer first. The app shuffles them. |

## Voice

Every sentence is recorded once per language, and the recordings live in `docs/audio/`. `<lang>.json` maps each displayed sentence to `[recording, start second, length]`, and the recording is `<lang>-<recording>.mp3`. `build.py` lists anything not recorded.

For a new puzzle, record its sentences, join them into a new file such as `en-p21.mp3`, and add the entries to `en.json`, and the same for each language. Until then the puzzle stays silent unless Listen is tapped, which uses the phone's own voice.

The voice is Charlie on ElevenLabs (`IKne3meq5aSn9XLyUdCD`, model `eleven_multilingual_v2`). Record words shorter than about 18 letters inside a sentence of the same language, separated by `<break time="1.5s" />`, then cut them out. On their own they come out with an English accent.

A recording is kept for offline use once it has been played online.

## Tactics in motion

`tactics.json` steps play as one moving point. Each step has `players` and `ball` in the same metres as the puzzles, plus optional `arc` (0 to 1, how high the ball goes; 1 is a lob), `link` (the ball's path before the step's own shot) and `linkArc`.

## Answers in motion

Each puzzle can have a `play`: one list of beats per option, in the same order as `options`. A beat has `ball` (the points the ball goes through next, from where it is), `arc` (its height, 1 is a lob) and `to` (where players 0 to 3 run meanwhile: you, partner, opponents). The first beat can also have `in`, the number of points of the incoming ball to play; its runs then happen as that ball arrives. A puzzle can have `arc` for its incoming ball, and `start` for where the ball is when `ball` is null. Without `play`, the answer shows as arrows.

`shots.json` holds the animated shot demos. `index.html` is the source page. `docs/` is the built app that GitHub Pages serves. The Barlow fonts are under the SIL Open Font License.
