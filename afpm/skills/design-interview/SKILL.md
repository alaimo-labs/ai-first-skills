---
name: design-interview
description: Design an interview guide for real user research from what you want to learn or validate — based on your insights, assumptions, and personas
argument-hint: "[what you want to learn/validate, or an opportunity/insight/idea/spec file]"
disable-model-invocation: true
---

# /design-interview

Design an interview guide for research with real users, following the `interview-guides` skill.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Workflow

1. **Resolve the learning goals.** If the arguments state them or name a file (an opportunity brief, insight, idea brief, or spec), start there. Otherwise scan `docs/product/` for the strongest candidates — the **Research agenda** rows of `docs/product/opportunities/` briefs marked for interviews, what the latest `docs/product/evidence/research/` file left as "needs primary research", the "why"s a survey analysis raised, open assumptions in ideas/specs, insights marked `source: synthetic` awaiting verification, hypotheses — propose 2–4 goals and confirm with the user before proceeding.

2. **Load context.** Read `docs/product/overview.md`, the personas relevant to the goals, the opportunity brief when there is one (its segment is the participant profile), `docs/product/evidence/research/`, and — if a survey on the same goals has been analyzed — its analysis in `docs/product/evidence/insights/` for the opt-in pool. Ask who the real participants will be; map them to a persona/segment so the guide's participant profile is concrete.

3. **Resolve the mode.** Exploration (open discovery) or validation (testing a specific idea/prototype). If not obvious from the goals, ask — one question, two options.

4. **Draft the guide** per the `interview-guides` skill: goals with their assumptions-at-risk and falsification notes, funnel structure, non-leading questions with probes, stimulus section only in validation mode.

5. **Present and iterate.** Walk the user through the goal→question mapping — every question they can't trace to a goal gets cut. Adjust until they own it.

6. **Draft the recruitment plan** — the guide's closing section: where, how, and how many.
   - **Channels:** the primary source is the survey respondents who opted in to a conversation, when a survey with the screening + opt-in block exists — selected by their answers, prioritizing those who contradict an assumption over those who confirm it (the confirmers teach less). When that survey carries a **Distribution** section, the plan **references** it as the upstream source ("the opt-ins will come from the channels in [survey file]") instead of repeating its channels, and names channels of its own only for what the survey doesn't cover — a segment its channels don't reach. Without a survey, or to fill the gaps: where these participants actually are, named concretely — own customer base, communities, LinkedIn, intercepts, panels — not "social media".
   - **Screening:** 2–3 screener questions derived from the participant profile, with explicit disqualifiers — data from the wrong people is worse than no data.
   - **Target:** how many interviews (typically 5–8 per segment; saturation — answers start repeating — beats hitting a quota).

7. **Save** to `docs/product/evidence/interview-guides/{YYYY-MM-DD-HHMM}-{slug}.md` (timestamp = creation date).

8. **Close with next steps in one line each:** pretest the guide before it meets real participants (`/test-interview-guide` — runs the guide against a synthetic persona and diagnoses what breaks), and after the real interviews, bring the transcripts to `/extract-insights`.

## Language

Conversation and the saved guide in the language of the conversation.
