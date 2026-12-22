# afpm — AI-First Product Manager

Agent skills for discovery and validation with synthetic users. Companion plugin for the [AI-First Product Manager](https://alaimolabs.com/es/courses/ai-first-product-manager) program by Alaimo Labs.

## Overview

This plugin gives your coding agent a product-discovery toolkit: frame opportunities before choosing solutions, compare solution alternatives against the evidence, test the chosen ones before building anything, create synthetic personas, interview them, extract insights, run critique panels over your specs, rehearse how a stakeholder of your company will read an update before the meeting, slice features into exposure plans, and measure them once revealed — AARS metrics from usage data, themes from post-launch feedback. It also bridges to real research: design interview guides and surveys, analyze the results, and derive evidence-based personas from the patterns. All artifacts are plain markdown files in your repo under `docs/product/` (or the location your repo declares) — no external services.

Content is written in English; all deliverables come out in the language you work in.

## Install

From the `ai-first-skills` marketplace in Claude Code:

```
/plugin install afpm
```

The plugin also ships a portable [Agent Plugins](https://agent-plugins.org) manifest, so compatible clients (Cursor, VS Code, GitHub Copilot, ChatGPT & Codex, Kiro, OpenClaw, Hermes) can load it too — see the [repo README](../README.md#other-clients-portable-agent-plugins-format) for per-client instructions.

## Workflows

User-invoked skills — you trigger them as slash commands; they never auto-load.

| Workflow             | What it does                                                  |
| -------------------- | ------------------------------------------------------------- |
| `/start-product`     | Bootstrap `docs/product/overview.md`: mode, context, sponsor (internal), ranked and tagged unverified assumptions; states where the product root goes (default `docs/product/`, or the location you name) and offers to declare it in the repo's agent instructions |
| `/take-request`      | For the request that arrives decided and with a date ("build this — when will it be ready?"): records it as it came, asks the three questions that expose the bet behind it, fits the first version to the date, drafts the one-page reply for whoever asked; run again after the date, it compares the bet with the result |
| `/frame-opportunity` | Frame a problem for a segment — signals, assumptions, research agenda — before any solution |
| `/research-market`   | Secondary research/benchmarking, every claim provenance-tagged |
| `/generate-personas` | Generate a diverse set of synthetic personas — typed `primary`/`secondary`/`tertiary`/`negative`, mix on request or proposed |
| `/interview-persona` | Interview a persona — exploration or validation mode          |
| `/extract-insights`  | Extract actionable insights from transcripts (synthetic/real) |
| `/design-interview`  | Design an interview guide + recruitment plan (survey opt-ins first) for real-user research |
| `/test-interview-guide` | Pretest a guide against a persona and fix what breaks      |
| `/design-survey`     | Design a survey questionnaire with an interview opt-in block and a distribution plan (named channels, one link each, target n, dates), ready for any survey tool |
| `/analyze-survey`    | Analyze survey results: quant summary, themes, insights       |
| `/derive-personas`   | Derive evidence-based personas from real research patterns    |
| `/map-frictions`     | Map cognitive frictions across a journey's steps (MFC)        |
| `/explore-solutions` | Starts from an opportunity: 3–5 alternatives with different mechanisms vs. the current workaround, judged desirable / feasible / viable against the evidence (problem evidence alone never makes desirability `strong`); you choose which ones to test, it ends with the value proposition and the assumption to test per alternative |
| `/design-solution-tests` | From a solutions file: the cheapest test that could refute the riskiest assumption of each alternative under test — type by risk, with whom, material needed, signal, threshold, decision rule, expected provenance — before anything is built; a multi-week pilot is a next step, never the first |
| `/build-solution-test` | Build the material for one designed test — prototype, prompt + input set + answer key, script, fake-door copy, always a capture sheet — exactly what the design asks for; never changes the signal or threshold |
| `/analyze-solution-tests` | Read the results against the pre-set thresholds, decide per alternative (`continue` / `change` / `discard`), mark classroom or role-play runs `synthetic`, update the solutions file and (for `real` results) the assumption registry |
| `/clarify-idea`      | The path without exploration — starts from one idea already decided: define it via one-question-at-a-time brainstorming; names its parent opportunity, the exploration and the tests it came from, or declares none |
| `/write-spec`        | Draft an evidence-based spec: journey, stories, criteria — from an idea brief or straight from a tested alternative; what was tested is fixed, and a decision that changes it is flagged |
| `/critique-spec`     | Persona panel critiques a spec/PRD, with synthesis            |
| `/slice-feature`     | Turn a spec's hypothesis into an Exposure Plan                |
| `/design-metrics`    | Before revealing a level: the four AARS metrics (acquisition, activation, retention, satisfaction) over the level's target audience — signal, expanded definition, signal threshold, calculation, target reconciled with the exposure plan, events to instrument |
| `/analyze-metrics`   | Compute the AARS metrics from usage data with a script (numerator, denominator, window), the funnel and the retention curve; mark what is below target, name the pattern, propose ranked hypotheses |
| `/analyze-feedback`  | Tag post-launch feedback (tickets, reviews, in-app comments, CS notes), group counted themes with severity and verbatims, and check each metrics hypothesis: `supported` / `contradicted` / `no signal`; works on its own too |
| `/stakeholder-review` | Rehearse the meeting: a stakeholder of the company (CEO, legal, marketing, engineering, the sponsor) reads an update, brief, or results report in character — questions, what they miss to decide, worries, and `approve` / `ask-for-more` / `stop`; asks role, stake, and how much they know first; never rewrites the document |
| `/review-evidence`   | Weekly sweep: new evidence vs. assumptions, drift report, corrections log |
| `/migrate-layout`    | Move a repo from the flat v1 layout (`product/specs/`, `product/insights/`…) to the v2 layout: shows the plan first, moves with history, rewrites every reference, verifies nothing points to an old path |

## Knowledge skills

Model-invoked — the agent loads them automatically when the topic matches.

| Skill                  | Knowledge it carries                                              |
| ---------------------- | ----------------------------------------------------------------- |
| `product-layout`      | Where artifacts are stored and how they are organized: resolving the product root, the layout by evidence / opportunities / features, file naming and the `created:` line, the generated `tree.md`, recognizing the v1 layout |
| `opportunity-framing`  | Opportunity vs. solution vs. outcome, signals vs. proof, research agenda, the OST as files |
| `solution-exploration` | Real alternative vs. variation, the workaround as baseline, the desirable / feasible / viable filter and who owns each judgment, problem evidence vs. solution evidence, the value proposition, the solutions file |
| `solution-testing`     | Testing an alternative before building it: one assumption per test, the cheapest test first, the test menu by risk (concierge, Wizard of Oz, prototype shown, usability test, technical test, fake door, buyer conversation), thresholds and decision rules written before the run, provenance of results, the tests file |
| `secondary-research`   | Provenance discipline, source hierarchy, lanes, assumption mapping    |
| `synthetic-personas`   | Archetype principles, persona structure, the four persona types, diversity requirements |
| `synthetic-interviews` | In-character interview roleplay; exploration vs. validation modes |
| `insight-extraction`   | Focus areas, grounding rules, insight quality bar                 |
| `interview-guides`     | Discussion-guide design: goals → questions, funnel, non-leading; pretesting |
| `survey-design`        | Questionnaire craft, wording bias, scales, results analysis       |
| `cognitive-frictions`  | The MFC lens: four friction categories, severity, opportunity bar |
| `feature-specs`        | Spec structure: journey, stories, criteria, hypothesis, risk-tagged assumptions |
| `persona-critique`     | In-character document reviews and panel synthesis                 |
| `stakeholder-critique` | Stakeholder vs. persona, the three basics to get into character, reading only what is on the page, the per-stakeholder reaction and decision, tensions between stakeholders |
| `exposure-plans`       | Build ≠ reveal, assumption decomposition, level design, validations   |
| `product-metrics`      | AARS over the target audience: signal, expanded definition, signal threshold, target, events; retention by expected frequency, the funnel, cohort curves, diagnostic patterns, feature vs. business metrics |
| `feedback-analysis`    | Post-launch feedback: the bias of each source, tagging, counted themes with severity and verbatims, weak signals, checking metrics hypotheses |

## File conventions

Artifacts are stored in your repo under the **product root** — `docs/product/` by default; `/start-product` lets you name another location and declares it in the repo's `CLAUDE.md` or `AGENTS.md` so every skill, and any coding agent, finds it:

```
docs/product/
├── overview.md              # product context, sponsor (internal), tagged + ranked assumption registry
├── corrections.md           # log of human corrections to AI proposals (kept by /review-evidence)
├── tree.md                  # the Opportunity Solution Tree as a generated view — never edited by hand
├── personas/                # one file per persona (synthetic or derived), each with a `type:` — primary / secondary / tertiary / negative
├── stakeholders/            # one file per stakeholder of the company that builds the product: role, what they have at stake, how much they know
│   └── reviews/             # stakeholder reviews of an update, brief, or report
├── evidence/                # collected and learned across features
│   ├── interviews/          # transcripts, synthetic and real
│   ├── interview-guides/    # guides for real-user interviews
│   ├── surveys/             # survey questionnaires, each with its distribution plan
│   ├── research/            # secondary research & benchmarks
│   ├── journeys/            # user journeys + cognitive friction maps
│   ├── insights/            # extracted insights, survey analyses, readings with no single feature behind them
│   └── data/                # usage exports and feedback corpora that get analyzed (input, never edited)
├── opportunities/{slug}/    # one folder per problem worth solving
│   ├── brief.md             # problem + segment + signals + research agenda, no solution yet
│   ├── solutions.md         # alternatives compared for it, the ones chosen for testing (with their value proposition), and after the tests the outcome per alternative
│   ├── solution-tests.md    # solution tests: design (assumption, type, with whom, signal, threshold, decision rule), results and decision per alternative
│   └── materials/           # per test: prototype, prompt + input set + answer key, script, capture sheet (written only by /build-solution-test)
└── features/{slug}/         # one folder per thing being built — everything about it in one place
    ├── request.md           # a request as it arrived, the bet behind it, the reply, and what happened (/take-request)
    ├── idea.md              # clarified idea brief — the path without exploration (names its parent opportunity, or `none (declared)`, the exploration and the tests it came from)
    ├── spec.md              # feature spec
    ├── exposure-plan.md     # exposure plan
    ├── metrics.md           # AARS metrics of the feature: audience, signal, threshold, target, events
    └── reviews/             # dated critique panels, metrics analyses & feedback analyses of this feature
```

Files under `opportunities/` and `features/` have fixed names and carry a `created:` line; files under `evidence/` and `reviews/` carry a `{YYYY-MM-DD-HHMM}-` prefix. A feature is linked to its opportunity by a field (`opportunity:`), not by folder nesting — the opportunity level is optional, and a feature linked to the wrong problem is corrected by changing one field. `tree.md` shows the result as a tree and closes with what the pattern of the work says: how many features belong to a problem nobody evidenced, how many bets were never checked.

**Coming from v1?** Up to v1.1.0 every kind of artifact had its own folder directly under `product/`. The skills read that layout but do not write into it: run `/migrate-layout` once — it shows the full plan, moves the files with their git history, rewrites every reference, and verifies that nothing points to an old path. Add `keep` to change the layout and leave the folder where it is.

**Personas vs. stakeholders.** Personas (`docs/product/personas/`) are the product's users and buyers — they review specs with `/critique-spec`. Stakeholders (`docs/product/stakeholders/`) are people in the company that builds the product — CEO, legal, marketing, engineering, the sponsor — with budget, risk, or reputation at stake; they review internal documents with `/stakeholder-review`. Neither stands in for the other, and a synthetic stakeholder's reaction never moves an assumption.

`overview.md` is the **single assumption registry**: every unverified assumption is kept there — never in per-opportunity, per-idea, or per-spec lists — tagged by scope (`[product]`, `[opportunity: {slug}]`, or `[feature: {slug}]`) and risk (`[value]` / `[usability]` / `[feasibility]` / `[viability]`), ranked by impact × uncertainty. Internal products also record their **sponsor**: who funds the product and what they need to see to keep funding it.

The three scopes mirror an **Opportunity Solution Tree**: `overview.md` (outcome + product assumptions) → `opportunities/{slug}/brief.md` (a problem for a segment, framed by `/frame-opportunity`) → `solutions.md` in the same folder (3–5 genuinely different alternatives for that problem, compared against the evidence by `/explore-solutions`; you choose which to test, it recommends) → `solution-tests.md` (the cheapest test that could refute each alternative's riskiest assumption, designed by `/design-solution-tests`, its material built by `/build-solution-test`, its results read by `/analyze-solution-tests`) → `features/{slug}/spec.md` → `exposure-plan.md`. Three sequences:

- **With exploration:** `/explore-solutions` → `/design-solution-tests` → `/build-solution-test` (once per test that needs material) → run the tests → `/analyze-solution-tests` → `/write-spec` → `/critique-spec` → `/slice-feature`. The spec inherits the opportunity, the persona, the value proposition, and the tested version from the solutions and tests files; a spec decision that changes what a test covered is flagged, and the assumption is unverified again.
- **Without exploration** (the idea arrives decided): `/clarify-idea` → `/write-spec`, as before.
- **From a request** ("build this — when will it be ready?"): `/take-request` → `/clarify-idea` or `/write-spec`, and back to `/take-request` after the date to compare the bet with what happened.

All three end in the same loop after the reveal:

```
/slice-feature → /design-metrics → reveal a level, collect data → /analyze-metrics → /analyze-feedback
                       ↑                                                                  │
                       └──────────── measure again ←── the PM decides the improvement ←───┘
```

`/design-metrics` fixes what counts as reaching the feature, getting value, coming back, and being satisfied — each a percentage of the level's target audience, never "all users", with its target set before the data. `/analyze-metrics` says **what** is happening (computed with a script, never by eye); `/analyze-feedback` says **why**, and which of the metrics' hypotheses the feedback supports. Neither chooses the improvement.

The middle levels are optional, but skipping them is a declared decision: the idea brief records `opportunity: none (declared)` and registers the problem it assumes as an assumption, `solutions explored: no (declared)` when the problem was framed but the idea never competed with alternatives, or `solutions tested: no (declared)` when it competed but was never tested. Problem evidence is not solution evidence: ten interviews about the pain prove the pain, and the alternative's value assumption stays open until someone reacts to the solution itself — that is what the tests are for. Runs with colleagues, classmates, or acted roles are rehearsals (`synthetic`) and never move an assumption.

As evidence arrives, assumptions in `overview.md` get a status appended on the assumption's own line — `— confirmed/contradicted/weakened by [file] (date)` (keywords stay in English, like `source:` values; no status = still unverified). Only evidence from real users confirms; synthetic evidence just makes an assumption promising. `/review-evidence`, `/extract-insights`, `/analyze-survey`, `/analyze-solution-tests`, `/analyze-metrics`, and `/analyze-feedback` (the last three for `real` results only) propose these annotations — you approve before anything is written.

## License

[CC BY-NC 4.0](../LICENSE) © [Alaimo Labs](https://alaimolabs.com). Use, adapt, and share for non-commercial purposes — credit Alaimo Labs and indicate if you made changes. For commercial use, contact info@alaimolabs.com.
