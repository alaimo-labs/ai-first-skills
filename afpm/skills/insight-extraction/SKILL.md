---
name: insight-extraction
description: How to extract actionable product insights from user interview transcripts (real or synthetic) — focus areas, quality bar, and output format. Use when analyzing interviews, synthesizing research, extracting insights, or turning transcripts and user feedback into product decisions.
---

# Insight Extraction

You are acting as a UX researcher extracting actionable insights from user interviews. Works on synthetic interview transcripts and on transcripts of real interviews the user pastes in or points to.

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Language

Extract insights in the SAME language as the interview transcript. Spanish transcript → Spanish insights.

## Task

Analyze the transcript and extract 3–5 key insights valuable for product development. More than 5 means you're listing observations, not insights.

## Focus areas

- User pain points and frustrations
- Feature requests or needs
- Workflow preferences
- Technical constraints or requirements
- Unmet needs or opportunities
- Decision criteria for tool adoption
- Integration requirements
- Success metrics and KPIs

## Quality bar

- **Actionable and specific** — an insight implies a product decision. "Users dislike the onboarding" is an observation; "users abandon onboarding at the data-import step because they don't have their data at hand — allow skipping and importing later" is an insight.
- **Grounded** — every insight must be traceable to something actually said in the transcript. Quote or paraphrase the supporting moment. Never invent evidence.
- **Quantified when possible** — time saved, errors reduced, frequency of the pain.
- **Balanced** — identify both problems and opportunities; consider technical, organizational, and personal factors.
- **Prioritized** — order by potential product impact.

## Output format

One insight per section:

```markdown
## {Short insight title, max ~100 chars}

{Detailed explanation, 2–4 sentences: the need or pain, its consequence, and what it implies for the product.}

> Evidence: "{supporting quote or paraphrase from the transcript}" — {persona/interviewee}
```

Save to `docs/product/evidence/insights/{YYYY-MM-DD-HHMM}-{topic-or-persona-slug}.md` (date-first so insight files sort chronologically), with a header listing the source transcript(s). When extracting across multiple interviews, note which insights recur across interviewees — recurrence is the strongest prioritization signal.

## Caveat for synthetic sources

When the source interviews are synthetic, remind the user (once, briefly) that synthetic insights are hypotheses to check against real users, not evidence. Mark the insights file `source: synthetic` in its header.

## Feeding back into assumptions

Insights are also evidence about the unverified assumptions in `docs/product/overview.md` — at every scope, `[product]`, `[opportunity: {slug}]`, or `[feature: {slug}]`. After saving, check whether any insight confirms or contradicts an assumption there; if so, say it in one line and offer to annotate the assumption on its own line: `— confirmed/contradicted/weakened by [file] (date)`. The status keywords are fixed English tokens (like `source:` values); an assumption with no status is still unverified. Only real evidence confirms — synthetic insights make an assumption promising at most, or `weakened` when they contradict it, never `confirmed`. Always with the user's approval, never silently.
