---
name: start-product
description: Start product discovery — place the product on two axes (new/existing, commercial/internal) and capture its context plus a tagged, ranked list of unverified assumptions into docs/product/overview.md, the context every other skill reads
argument-hint: "[product name or one-line idea; empty to be interviewed]"
disable-model-invocation: true
---

# /start-product

Create `docs/product/overview.md` — the product context every other skill reads. The deliverable is small; the value is in the last section: the user's unverified assumptions, tagged and ranked, which the rest of the loop exists to test.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Workflow

1. **Check what already exists.**
   - **The product root.** Resolve it as the note above describes. When none exists yet, say in one line where it will be created — `docs/product/` by default — and take another location if the user names one; never turn it into a question that holds up the interview.
   - `docs/product/overview.md` already there → offer to review and update it instead of overwriting; never silently replace it.
   - The repo has product context (README, docs, specs): read it, but treat it as hypothesis, not fact. Present what was inferred point by point, naming the source file for each ("from `README.md` I gather that…"), and ask the user to confirm or correct before any of it goes into the overview — documents can be stale or aspirational; only the user knows which.
   - Nothing anywhere: start from the arguments (or ask for the idea in one line) and interview the user briefly — a few questions, one at a time, not a form.

2. **Place the product on two axes.** Before any probing, establish the mode — ask whatever the arguments or repo evidence don't already answer (confirm inferences instead of re-asking):
   - **New or existing?** New = not in anyone's hands yet — an idea or a prototype without users. Existing = live, with users, and the question is what comes next.
   - **Commercial or internal?** Commercial = external customers pay for it (or will). Internal = built for the organization's own people; nobody pays directly — someone sponsors.

   The axes decide which probes apply below, how the overview is structured, and the closing step.

3. **Ask only for what documents can't contain.** Facts found in the repo are confirmed, not re-asked. What always needs the user: who the product is for (as specifically as they can say — "PMs" is a segment, "PMs at 10-person startups who do research themselves" is a target) and the assumptions the probes below draw out.

4. **Probe value risk** — would anyone want this? — by the first axis, adding the internal probes when the product is internal:
   - **New:** does the problem actually exist — who has it badly enough to act? would they change from what they do today?
   - **Existing:** why do current users actually use it (not why it was built)? which segment gets the most value from it? why do the ones who leave, leave? what do we believe about the next bet? — the bet may arrive as a problem for a segment ("improve X for Y") or as a decided feature; accept either as stated and don't push a shapeless bet toward a feature: an opportunity is a valid answer.
   - **Internal (on top of the above):** would people abandon their current workaround for it? would anyone use it voluntarily, if nobody mandated it?

5. **Probe viability risk** — can this sustain itself? — by the second axis:
   - **Commercial:** would they pay? how much — and what would make it worth that price?
   - **Internal:** who funds this? what do they need to see to keep funding it? Capture the sponsor (name or role) in the overview — an internal product without a nameable sponsor is already at risk.

6. **In existing mode, separate what's known from what's believed.** "What we know" holds facts backed by evidence — usage data, revenue, support tickets, past research — each fact naming its evidence on the same line. "Unverified assumptions" holds the frontier: what the team assumes but has never checked. When the user states something as fact, ask what the evidence is; no evidence → it's an assumption.

7. **Tag, rank, and cap the assumptions.** Ask for 3–5 assumptions (5 at most — with more, none gets tested), each concrete enough that an interview or survey could prove it wrong. If the user has no answer, use the probes above as prompts. An assumption everyone would agree with cannot be tested — make it more specific until it is falsifiable. Each assumption line opens with two tags, fixed English tokens in every language (like `source:` values):
   - **Scope:** `[product]` — every assumption this skill writes is product-wide. (Later skills append to the same list at two narrower scopes — `[opportunity: {slug}]` from `/frame-opportunity`, `[feature: {slug}]` from `/clarify-idea` and `/write-spec`; the tag exists so product bets, problem bets, and feature bets never blur.)
   - **Risk:** `[value]` (do they want it?) or `[viability]` (does it sustain itself — revenue or sponsorship?). The registry's risk vocabulary has four tokens — `[value]`, `[usability]`, `[feasibility]`, `[viability]` — but this skill emits only the two it probes; feature-level skills use the full set.

   Rank by impact × uncertainty: the assumption that would change the product most if proven wrong, and has the least evidence behind it, goes first. Name assumption #1 as the first to test — in conversation and in the overview.

8. **Draft, show, confirm, save** to `docs/product/overview.md` (no timestamp prefix — the overview is one file, edited in place):

   ```markdown
   # {Product name}

   mode: {new | existing} · {commercial | internal}

   {What it is, in 2–4 sentences.}

   ## Who it's for

   {Target users, specifically.}

   ## Sponsor                          <- internal products only

   {Who funds it, and what they need to see to keep funding it.}

   ## What we know    <- existing products only

   - {Fact — evidence named: metric, file, study}

   ## Unverified assumptions

   {Ranked by impact × uncertainty — the first is the next to test.}

   1. [product] [value] {Assumption — falsifiable}
   2. [product] [viability] {Assumption}
   - …
   ```

   Then offer, with approval, to add the one-line location declaration to the repo's `CLAUDE.md` (or `AGENTS.md`), as the `product-layout` skill words it — required when the user chose a location other than `docs/product/`, recommended otherwise: it is what tells a coding agent where the product's reasons are written before it plans a change.

9. **Close with the next step in one line, by mode:**
   - **New** → `/generate-personas`. If the assumptions raise market questions (does this already exist? what does it cost?), mention `/research-market` as an optional detour before the personas.
   - **Existing, with a bet at problem level** ("improve X for Y", a strategy line, a signal without a solution) → `/frame-opportunity` to frame it before any solution is chosen.
   - **New or existing, when what started all this is a request that came down decided and with a date** ("build this — when will it be ready?", stated by the user or found in the repo's context) → `/take-request` to name the bet behind it and draft the reply. It comes before the other closes.
   - **Existing, with a decided feature in mind** → `/clarify-idea` to turn it into a brief (it will ask which opportunity the feature answers; "none" is a valid, recorded answer).
   - **Existing, no specific bet yet** → test assumption #1: `/derive-personas` if the repo holds real evidence; otherwise `/design-interview` — the users exist and are reachable, so go talk to them about assumption #1. Mention `/generate-personas` only as an optional rehearsal if the PM wants to practice the interview before facing real users.

## Language

Conversation and the saved overview in the language of the conversation (section headings included). The `mode:` values and the assumption tags (`[product]`, `[opportunity: {slug}]`, `[feature: {slug}]`, `[value]`, `[usability]`, `[feasibility]`, `[viability]`) are fixed English tokens in every language, like `source:` values.
