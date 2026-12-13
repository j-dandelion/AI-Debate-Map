# Contributing

## Adding a reply to an existing debate

1. Open `data/threads/<debate>.json` and find the move you're replying to.
2. Add your move's `id` to that move's `n` list. Ids follow the path: a reply to `n3a` is `n3a1`, its sibling is `n3a2`, and a reply to `n3a1` is `n3a1a`.
3. If your move ends the branch, give it `cx`, `tk` and `kind`. If you're extending a branch that used to end, move the old end point's `cx`, `tk` and `kind` down to the new end.
4. Set `"checked": "YYYY-MM"`, and add any new sources to `data/sources.json`.
5. Run `node scripts/check.js` and `python3 scripts/build.py`, then preview `dist/index.html`.

## Adding a debate

Create `data/threads/<id>.json`:

```json
{ "id": "example", "area": "policy", "open": "for", "name": "\"Opening claim in quotes\"",
  "sides": ["Critic", "Defender"], "lenses": [], "nodes": [ ...first node is the opening... ] }
```

- `open` is `against` (opening move `w: "c"`), `for` (`w: "d"`), or `question` (`w: "q"`, no strength).
- Add the id to `data/order.json` where it should appear, and to any perspective in `data/perspectives.json` that typically makes these arguments.
- Keep the opening mix balanced. The checker warns if either `against` or `for` passes 60% of the debates that open with a side.
- Link to existing sub-debates with `xr` instead of copying them.

## Writing the in-depth body

Every move gets a short summary (`x`, 1–3 sentences) and, over time, an in-depth `body`: a list of 2–4 paragraphs, roughly 120–300 words in total, shown under the summary as "In depth". A good body:

- **States the argument in its strongest form.** Write it the way its best advocates would.
- **Gives several concrete examples, not one.** "Refusing AI is a privilege" covers law, tutoring, accessibility and language, not just lawyers.
- **Brings the key evidence with figures and dates.** Every figure needs a source in `src`.
- **Ends by saying what the move does and doesn't claim,** so the reply that follows can engage with the real claim.

When a body exists, it replaces the old `dp` ("Go deeper") text. Fold anything useful from `dp` into the body.

## Saying who argues a move

Add an optional `"by"` to a move to say which camp usually makes it, for example `"by": "People skeptical of AI hype, who are usually critics of AI in other debates"`. The page shows it as "Usually argued by …". Use it wherever the usual alignment flips. In the extinction debate, for example, the worried side believes AI is very capable, and some AI critics are on the unworried side. Name camps, not individuals, unless a person's position is public and well documented.

## Standards for a move

- **Recognizable:** someone who holds the view would say "yes, that's what I mean."
- **Short:** 1–3 sentences in the main text. Put detail in the in-depth `body`.
- **Sourced:** any figure or event needs a source, and figures carry their date.
- **Rated honestly:** 3 means it holds up well against the best reply. 2 means it's reasonable but has real gaps. 1 means it's common but weak.
- **Reasoning-only strong moves:** a strong move whose strength comes from logic that needs no facts (for example "where a belief comes from doesn't decide whether it's true") can set `lg: true` and skip the source. Its `why` must say that it is reasoning. Any move that makes a factual claim needs a source.
- **Fair endings:** a branch ends where the other side has no strong reply left, not where the writer stopped. On a values question, if one side keeps getting the last word, add a `balance` note explaining why. On a factual question, the last word goes where the evidence goes: link the end point to its verdict with `q` (see `docs/approach-v2.md`).
- **Weigh, don't balance:** factual questions get an evidence verdict (`qs` on the debate), even when it favors one side. Values questions get none. Every verdict says what would change it, and the same standard applies to every side and every company.
- **Plain language:** no jargon without a short explanation.

## Adding or signing off a perspective

`data/perspectives.json` tracks who holds each view and how well the map covers it. The `status` field means:

- `missing`: no content yet
- `partial`: thin coverage
- `drafted`: content exists, waiting for sign-off
- `covered`: signed off, with `signoff: true`

Only change a perspective to `covered` after someone who holds the view, or their own published writing, confirms the wording is fair. Record who confirmed it, or which writing you checked against, in the commit message.

## Reader feedback

Readers with Contributor access can use "My view isn't here" and "I'd rate this differently" on the live page. Submissions land in the artifact database (`feedback/*`, `disputes/*`), to be triaged into issues using the templates in `.github/ISSUE_TEMPLATE`.
