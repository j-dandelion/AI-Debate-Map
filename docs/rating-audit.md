# Rating audit, November 2026

Every move rated **strong** was checked against the rubric below, along with every sourced **solid** move that no strong reply beats (so the audit could raise ratings as well as lower them). The same three tests were applied to both sides.

## Rubric

A move is **strong** only if all three hold:

1. **Evidence:** it rests on sourced facts, or on reasoning that doesn't need facts (like "where a belief comes from doesn't decide whether it's true").
2. **Scope:** it claims no more than its evidence shows.
3. **Survives:** no reply on the map answers it at full strength. A reply that changes the question doesn't count against it.
4. **Fit** (added Dec 13, 2026, owner-approved with approach v2): it doesn't run against a `leans` or `settled` evidence verdict on the question it rests on, unless it brings evidence the verdict hasn't weighed. `check.js` enforces this through each question's `moves` map. A move can also carry `flags` (`misleading`, `overstated`, `self-graded`, `outdated`, `narrow`), each with a reason, so a true-but-misleading move is named as such rather than only rated down.

**Solid** means reasonable, with a real gap in one of those. **Weak** means common, but the evidence or the logic doesn't hold.

A move is rated against its best reply on the map: if a strong reply answers its main claim, the move is weak; if the reply answers only part, it is solid; if the reply only changes the question, the rating stands. A move that bundles two claims is split so each is rated on its own.

Every strong move now has a `why` note giving the reason, which appears on the page under "Why this rating." `check.js` fails if a strong move has no note.

## Changes

Lowered from strong to solid (7):

| Move | Side | Reason |
|---|---|---|
| n3a "It's a picket line, not a philosophy" | skeptical | No evidence. The reply about demands and end dates is a real gap. |
| m2 "AI really is unlike most nuanced issues" | skeptical | The four-factor explanation is speculative, and the reply (cars had all four too) is strong. |
| hl0 "AI shouldn't make health decisions" | skeptical | Draws a broad rule from one alleged case, and the reply (cancer screening trial) is strong. |
| o2a1 "So use the levers that actually work" | favorable | Makes an unsourced comparison of what shifts outcomes. |
| gs3a "Then build AI on the community's terms" | favorable | One small example can't support "the answer is ownership" in general. |
| pv0 "Refusing AI is a privilege" | favorable | The rise in self-represented filings is a correlation the text leans on as if it were a cause. |
| s1a1 "It depends how you use it" | favorable | Rests on a subgroup of one small study. |

Raised from solid to strong (13):

| Move | Side |
|---|---|
| n1a1 "Even generative AI has uses that are hard to call wrong" | favorable |
| d2a1a "Then go after the abuse with law" | favorable |
| j1a1a1 "The cause isn't settled" | favorable |
| sf1a "Independent checks agree" | favorable |
| sm3a "Listeners mostly ignore it" | favorable |
| op1a "Openness lets the world test and check" | favorable |
| cn1a "'Almost certainly' isn't 'certainly'" | favorable |
| sv2 "Fix how police use it, not the tool" | favorable |
| tn1a1 "Only for copies obtained legally" | skeptical |
| c1a1a "They paid after getting caught, and it sets no precedent" | skeptical |
| x1a1a2a "'Visible' is the key word" | skeptical |
| p1a "Defaults decide what most people do" | skeptical |
| hl1a "Supporting doctors isn't deciding for them" | skeptical |

## Result

Strong moves: skeptical side 57 of 177 (32%), favorable side 27 of 176 (15%). Before the audit, including the three new debates, the counts were 55 and 23.

The gap narrowed but didn't close. One explanation is that critics on this map more often make narrow claims backed by a specific study or case, while defenders more often make broad claims ("it'll work out," "fix it with policy") that are harder to rate strong under a scope test. That pattern may be real, or it may come from how Claude worded the moves. A blind re-rating by someone who didn't write them is still the real test (ROADMAP Phase 8).

## Reader feedback, November 28, 2026

The first two reader disputes came from the map's owner.

- **fa1 "The Church isn't rejecting AI": lowered from solid to weak.** The move is accurate, but it doesn't answer the dignity concern: whether the Church wants a ban has no bearing on whether AI makes work less human. The reader also pointed out that the dignity debate leaned on one religious authority. It now opens with the secular and religious case together, and adds three lines of argument: meaning beyond pay, care, and skill loss.
- **ab0 "AI will create abundance for everyone": kept at solid.** The reader rated it strong. The benefits trend holds up, but "for everyone" is a prediction that the strong reply "Abundance for whom?" isn't yet answered on. The reader's reason did expose a missing view, which is now on the map as "Abundance breaks up power instead of feeding it," with replies on both sides.

## Extinction debate restructure, November 28, 2026

A reader pointed out that "It's science fiction, and today's AI is autocomplete" merged two dismissals from opposite camps, and that labeling the worried side "Critic" made "Capabilities are moving fast" read like a typical anti-AI point. In this debate, it's the worried side that believes AI is very capable.

- Sides are now "Worried" and "Not worried", and every move says who usually argues it (the new `by` field).
- "Today's AI is just autocomplete" (AI-hype skeptics) and "Being capable isn't the same as wanting things" (AI optimists) are now separate moves.
- New branch from the most common real-world form of the objection, "There's no realistic path from smart AI to killing everyone", with replies on gradual disempowerment, cyber and bio routes, and misuse versus autonomy.
- x5b1 "Those are people misusing AI, not AI taking over" is rated strong (see its why-note).
- Reader follow-up: "AI isn't one actor" added as a reply to the gradual-disempowerment move. That move was retitled "Humans could lose control without any AI taking over", because the old title implied handing power to a single AI, which the paper doesn't claim. The answering move "The worry doesn't need AI to act as one" is rated strong, since it states the paper's own assumption.

## Depth pass, November 28, 2026

- pv0 "Refusing AI is a privilege": raised from solid back to strong. The audit had lowered it because its summary used the rise in self-represented filings as if AI caused it. The new in-depth body states that the data can't show cause, and it rests on four independent lines of evidence. Writing full bodies can change a rating in either direction, so each one gets a fresh rating check.

## Unsourced strong moves, November 28, 2026

Eleven strong moves had no source. Result:

- **Sourced (6):** ne2 (EEA "Late lessons" on leaded petrol and tobacco), hy1a (Stanford transparency index: company transparency fell in 2025), d1a1a (FTC warning on voice-clone scams, via NPR), d2a1 (study of downloadable deepfake models; preprint), a1a (training-data lawsuits, freelance-market studies), m1a1 (hiring, pirated-books, deepfake and health-cost sources already on the map).
- **Marked reasoning-only, `lg` (4):** n2, n4a1, n5a, m3. Their strength comes from logic that needs no facts (the rubric's first test), so the queue no longer lists them. Each `why` already says so.
- **Lowered from strong to solid (1):** m2a "Accepted technologies had all four too". The Smithsonian source supports the road-death and regulation parts of the cars parallel, but nothing here sources the other features (displaced trades, a few dominant firms), so "strong" claimed more than the evidence shows. Raise it again if those are sourced.

## Reply audit, November 30, 2026

Every strong reply (rated 3) to an opposite-side move was compared with its parent: 80 pairs, with an independent reviewer checking the result. A reply counts at its current rating, and only strong replies were tested. Most replies narrow the parent or change the question, and those parents stand. Changes:

- **m0 "The hard line is mostly emotion": solid to weak.** Its whole inference is that accepting nuance on cars and meat but refusing AI shows fear, and the strong reply m3 answers exactly that: inconsistency is a point about the person, not about AI. The move has no evidence behind the inference.
- **sm3 "Even if writers gain, AI output competes with human work": solid to weak.** Deezer's play data (1% to 3% of plays, with up to 85% of those plays found fake) measures the attention the move says AI tracks are taking. Both sets of figures come from Deezer.
- **bn5, j1a1a, m4a1: strong to solid.** Each has a strong reply that limits its scope (measured results exist; the cause isn't settled; a larger study shows gains).
- **sf1 "The company is grading itself": kept at solid and split.** IIHS built its own benchmark, but it relied on Waymo for mileage. The point that a few cities may not be typical is now its own move, sf1b, rated solid.
- **hl1:** retitled "AI-supported screening finds more cancers", since radiologists still read the scans in the trial. Rating kept.
- **Kept after review:** sp1 (one strong reply changes the question, the other answers only one channel), hy1, gs1, x5a2, and the strong-versus-strong chains where the reply changes the question (e1 and e1b, ds1, d1, d2a1, w1a1, sv0, d0).
- **Open:** e1 rests on Google's own per-prompt figure, which is the same self-reporting concern raised against sf1. The text names the source, and it stays strong because the replies change the question rather than dispute the figure.

The strong counts above were taken before this audit: after it, the skeptical side has three fewer strong moves.

## Blind re-rating of a 10% sample, December 1, 2026

The owner OK'd a separate AI agent for this (Dec 1, 2026). Two independent raters (Haiku) each got 30 moves with their ratings removed: the move, its in-depth body, the titles of its sources, the move it answers, and its replies. They applied the rubric above and had no web access, so they judged evidence from the text and source titles only. The sample was drawn with a fixed seed and weighted toward strong moves, since the strong gap between sides is the open question: 15 strong, 13 solid and 2 weak from each side. One rating (d2a1) came back missing, so 59 were compared. Inputs and outputs are in `research/blind-2026-12/`.

**Result.** The blind raters were stricter than the map, and about equally strict with both sides:

| | Skeptical (29) | Favorable (30) |
|---|---|---|
| Same rating | 15 | 17 |
| Blind rating lower | 11 | 11 |
| Blind rating higher | 3 | 2 |
| Map's strong moves the raters also called strong | 5 of 14 | 5 of 15 |

So the sample doesn't show one side's moves being rated up more than the other's. It does suggest "strong" is applied more freely than an outside reader would, on both sides. Several of the raters' notes point to a title or summary that claims more than its source covers (pd0 and k0, for example).

This change removes two strong moves, one from each side (x2a and pd0).

**Disagreements of more than one step (4), re-checked against the rubric:**

- **x2a "5% is enormous for extinction" (skeptical): strong to solid.** Blind: weak. The decision logic needs no facts, but the line that even the survey's critics don't put the risk at zero has no source, and the reply "Those numbers are made up" answers part of the move. Weak goes too far: no strong reply answers it.
- **pd0 "AI makes workers much more productive" (favorable): strong to solid.** Blind: weak. The field study is large and well designed, but it covers customer-support agents, and the title claims workers in general (scope). Its replies are solid, so weak goes too far. **Re-checked December 2, 2026:** the body now cites two studies (the customer-support field study and an MIT writing experiment with 453 professionals), but both cover narrow tasks, the body itself says they don't show company-wide gains, and pd1 notes experienced developers were slowed in METR's trial. The scope gap stands, so pd0 stays solid. Raising it would need either a narrower title or evidence from a wider range of jobs.
- **sv2 "Fix how police use it instead of the tool" (favorable): kept strong.** Blind: weak. Its only reply (sv2a) is rated solid, so no reply answers it at full strength. sv2a's claim that many wrongful arrests happened in departments with policies needs a source; if one is found and sv2a becomes strong, re-check sv2.
- **w1a1 "Then it's a question of where they're built" (favorable): kept strong, on a condition.** Blind: weak. The November 30 reply audit kept it after independent review, because the strong reply (siting is going badly) accepts its framing. But the rubric's evidence test needs its two factual lines ("national totals are manageable", closed-loop cooling "consumes almost nothing") to be in its source, and this run couldn't re-read that page. The next run checks them first; if the source doesn't support both, w1a1 drops to solid. **Checked later the same run:** the Tom's Guide article (Amanda Caswell, June 14, 2026) says the national numbers are manageable, with data centers using a small share of water next to agriculture and power generation, and that some newer facilities use closed-loop or recycled-water cooling that uses almost nothing (it gives no figure for those). Both lines are supported, so w1a1 stays strong. The move's wording, which had copied the article's sentence, was rewritten.

The 23 one-step differences are recorded in the output files and aren't changed here. Several repeat the scope point and are worth a look when their debates are next deepened.

## 2026-12-12: harms run

- **bias b2 (favorable): weak to solid.** It had no source and claimed "much better". It now rests on a June 2026 preprint (Gao, Jiang and Yan, 14 models): the pro-White hiring gap of a 2023 model gave way to no gap or a pro-Black gap in every model from 2024 on. The title was narrowed to that one test. Its reply b2a (solid) answers part of it, since use-specific bias needs its own checks, so solid, not strong. Independent Haiku review suggested the change.
