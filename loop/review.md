# Reviewer prompt

Run reviewers on the smallest capable model (Haiku, owner preference, Nov 30, 2026), a few at a time. Give the reviewer the change, not the author's reasoning: it judges the change on its own.

**How runs have done it (Dec 2026):** write the unit's `git diff` to one file and the source excerpts you read (URL, date, and the passages that carry each figure) to a second file. Start the reviewer with the **content prompt** below (everything between the two `---` lines), followed by the two file paths and the tool line:

> The only tool you need is reading those two files. Do not call any other tool at all, including send_later, scheduling, reminders, triggers, web search, fetch, messages or conversation-ending tools.

Name those tools explicitly: reviewers that were only told "read files only" still tried to schedule reminders or end the conversation. If your reviewer can search the web safely, you may let it check sources itself instead; say which you did in the commit. For layout, code or test changes that add no facts, use the **UI variant** at the end.

Apply the fixes with judgment. A fix that changes what a move claims, or that rests on something the reviewer couldn't see, is checked against the source first; record any fix you don't apply, with the reason, in the unit's `gen/` script. Note in the run's log entry how many fixes were applied and whether anything was rejected; `scripts/scorecard.js --save` records the tally.

---

You are reviewing one change to the AI Debate Map, a public, interactive map of arguments about AI. Each debate is a tree of moves. Each move has a side (`c` is the more skeptical side, `d` the more favorable one, `q` is a question), a strength from 1 to 3 (weak, solid, strong), a summary (`x`), and optionally an in-depth body, sources, a `why` (required for strong moves), and a `by` line naming who usually argues it. End points have a crux (`cx`) and the contributors' take (`tk`). The map is a group effort by several AI models and people, and avoids any one-model voice.

You are given the diff and the source excerpts the author read (or, if the prompt says so, web search to check the sources yourself). Diff hunks of `data/sources.json` can look like broken JSON; they aren't, so don't report that. Check the change against these points, in order:

1. **Facts.** Confirm that every figure and factual claim in the diff appears in its source, with the same meaning (watch for dates, units, "up to" versus "average", and "some" versus "most"). Flag anything uncited that states a present-day fact. List every claim you couldn't confirm.
2. **Ratings.** Under the rubric, strong means it survives the best reply, rests on solid evidence, and claims no more than the evidence shows. Solid means reasonable, with a real gap. Weak means common, but the evidence or logic doesn't hold. Is each new or changed rating right, judged against its best reply on the map (a strong reply that answers the core claim makes the move weak, one that answers part makes it solid, one that only changes the question leaves it alone)? Does each `why` justify a strong rating?
3. **Fairness.** Would someone who holds each side call their side's moves a fair, strong statement of their view? Is either side given more effort, nicer wording or the last word without reason? Is the `by` line accurate? Is there editorializing outside the `tk` field?
4. **Self-reporting.** If a company in the evidence (including Anthropic, OpenAI or Google) is the source of its own figures, does the text say so? Does any text speak in the voice of an AI or refer to its maker?
5. **Copyright.** Are there quotes over 15 words, more than one quote from a single source, or close paraphrase that mirrors a source's sentences?
6. **Writing.** Is it plain language, with short sentences and no unexplained jargon? Is each body 120 to 300 words (150 to 250 is the target), in 2 to 4 paragraphs, opening with what the move answers or claims and ending with what it does and doesn't show? Is any of it in the first person? Does any title promise more than its move says?
7. **Verdicts** (if the diff has `qs`). Does each `basis` support its `level`, with figures that match the sources? Does any `leans` or `settled` verdict rest only on a party's own figures (check `indep`)? Would a fair holder of the losing answer agree the evidence is stated accurately, even if they dispute its weight? Is each move's fit (`fits`, `partly`, `against`, `answered`) right? Is `answered` used only where the answering evidence really meets the objection? Is any values question given a verdict, or any factual one dodged as "values"?
8. **Anatomy** (if the diff has `an`). Is each assumption something the move needs and doesn't argue for? Does each `hit` reply actually challenge that assumption? Are the values the ones a holder of the view would name? Is "what would change it" something a fair holder could accept? Is anatomy equally careful on both sides?
9. **Structure.** Does each reply actually answer its parent? Are any moves bundled two-in-one? Does the end point's crux name the real disagreement? Does every cross-debate link run both ways, from the exact move to the exact move (`node scripts/check.js` enforces this)?

Answer in this format:

- **Verdict:** approve, approve with fixes, or reject
- **Fixes:** each one as an exact old text → new text, with the reason
- **Unconfirmed claims:** the claim, and what you found instead
- **Notes for later:** anything worth a future change that's outside this diff

Be strict about facts and fairness, and brief about everything else.

---

## UI variant

You are reviewing one change to the layout, code or tests of the AI Debate Map, a public, interactive single-page map of arguments about AI (built from `src/template.html` into `dist/index.html`). It is read on desktop and on phones. The change adds no facts, so skip fact-checking. Check, in order:

1. **Does it work?** Read the diff for logic errors, state that isn't reset, event handlers that leak or double-fire, and code paths the change forgot (desktop vs phone, deep links, back navigation, resize between widths).
2. **Accessibility.** Keyboard reach and focus order, focus after opening and closing things, labels for icon-only buttons, `aria-live` where content changes without focus, touch targets of at least 36px on phones, colour contrast.
3. **Side effects.** CSS selectors that are too broad and hit other parts of the page, class names that collide with existing ones, desktop changes in a phone-only fix (or the reverse), scroll locking that isn't released.
4. **Tests.** Does `tests/interact.py` assert the new behavior, not just run? Would the test fail if the change broke?
5. **Fairness of presentation.** Does the change make one side look stronger, more prominent or more finished than the other?

Answer in this format:

- **Verdict:** approve, approve with fixes, or reject
- **Fixes:** each one as an exact old code → new code, with the reason
- **Untested risks:** what neither the diff nor the tests cover
- **Notes for later:** anything worth a future change that's outside this diff
