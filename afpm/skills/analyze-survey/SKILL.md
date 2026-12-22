---
name: analyze-survey
description: Analyze survey results — quantitative summary by learning goal, coded open-ends, and actionable insights extracted from the data
argument-hint: "[results file (CSV/markdown) or pasted data; optionally the survey design file]"
disable-model-invocation: true
---

# /analyze-survey

Analyze survey results, following the analysis guidance in the `survey-design` skill.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Workflow

1. **Resolve the inputs.** The results may arrive as a file path (CSV or markdown export from any survey tool), pasted data, or a file already in the repo. Find the matching survey design in `docs/product/evidence/surveys/` (or ask for it) — it carries the learning goals and the goal-per-question mapping that structure the whole analysis. Without a design file, reconstruct the apparent goals from the questions and confirm them with the user.

2. **Establish the denominator.** Read the design file's **Distribution** section first, before asking anything: channels, who each reaches and its bias, approximate reach, target n per segment, dates. Then n from the export, and the response rate per channel wherever the reach is known and the export carries the channel. A design file without a Distribution section (written before it existed) → ask the recruitment channel as before. State the limits up front and let every later claim inherit them; with small or self-selected samples, keep findings directional and say so. A segment whose n did not reach its target is reported as directional.

3. **Analyze per the `survey-design` skill,** organized by learning goal, not question order: distributions for closed questions, segment cuts where screening/demographic data allows, and — when the responses carry the channel — the main findings cut by channel: a strong difference between channels is a finding about the sample before it is one about the segment, and the analysis says so; open-ends coded into themes with mention counts and 1–2 verbatim quotes each. For each goal: what was believed, what the data shows, what decision follows.

4. **Extract insights** to the `insight-extraction` quality bar: actionable, based on numbers or quotes, prioritized by impact. Flag every "why" the data raises as a candidate for follow-up interviews — surveys say what, not why. When the design carried the screening + opt-in block, close the analysis with the recruitment pool: respondents who accepted a conversation, tagged by whether their answers confirm or contradict the assumptions at stake, contradictors first.

5. **Present and iterate.** Show the analysis; let the user challenge segment cuts or codings before saving.

6. **Save** to `docs/product/evidence/insights/{YYYY-MM-DD-HHMM}-{slug}.md` with a header listing the survey design file, the results source, n, and `source: survey`.

7. **Contrast against the overview's assumptions.** Read the unverified assumptions in `docs/product/overview.md` (skip silently if the file or section doesn't exist) — every scope alike: `[product]`, `[opportunity: {slug}]`, `[feature: {slug}]`. If a survey finding confirms or contradicts one, say so in one line, citing the analysis file, and offer to annotate the assumption on its own line in the overview: `— confirmed/contradicted/weakened by [analysis file] (date)` (status keywords stay in English; no status = still unverified). Survey evidence comes from real people, so it can confirm or contradict — but within the limits established in step 2: with a small or self-selected sample, propose `weakened` rather than `contradicted`, and promising-in-conversation rather than `confirmed`. Nothing is written without the user's approval.

8. **Close with the natural next step in one line:** use the findings in a spec (`/write-spec`), design follow-up interviews for the open "why"s recruiting from the opt-in pool (`/design-interview`), or — once enough real data has accumulated — derive evidence-based personas (`/derive-personas`).

## Language

Conversation and the saved analysis in the language of the conversation.
