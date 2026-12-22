# Next Shot Padel

Padel tactics as puzzles: look at a match situation, choose the play, see why it works. Installs on a phone from the browser, works offline, and keeps each person's progress on their own phone.

## Add a language

Copy a file in `lang/`, translate the right-hand side of each line, then add the language to `LANGS` and `REG` in `index.html` and to the file list in `docs/sw.js`.

## Add a puzzle

1. Add an entry to `puzzles.json`.
2. Run `python3 build.py`, which checks every puzzle and updates `docs/`. It lists any text that still needs translating; add those to the files in `lang/`. Until then the app shows English.
3. Commit and push. Everyone gets the new puzzle the next time they open the app online.

The court is 20 by 10 metres, seen from above, with the net at x = 10 and your team on the left.

| Field | Meaning |
| --- | --- |
| `id` | Unique. Never change or reuse one: progress is saved against it. |
| `skill` | The tactic it belongs to, such as `lob` or `bandeja`. |
| `level` | Rough difficulty, 800 to 1200. |
| `players` | x, y for you, your partner and the two opponents. |
| `ball` | Path of the incoming ball as x, y pairs, or `null`. |
| `from` | Where your shot or movement starts. |
| `options` | Three of `[label, x, y, reason]`, best answer first. The app shuffles them. |

`index.html` is the source page. `docs/` is the built app that GitHub Pages serves. The Barlow fonts are under the SIL Open Font License.
