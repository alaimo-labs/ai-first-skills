---
name: test-interview-guide
description: Pretest an interview guide by running it against a synthetic persona — finds speculation, leading questions, dead ends, and coverage gaps in the guide, then revises it
argument-hint: "[guide file; defaults to the most recent] [persona name; defaults to the guide's participant profile]"
disable-model-invocation: true
---

# /test-interview-guide

Pretest an interview guide before it meets real participants. The persona is the instrument, not the subject: the deliverable is a diagnosis of the guide and a revision of it — **not** research findings.

Follow the pretesting section of the `interview-guides` skill for what counts as a defect, and the `synthetic-interviews` skill for the roleplay.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Workflow

1. **Resolve the guide.** A file in the arguments takes precedence; otherwise take the most recent in `docs/product/evidence/interview-guides/`. If none exist, suggest `/design-interview` first and stop.

2. **Resolve the persona.** A name in the arguments takes precedence; otherwise match the guide's participant profile against `docs/product/personas/` and say which one you picked and why. If nothing matches the profile, say so — a guide pretested against the wrong participant proves nothing — and ask the user to choose or to generate a fitting persona.

3. **Load context** from `docs/product/overview.md` (or equivalent) and the persona file.

4. **Announce the run** in two or three lines: which guide, which persona, and that this is a pretest of the guide's design — no interviewing on the user's part, no evidence produced. Note they can interrupt at any point to probe a question themselves.

5. **Dry-run the guide.** Ask its questions in order, in character as the interviewer, and answer in character as the persona. Mark the two voices clearly. Rules for the run:
   - Follow the guide as written — including its probes, and including questions you can already tell are broken. The point is to observe the failure, not to repair it mid-run.
   - Answer as a real participant would on an ordinary day: partially attentive, sometimes vague, occasionally off-topic, not always sure why they do what they do. Never expand a thin answer into a helpful one; a thin answer is data about the question.
   - Keep the persona's `synthetic-interviews` fidelity rules — frustrations carry consequences, no politeness, no pitching back.
   - Skip the interviewer-coaching asides from `synthetic-interviews`. Defects get collected in step 6 instead of interrupting the run.

6. **Diagnose the guide**, out of character, against the failure taxonomy in `interview-guides`. For each finding: quote the question, quote the answer that exposes it, name the defect, and propose the rewrite. Cover coverage in both directions — a learning goal no question reaches, and a question serving no goal. Close with the two or three defects worth fixing first.

7. **Revise the guide in place.** Same file, no rename — the timestamp is the creation date. Apply the fixes the user approves, then append (or update) a dated `## Pretest notes` section recording which persona it was run against, what changed, and what was left alone on purpose.

8. **Close** with:
   - an offer to re-run the pretest on the revision (a second pass catches defects the first round's fixes introduced);
   - an offer to save the dry-run transcript — **off by default**. Say why: a transcript in `docs/product/evidence/interviews/` reads as evidence, and this one isn't. If the user wants it, save to `docs/product/evidence/interviews/{YYYY-MM-DD-HHMM}-pretest-{guide-slug}.md` with `source: synthetic` and `mode: pretest` in the header, and note it should not be used as input for `/extract-insights`.
   - the honest limit, in two lines: this pretest catches structural defects — speculation, leading, redundancy, ordering, coverage. It cannot tell the user whether real people will understand the wording or open up, because a persona is more articulate and more cooperative than any real participant. A clean pretest means the guide is sound, not that it is validated.

## Rules

- Never save findings to `docs/product/evidence/insights/` — that directory holds user evidence, and this is instrument QA.
- Never revise a question silently. Every change is proposed with the evidence that motivated it, and the user decides.
- All conversation, the dry-run, and the revised guide in the language of the conversation — and if the guide notes that the real interviews run in a different language, pretest in that language, since wording defects don't survive translation.
