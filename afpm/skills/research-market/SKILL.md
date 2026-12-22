---
name: research-market
description: Run secondary research / benchmarking on your product's market — competitors, alternatives, pricing, trends — with every claim labeled by provenance, mapped back to your unverified assumptions
argument-hint: "[research question, topic, or an opportunity file; defaults to questions derived from your overview's assumptions]"
disable-model-invocation: true
---

# /research-market

Run secondary research, following the `secondary-research` skill.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Workflow

1. **Resolve the research questions.** From the arguments, or derive them from the artifacts: unverified assumptions in `docs/product/overview.md` that secondary evidence could bear on ("does something like this already exist?", "what does the market charge?") — `[product]` and `[opportunity: {slug}]` assumptions alike — plus the **Research agenda** of the briefs in `docs/product/opportunities/` (the rows marked for secondary research are pre-written questions) and open assumptions in idea briefs or specs. When the arguments name an opportunity, scope the run to that opportunity's assumptions and agenda. Propose 2–4 questions and confirm before running — research without a question returns trivia.

2. **State the method up front.** Check what the environment offers: web search available or model knowledge only; subagents available or sequential. Tell the user what the run will be (e.g. "web search via 4 parallel agents" or "model knowledge only — everything will be labeled as unverified") and let them redirect before spending the time.

3. **Run the lanes** per the `secondary-research` skill — direct competitors, alternatives/non-consumption, pricing and business models, positioning, trends — one subagent per lane in parallel when possible, sequentially otherwise. Every finding carries its provenance label; unknowns stay unknown.

4. **Synthesize:** the 2–3 findings that change decisions, the per-lane detail, and the assumption-impact table — for each assumption in the overview touched by the questions, the opportunity's `[opportunity: {slug}]` assumptions included, not only the `[product]` ones: supported, contradicted, or untouched by the findings. Close the artifact with what still needs primary research. **The impact table is written in the research file only.** This skill never writes to `docs/product/overview.md`: market evidence cannot verify assumptions about your users, so it justifies no `confirmed`/`contradicted` annotation, and whether a contradiction warrants `weakened` is `/review-evidence`'s call, with the research file as its evidence.

5. **Present and iterate.** Walk the user through the assumption-impact table in particular; let them challenge verdicts before saving.

6. **Save** to `docs/product/evidence/research/{YYYY-MM-DD-HHMM}-{slug}.md` (timestamp = creation date) with the `source: secondary` header block from the knowledge skill — including `opportunity: {slug}` when the run was scoped to one, so the brief's research agenda can be traced to this file without editing the brief. The only files this skill writes are its own research files. Research files are kept apart from `docs/product/evidence/insights/` on purpose — insights are evidence about your users; research is evidence about the market.

7. **Close with the natural next step in one line:** the assumptions the research couldn't touch are the primary-research agenda — when an opportunity is in play, name explicitly which go to a survey (`/design-survey`: how many, how often, how much) and which to interviews (`/design-interview`: why, what they do today), aligned with the brief's research agenda; findings that change the idea go into `/clarify-idea` or `/write-spec`.

## Language

Conversation and the saved research in the language of the conversation.
