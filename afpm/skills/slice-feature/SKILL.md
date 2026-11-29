---
name: slice-feature
description: Turn a feature spec's hypothesis into an Exposure Plan — accumulative reveal levels that each test one falsifiable belief
argument-hint: "<spec file> [flags|incremental]"
disable-model-invocation: true
---

# /slice-feature

Generate an Exposure Plan for a feature spec, following the `exposure-plans` skill.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` wins, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

## Workflow

1. **Resolve the spec.** A file path (look for the feature's `docs/product/features/{slug}/spec.md` first) or pasted content. If nothing resolvable, ask for the spec. If the feature's folder holds a `request.md`, read it too: its date and its first version bound the plan — Level 1 is what ships by the `due:` date, and when the levels cannot fit it, say so instead of planning past it silently.

2. **Resolve the mechanism preference.** If the user passed `flags` or `incremental`, it's binding. Otherwise the skill recommends one.

3. **Build the plan** per the `exposure-plans` skill: locate or derive the hypothesis (confirm with the user if derived), decompose into sequenced falsifiable beliefs, 1–5 accumulative levels each with belief/audience/duration/validation, mechanism note, parallel validations, open questions. Same language as the spec.

4. **Present and confirm.** Show the full plan in the conversation — never ask to save (or save) a plan the user hasn't seen. Walk them through the belief sequence and the levels; adjust until they own it.

5. **Save** to `docs/product/features/{slug}/exposure-plan.md` (next to the spec it slices; `created:` line under the title; revise in place) once the user agrees.

6. **Close in one line:** `/design-metrics` before revealing the first level — what counts as reaching the feature, getting value, coming back, and being satisfied, over the level's audience, and the events the product must log to read it.
