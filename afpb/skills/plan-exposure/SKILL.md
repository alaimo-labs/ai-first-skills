---
name: plan-exposure
description: Build an Exposure Plan for a hypothesis or spec — accumulative reveal levels, each testing one falsifiable belief
argument-hint: "<hypothesis/spec file or description> [flags|incremental]"
disable-model-invocation: true
---

# /plan-exposure

Generate an Exposure Plan, following the `exposure-plans` skill.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` wins, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

## Workflow

1. **Resolve the source.** A hypothesis file (`docs/product/features/{slug}/hypothesis.md`), a spec file (`spec.md` in the same folder), or a description given inline. If nothing resolvable, ask. If a hypothesis file exists for this feature, use its hypothesis verbatim as the spec-level hypothesis.

2. **Resolve the mechanism preference.** `flags` or `incremental` if passed — binding. Otherwise the skill recommends one and names the driver.

3. **Build the plan** per the `exposure-plans` skill: sequenced falsifiable beliefs, 1–5 accumulative user-visible levels with belief/audience/duration/validation, mechanism fit note, parallel validations, open questions. Same language as the source document.

4. **Present and confirm.** Show the full plan in the conversation — never ask to save (or save) a plan the user hasn't seen. Walk them through the belief sequence and the levels; adjust until they own it.

5. **Save** to `docs/product/features/{slug}/exposure-plan.md` (next to the hypothesis or spec it slices; `created:` line under the title; revise in place) once the user agrees.

Close in one line, according to the mechanism: with `flags`, suggest building every level behind its own flag, all off, and wiring the instrumentation defined in the hypothesis before turning on Level 1; with `incremental`, suggest building Level 1 and wiring that instrumentation before revealing anything.
