# Approach v2: weigh the evidence, show the anatomy

A working plan, Dec 13, 2026. The owner approved the approach on Dec 13 ("Looks great. Let's continue with this."); section 8's recommendations are being used as defaults until the owner says otherwise. It changes no data and no page code; the migration below does that, one reviewed unit at a time. Mockups are in `docs/mockups/approach-v2/`: `1-verdicts.png` (psychosis debate split into questions), `2-anatomy.png` (one move's anatomy), `3-lopsided.png` (a lopsided question in a by-question view) and `3b-lopsided-tree.png` (the same, inside the tree; the chosen main view). Mockup wording comes from current moves and hasn't been reviewed.

Two asks from the owner drive it:

1. **Stop forcing symmetry.** In some places one side really is more accurate. The map should say so where the evidence does, and stay balanced where the disagreement is about values.
2. **Show a move's anatomy.** Clicking a move should show the values, assumptions and predictions inside it.

## 1. Where the map forces symmetry today

These are in the repo now, not guesses:

| Where | What it does | Why it's a problem |
|---|---|---|
| `scripts/check.js` (line 52) | Warns when one side has the last word in over 75% of a debate's branches | On a factual question, the side the evidence backs *should* usually have the last word. The warning pushes runs to add a reply instead. |
| End points (`kind`) | Values: 53 skeptical, 53 favorable. Facts: 25 and 29. Predictions: 40 and 37 | The facts split is close to even across 54 factual end points. That is unlikely to be what the evidence says; it looks like the result of balancing. |
| `tk` on factual end points | Shown as "A contributor's take. A judgment call rather than a fact" | On a facts crux the take often *is* an evidence call ("the critics have the facts right about local harm"). The label undersells it, and it's buried at the end of a branch. |
| `ROADMAP.md`, "known open issue" | The 60 vs 31 strong-move gap is treated as something to explain away | A gap can be honest. The aim should be the same standard on both sides, not equal counts. |
| `research/leads.md`, Dec 12 run | Found sources for 11 unsourced favorable replies because that side looked thin | Sourcing is good. Choosing *what* to source by which side looks thin is balancing, not weighing. |
| Ratings (`s`) | Mostly grade sourcing and scope | A well-sourced move that is true but misleading can still rate solid or strong. |
| Equal tree layout | Every reply gets the same size card | Equal space reads as equal weight. |

## 2. Principles

**What changes:**

- **Facts and values get different treatment.** A factual question ("does X happen, how often?") gets a verdict on the evidence. A values question ("is X worth Y?") stays balanced, with each side in its strongest form.
- **Verdicts attach to questions, not to sides.** The map never says "Critics win." It says "On whether chatbots worsen existing delusions, the evidence leans yes." One debate can have verdicts that go different ways, as the psychosis mockup shows.
- **Space follows evidence.** A lopsided question shows the supported case in full and the best counterpoint briefly, rather than two equal columns.
- **Grade the argument, not just its sources.** A true fact used to imply something it doesn't show is flagged.

**What stays fixed:**

- The same standard for every side and every company, including Anthropic, OpenAI and Google. Self-reported figures stay labelled.
- Steelmanning: each side in words its defenders would sign, including the side the evidence goes against.
- "Unknown" is a fine answer, said plainly.
- Every verdict says what would change it, and carries a `checked` date.
- No single-AI voice, no first person.

## 3. Evidence verdicts

### Levels

Five labels a reader can understand at a glance. Internally each is set from two things, borrowed from the IPCC's way of stating confidence: **how much good evidence** there is (limited, medium, robust) and **how far it agrees**.

| Label | When to use it | Evidence × agreement |
|---|---|---|
| **Settled** | Experts and independent studies agree; the other answer has been tested and failed | robust × high |
| **Leans [answer]** | Most good evidence points one way, with real gaps (few studies, one company's data, short time span) | medium-to-robust × medium-to-high |
| **Contested** | Good evidence points both ways | medium-to-robust × low |
| **Unknown** | Too little evidence to say either way, or too early | limited × any |
| **Values question** | Not decided by evidence. No verdict; both sides in full | n/a |

Predictions use the same labels, applied to the evidence for a forecast. Most will be "Unknown" or "Contested", and that is fine. Each prediction verdict names what to watch and a check-by date.

### Data model

A new optional `qs` list on each debate, one entry per question the debate turns on:

```json
"qs": [
 { "id": "psq2", "kind": "facts",
   "q": "Do chatbots make delusions worse in people already at risk?",
   "level": "leans", "says": "Leans yes",
   "basis": "In a 2026 Vanderbilt case review, the chatbot amplified existing ideas in 18 of 28 chatbot-linked cases. Records reviews in Denmark point the same way. No controlled studies yet.",
   "quality": "case reviews; authors say the design can't show cause",
   "change": "A controlled or cohort study finding no extra worsening among at-risk users who use chatbots heavily.",
   "moves": { "ps0": "fits", "ps1": "partly", "ps1a": "fits" },
   "src": ["jama_vumc_psychosis", "aarhus_2026"], "indep": ["jama_vumc_psychosis", "aarhus_2026"],
   "checked": "2026-12" }
]
```

- `moves` maps each move that makes a claim about this question to how it sits with the verdict: `fits`, `partly`, `against`, or `answered` (an objection the evidence has since answered; the page shrinks it to a small card in place). The page tags each move with this.
- `indep` lists the sources in `src` that don't come from a party to the question (a company reporting on its own product, an advocacy group on its own cause).
- An end point with `kind: "facts"` or `"prediction"` gets `q: "<question id>"`. Its `tk` then moves into the verdict's `basis`, and the "judgment call" label goes away for it. Values end points keep `tk` as it is.
- `check.js`: every `qs` entry needs `basis`, `change`, `src`, `checked`; every `leans` or `settled` verdict needs at least one `indep` source; a strong move marked `against` a `leans` or `settled` verdict is an error (the "fit" test); a verdict older than 6 months gets the stale note.

### Grading the argument

Keep `s` (1 to 3) and the three rubric tests. Add two things:

1. **A fourth test, "fit".** A move can't be strong if it runs against a `settled` or `leans` verdict on the question it rests on, unless it gives new evidence the verdict hasn't weighed.
2. **Optional `flags`** shown as small tags on the card, each with a one-line reason:
   - `misleading`: true facts arranged to imply something they don't show
   - `overstated`: claims more than its evidence (today this only lowers the rating; the flag says why)
   - `self-graded`: rests mainly on a party's own figures
   - `outdated`: the evidence has moved on since the move's claim
   - `narrow`: true, but answers a smaller claim than its parent made

The rubric is a fixed rule in `LOOP.md`, so the "fit" test needs the owner's sign-off before it's added (see section 8).

## 4. Space follows evidence

On the page:

- **Verdict strip** at the top of each debate: one row per question, with its label, a one-line answer and a link to the moves. Values questions show "Values question: no verdict" in neutral grey.
- **Shaded tree (main view, mockup 3b).** The branching map stays. Each branch is shaded by the question it turns on and labelled with that question's verdict. An `answered` objection shrinks to a small card where it sits, and the move that answers it gets the room. The best remaining counterpoint sits beside it. Values branches look as they do today.
- **Question lanes (optional later view, mockup 3).** A second view of the tree (beside "Outline"), grouping moves by the question they turn on, each lane headed by its verdict. On a `settled` or `leans` question, moves the evidence backs stay full size; answered moves on the other side shrink to one line labelled **Counterpoint**, a click from their full text. Each lane ends with its **best remaining counterpoint** and what would change the verdict. Nothing is deleted.
- **Tags in the tree.** In the normal tree view, each move carries small tags for its questions, coloured by verdict and marked ✓ fits, ~ partly fits, ✗ runs against.
- **"Answered by evidence"** tag on a move whose main claim an independent study has since answered (for example "The company is grading itself", answered by the insurer-funded IIHS study).
- On `contested`, `unknown` and values questions the tree looks as it does today.

## 5. Move anatomy

Clicking a move opens an **Anatomy** section in the card, between the summary and "In depth". Each part is a short list, a line or two per item.

### Recommended set (five)

| Part | Question it answers | Why it earns a place |
|---|---|---|
| **Values** | What does this move care about most? | Shows where people disagree about priorities, not facts. Tagged from a fixed list (below) so a reader can follow one value across the map. |
| **Assumptions** | What has to be true for this to work, that the move doesn't argue for? | The most useful part: each assumption says which reply challenges it, or "unchallenged". An unchallenged, load-bearing assumption is a lead for a new reply. |
| **Predictions** | What does it expect to happen, and by when? | Gives a horizon and a check-by date, which feeds the watch list. |
| **Facts it rests on** | Which factual claims does it need? | Each links to that question's verdict, so a reader sees at once if a move rests on something the evidence doesn't support. This is where argument grading becomes visible. |
| **What would change it** | What evidence or event would make a fair holder of this view give it up? | The crux, per move. Keeps every side honest, the favored one included. |

Values come from a short fixed list, extended only by an owner decision: safety, fairness, livelihood, autonomy, privacy, truth, accountability, care for the vulnerable, human dignity, creativity, progress, access, the environment.

### Considered, not recommended yet

- **Stakeholders** (who gains, who pays): useful, but overlaps with the `by` line and with values. Good second-wave candidate.
- **Time horizon**: folded into Predictions as the "by when".
- **Framing or analogy** ("it's like the printing press"): strong for some moves, empty for most. Better as an optional flag.
- **Burden of proof** (who has to show what): fascinating and often the real crux, but hard to write consistently. Revisit after 50 anatomies.
- **Confidence**: covered by the verdict and the rating; a third confidence scale would confuse.
- **Toulmin parts** (claim, data, warrant, backing, qualifier, rebuttal): the academic model behind this. "Assumptions" is the warrant and "facts" is the data; the full six is too much for readers.
- **Moral foundations** (care, fairness, liberty, and others): tempting, but tagging moves that way invites stereotyping a side.

### Data

```json
"an": {
 "v": ["accountability", "truth"],
 "a": [ { "t": "Pre-existing risk explains most cases", "hit": "ps1a" },
        { "t": "Chatbots are like radios: what a delusion is about, not what drives it", "hit": null } ],
 "p": [ { "t": "Better studies will find little effect on people without risk factors", "by": "2028" } ],
 "f": [ { "t": "Many reported cases had known risk factors", "q": "psq2" } ],
 "ch": "A study showing people with no prior risk developing delusions at higher rates with heavy chatbot use."
}
```

`check.js`: `hit` must be a child or descendant of the move; `q` must exist in the debate's `qs`; each item 15 words or fewer.

## 6. How the loop and review change

- **`LOOP.md` step 2** gets a new pick: "a debate with factual end points and no `qs`". During the migration it goes above depth work.
- **New unit type, "verdict"**: one debate's questions, verdicts and anatomies for its opening and first replies. About 20 to 30 minutes with review.
- **Reviewer prompt (`loop/review.md`)** gets two checks:
  - *Verdicts:* does the basis support the level? Is any `leans` or `settled` verdict resting only on a party's own figures? Would a fair holder of the losing answer agree the evidence is stated accurately, even if they dispute the weight?
  - *Anatomy:* is each assumption something the move really needs and doesn't argue for? Does each `hit` actually challenge it? Are values tagged from the list?
- **Blind second verdict.** For every `settled` or `leans` verdict, a second reviewer (Haiku, a different prompt, not shown the first verdict) reads the sources and gives its own level. Disagreement drops the verdict to `contested` until a run resolves it. This guards against the map's writers, who are AI models, being too kind or too hard on AI.
- **`check.js` balance warning** fires only on values end points. Factual end points with a verdict are exempt. The report adds a line: verdicts by level, and how many point each way.
- **Scorecard** stops treating the strong-move gap as a problem in itself and adds: questions with a verdict, verdicts older than six months, anatomies written.
- **Leads and queues** stop picking work by which side looks thin.
- **Stress test section** on the page: keep it, but list each side's weak spots by evidence, not two lists forced to equal length.
- **Reader disputes**: add "I'd judge this verdict differently" next to "I'd rate this differently".

## 7. Migration order

One debate per unit, each reviewed and shipped on its own. Data model and check.js first, so content has somewhere to go.

1. **Schema and checks.** `qs`, `an`, `flags` in `check.js` and `README.md`; balance warning limited to values end points. No page change yet.
2. **Page.** Verdict strip, anatomy section, counterpoint layout; `tests/interact.py` asserts each. UI review.
3. **Harms debates first** (most factual end points, and where the false-balance risk is highest): psychosis, kids, connect (companionship), health, skills, trust, fakes.
4. **Environment and work**: water, energy, jobs, productivity, safer, career.
5. **Capabilities and hype**: wall, agi, mathai, rsi, auto.
6. **Everything else.** Values-heavy debates (never, use, faith, aiart, successor) get anatomies but few or no verdicts.

After step 3, pause for the owner to look at the live result before the pattern spreads.

## 8. Decisions for the owner

1. **Add the "fit" test to the rubric?** The rubric is a fixed rule, so this needs a yes. Recommended: yes.
2. **Verdict labels.** Default chosen: the data key stays `settled`, and the page shows it as "Strong consensus", which claims less than "Settled". Easy to change later.
3. **How far to shrink counterpoints.** One line each with the best one expanded (recommended), or keep full cards and add only the verdict strip.
4. **The values list** in section 5: add or drop any?
