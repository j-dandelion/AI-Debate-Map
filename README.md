# AI Debate Map

An interactive flowchart of the whole public conversation about AI: ethics, hype and capabilities, money, work, everyday use, creativity, society, policy, safety and minds. Each debate opens from one of three directions: an argument against AI, an argument for it, or a neutral question. At each step the reader picks from the replies people commonly make and follows the debate down to the disagreement underneath.

Every move has:
- a side: the more skeptical one is pink, the more favorable one is blue, and each debate names its own sides (e.g. "Bear / Bull")
- a strength rating (weak, solid, strong) for how well it holds up against the evidence
- linked sources and a "checked" date
- optional "go deeper" text, plus links into other debates where the argument continues

Every end point names the core disagreement, tags it as a matter of **values**, **facts** or **prediction**, and gives a take. The takes are editorial judgments from the contributors (AI models and people, to be credited), and the page says so.

**Live page:** https://claude.ai/artifact/WuRx8wAMFvfSvZ4pDJF8Rf

## What's on the page

- **A map-first layout** (Rosé Pine Moon colors): the debate's tree fills the screen, and the move you're on floats over it as a card. On phones the map is replaced by a full-screen reader for each move. Drag to pan, Ctrl+scroll or the buttons to zoom, Fit to see the whole debate, and arrow keys to move.
- **A start screen** with three doors (starts against AI, for AI, or with a question), a short how-to-read guide, and the note on bias.
- **A debate drawer** (☰, or "/" to search), grouped by opening, filterable by topic, with how much of each debate you've read.
- **"Start from where you stand":** pick one of 30 perspectives to see the debates where that view comes in, with its side's moves outlined.
- **Search** across every move, a **random hard question** button, and **tree or outline view** with zoom, column labels and arrow-key navigation.
- **Why this rating:** every move rated strong explains why, and "How ratings work" shows the rubric (`docs/rating-audit.md`).
- **Your path:** every end point recaps the moves that led there, with "Copy path as text" for pasting into a discussion.
- **The whole conversation:** an atlas of every debate grouped by topic, with lines where arguments continue from one debate into another.
- **Phones:** choosing a debate opens a full-screen reader on top of the page (the page behind is locked, so only the move's text scrolls; the X, "All debates" or Escape returns to where you were). Each move shows its summary, its full text where one is written, and its sources at the end. Up to three replies are pinned at the bottom ("Show all" for the rest), with a "Back" to the parent move. "Whole debate" opens the full-screen map: pannable, with zoom buttons. Tapping a node selects it, and "Read this move" opens it.
- **Read markers:** the moves you've already read are dotted (stored in your browser).
- **"My view isn't here"** and **"I'd rate this differently"** on every move. These save to the page's database for viewers with Contributor access. Anyone else gets their note as text to copy and send.
- **"Contested by N readers"** badges, which appear once two or more readers rate a move differently.
- **Stress-test summary:** where a strongly pro-AI view is most exposed, where a strongly anti-AI view is, and a balance table for every debate.
- **Perspective coverage:** every tracked view and its sign-off status.

## Layout

| Path | What it is |
|---|---|
| `data/threads/<id>.json` | One debate per file: area, opening, side labels, optional `balance` note, and its moves |
| `data/sources.json` | Every source, by key |
| `data/perspectives.json` | The perspective inventory: who holds each view, its side, its threads, and its sign-off status |
| `data/areas.json`, `data/order.json` | Topic areas, and the order debates appear in the list |
| `data/summary.json` | The two "most exposed" lists in the stress-test section |
| `src/template.html` | Page layout, styles and behavior. `__DATA__` is replaced at build time |
| `scripts/assemble.js` | Loads `data/` into one object (thread lenses are derived from perspectives) |
| `scripts/check.js` | Validates everything and prints the balance report |
| `scripts/build.py` | Writes `dist/index.html` |
| `dist/index.html` | Built, self-contained page. Publish this file |

## Working on it

```sh
node scripts/check.js      # validate; print balance, opening mix, stale evidence, missing perspectives
python3 scripts/build.py   # write dist/index.html
python3 scripts/thumb.py   # optional: write dist/thumb.png (needs Playwright + Chrome); publish it alongside index.html
```

**Publishing rule:** every push that changes `data/` or `src/` is followed by a rebuild and a republish of `dist/index.html` (and `dist/thumb.png` if the look changed) to the live artifact, so the page and the repo never drift apart.

CI runs both on every push. Errors fail the build (including a strong move without a `why` note). Warnings flag lopsided debates (one side has over 75% of the last words with no `balance` note), an opening mix where one side has more than 60% of the openings, evidence older than six months, and missing perspectives.

## Data format (one move)

```json
{ "id": "n3a", "w": "c", "t": "It's a picket line, not a philosophy", "s": 3,
  "x": "Main text, 1–3 sentences.",
  "dp": "Optional go-deeper text.",
  "src": ["handshake"],
  "n": ["n3a1"],
  "xr": [{ "to": "pv0" }],
  "checked": "2026-11" }
```

- `w`: `"c"` (more skeptical side), `"d"` (more favorable side), or `"q"` (a neutral question, only as a debate's opening).
- `s`: strength, 1 weak, 2 solid, 3 strong.
- `n`: replies. An empty list makes the move an end point, which also needs `cx` (the core disagreement), `tk` (the take) and `kind` (`values`, `facts` or `prediction`).
- `why`: required when `s` is 3, one sentence on why it meets the rubric (evidence, scope, survives the best reply).
- `xr`: optional links to moves in other debates where this argument continues.

### Evidence verdicts, anatomy and flags (approach v2)

See `docs/approach-v2.md` for the why. All three are optional; `check.js` validates them when present.

- **`qs` on a debate:** the questions it turns on. Each has `id`, `kind` (`facts`, `prediction` or `values`), `q` (the question), `level` (`settled`, shown as "Strong consensus"; `leans`; `contested`; `unknown`; or `values` for values questions only), `says` (the short answer, like "Leans yes"), and for evidence questions `basis`, `change` (what would change the verdict), `src`, `checked`. `indep` lists the sources in `src` that don't come from a party to the question; a `leans` or `settled` verdict needs at least one. `moves` maps move ids to `fits`, `partly`, `against` or `answered` (an objection the evidence has answered; the page shrinks it in place; evidence questions only). Every move listed must be in the same debate. A strong move can't be `against` a `leans` or `settled` verdict.
- **`q` on an end point:** a `facts` or `prediction` end point can point to its evidence question. If that verdict is `leans` or `settled`, the end point follows the evidence and is left out of the last-word balance warning.
- **`an` on a move (anatomy):** `v` values (from the fixed list in the plan), `vx` one line on them, `a` assumptions (`t`, optional `hit`: the reply below that challenges it, or `shared: true`; with neither, the page shows it as unchallenged, which is a lead for a new reply), `p` predictions (`t`, optional `by` year), `f` facts it rests on (`t`, optional `q`), `ch` what would change a fair holder's mind. The text of `a`, `p` and `f` items is 15 words or fewer; `vx` and `ch` are a sentence each.
- **`flags` on a move:** `[{ "f": "narrow", "why": "..." }]`, from `misleading`, `overstated`, `self-graded`, `outdated`, `narrow`.

Reader feedback lives in the artifact's database: `feedback/<user>` (readable only by the owner and editors) and `disputes/<user>` (readable by all, so the page can count them).

## Improvement loop

Work sessions follow `LOOP.md`; anyone new to the project (a person or another model) starts with `loop/HANDOFF.md`. Research notes and leads that carry between sessions are in `research/`, and each run is logged in `docs/loop-log.md`. `node scripts/scorecard.js` compares the map with the Nov 28, 2026 baseline and the last run, and lists recurring passes that are due. Runs are started by the owner; `loop/schedule.md` drafts a weekly option that is switched off.
