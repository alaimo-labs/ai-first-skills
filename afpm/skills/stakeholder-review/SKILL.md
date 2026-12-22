---
name: stakeholder-review
description: Have a stakeholder of the company that builds the product (CEO, legal, marketing, engineering, sales, the sponsor) read an update, brief, or results report in character and say what they would ask in the meeting, what they miss to decide, what worries them, and whether they would approve, ask for more, or stop. Asks a few basics first to get into character
argument-hint: "<document file or pasted text> [stakeholder role(s)]"
disable-model-invocation: true
---

# /stakeholder-review

Rehearse the meeting before it happens, following the `stakeholder-critique` skill. A stakeholder reads the document as they would receive it and reacts in character. **This skill never rewrites the document, never uses user personas as stakeholders, and never annotates an assumption** — a synthetic stakeholder's reaction is preparation, not evidence.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Workflow

1. **Resolve the document.** A file path (an update, a brief, a results report, a spec), or pasted text. If nothing resolvable, ask.

2. **Get into character.** One stakeholder by default; up to three if the user names more. If a matching file exists in `docs/product/stakeholders/`, use it and ask only what is missing. Otherwise get the three basics from `stakeholder-critique` — role, what they have at stake, how much they know about the project — one question at a time. Each question offers 3 or 4 example answers to pick from, the recommended one first, plus **Other** to type a custom answer; use the multiple-choice question tool when the client has one (it adds Other), otherwise a numbered list ending in "Other: write your own". Build the example answers from the role the user named, from what the document asks for, and — when `docs/product/overview.md` says the product is `internal` — from its Sponsor section, whose stake is the recommended answer for the sponsor (e.g. for a CEO's stake: approve the budget for the next level · decide whether to announce it · weigh it against other priorities · Other). Never take a stakeholder from `docs/product/personas/`.

3. **Read in character.** Each stakeholder reads only the document, plus what the user said they already know. The overview and stakeholder files only set up the character; anything else in the repo stays out. If the document does not say it, the stakeholder does not know it — and when it matters to their decision, they name it under what they are missing.

4. **React** in the per-stakeholder format of `stakeholder-critique`: first reaction, questions they would ask, what they miss to decide, what worries them, and what they do with the ask (`approve`, `ask-for-more`, or `stop`, with the reason). Demanding but reasonable — neither villain nor ally.

5. **Step out of character** and name, per stakeholder, the 2 or 3 things in the document that would most change their reaction — what to add, clarify, or answer, never a rewritten version. With more than one stakeholder, add a short synthesis: where they agree, and at least one tension where they pull in different directions.

6. **Save, with approval,** to `docs/product/stakeholders/reviews/{YYYY-MM-DD-HHMM}-{document-slug}.md`, with a header naming the document reviewed and the stakeholders (role, stake, how much they know). Offer to save each new stakeholder to `docs/product/stakeholders/{role-slug}.md` (role, what they have at stake, how much they know; no date prefix, a file updated in place) so the next review starts from it.

7. **Close in one line:** revise the document (the user does it, by hand or with their own skill) and run `/stakeholder-review` again with the same stakeholder to see whether the reaction changes.

## Language

Conversation, the in-character reactions, and the saved file in the language of the document. Decision tokens (`approve`, `ask-for-more`, `stop`) are fixed English tokens.
