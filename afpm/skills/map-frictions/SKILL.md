---
name: map-frictions
description: Analyze a user journey step by step to identify cognitive frictions where AI could add real value (Cognitive Friction Map)
argument-hint: "[journey file or description; elicits the journey if none exists]"
disable-model-invocation: true
---

# /map-frictions

Map cognitive frictions across the steps of a user journey, following the `cognitive-frictions` skill.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Workflow

1. **Resolve the journey.** If a file was named, use it. If the journey was described or pasted in the conversation, use that. If a feature's spec (`docs/product/features/{slug}/spec.md`) contains a journey section, offer to analyze that journey. With nothing to start from, elicit it: who is the actor (link to a persona from `docs/product/personas/` if one fits), what goal they pursue, and the steps from trigger to outcome — one user action or decision per step, typically 5–15. Confirm the step list before analyzing.

2. **Analyze each step** through the MFC lens per the `cognitive-frictions` skill: which of the four categories applies (if any — never force a friction onto a frictionless step) with a one-line why per category, the friction (mental effort), the problem (observable consequence, one sentence), the evidence metric, and severity as frequency × intensity. Evidence metrics come from data already in the repo (insights, survey analyses, research, analytics the user shares) — when nothing measures a friction yet, propose the metric to instrument marked "not yet measured", never invented numbers.

3. **Prioritize.** Rank the identified frictions by severity and state each one's metric impact — the input metric it degrades, per `docs/product/overview.md` or specs. If the product declares no input metrics yet, note that once and mark each impact as proposed. The top of the ranking is the list of AI-opportunity candidates.

4. **Save** to `docs/product/evidence/journeys/{YYYY-MM-DD-HHMM}-{journey-slug}.md`: journey (actor, goal, steps), the per-step friction map, and the ranked opportunities — in the language of the conversation, with a header noting the persona (if any) and the journey's source (elicited, spec, existing file).

5. **Suggest next steps** in natural language: shape the top friction into a feature idea with `/clarify-idea` or straight into a spec with `/write-spec`; or pressure-test whether the friction is real by interviewing a persona with `/interview-persona`.
