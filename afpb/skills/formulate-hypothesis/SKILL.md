---
name: formulate-hypothesis
description: Turn a product idea or conviction into a falsifiable hypothesis with behavioral success criteria and a decision rule
argument-hint: "<idea, assumption, or feature you want to test>"
disable-model-invocation: true
---

# /formulate-hypothesis

Turn a conviction into a testable hypothesis, following the `falsifiable-hypotheses` skill.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Workflow

1. **Capture the conviction.** Restate what the user believes in one sentence and confirm it's the assumption they most need to test. If several assumptions are tangled together, list them and ask which is load-bearing.

2. **Anchor it in the assumption registry.** If `docs/product/overview.md` exists (skip this step silently if it doesn't), find the registered assumption the conviction corresponds to and cite it in the hypothesis doc's `Tests:` line. Conviction not registered yet → propose appending it to the overview's unverified assumptions, matching the scope and risk tag format already used in that file, with the user's approval.

3. **Draft the hypothesis** using the skill's structure: segment, observable behavior, underlying need, behavioral signal with threshold, timeframe, and refutation condition. Push back on opinion-based signals and vanity metrics — propose a behavioral alternative.

4. **Design the experiment:** smallest exposure that tests it, instrumentation (which events/records capture the signal in the prototype), and the advance/iterate/stop decision rule — all agreed before anything is built.

5. **Save** to `docs/product/features/{slug}/hypothesis.md` — `{slug}` is the feature the hypothesis is about: reuse the folder of its spec or idea brief when one exists, otherwise name a new one after the feature. The `created:` line goes under the title.

Close in one line: if the exposure has several layers, suggest `/plan-exposure`; otherwise suggest building the smallest exposure now. When the experiment later concludes and the Outcome section is added to the doc, the cited overview assumption gets its annotation proposed — see the `falsifiable-hypotheses` skill.
