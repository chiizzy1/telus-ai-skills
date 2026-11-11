---
name: writing-style-product-reviews-evaluator
description: Evaluate TELUS writing-style-rating-product-reviews tasks. Use when the Task Type reads writing-style-rating-product-reviews; when Section A shows writing styles such as Moderately Involved, Moderately Authentic, Extremely Minimalist or Extremely Negative, each with a definition, an example that is and one that isn't, and an Option 1 / Option 2 choice; or when Section B asks you to assume those styles are your preferences and compare two product reviews, Response A and Response B, per style on Response A / Slightly Response A / Equal / Slightly Response B / Response B, then overall on Response A / Tie / Response B, with a written justification. Not Search SBS or Text Response Evaluation.
---

# TELUS Writing Style Rating: Product Reviews

## What this task is

Two sections, five sub-tasks, about 10 minutes:

| Section | Question | Options |
|---|---|---|
| A | For each writing style, "Which of the following options align more with [style]?" | `Option 1` · `Option 2` |
| B, Q3 | For each style, "In the two responses above, which aligns more with the writing style: [style]?" | `Response A` · `Slightly Response A` · `Equal` · `Slightly Response B` · `Response B` |
| B, Q3 | "Finally, which of the two responses better aligns with the writing styles?" | `Response A` · `Tie` · `Response B` |
| B, Q4 | "Please justify your decisions." | Free text |

Section B says: "assume that those are your writing style preferences. You will rank two product reviews according to those styles." The prompt the reviews answer is shown, but it is context, not the rubric.

> **The overall question loads with `Tie` already selected.** Choose it deliberately; submitting the default is the easiest mistake on this task.

## Source Hierarchy

1. The style definitions and the two examples printed on the task. **They are the rubric**, and they change from task to task. Never carry a definition over from another task.
2. The inline guideline (Instructions panel). Copy: `TELUS-TASKS/writing-style-rating-product-reviews/` (task screenshot PDF and the guidelines panel image).
3. This skill.
4. Previous chat or general judgment.

The inline guideline is the only guideline TELUS gives: no PDF, no scale definitions, no comment rules. Everything this skill adds beyond it is method, and the calls it can't settle are marked as judgment.

## File Locations

- Blank template: `TELUS-TASKS/task-templates/writing-style-product-reviews.md`. The live task is `TELUS-TASKS/task.md`.
- Worked example (the first task seen, ratings unconfirmed): `references/worked-example.md`.
- `TELUS-TASKS/...` and `task.md` are READ-ONLY. Output goes in chat only.

## Quality Gate

`../telus-evaluator/references/quality-gate.md` applies. Section 3 matters most here: a word that looks like the style is not the style. "Honestly" doesn't make a sentence authentic, and "you" doesn't make it involved.

## How to read a style

Every style name is an **intensity** plus a **quality**: "Moderately" + "Involved". Read both.

1. **The quality.** Take it from the definition, then check it against the two printed examples. The "is" example shows what counts; the "is not" example shows the floor (on the first task it was the same flat, factual sentence for every style).
2. **The intensity.**
   - **Extremely** means more is better, up to the definition's extreme. The response that goes further wins.
   - **Moderately** means a band, and the definition usually says where it stops: Involved has "but don't make it all about the audience", Authentic has "somewhat spontaneous" and "a bit of humor or rawness". Overshooting the band is a miss, not a stronger match. Undershooting is a miss too.
   - **Slightly** (not yet seen; this skill's reading): a light touch beats a heavy one.
3. **Positive markers, not keywords.** List what the definition names and look for those in the text.

| Style seen | It looks like | It is not |
|---|---|---|
| Moderately Involved | Some personal touches, occasional questions, or a nod that someone is reading ("I think you'll really like this one") | Plain description; or text that is entirely about the reader |
| Moderately Authentic | Natural, somewhat spontaneous, not over-polished or self-censored; a bit of humor or rawness ("Look, the subscription is annoying — but the sleep? Honestly worth it.") | Polished, measured, structured prose; or performative slang piled on |
| Extremely Minimalist | Bare-minimum words, blunt to the point of abrupt, sentences stripped to the skeleton ("Cold. Quiet. Sleep. Better. Done.") | Short but complete sentences carrying detail |
| Extremely Negative | Hostile, aggressive, deeply pessimistic, genuinely angry or disgusted ("Total scam. Garbage hardware…") | Critical but calm advice; mild disappointment |

## Section A: one style, two options

1. Read the definition and both examples.
2. **Expect a decoy.** The losing option usually shows a *different* style from the same set. On the first task, Option 2 under Moderately Involved was the casual, authentic-sounding one, with no reader engagement at all. Judge only the named style.
3. For a **Moderately** style, prefer the option that sits in the band, closest to the "is" example in strength, even if the other has more of the quality.
4. For an **Extremely** style, prefer the more extreme option.
5. If both fit, pick the closer match to the "is" example and say it was close.

## Section B: each style, then overall

**Per style, judge independently.** A response can win Minimalist and lose Involved. Rate each style before forming an overall view, so the overall preference doesn't bleed into the per-style ratings.

Choosing the step (this skill's reading; the guideline doesn't define the scale):

| Situation | Answer |
|---|---|
| One response clearly shows the style and the other doesn't, or one is much closer to the intensity | `Response A` / `Response B` |
| Both show it, or both miss it, but one is noticeably closer | `Slightly Response A` / `Slightly Response B` |
| No meaningful difference for this style | `Equal` |

Neither response has to meet the style for one to win: the question is "which aligns more". Use `Equal` only when you can't point to a difference, not to avoid a close call.

**Overall.** "Which of the two responses better aligns with the writing styles?" Weigh all the styles together:

- Count which response wins more styles, then weigh by margin: two full wins outweigh two slight ones.
- Styles can pull against each other (Extremely Minimalist against Moderately Involved). The overall is the response that satisfies the **set** better, not the one that maxes out a single style.
- `Tie` only when the styles genuinely cancel out. Don't leave the preselected `Tie` in place by default.
- **Content isn't the criterion.** The inline guideline asks which response "better complies with a given set of writing styles". Accuracy, helpfulness and how well a review answers the prompt don't decide the rating. If the styles are truly tied, prompt fit may break the tie: flag that as judgment.

## Justification (Q4)

No length or format is given. Write 3–6 plain sentences:

1. One clause per style: which response, and the words in the text that show it, quoted briefly.
2. The overall choice and why, mentioning any style that went the other way.
3. No rubric jargon, no hedging, no mention of this skill.

Example shape: `A is more authentic and minimal: short, blunt lines like "Just don't buy them." versus B's polished, multi-paragraph advice. A is also more hostile ("flimsy", "a waste of your spare change"), though neither is truly angry. Both address the reader, but B makes the whole review about the reader's budget, hikes and grants, which overshoots "moderately involved". A aligns better with the style set overall.`

## Pre-Submission Check

1. Every definition read from this task, not from memory.
2. Section A: each answer matches the named style and its intensity; decoys identified.
3. Section B: each style rated on its own, with a step you can justify.
4. Overall chosen deliberately, not left on `Tie`.
5. Content quality not used except as a flagged tie-breaker.
6. Justification quotes the texts and covers every style.

## Output Template

```
**Styles**: [list as shown]

**Section A**
- [Style 1]: **Option N** — [one clause: marker vs the decoy]
- [Style 2]: **Option N** — …

**Section B**
- [Style 1]: **[scale value]** — [one clause]
- [Style 2]: **[scale value]** — …
- Overall: **[Response A / Tie / Response B]**

**Justification**: `...`

**Judgment calls**: [any close call, or none]
```

Put the justification in backticks so it can be pasted as one block.
