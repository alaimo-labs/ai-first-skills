---
name: review-evidence
description: Weekly evidence review — sweep the docs/product/ artifacts created since the last review against the unverified assumptions in docs/product/overview.md, propose assumption-status annotations, report what is pending, and log human corrections to AI proposals
argument-hint: "[review window, e.g. \"last 2 weeks\"; defaults to since the last review]"
disable-model-invocation: true
---

# /review-evidence

The PM's weekly sweep. The other skills produce evidence — interviews, insights, survey analyses, research — but evidence that never updates an assumption is filing, not learning. This workflow closes the loop: it reads the new artifacts, contrasts them against the unverified assumptions in `docs/product/overview.md`, and proposes updates.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Workflow

1. **Establish the window and gather the evidence.** Read `docs/product/overview.md` (the assumptions) and `docs/product/corrections.md` if it exists — its most recent entry marks the last review; the arguments may override the window; if neither exists, this is the first review: cover everything and say so. Then list every artifact under `docs/product/` created or modified in the window: prefer `git log` when the repo is under git; without git, fall back to the `{YYYY-MM-DD-HHMM}-` filename prefixes of the dated files and the `created:` line of the fixed-name ones — briefs, solutions and tests files, requests, idea briefs, hypotheses, specs, exposure plans, metrics files — (and note that in-place revisions — a spec edited after a critique — are invisible to filenames alone).

2. **Contrast the new evidence against each assumption.** For every assumption — whatever its scope tag, `[product]`, `[opportunity: {slug}]`, or `[feature: {slug}]`; the three are annotated the same way — ask of the new artifacts: does any confirm it, contradict it, or leave it untouched? Cite the evidence file for every verdict — no verdict without a file behind it. Respect the provenance hierarchy, `source: real` > `survey` > `secondary` > `synthetic` (metrics and feedback analyses in each feature's `reviews/` folder, `docs/product/features/{slug}/reviews/`, carry the same `source:` header — usage observed from real exposure is `real`):
   - Real interviews and survey results can confirm or contradict an assumption (surveys within the limits their analysis states — small or self-selected samples weaken rather than confirm).
   - Secondary research raises or lowers an assumption's priority, but market evidence cannot verify assumptions about your users (see the `secondary-research` skill).
   - Synthetic evidence never confirms an assumption on its own. Supporting synthetic evidence makes the assumption *promising* — say so in the report, propose no annotation. Contradicting synthetic evidence can at most propose `weakened`.

3. **Propose updates to the overview.** For each affected assumption, propose an annotation appended on the assumption's own line:

   ```
   - {The assumption as written} — confirmed by [docs/product/evidence/insights/2026-08-20-1430-onboarding.md] (2026-08-20)
   ```

   The three status keywords — `confirmed`, `contradicted`, `weakened` — are fixed English tokens (like `source:` values) so they stay consistent and searchable; the surrounding text follows the file's language. No status = still unverified. Annotations accumulate: when new evidence conflicts with an existing annotation, show the conflict to the user to resolve — never silently overwrite. Show every proposed edit and get the user's approval before writing. Never delete an assumption; only annotate it.

4. **Report what is pending.** The items that tend to stay unattended:
   - Assumptions with no evidence yet, from any source.
   - Opportunity briefs in `docs/product/opportunities/` whose research agenda has no artifact against it yet — a framed problem nobody started researching — and, once an opportunity's assumptions are contradicted, idea briefs that still name it as their opportunity.
   - Opportunities whose `[value]` assumptions already carry `survey` or `real` evidence and have no `solutions.md` in their folder — a problem that holds and nobody compared ways to solve it (`/explore-solutions`).
   - Idea briefs (`docs/product/features/*/idea.md`) with a parent opportunity that neither name a solutions file nor declare `solutions explored: no (declared)` — an idea that skipped the comparison silently.
   - Solutions files with `status: testing-several` (or `chosen`) and no `solution-tests.md` next to them — alternatives chosen for testing that nobody designed a test for (`/design-solution-tests`).
   - Tests files (`docs/product/opportunities/*/solution-tests.md`) with `status: designed` whose tests need material (Material needed is not `none needed`) and have none — tests that cannot run yet (`/build-solution-test`).
   - Tests whose test status is still `designed` or `ready` and whose duration or time box, counted from the test's **Designed** date, has elapsed with no result in the Results section — tests run, or never run, and never analyzed (`/analyze-solution-tests`). Read it per test, not per file: a tests file holds every round of its opportunity.
   - Specs (`docs/product/features/*/spec.md`) written over an alternative from a solutions file whose riskiest assumption was neither tested (no tests file, or `not run`) nor declared as untested under *Tested before spec* — a spec that skipped the test silently.
   - Exposure-plan levels already revealed — by the plan's dates and level durations — with no `metrics.md` in the feature's folder: a feature in users' hands that nobody defined how to measure (`/design-metrics`).
   - Metrics files still `status: designed` whose level's duration has elapsed with no metrics analysis in the feature's `reviews/` folder (`{YYYY-MM-DD-HHMM}-metrics.md`): a level revealed and never read (`/analyze-metrics`).
   - Metrics analyses with a metric `below target` and no feedback analysis (`{YYYY-MM-DD-HHMM}-feedback.md` in the same `reviews/` folder, naming it in `metrics-analysis:`) covering the same period: a low number nobody asked why about (`/analyze-feedback`).
   - `source: synthetic` insights never verified against real users.
   - Surveys in `docs/product/evidence/surveys/` whose first-review date has passed with no analysis in `docs/product/evidence/insights/` (a `source: survey` file naming the design) — responses nobody read; and surveys with no Distribution section at all, flagged as "no distribution plan".
   - Specs (`docs/product/features/*/spec.md`) with no critique in their feature's `reviews/` folder (`{YYYY-MM-DD-HHMM}-critique.md`).
   - Requests (`docs/product/features/*/request.md`) whose `due:` date has passed with the **What happened** section still empty — a bet that shipped, or did not, and was never compared with its result — and requests still `status: open` with no reply sent (`/take-request`).
   - If any feature holds a `hypothesis.md`: hypothesis files whose Outcome section is still empty — an experiment exposed but never scored.

5. **Ask the correction question:** "What did you correct this week of what the AI proposed, and why?" Append each correction to `docs/product/corrections.md` — a single file, no timestamp prefix, dated entries appended at the end (create the file on first use):

   ```markdown
   ## {YYYY-MM-DD}

   - **Artifact:** {file the correction applies to}
     **AI proposed:** {what}
     **Human decided:** {what instead}
     **Why:** {the reasoning — the valuable part}
   ```

   If there were no corrections, don't invent any — record the review anyway (a dated entry noting no corrections), so the next `/review-evidence` knows where the last one ended.

6. **Rebuild the tree.** Rebuild `docs/product/tree.md` as the `product-layout` skill describes: the annotations just approved change its assumption counts, and its closing section is the pattern this review reports on.

7. **Close with a one-screen summary:** assumption status at a glance (confirmed / contradicted / weakened / promising / untouched), the pending items prioritized by what most blocks learning, and the suggested next step in one line — name the workflow to run on the top pending item: `/design-interview` or `/design-survey` to take an assumption or a synthetic insight to real users, `/critique-spec` for a spec that skipped its panel, `/analyze-survey` for unanalyzed results, `/explore-solutions` for an opportunity that holds and has no alternatives compared, `/design-solution-tests` for alternatives chosen for testing with no tests file, `/build-solution-test` for a designed test still waiting for its material, `/analyze-solution-tests` for a test whose time box elapsed without analysis, `/design-metrics` for a revealed level with no metrics defined, `/analyze-metrics` for a level whose duration elapsed without reading its data, `/analyze-feedback` for a metric below target with no feedback read, `/stakeholder-review` to rehearse how a stakeholder will read an update or results report before sending it. (Name these explicitly — user-invoked workflows never auto-load, so their names are not otherwise in context.)

## Language

Conversation, annotations, and `corrections.md` entries (field labels included) in the language of the conversation. The only exception is the three status keywords, which stay in English as fixed tokens.
