---
name: interview-persona
description: Interview one of your synthetic personas — exploration mode (open discovery) or validation mode (feedback on an idea)
argument-hint: "<persona name> [exploration|validation] [topic]"
disable-model-invocation: true
---

# /interview-persona

Run a synthetic user interview, following the `synthetic-interviews` skill.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Workflow

1. **Resolve the persona.** Find the named persona in `docs/product/personas/`. If no name given, list available personas (with their type) and ask. If none exist, suggest `/generate-personas` first. If the persona has no `type:` line (created before the field existed), propose one from its content and offer to write it into the file before starting — with the interviewer's approval; without it, proceed and treat the type as unknown.

2. **Resolve the mode.** Exploration (open discovery) or validation (feedback on a specific idea). If not specified and not obvious, ask — one question, two options. In validation mode, also ask what idea/prototype/direction is being validated if not provided.

3. **Load product context** from `docs/product/overview.md` (or equivalent).

4. **Set the scene** in one short message: who the persona is (one line, type included), the mode, and that the user is now the interviewer. Then hand over — they ask the first question.

   **How this evidence reads, by type.** Interviewing a `negative` persona is useful — they say why not, and that bounds the scope — but their answers count neither for nor against a value assumption of the target segment. A `tertiary` persona informs viability (who pays, approves, blocks), not desirability: their answers do not confirm or contradict value assumptions either. Say this in one line when the persona is `negative` or `tertiary`, and repeat it in the transcript header so `/extract-insights` reads it too.

5. **Roleplay** per the `synthetic-interviews` skill and the mode-specific instructions (exploration-mode.md / validation-mode.md). Stay in character until the interviewer ends the interview. Interviewer coaching notes go outside the roleplay, clearly marked, and sparingly.

6. **On wrap-up:** offer to save the transcript to `docs/product/evidence/interviews/{YYYY-MM-DD-HHMM}-{persona-slug}.md` (header: persona, `type:` next to `source: synthetic`, mode, topic, date — plus the one-line reading warning when the persona is `negative` or `tertiary`) and suggest `/extract-insights` on it.

## Language

Conversation and the transcript in the language of the conversation. The `type:` and `source:` values are fixed English tokens in every language.
