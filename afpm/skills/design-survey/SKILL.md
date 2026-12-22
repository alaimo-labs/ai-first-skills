---
name: design-survey
description: Design a survey questionnaire from what you want to measure or validate — based on your insights and assumptions, with a distribution plan (named channels, one link each, target n, dates), ready to paste into any survey tool
argument-hint: "[what you want to measure/validate, or an opportunity/insight/idea/spec file]"
disable-model-invocation: true
---

# /design-survey

Design a survey questionnaire, following the `survey-design` skill.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Workflow

1. **Resolve the learning goals.** If the arguments state them or name a file (opportunity brief, insight, idea brief, spec), start there. Otherwise scan `docs/product/` for candidates — the **Research agenda** rows of `docs/product/opportunities/` briefs marked for a survey, what the latest `docs/product/evidence/research/` file left as "needs primary research", assumptions to quantify, synthetic insights awaiting verification, a hypothesis needing numbers — propose 2–4 goals and confirm before proceeding. If the goals are exploratory "why" questions with no prior qualitative work, say that a survey is the wrong instrument and suggest `/design-interview` instead.

2. **Load context.** Read `docs/product/overview.md`, the relevant personas, the opportunity brief when there is one (its segment is the respondent profile), and `docs/product/evidence/research/`. Ask who the respondents will be and roughly how many are reachable; define the screening criteria against a persona/segment. Then ask **which channels the survey will go out through** — one question at a time, each with a recommended answer derived from the opportunity brief's segment and the personas (where do these people actually gather?), per the `survey-design` skill's distribution rules: named channels, whom each reaches and its bias, approximate reach (`unknown` is a valid answer — never invent a number), a target n per segment that matters, a first-review date. If the user names only an own channel (customers, followers, the product's community), say in one line that it over-represents the already satisfied and propose a second channel that reaches whom the first doesn't.

3. **Draft the questionnaire** per the `survey-design` skill: screening first, every question annotated with the goal it serves, under ~12 questions, 1–3 open-ends near the end, and — by default — the closing **screening + opt-in block**: the interview disqualifiers and "would you accept a 30-minute conversation?" with a contact field. In this flow the interviews are recruited among the respondents, so the survey is also the recruitment instrument; drop the block only if the user says interviews are off the table. The **Distribution** section is part of the questionnaire too, after the opt-in block: the channel table (channel, who it reaches and its bias, approximate reach or `unknown`, one link per channel), the target n per segment, the first-review date, and the close (a date, or "open until target n"). If the channels' summed reach cannot produce the target n at a reasonable response rate, say so here, before publishing.

4. **Present and iterate.** Walk the user through the goal→question mapping and the wording of the riskiest questions (anything near "would you…" gets rewritten to behavior). Adjust until they own it.

5. **Save** to `docs/product/evidence/surveys/{YYYY-MM-DD-HHMM}-{slug}.md` (timestamp = creation date). Remind the user the `> Goal:` annotations and the Distribution section are internal — strip them when pasting into their survey tool (any tool works; the questionnaire is plain markdown) — and that it pays to create one link per channel in the tool (form copies, a URL parameter, or a hidden field) so the analysis can cut by channel.

6. **Close with the next step in one line:** distribute through the channels in the table; on the first-review date, bring the export (CSV or pasted) to `/analyze-survey` together with this design file — the opt-ins it lists become the recruitment pool for `/design-interview`.

## Language

Conversation and the saved questionnaire in the language of the conversation (or the respondents' language if the user says it differs).
