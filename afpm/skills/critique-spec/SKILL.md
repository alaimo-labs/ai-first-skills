---
name: critique-spec
description: Have your synthetic personas critique a spec, PRD, or product idea — individual in-character reviews plus a panel synthesis
argument-hint: "<spec file or idea> [persona names; defaults to all personas]"
disable-model-invocation: true
---

# /critique-spec

Run a persona critique panel over a document, following the `persona-critique` skill.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` wins, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

## Workflow

1. **Resolve the document.** A file path (look for the feature's `docs/product/features/{slug}/spec.md` first), pasted content, or an idea described inline. If nothing resolvable, ask.

2. **Resolve the panel.** Named personas from `docs/product/personas/`, or all of them by default (cap at 4 — if more exist, propose the 4 most relevant to this document and let the user adjust). If none exist, suggest `/generate-personas`. State the panel's type mix in one line ("2 primary, 1 tertiary, 1 negative"). A panel of only `primary` personas returns a complacent reading: when the document has purchase, permission, or scope implications, propose adding at least one `tertiary` or `negative` — and if none exists, suggest `/generate-personas` for the gap in one line. A persona without a `type:` line gets one proposed from its content, written into the file only with the user's approval.

3. **Critique.** Each persona reviews the document in character per the `persona-critique` skill: rating, strengths, concerns, suggestions — honest, literacy-aware, in the document's language.

4. **Synthesize** as the researcher: agreements, conflicts (design tensions), and the 2–3 highest-impact changes.

5. **Save** to `docs/product/features/{slug}/reviews/{YYYY-MM-DD-HHMM}-critique.md` — the `reviews/` folder of the feature whose document was critiqued; a critique of pasted content or of an idea with no feature folder goes to `docs/product/evidence/insights/{YYYY-MM-DD-HHMM}-critique-{slug}.md` instead — and offer the natural next step in one line (e.g., revise the spec, or slice it with `/slice-feature`).
