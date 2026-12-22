---
name: feature-specs
description: Structure and quality bar for evidence-based feature specs — problem, user journey, critical user stories with acceptance criteria, and a falsifiable hypothesis. Use when writing a feature spec or PRD, defining user stories or acceptance criteria, mapping a user journey, or turning insights into a spec.
---

# Feature Specs

A feature spec in this method is a **bet backed by evidence**, not an enterprise PRD. It stays short enough to critique in one sitting and carries everything the downstream skills need: personas critique it, and the exposure plan is derived from its hypothesis. Nothing in the spec floats free — every claim traces to an insight, and through it to a quote from an interview.

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Language

Write the spec in the language of the conversation — the language the user is writing in now. Evidence files in another language (insights, transcripts, research) do not change it: quotes stay verbatim in their original language, everything around them follows the conversation.

The structure below is written in English only because skill files are. **Translate all of it**: section headings, labels (*Acceptance criteria*, *Traces to*, *Evidence*, *Explored in*, *Tested in*, *Metrics*), the user-story pattern ("As {persona}, I want…, so that…"), and the hypothesis pattern ("We believe… We're wrong if…") — use the natural equivalents in the conversation's language. A spec in Spanish has no English headings. What stays in English are only the fixed tokens: assumption scope and risk tags (`[feature: {slug}]`, `[value]`…), provenance labels, result tokens (`passed`, `failed`, `not tested (declared)`, `result no longer applies`), and status keywords.

Downstream skills (`/critique-spec`, `/slice-feature`, `/design-metrics`, `/review-evidence`) find a spec's sections by their meaning — the hypothesis and its refutation clause, the tested-before-spec section — never by the English heading.

## Structure

```markdown
# {Feature name}
created: {YYYY-MM-DD HH:MM}

## Problem
{2–4 sentences: the pain, its cost, and why now.}
> Evidence: "{quote or paraphrase}" — {persona}, {insight or interview file}

## Who it's for
{The persona(s) this serves, by name, with one line on why them.}

## User journey
{The primary persona's path, from their point of view:}
1. **Trigger** — {what happens in their life/work that starts the journey}
2. {step} — {what they do, what they see}
3. …
N. **Outcome** — {the moment they get the value; what is different now}

## Critical user stories

### {Story title}
As {persona name}, I want {action}, so that {benefit}.

Acceptance criteria:
- [ ] {observable, testable condition}
- [ ] …

Traces to: {insight title or file}

## Hypothesis
We believe {users} will {behavior} because {motivation}.
We're wrong if {observable signal}.

## Alternatives considered
{Only when the idea comes from `/explore-solutions`. One link and one line per alternative — the comparison is in the solutions file, not here.}
Explored in: docs/product/opportunities/{opportunity-slug}/solutions.md
- {alternative} — discarded: {reason}
- {alternative} — parked: {reason}

## Tested before spec
{Only when the alternative has a tests file. One link and one line per test — the analysis is in the tests file, not here. A spec decision that changed what a test covered says so.}
Tested in: docs/product/opportunities/{opportunity-slug}/solution-tests.md
- T1 {test name} — passed (real, n=…) · {assumption}
- T2 {test name} — failed (synthetic, rehearsal) · {assumption}
- {or} riskiest assumption not tested (declared)
- {if applicable} T{n} — result no longer applies: {what this spec changed}

Metrics: docs/product/features/{slug}/metrics.md
{Only once `/design-metrics` has defined them — one line, the metrics are never repeated here. Without a Tested-before-spec section, the line goes right after the Hypothesis.}

## Assumptions
{References to `docs/product/overview.md` — the single assumption registry; the spec keeps no separate list.}
- [feature: {slug}] [{risk}] {assumption as registered} {— owner: {role}, only when it differs from the default}
```

## Assumptions and risk

Assumptions are kept in `docs/product/overview.md` — the single assumption registry — tagged `[feature: {slug}]`; the spec's Assumptions section references them and never keeps its own list. New assumptions that come up while drafting are proposed to the registry with the user's approval. Classify each by risk, one of four fixed English tokens:

| Risk | The question it carries | Default owner |
| --------------- | ------------------------------------------------------------ | ------------- |
| `[value]` | Do they want it — does it solve a problem they care about? | PM |
| `[usability]` | Can they figure out how to use it? | UX |
| `[feasibility]` | Can we build it with the time, skills, and tech we have? | Tech |
| `[viability]` | Does it work for the business — revenue or sponsorship? | PM |

The owner derives from the risk; write it down only when the real owner differs from the default. Every assumption needs a nameable owner — an assumption nobody owns is an assumption nobody will test.

## Quality bar

- **Traceable.** Every story and journey step must be justified by an insight or interview moment. If the evidence doesn't exist, don't invent it — register the claim as an assumption instead. The Assumptions section is a feature, not a confession.
- **Journey is based on evidence, not aspirational.** Steps describe what interviews revealed about how this persona actually works, with the feature inserted at the point of pain — not an idealized flow. Name the step where the user gets the value.
- **Critical stories only: 3–5.** This is discovery, not a backlog. Each story should be INVEST-shaped — independent, negotiable, valuable, estimable, small, testable — with the persona's real name as the role, never a generic "user."
- **Acceptance criteria are observable: 3–6 per story.** Each one answers yes/no by looking at the product — no "works well", no "is intuitive". Include at least one edge case. Well-written criteria double as validation signals for the exposure plan later.
- **Hypothesis is falsifiable.** The "we're wrong if" clause names a signal you could actually observe. This block is what `exposure-plans` decomposes — a spec without it can't be sliced.
- **Alternatives are linked, not re-argued.** When the idea descends from a solutions file, the spec says which alternatives lost and why in one line each and links the file; it never rewrites the comparison. A spec whose idea skipped the exploration omits the section — the idea brief already records `solutions explored: no (declared)`.
- **What was tested is fixed.** When the alternative has a tests file (see the `solution-testing` skill), the spec links it under *Tested before spec* with one line per test — result and provenance — and keeps the tested version: the mechanism, who does what, the behavior measured, the segment. A spec decision that changes one of them invalidates that test's result; the spec says so in the same section (`result no longer applies`), and the assumption is unverified again for the new version. An alternative that came from an exploration and was never tested declares it: `riskiest assumption not tested (declared)`.
- **The spec is written from a tested alternative without an idea brief.** When the bet is a solutions file plus its analyzed tests file, the opportunity, the persona, the value proposition, what it replaces, and the smallest version come from those files by reference; the spec asks only the detail decisions that remain.
- **From a request, say what is assumed.** A spec written from a request (`request.md` in the feature's folder) usually has no insight or interview behind it. It opens with one `Request:` line — the file, who asked, the date — right under `created:`. Its evidence is the request itself: the trigger and what the requester said, cited as that. Roles are the ones the request names when no persona exists. The journey is marked as assumed, in one line above its steps, instead of being presented as observed; only the bet goes to the registry, not every assumed step. Stories trace to the request. Its scope is the request's first version; what the request left for later is listed as out of scope.
- **Metrics are linked, not repeated.** Once the feature's AARS metrics exist (see the `product-metrics` skill), the spec carries one `Metrics: docs/product/features/{slug}/metrics.md` line next to *Tested before spec*; the definitions are in the metrics file.
- **Accessible.** Short sentences, no jargon a newcomer to the product would trip on.

## Location

Save to `docs/product/features/{slug}/spec.md` — one folder per feature, shared with its request, idea brief, exposure plan, metrics, and `reviews/`; `{slug}` is the slug the feature's `[feature: {slug}]` assumptions carry. The `created:` line under the title is the creation date (a fixed English token, like `source:`). Revise in place: after a critique panel, edit this file rather than creating a new one.
