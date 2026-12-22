---
name: slice-feature
description: Turn a feature spec's hypothesis into an Exposure Plan — accumulative reveal levels that each test one falsifiable assumption
argument-hint: "<spec file> [flags|incremental]"
disable-model-invocation: true
---

# /slice-feature

Generate an Exposure Plan for a feature spec, following the `exposure-plans` skill.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Workflow

1. **Resolve the spec.** A file path (look for the feature's `docs/product/features/{slug}/spec.md` first) or pasted content. If nothing resolvable, ask for the spec. If the feature's folder holds a `request.md`, read it too: its date and its first version bound the plan — Level 1 is what ships by the `due:` date, and when the levels cannot fit it, say so instead of planning past it silently.

2. **Resolve the mechanism preference.** If the user passed `flags` or `incremental`, it's binding. Otherwise the skill recommends one.

3. **Build the plan** per the `exposure-plans` skill: locate or derive the hypothesis (confirm with the user if derived), decompose into sequenced falsifiable assumptions, 1–5 accumulative levels each with assumption/audience/duration/validation, mechanism note, parallel validations, open questions. Same language as the spec.

4. **Present and confirm.** Show the full plan in the conversation — never ask to save (or save) a plan the user hasn't seen. Walk them through the assumption sequence and the levels; adjust until they own it.

5. **Save** to `docs/product/features/{slug}/exposure-plan.md` (next to the spec it slices; `created:` line under the title; revise in place) once the user agrees.

6. **Close in one line:** `/design-metrics` before revealing the first level — what counts as reaching the feature, getting value, coming back, and being satisfied, over the level's audience, and the events the product must log to read it.
