---
name: analyze-feedback
description: Analyze post-launch feedback (reviews, tickets, in-app survey comments, CS notes, social mentions) — tag each entry, group into themes with counts, severity and verbatims, and, when a metrics analysis exists, say which of its hypotheses the feedback supports or contradicts. Works on its own too
argument-hint: "<feedback file(s)> [feature slug or metrics analysis file]"
disable-model-invocation: true
---

# /analyze-feedback

Turn a feedback corpus into counted themes and, when there are metrics, into evidence for or against each hypothesis, following the `feedback-analysis` skill. The agent tags, counts, and proposes; the user decides. **This skill never chooses the improvement and never invents entries.**

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Workflow

1. **Resolve the corpus.** File paths (CSV, markdown, JSON exports), pasted entries, or files in `docs/product/evidence/data/`. Identify per entry, where present: source, date, author segment or role, rating, text. Read the provenance (`real` or `synthetic`) from the file name or header, or ask. Resolve which feature the feedback is about — from the argument, from the metrics analysis named, or by asking — and match it against the folders in `docs/product/features/`; never create a feature folder for it. Feedback about the product as a whole has no feature: say so and skip the metrics lookup. Find the latest metrics analysis for the feature in its `reviews/` folder (`docs/product/features/{slug}/reviews/{YYYY-MM-DD-HHMM}-metrics.md`), or take it from the argument; without one, the analysis runs on its own and says so in one line.

2. **Describe the corpus before analyzing:** n per source, period, and the known bias of each source (per `feedback-analysis`). If one source is more than half the corpus, say so: the themes will lean toward it. When a metrics analysis exists, say whether the corpus covers the same period and the same audience.

3. **Tag every entry** with the part of the feature it refers to and its type (`bug`, `usability`, `request`, `praise`, `complaint`). Entries about something else are counted as out of scope and left out. Show a sample of the tagging (a dozen entries, spread across sources) so the user can correct the criteria before the full count.

4. **Group into themes** with count, percent of the in-scope total, sources, segments, type, severity, trend when dates allow, and one or two verbatims each, quoted exactly. Single mentions go to weak signals, not themes. Count with code when the corpus is large (a script over the tagged entries, saved next to the analysis with the same name); never estimate counts.

5. **Against the metrics hypotheses** (only with a metrics analysis): per hypothesis, `supported`, `contradicted`, or `no signal`, with the themes, counts, and verbatims behind it. Name the themes that could explain the low metric but no hypothesis covered. For `no signal`, suggest how to ask directly — e.g. `/design-interview` with users who stopped using the feature.

6. **Show the full analysis, then save** to `docs/product/features/{slug}/reviews/{YYYY-MM-DD-HHMM}-feedback.md` — the `reviews/` folder of the feature the feedback is about; feedback about the product as a whole, with no single feature behind it, goes to `docs/product/evidence/insights/{YYYY-MM-DD-HHMM}-feedback-{slug}.md` — with the header in `feedback-analysis`, once the user agrees — never ask to save content the user has not seen.

7. **Contrast against the overview's assumptions.** For `real` feedback only, offer to annotate a `[feature: {slug}]` assumption a theme confirms or contradicts: `— confirmed/contradicted/weakened by [analysis file] (date)`. Feedback is self-selected: propose `weakened` rather than `contradicted` unless the metrics point the same way. Synthetic feedback proposes nothing. Nothing is written without approval; no `docs/product/overview.md` → skip silently.

8. **Close in one line:** the decision is the user's — which hypothesis to act on, the smallest change that addresses it, and which metric should move. If the change alters what the spec says, suggest revising it with `/write-spec`; then reveal, collect data for one more period, and run `/analyze-metrics` again.

## Language

Conversation and the saved analysis in the language of the conversation; verbatims stay as written. Type tokens, hypothesis-check tokens (`supported`, `contradicted`, `no signal`), trend tokens, status keywords, and provenance labels are fixed English tokens, like `source:` values.
