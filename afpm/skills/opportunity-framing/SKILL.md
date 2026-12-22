---
name: opportunity-framing
description: How to frame a product opportunity — a problem for a segment, backed by signals, with no solution chosen yet — and keep it apart from solutions. Opportunity vs. solution vs. outcome, signals vs. proof, the value and viability assumptions of an opportunity, the research agenda, and the Opportunity Solution Tree as a file layout. Use when framing an opportunity, deciding whether something is a problem or a solution, working with an opportunity solution tree, or when an idea arrives as a solution and you need the problem underneath it.
---

# Opportunity Framing

An **opportunity** is a problem, need, or desire of a specific segment, stated from their side, with signals that it exists — and **no solution chosen yet**. It is the middle level of Teresa Torres's Opportunity Solution Tree: an *outcome* the business wants, *opportunities* that would move it if addressed, *solutions* that address one opportunity each, and *experiments* that test a solution. Teams that skip the middle level jump from "we want retention" to "let's build a dashboard" and never learn why nobody used it.

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Language

Write the brief in the language of the conversation. The assumption tags, the provenance labels, and the `opportunity:` field values are fixed English tokens, like `source:` values.

## The tree as files

```
docs/product/
├── overview.md                  outcome + [product] assumptions — the single assumption registry
├── tree.md                      the tree as a generated view (see `product-layout`)
├── opportunities/{slug}/
│   ├── brief.md                 one problem for one segment, with signals  → [opportunity: {slug}] assumptions
│   ├── solutions.md             alternatives compared for this opportunity, and the ones chosen for testing → proposes [feature: {slug}] assumptions (see `solution-exploration`)
│   ├── solution-tests.md        solution tests: design, results, decision per alternative (see `solution-testing`)
│   └── materials/{test-slug}/   the material of one test
├── features/{slug}/
│   ├── request.md               a request as it arrived, with the bet behind it (`/take-request`)
│   ├── idea.md                  clarified idea brief — the path without exploration, with a parent opportunity (optional, declared) → [feature: {slug}] assumptions
│   ├── spec.md → exposure-plan.md
│   ├── metrics.md               the AARS metrics of the feature: audience, signal, threshold, target, events (see `product-metrics`)
│   └── reviews/                 dated critiques, metrics analyses, and feedback analyses of this feature
└── evidence/                    collected and learned across features: interviews, surveys, research, journeys, insights, and data/ (usage exports and feedback corpora — input, never edited)
```

A feature links to its opportunity by reference — the `opportunity:` field of its request or idea brief, the solutions file its spec inherits from — never by folder: the opportunity level is optional, and one opportunity may lead to several features.

`docs/product/overview.md` stays the single assumption registry: opportunity assumptions are appended there with the `[opportunity: {slug}]` scope tag, and an idea brief that belongs to an opportunity inherits those assumptions by reference instead of re-registering them.

**The opportunity level is optional; skipping it is a decision, never an omission.** A team may take a decided feature straight to `/clarify-idea`. When it does, the idea brief says so — `opportunity: none (declared)` — and the assumption the opportunity would have carried ("the problem X exists for Y") is registered explicitly as a `[feature: {slug}] [value]` assumption, so the skipped level leaves a visible trace.

## Personas and the problem

Persona **type** (`primary | secondary | tertiary | negative`, from the `synthetic-personas` skill) and **suffering this problem** are independent dimensions. A `tertiary` persona may not suffer the problem and still be the one who answers the opportunity's viability assumption — they pay for it, approve it, or block it. A `primary` persona of the product may have nothing to do with this particular opportunity. So the brief lists every persona with both: its type and whether it suffers the problem, and names the persona that is missing when nobody in the set suffers it.

**The filter at the opportunity level is relation to the problem, never type.** The type never rules a persona out of an opportunity; it only says which assumption their evidence can inform (value for `primary`/`secondary`, viability for `tertiary`, scope for `negative`).

## Opportunity vs. solution vs. outcome

| It is…            | Sounds like                                     | How to recognize it                                             |
| ----------------- | ----------------------------------------------- | ------------------------------------------------------ |
| An **outcome**    | "Increase retention", "cut support cost"        | The business wants it; no user is named. It is written in the overview. |
| An **opportunity**| "Team leads lose the decisions made in meetings" | A segment and a behavior or cost; several solutions could address it. |
| A **solution**    | "A better whiteboard", "automatic meeting notes" | It can be built. Only one of many answers to the problem. |

How to recognize a solution presented as an opportunity: it can be built. An opportunity can only be understood. When an opportunity arrives as a solution, record the solution as a *candidate idea* and ask for the problem behind it: "what would have to be true about these people for a better whiteboard to matter?" One opportunity may later lead to several ideas — whiteboard, live notes, live agenda, quick voting — and that is the point of framing it first: `/explore-solutions` puts them side by side against the evidence, and `/design-solution-tests` tests the ones chosen before any one of them is specified.

## Signals vs. proof

A **signal** makes the problem more likely: support tickets, a line in a strategy deck, a competitor shipping something, a number in a brief, a synthetic interview. **Proof** is evidence with named provenance that meets the registry's hierarchy (`real` > `survey` > `secondary` > `synthetic`). Every signal in a brief carries a provenance label:

- `real` — observed behavior or words from real users, with the file.
- `survey` — from a survey analysis, with n.
- `secondary` — market evidence from `docs/product/evidence/research/`.
- `synthetic` — from synthetic personas or interviews; a hypothesis, not evidence.
- `unverified` — stated by someone (a stakeholder, a deck, a number without a source). Numbers quoted in a brief are `unverified` until the source is named.

A brief full of `unverified` signals is a fine brief — it just has a longer research agenda.

## The assumptions of an opportunity

Two assumptions carry the risk before any solution exists, both stated so an instrument could prove them wrong:

- `[opportunity: {slug}] [value]` — the segment has this problem badly enough to act (pay, switch, work around it today). "They would like X" is not falsifiable; "they spend N hours a week on the workaround" is.
- `[opportunity: {slug}] [viability]` — solving it moves the outcome the business cares about: revenue, retention, or upgrade for commercial products; the sponsor's metric or a cost avoided for internal ones.

`[usability]` and `[feasibility]` belong to solutions and are usually premature here; register one only if it bounds the whole opportunity ("the data this needs is not captured anywhere").

## The research agenda

The payoff of a brief: for each assumption, the cheapest instrument that could resolve it, in order of cost.

1. **Data the product already has** — logs, tickets, revenue by segment. Free; often ignored.
2. **Secondary research** (`/research-market`) — does the market show this problem is real and paid for? Cheap, never conclusive about *your* users.
3. **Survey** (`/design-survey`) — how many, how often, how much. Recruits the interview pool through its opt-in block.
4. **Interviews** (`/design-interview`) — why, and what people do today. Recruited among survey respondents who opted in, preferring those whose answers contradict an assumption.

An agenda without a decision attached is a reading list: say what decision each assumption unlocks and when the team needs it.

## Brief format

```markdown
---
created: {YYYY-MM-DD HH:MM}
status: framed | minimal | discarded
segment: {who, specifically}
personas: {slugs from docs/product/personas/, or "none yet"}
---

# Opportunity: {title}

{One sentence: the problem, the segment, why now.}

## Segment and personas
- {persona name} ({type}) — suffers it / does not suffer it
- Missing: {the persona that would suffer it, if none in the set does — or "none"}

## Signals
| Signal | Provenance | Source |
|---|---|---|
| … | real / survey / secondary / synthetic / unverified | {file or who said it} |

## Business outcome
{Commercial: revenue, retention, upgrade. Internal: sponsor metric or cost avoided.}

## Constraints
{Budget, dates, compliance — facts that bound any future solution, not decisions about it.}

## Assumptions
{References to docs/product/overview.md — the single assumption registry. No independent list.}
- [opportunity: {slug}] [value] {assumption as registered}
- [opportunity: {slug}] [viability] {assumption as registered}

## Research agenda
| Assumption | Instrument | Decision it unlocks | By when |
|---|---|---|---|

## Candidate ideas (not evaluated)
- {solutions that came up while framing — recorded, not evaluated}
```

Save to `docs/product/opportunities/{slug}/brief.md`; the folder name is the slug the `[opportunity: {slug}]` tag uses, and the solutions file, the tests file, and the test materials of this opportunity are stored in the same folder. `created:` is the creation date; the file is revised in place. Three statuses: `framed` (went through `/frame-opportunity`), `minimal` (created by `/clarify-idea` after the user declared no parent — statement, segment, and the `[feature: {slug}] [value]` assumption it references; no signals table, no research agenda; framing it for real still takes `/frame-opportunity`), and `discarded` (saved with the reason — that record is useful later too).

## Anti-patterns

- A solution wearing the opportunity's clothes ("users need a dashboard")
- An outcome posing as an opportunity ("increase engagement") — no segment, no behavior
- A segment so broad nobody is excluded ("all users")
- Signals promoted to proof because they came with a number
- Asking the user to imagine the solution while framing the problem
- Framing forever: a research agenda with no decision and no date attached
- Skipping the level silently — the idea brief must say `opportunity: none (declared)`
- Promoting a parked candidate idea straight to `/clarify-idea` without letting it compete — the candidate list is the input of `/explore-solutions`, not a shortlist
- Filtering personas by type instead of by relation to the problem — a `tertiary` who does not suffer it can still answer the viability assumption
