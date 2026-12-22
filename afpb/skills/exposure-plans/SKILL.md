---
name: exposure-plans
description: How to build an Exposure Plan — an ordered set of accumulative reveal levels that validate a feature's hypothesis layer by layer, each level testing one falsifiable assumption. Use when slicing a feature, planning a progressive reveal, designing how to validate a hypothesis in stages, or deciding what to expose to which users in what order.
---

# Exposure Plans

An Exposure Plan turns a feature spec's hypothesis into an ordered set of reveal levels. Each level adds a visible layer of the product and tests one assumption. It answers: what becomes visible, in what order, to whom, under what assumption.

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Core mental model

- **Build ≠ Reveal.** The Exposure Plan controls what becomes visible, independent of when the code is built and merged. Default mechanism: build whole, flip layers on with feature flags. Incremental development (no flags, ship each layer as built) is a lighter alternative only when every level exposes to the entire deployment population AND the coding agent maintains context across iterations. The plan suggests a mechanism; engineering owns the final call.
- **Each level accumulates.** Level 2 includes everything in Level 1. You never remove something that was revealed; you add.
- **Each level tests one assumption.** One clear falsifiable claim per level, written from the user/business perspective, never technical.
- **The set of assumptions validated across levels = the spec's hypothesis resolved.**
- **Audience characterization, not traffic percentages.** Describe who is exposed by behavior or role ("active users with 3+ sessions in the last 2 weeks"), never by technical cohort ("10% of traffic").

## Terminology (strict)

- **Bet / assumption** — level-scoped claims. Reserve "hypothesis" for the spec-level hypothesis being resolved.
- **Value** = desirability + utility: will users want this, use it, get something real from it?
- **Viability** = will this work for the business (economics, operations, support, legal)?
- **Level** = one accumulative reveal step that tests one assumption.
- **Validation** = the success criterion for a level: what evidence says "advance", what says "stop".

## Language

Write the plan in the same language as the spec. If Spanish spec → entire output in neutral Spanish that addresses the reader as "tú" ("divide", not "dividí" and not "divida"), including section titles and level names.

## Workflow

### Step 1 — Locate or confirm the hypothesis

Use the spec's `## Bet` / `## Hypothesis` sections verbatim if present. If absent, derive an implicit hypothesis in one sentence from the Overview + Success Criteria, show it to the user, and ask them to confirm or correct it before continuing. If proceeding without confirmation, prepend the plan with: `> ⚠ Derived hypothesis — confirm before validating.` (in the spec's language).

### Step 2 — Decompose the hypothesis into sequenced assumptions

Quality bar for an assumption:

- Active-voice claim: "Users understand…", "Customers act on…".
- Falsifiable — describable evidence could make the team say "no, this didn't hold".
- User/business framing — not "the system detects patterns correctly" but "users find the detected patterns actionable enough to change what they do next".
- Load-bearing — if assumption N fails, assumption N+1 is uninterpretable or irrelevant. Order accordingly.

### Step 3 — Decide how many levels

- Single-capability feature: 1 level may be enough.
- Typical feature: 2–4 levels.
- Large feature with loosely-coupled modules: up to 5.
- **Never exceed 5.** If 6+ feel necessary, the feature is too big — say so in open questions and suggest splitting the spec.

Each level must add something **user-visible**. Not internal polish, not pipeline work.

### Step 4 — Write each level

- **Level name** — what's revealed, from the user's lens. Short.
- **What is revealed** — concrete list of what's visible, including what is deliberately still dark.
- **Assumption** — the one falsifiable claim this level tests.
- **Audience** — who is exposed, by behavior or role.
- **Duration** — typically 1–3 weeks.
- **Validation** — **Advance if:** evidence the assumption held. **Stop if:** evidence it didn't.

Keep each level dense and short — grasped in under 30 seconds, no sub-sections.

### Step 5 — Reveal mechanism

If the user expressed a preference (flags or incremental), adopt it — binding, don't argue, don't switch silently — but honestly note fit in 2–3 lines (e.g., "incremental was chosen, but Level 2 targets a behavioral sub-cohort which incremental can't deliver").

Otherwise recommend one: **feature flags** by default; **incremental** only when no level needs sub-cohort targeting AND the coding agent maintains context across iterations. Name the driver explicitly.

### Step 6 — Close

- **Parallel validations** — viability risks (operational cost at scale, regulatory exposure, partner dynamics) and precondition risks needing non-product investigation alongside the reveal. One or two sentences each.
- **Open questions for the product team** — what the plan can't resolve alone: audience recruitment constraints, internal team capacity, existing data that could reduce early risk.

## Output

Markdown, saved to `docs/product/features/{slug}/exposure-plan.md` — `{slug}` is the feature's folder, the one that holds the spec or hypothesis being sliced — with a `created: {YYYY-MM-DD HH:MM}` line under the title; revise in place. No preamble, no closing fluff — the document IS the response.

## Anti-patterns

- Levels as audience cohorts. A level is a product layer turning on, not a different group being exposed.
- Technical rollout plans. Recommending the mechanism is in scope; naming flag platforms, canary infra, or deployment rings is not.
- Viability assumptions as levels — they go in Parallel validations.
- More than one assumption per level.
- Vague validations. "See how it goes" is not a validation; validations have a concrete threshold and an advance/stop decision.
- Treating the spec's claims as facts. "Users will return weekly" is an assumption to test, not a given.
- Mixed languages.
