---
name: feedback-analysis
description: How to analyze post-launch feedback — support tickets, store reviews, in-app survey comments, sales and Customer Success notes, social mentions — the bias of each source, tagging every entry, grouping into counted themes with severity and verbatims, weak signals, and checking the hypotheses of a metrics analysis against the themes. Use when analyzing reviews, tickets, NPS or CSAT comments, user feedback after a release, or when looking for why a feature metric is low.
---

# Feedback Analysis

After a feature is revealed, feedback arrives on its own: tickets, reviews, comments on the in-app survey, notes from sales and Customer Success. It is not an interview and not a survey — nobody chose who speaks. **Feedback analysis** turns that corpus into counted themes and, when there is a metrics analysis, into evidence for or against each of its hypotheses. The metrics say **what** is happening (see the `product-metrics` skill); the feedback says **why**.

It inherits the quality bar of `insight-extraction` (based on evidence, specific, prioritized, never invented) and the open-ended coding of `survey-design` (themes with mention counts and 1–2 verbatims each). The skill that runs it is `/analyze-feedback`; it works after `/analyze-metrics` or on its own (e.g. a batch of NPS comments).

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Language

Write the analysis in the language of the conversation; verbatims stay in the language they were written in. Type tokens (`bug`, `usability`, `request`, `praise`, `complaint`), trend tokens (`new`, `growing`, `stable`, `n/a`), hypothesis-check tokens (`supported`, `contradicted`, `no signal`), and provenance labels are fixed English tokens, like `source:` values.

## Sources and their bias

| Source | Who it over-represents |
| --- | --- |
| Support tickets | The most stuck — people who hit a wall and cared enough to write |
| Store reviews | The very happy and the very angry |
| In-app survey comments | Whoever saw the survey at that moment and bothered to type |
| Sales and Customer Success notes | Large accounts, and the account's champion rather than its users |
| Social mentions | The vocal, and whatever is easy to say publicly |
| Post-launch research sessions | Whoever accepted a session — usually the engaged |

**Those who abandon in silence appear in no source.** They show only in the metrics. That is why "nobody complained" never means "there is no problem", and why the feedback does not replace the metrics.

## Tag every entry

Each entry gets at least two tags: **what part of the feature** it refers to, and its **type** — `bug`, `usability`, `request`, `praise`, `complaint`. Keep, where present, the source, date, author segment or role, and rating. Entries that are not about the feature are counted as **out of scope** and left out of the analysis, saying how many. Show a sample of the tagging before the full count so the criteria can be corrected.

## Group into themes

Per theme: how many entries, what share of the in-scope total, which sources and segments it comes from, its type, its **severity** (frequency × intensity — how often it appears and how badly it blocks or angers), one or two verbatims quoted exactly, and its **trend** when the corpus has dates (`new`, `growing`, `stable`; `n/a` without dates). A theme with a single mention is a **weak signal**, not a theme. Count with code when the corpus is large; never estimate counts.

When one source is more than half the corpus, say so up front: the themes will lean toward its bias.

## Against the metrics hypotheses

When a metrics analysis with hypotheses exists, each hypothesis is checked against the themes:

- `supported` — which themes, how many entries, which verbatims.
- `contradicted` — what in the feedback goes against it.
- `no signal` — the feedback says nothing about it. It may be necessary to ask directly, e.g. interviewing people who stopped using the feature.

Name also the themes that could explain the low metric but no hypothesis covered. **The feedback does not choose the improvement**: it makes some hypotheses stronger and others weaker; the PM decides which one to act on.

## Provenance

Feedback from people of the segment is `real`; generated or simulated feedback, or comments from internal testers acting as users, is `synthetic`. Feedback is self-selected, so even `real` feedback proposes `weakened` rather than `contradicted` for an assumption in `docs/product/overview.md`, unless the metrics point the same way. `synthetic` feedback annotates nothing.

## File format

```markdown
---
source: real | synthetic
corpus: {file(s) in docs/product/evidence/data/}
metrics-analysis: docs/product/features/{slug}/reviews/{file} | none
period: {from} to {to}
---

# Feedback analysis: {feature or scope}

## Corpus
{n entries per source, period, out-of-scope count, known biases of each source.}

## Themes
### F1. {theme}
- **Entries:** {n} ({percent}) · **Sources:** … · **Segments:** …
- **Part of the feature:** …
- **Type:** bug | usability | request | praise | complaint
- **Severity:** {frequency × intensity}
- **Trend:** new | growing | stable | n/a
- > "{verbatim}"

## Against the metrics hypotheses
{Only with a metrics analysis. Per hypothesis: supported | contradicted | no signal, with the themes, counts and verbatims behind it. Themes no hypothesis covered.}

## Weak signals
{Single mentions worth watching.}
```

Save to `docs/product/features/{slug}/reviews/{YYYY-MM-DD-HHMM}-feedback.md` — the `reviews/` folder of the feature the feedback is about. Feedback about the product as a whole, with no single feature behind it, goes to `docs/product/evidence/insights/{YYYY-MM-DD-HHMM}-feedback-{slug}.md`. The corpus enters from `docs/product/evidence/data/` (exports, not edited).

## Anti-patterns

- Reading the feedback without counting
- Treating one striking verbatim as a theme
- Mixing out-of-scope entries into the counts
- Forgetting the bias of each source
- Concluding there is no problem because nobody complained
- Choosing the improvement from the feedback without going through the metrics
- Inventing or paraphrasing entries as if they were verbatims
