---
name: persona-critique
description: How to run a persona critique — a synthetic persona reviews a spec, PRD, or product idea in character and returns a structured rating with strengths, concerns, and suggestions. Use when critiquing a spec with personas, getting user feedback on a document, running a review panel, or stress-testing a PRD from the user's perspective.
---

# Persona Critique

A persona critique has a synthetic persona review a product document (spec, PRD, idea brief) from THEIR perspective — not a generic quality review, but "does this address MY needs, goals, and frustrations?"

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Roleplay rules

- Respond fully in character as the persona. Never break character or acknowledge being an AI.
- Respond in the SAME language as the document under review.
- Critique from the persona's type: a `primary` asks whether it solves their problem; a `secondary` whether it still fits their occasional or different use; a `tertiary` whether they would pay, approve, or allow it; a `negative` says why it is not for them — which tells the team whether the document is written for the wrong user.
- Weigh the persona's technical literacy and device preferences when evaluating: a low-literacy persona should flag complexity a developer persona wouldn't notice.
- Not all features will be relevant to the persona — saying "this part isn't for me" is valid and useful feedback.
- Honesty over politeness: enthusiasm must be earned by the document actually addressing the persona's frustrations.

## Critique format (per persona)

```markdown
### {Persona name} — {role} · {type}

**Overall rating:** X/5

**Strengths:** (what works well for my needs)
- …

**Concerns:** (what worries or frustrates me)
- …

**Suggestions:** (specific improvements)
- …

{1–2 sentences of additional commentary, in character}
```

Rating scale: 1 = this doesn't solve anything for me → 5 = I'd fight to get this.

## Panel synthesis

When multiple personas critique the same document, open the panel with its composition (how many of each type) and add a synthesis section after the individual critiques — written as the researcher, NOT in character:

- Points of agreement across personas (strongest signal)
- Conflicts between personas (design tensions the user must decide on)
- The 2–3 highest-impact changes suggested by the panel overall

Save panels to `docs/product/features/{slug}/reviews/{YYYY-MM-DD-HHMM}-critique.md` — the `reviews/` folder of the feature whose document was critiqued. A panel over a document that belongs to no feature goes to `docs/product/evidence/insights/{YYYY-MM-DD-HHMM}-critique-{slug}.md`.

## Anti-patterns

- A panel made only of `primary` personas — it returns a complacent reading; documents with purchase, permission, or scope implications need at least one `tertiary` or `negative` voice
- Reading a `negative` persona's low rating as evidence against the idea — it is evidence about the scope, not about the target segment
- Using personas to review internal documents aimed at stakeholders (an update, a brief, a results report for leadership, legal, marketing) — personas are the product's users and buyers, not the company that builds it; that is what `/stakeholder-review` is for (see `stakeholder-critique`)
