---
name: derive-personas
description: Derive evidence-based personas from patterns that recur across real interviews and survey results — bottom-up, every trait traceable to evidence
argument-hint: "[interview/survey files to draw from; defaults to all real-source material in docs/product/]"
disable-model-invocation: true
---

# /derive-personas

Derive personas bottom-up from real research evidence. The opposite move from `/generate-personas`: that one invents archetypes top-down as hypotheses; this one clusters patterns that actually showed up in the data.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Workflow

1. **Gather the evidence.** From the named files, or by default: transcripts in `docs/product/evidence/interviews/` marked `source: real`, survey analyses in `docs/product/evidence/insights/` marked `source: survey`, plus any raw material the user points to. If the corpus is thin (fewer than ~4–5 real interviews and no survey data), say so — patterns from 1–2 conversations are anecdotes — and offer to proceed anyway with the personas explicitly marked low-confidence.

2. **Cluster by behavior, not demographics.** Read the corpus and group interviewees/respondents by recurring patterns in goals, pains, workflows, and context — two people with different job titles who share the same struggle belong together; same title, different struggle, apart. Present the candidate clusters with their supporting evidence and rough coverage (how many sources support each) before writing any persona.

3. **Draft one persona per confirmed cluster,** using the structure from the `synthetic-personas` skill, with two differences: every major trait must be traceable to the evidence (attach 1–3 supporting quotes per section — never fill gaps with invention; a section without evidence stays marked "no evidence yet"), and the header carries `source: derived` plus the list of source files with coverage. The `type:` field is assigned from the evidence, never invented: a cluster that suffers the problem and would use the product is `primary`; one that uses it occasionally or for something else, `secondary`; one that does not use the product but decides, pays, or approves it, `tertiary`; one that shows up in the data and falls outside the declared scope, `negative`. When the evidence does not settle it, the type stays marked "no evidence yet" like any other section.

4. **Reconcile with existing personas** in `docs/product/personas/`. For each existing synthetic persona: validated by a cluster (note it and suggest merging the evidence in), contradicted (say how, and suggest revising or retiring it), simply not observed in the data yet (leave it, noted), or **typed wrong** — the type the synthetic persona assumed does not hold in the data (a supposed `primary` that never uses the product but signs off on it is a `tertiary`): propose the type change with the evidence behind it; if the user accepts, update the persona's `type:` line and record the correction in `docs/product/corrections.md` (dated entry: artifact, what the AI assumed, what the human decided, why). An existing persona with no `type:` line gets one proposed from the evidence the same way. The user decides; never delete anything unasked.

5. **Present the set, iterate, and save** each persona to `docs/product/personas/{name-slug}.md`. Derived and synthetic personas are stored in the same directory, distinguished by the `source:` header.

6. **Close in one line:** the whole loop works with derived personas too — interview them (`/interview-persona`), run critique panels (`/critique-spec`) — now with personas based on evidence instead of hypothesis.

## Language

Conversation and the saved personas in the language of the conversation (matching the existing persona files).
