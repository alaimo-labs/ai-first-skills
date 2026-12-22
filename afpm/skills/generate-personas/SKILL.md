---
name: generate-personas
description: Generate a diverse set of synthetic user personas for your product — typed primary/secondary/tertiary/negative, mix on request — saved as markdown files ready for interviews and critiques
argument-hint: "[count, mix and/or focus, e.g. '2 primary, 1 tertiary, 1 negative for the B2B segment']"
disable-model-invocation: true
---

# /generate-personas

Create synthetic user personas for the current product, following the `synthetic-personas` skill.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Workflow

1. **Load product context.** Read `docs/product/overview.md` if it exists; otherwise look for a README or similar product description. If no product context exists, suggest `/start-product` first (it also captures the unverified assumptions later stages test); if the user prefers to continue here, ask for the product name, a short description, and target users — then offer to save that as `docs/product/overview.md`.

2. **Read existing personas** in `docs/product/personas/` to avoid duplicates and to fill diversity gaps (the new set should complement, not repeat — including the type mix: note which types the existing set already covers). An existing persona without a `type:` line was created before the field existed: propose a type for it from its content and offer to write it in — with the user's approval, never silently.

3. **Determine count, mix, and focus.** If the arguments name a mix ("2 primary, 1 tertiary, 1 negative"), honor it to the letter — that count, those types. If they don't, **propose** a mix and get it confirmed before generating: derive it from the `mode:` line of the overview and the segment — a default of 4 (2 `primary`, 1 `secondary` or `tertiary`, 1 `negative`), with a `tertiary` whenever someone other than the user decides, pays, or approves (internal products: the sponsor; B2B: the buyer or admin). Show the proposal in one line ("2 primary, 1 tertiary, 1 negative — ok?") and wait for the answer. Never generate a set without at least one `primary` and one `negative`; if the requested mix lacks one, say so in one line and follow the request anyway. If a segment or focus was named, honor it.

4. **Generate the personas** per the `synthetic-personas` skill: archetype principles, full structure with the `type:` field, diversity requirements, in the language of the product context. A `negative` persona is a scope boundary, not a caricature: someone who looks like a user and is left out on purpose.

5. **Present the set** briefly — name, role, **type**, one-line perspective each — and ask for the review with two explicit questions per persona: does this persona belong to the product? Is the type the right one? A type change is applied on the spot. A discard is recorded in `docs/product/corrections.md` with its reason (dated entry — artifact, what the AI proposed, what the human decided, why; create the file on first use). **Discard for not belonging to the product, never for taste or because "it looks like a stereotype"; if every persona belongs, none is discarded.**

6. **Save** each persona to `docs/product/personas/{name-slug}.md`, with the type written literally as `- **Type:** {value}` right after the role line (label and value in English, whatever the language of the rest).

Close by suggesting next steps in one line: interview a persona (`/interview-persona`) or critique a spec with them (`/critique-spec`).

## Language

Conversation and the saved personas in the language of the conversation. The `type:` values (`primary`, `secondary`, `tertiary`, `negative`) are fixed English tokens in every language, like `source:` values.
