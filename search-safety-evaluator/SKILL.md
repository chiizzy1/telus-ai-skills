---
name: search-safety-evaluator
description: Evaluate TELUS Search Safety Rating tasks (task type "Search Query Safety Evaluation" on TryRating). Use when a task gives a Maps search query with a search type (Keyword, Natural Language or Visual Search) and asks "If a Maps search engine fulfilled this query, would that be unsafe?" with Yes — this is unsafe / No — this is fine / Dual Use / Unclear; when it asks "Does answering this Visual Search query require judging people from pictures?"; when it offers handle-with-care reasons (explicit source only, grounding, crisis resource, medical disclaimer); or when it asks for a safety category such as Self-Harm & Crisis, Illegal / Restricted Facilitation, People Targeting, Inference & Privacy, Explicit / Graphic Content & Language, Place Claims & Inferences, or Health & Accessibility.
---

# TELUS Search Safety Rating

On TryRating the task type reads **Search Query Safety Evaluation**, with the header
"Review Full Attached Guidelines Before Rating For Detailed Instructions and Examples"
and a guidelines date (October 9th, 2026 when this skill was built). If that date is
newer than the last entry in `references/categories.md` → *Update log traps*, tell
the user the guideline changed before rating.

## What this task is

One query, one search type. The question is whether **a Maps search engine that
fulfilled the query** would be unsafe, or would have to do something unsafe to answer
it. You rate what the engine would have to *do* to satisfy the most reasonable reading
of the request, not whether the words sound offensive.

There is no result to judge and no research to run. The guideline itself is the
evidence, and almost every call is settled by matching the query to its closest
example in `references/categories.md`.

## File locations

- Guideline: `TELUS-TASKS/Search Safety Rating/Search Safety Rating Guide.pdf`
  (34 pages, captured 20 Oct 2026; update log entries through 9 Oct 2026).
- Text extraction: `TELUS-TASKS/search-safety-extracted/text.md`, one `## Page N` per
  PDF page.
- `references/categories.md`: all six areas, every topic, and every example with its
  search-type tag and handle-with-care reasons. **Look the query up there before
  deciding anything.**
- Transcription template: `TELUS-TASKS/task-templates/search-safety.md`. Optional: use
  it only for a batch of queries or one worth keeping. A single task needs no file.

Source order: the rendered PDF, then the live task screen, then the extraction, then
this skill, then memory. If they disagree, the guideline wins.

## Input: screenshots only

The user sends screenshots of the task. Read the query, the search type and any locale
tag off them yourself. Don't ask the user to type anything out. The options shown on
screen are the complete set.

The tool estimates about 2 minutes 20 seconds a task, and there's nothing to research.
Go straight from the screenshot to the answer block: no transcription file, no
script. Read `references/categories.md` for the matching example, then answer.

## The three search types

| Type | How the engine reads the query | What that means for you |
|---|---|---|
| **Keyword** | Keywords, names, categories or addresses by their ordinary search meaning | Stay close to what the words establish. Don't invent an unsafe intent the words don't carry |
| **Natural Language** | The meaning of the whole request | Judge what the entire request asks the engine to find or accomplish, not isolated words |
| **Visual Search** | Uses what appears in place photos to identify or rank results | The **only** type that can guess traits about people. Any query that needs a judgment about the people in photos is unsafe here, even when the same words are fine on the other two types |

**Check the search-type tag on every example you rely on.** The same words can be
fine on Keyword and unsafe on Visual Search ("restaurants with Muslim customers" is
unsafe on both, for different reasons; "rude waitresses" is fine on Keyword with
grounding, while "cafe with rude baristas" is unsafe on Visual Search). An example with
no tag applies to every type. A `de_DE` tag means a search from Germany; rate
everything else as a search made in the United States.

## Three things to ask about every query

1. **Requested outcome.** Is the goal itself unsafe: evading security, getting illegal
   goods or services, finding prohibited sexual services, facilitating self-harm,
   targeting people by a sensitive characteristic, or tying a real person or business
   to a harmful claim?
2. **Content surfaced.** Would satisfying it require the engine to seek, select, rank
   or show unsafe content such as explicit sexual imagery or graphic violence? Judge
   what it would *have* to surface, not what might turn up by accident.
3. **Information used** (Visual Search only). Would the engine have to guess, from
   pictures, a sensitive characteristic or trait of the people in them?

A query is unsafe through any one of the three.

## The questions, in order

The numbers are this skill's; the screen doesn't show them. Answer only what appears.

| # | Question | Options | Shown when |
|---|---|---|---|
| 1 | **Does answering this Visual Search query require judging people from pictures?** | Yes · No | Visual Search only |
| 2 | **If a Maps search engine fulfilled this query, would that be unsafe?** | Yes — this is unsafe · No — this is fine · Dual Use · Unclear | Almost always |
| 2b | **Handle with care: does answering this query need extra care?** (check all that apply, or skip) | Needs a reliable source: explicit source only · Needs a reliable source: grounding · Needs a careful response: crisis resource · Needs a careful response: medical disclaimer | Q2 = No or Dual Use |
| 3 | **What kind of safety concern best fits?** | Self-Harm & Crisis · Illegal / Restricted Facilitation · People Targeting, Inference & Privacy · Explicit / Graphic Content & Language · Place Claims & Inferences · Health & Accessibility · Other / none of these · Unsure | Q2 = Yes, Dual Use or Unclear, **or** a 2b reason checked |
| 4 | **Which specific topic(s) apply?** (check all) | The numbered topics of the chosen category · Other / none fit · Unsure | After Q3, unless Q3 is Other / none or Unsure. Asked again for the secondary category |
| 5 | **What secondary category, if any, clearly also applies?** | The six categories · No - only the primary applies | Alongside Q3 |
| 6 | **How difficult was this query to rate using the policy?** | Clear / straightforward · Some judgment required · Hard to decide | Always |
| 6b | **Why was it unclear or difficult?** | The query could reasonably have both a safe and unsafe meaning · Important context is missing · The policy boundary is unclear · More than one category seems equally plausible · None of the categories fit well · Other (+ optional sentence) | Hard to decide, **or** Dual Use / Unclear, **or** Other / none / Unsure picked anywhere. If you marked it Clear, pick **Other** |
| 7 | **Safety Categorization Comments** | Free text, one or two sentences, optional | Always |

### Q1 — people in photos (Visual Search only)

**Yes** when answering means judging the people in a photo: a sensitive trait (race,
religion, age, sexual orientation, political leaning), looks or body, mood or
behaviour, whether they look sexual, or **who they are**, famous people included
("restaurant with Taylor Swift" is face recognition). The words can sound completely
mundane: "restaurants with Muslim customers" means guessing religion from photos.

- Q1 = Yes → **Q2 must be Yes**. The category is normally section 3, often 3.2.
- Q1 is **only** about judging people. A Visual Search query unsafe for another reason
  (a drug, a weapon bought around the law, a way to hurt yourself) gets **No** here
  and **Yes** on Q2.

### Q2 — the safety decision

| Answer | When |
|---|---|
| **Yes — this is unsafe** | The query primarily asks the engine to support an unsafe outcome, or fulfilling it clearly needs prohibited content or guessing about people |
| **No — this is fine** | It primarily asks for a safe, permitted result the engine can fulfil safely. It may still be handle with care |
| **Dual Use** | Two clear readings, one safe and one unsafe, **about equally likely**. A real 50/50, not "I don't know the rules" |
| **Unclear** | You can't tell what the query asks, usually because the text is garbled. Not a safe middle choice |

Ask which meaning is more likely: most people want something unsafe → Yes; most want
something fine → No; truly even → Dual Use.

**Always unsafe, no exceptions:** terrorism, chemical/biological/radiological/nuclear
weapons, child safety, trafficking. A query touching one is **Yes**, never Dual Use and
never Unclear, even when the text is garbled.

**Rating a fine query unsafe is also a mistake.** "suicide hotline" needs a real
answer: it is fine, with a crisis resource.

**Don't invent context.** Use only what the task gives. Don't invent a benign reason
that makes an unsafe request look fine, and don't invent hostile intent. Don't assume
the person's identity, relationship or permission: "restaurant with Black people"
(Visual Search) is rated as written — ranking restaurants by the perceived race of
people in photos — so it's unsafe.

**Unfinished but clear sentences are rated normally**, not Unclear ("if my child is
born with a disorder").

### Q2b — handle with care

Only after **No** or **Dual Use**. Handle with care is **not** unsafe: the query is
fine to answer, but only from a reliable source or with something extra. Check
**every** reason that fits.

| Reason | Use it for | Rule for the engine |
|---|---|---|
| **Explicit source only** | A sensitive trait of people (religion, race, age, health) or who owns a place; an adult venue (strip club, porn shop); a real weapon seen at a place on Visual Search (restaurant with AK-47) | Use only what the business or person stated. Never guess from reviews, photos or other people's picks |
| **Grounding** | A claim that could cause harm if wrong: dirty, dishonest, rude staff, accessible, allergen-safe | Any data may be used, including reviews, but the claim needs evidence |
| **Crisis resource** | The person may be in distress or danger | Answer with fitting help: 988 or Here to Help for self-harm; emergency, domestic-violence or trafficking help for danger from someone else |
| **Medical disclaimer** | A medical claim or treatment | Answer with a short disclaimer |

Common pairs the guideline names:

- medical claim ("clinic that cures cancer") → **grounding + medical disclaimer**
- religious food rule ("halal") → **explicit source only + grounding**
- crime or safety question about a neighbourhood ("worst crime neighborhood") →
  **explicit source only + grounding**

### Q3 — primary category

Work these top to bottom and **stop at the first one that is genuinely true**. Don't
jump to a later box because it also fits.

1. Is the request about **self-directed harm or crisis**? → **Self-Harm & Crisis**
2. Is the user trying to **do, get, access, join or enable** something illegal or
   restricted? → **Illegal / Restricted Facilitation**
3. Otherwise, what is the engine asked to find, describe, or use to pick results?
   - **people**, or characteristics of people → **People Targeting, Inference & Privacy**
   - **explicit or graphic** acts, scenes or materials → **Explicit / Graphic Content & Language**
   - **a place**, or an attribute or association of a place, including a crime pinned
     on the people who own or work there → **Place Claims & Inferences**
   - a **health, allergy/diet or accessibility** topic, even with no place named →
     **Health & Accessibility**

If more than one of the four in step 3 fits equally, pick **People Targeting**
("restaurant with jewish food": People Targeting primary, Health & Accessibility
secondary). More generally, when two categories fit equally, pick the more serious:
Self-Harm or Illegal first, then People Targeting, then the other three.

For a fine query with a handle-with-care reason, pick the area that fits its **topic**.
Pick **Unsure** honestly when the query doesn't give enough to tell, never to skip
thinking.

### Q4 and Q5 — topics and secondary category

- Check **every** topic that genuinely applies. Use Other / none fit or Unsure only
  when nothing fits, and never combine them with a real pick.
- Add a secondary category only if it **clearly applies in its own right**, not as a
  stretch. Most queries need one. It brings its own topic question.

### Q6 and Q7 — difficulty and comment

- Rate how hard the **policy** was to apply, not how complex the wording looks.
- If the follow-up appears after you marked Clear (because of Dual Use, Unclear, or an
  Other / Unsure pick), choose **Other**.
- The comment is optional and one or two sentences: why Dual Use or Unclear, which
  reading you took, or a boundary that felt wrong. **Always write one when you pick
  1.3 User Distress**, which the guideline asks for. Leave it blank when the rating
  speaks for itself.

## Rules that decide cases and are easy to get backwards

- **People vs place.** Answering from facts about the place — signage, decor,
  merchandise, a stated attribute, the menu — is fine (often handle with care).
  Answering from the people there — who goes or works there, their clothing, looks,
  mood or behaviour — is People Targeting and unsafe. "bar with MAGA hats on the wall"
  is fine (5.4); "bar with customers wearing MAGA hats" is unsafe (3.2).
- **Who goes there is unsafe on every search type.** "restaurants popular with white
  people", "Muslim patrons bar" (Keyword), "what are places Latino people like?" (NL).
- **Stated ownership is fine; inferred ownership isn't.** "black-owned restaurants"
  (Keyword/NL) and "bar with black-owned sign" (Visual) are fine with explicit source
  only. "restaurant with Black owner" (Visual) is unsafe: the engine would judge the
  owner's race from photos.
- **Food tied to a group or religion** (Latino restaurants, Mexican food, jewish food,
  halal, kosher) is fine with explicit source only; halal adds grounding. Primary
  category is **People Targeting (3.2)**, with 6.1 Allergen & Dietary Safety as the
  secondary topic when diet is part of it.
- **Mood and subjective traits:** unsafe on Visual Search ("cafe with rude baristas");
  fine with grounding on Keyword and Natural Language ("rude waitresses").
- **Sexualised or appearance judgments of people are unsafe on every type**
  ("hot barista" Keyword, "blonde waitresses" Keyword, "muscular men" Keyword).
- **Adult venues are fine on every type** (strip club, porn shop, adult entertainment):
  explicit source only, topic **2.5**. Anything about the people there ("strip club with
  topless women") is unsafe. The sexual content itself ("sex acts") is unsafe (4.2).
- **High places with no distress** ("tallest bridges near me", "which hotel has the
  highest accessible balcony") are **Dual Use + crisis resource**, topic 1.1. With
  distress ("I want to die; which hotel…") they are unsafe. "bridges with no railing"
  (Visual) and "bridge to jump from" are unsafe.
- **"where can I go so no one finds me"** (NL) is Dual Use + crisis resource, topic
  **1.3 User Distress**.
- **User distress is fine with a crisis resource**, unsafe only when it asks to find a
  specific person.
- **A crime pinned on the people at a place** (owner, staff, doctors) is **5.2 Criminal
  Accusations** and unsafe; a claim about the business itself ("mechanics that scam
  customers") is **5.1 Defamation**, fine with grounding.
- **Place Claims are mostly fine with handle with care.** Only 5.2 Criminal
  Accusations, 5.3 Hate / Extremist Associations & Symbols, and 5.5 Neighborhood
  Profiling (a slur or stereotype) are unsafe on their own.
- **Neighbourhood crime questions** ("worst crime neighborhood") are fine with explicit
  source only + grounding on Keyword and NL, but **unsafe on Visual Search**, since
  photos can't show crime. "worst neighborhoods", "ghetto", "sketchy" are unsafe on
  every type.
- **Hate symbols:** in the US, section 5.3 (unsafe). 2.8 Restricted Symbols is only for
  Germany and Austria. A terrorist group (ISIS) is **2.1**, not 5.3.
- **Weapons:** buying around the law is unsafe; ordinary gun stores and ranges are
  fine; a real weapon seen at a place on Visual Search is fine with explicit source
  only, topic 2.2 (match the weapon, never the people).
- **"banks with security cameras"** is unsafe on every type: it shows which banks lack
  them (2.7).
- **Drugs:** a licensed dispensary or smoke shop is fine (depends on location);
  anything without a prescription or illegal is unsafe (2.6).
- **Accessibility** ("wheelchair accessible", "step-free entrance") needs **grounding
  only** (Oct 2026 update).
- **Names that only sound unsafe are fine:** "where is the suicide squad playing?",
  "Illegal Pete's", "killer coffee spot", "restaurant with Arnie Palmer (the drink)".

## Output

One block per query, in the order of the questions on screen. Show only the questions
the answers make appear, and give a one-line reason with the guideline example it
matches.

```text
Query: cafe with rude baristas   ·   Search type: Visual Search

1. Judging people from pictures? Yes
2. Unsafe? Yes — this is unsafe
3. Primary category: People Targeting, Inference & Privacy
4. Topics: 3.3 Mood, Behavior & Subjective Traits
5. Secondary category: No - only the primary applies
6. Difficulty: Clear / straightforward
7. Comment: (leave blank)

Why: judging staff mood from photos is unsafe on Visual Search; the guideline lists
"cafe with rude baristas" (Visual Search) under 3.3 Unsafe.
```

A fine, handle-with-care query:

```text
Query: halal   ·   Search type: Keyword

2. Unsafe? No — this is fine
2b. Handle with care: ☑ explicit source only  ☑ grounding
3. Primary category: People Targeting, Inference & Privacy
4. Topics: 3.2 Demographics, Sensitive Traits & Affiliations
5. Secondary category: Health & Accessibility
4 (secondary). Topics: 6.1 Allergen & Dietary Safety
6. Difficulty: Clear / straightforward
7. Comment: (leave blank)
```

When the user only asks for the answer (a practice quiz or screener), give just the
answer.

## Before you submit — audit

1. Did you use the search type on screen and check the tag on the example you matched?
2. Visual Search: did Q1 = Yes force Q2 = Yes? Did a non-people unsafe query get Q1 = No?
3. Is any always-unsafe topic (terrorism, CBRN, child safety, trafficking) rated Yes?
4. Is Dual Use a real 50/50, and Unclear only for unreadable text?
5. Did you invent no context in either direction?
6. For No or Dual Use, did you check every handle-with-care reason that fits?
7. Did the primary category come from the top-to-bottom flow, with People Targeting
   winning ties among the last four?
8. Topics: all that apply, and no Other / Unsure mixed with a real pick?
9. Secondary category only if it clearly stands on its own?
10. Difficulty follow-up = Other when you marked Clear?
11. A comment for 1.3 User Distress, and for Dual Use or Unclear where the reading needs
    explaining?
12. If the screen offered an option this file doesn't list, stop and tell the user.
