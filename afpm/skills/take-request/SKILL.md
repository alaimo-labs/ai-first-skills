---
name: take-request
description: Take a request that arrives already decided and with a date ("build this — when will it be ready?") — record it as it came, ask the three questions that expose the bet behind it, fit the first version to the date, and draft the one-page reply for whoever asked. To define the idea in depth afterwards, use /clarify-idea
argument-hint: "<the request as it arrived: what was asked, who asked, by when — or a feature slug to come back to after the date>"
disable-model-invocation: true
---

# /take-request

Help the user answer a request that came down as a solution with a deadline. The person who asked is waiting for a date; this skill gives the user something better to bring back than a date or a no: what was understood, what is being bet on, what ships by then, and what will be looked at afterwards. **This skill never refuses the request, never blocks on research, and never decides for the user** — it makes the bet visible, so it can be checked once the work ships.

It is the entry point for work that does not start from discovery. The tree gets built from the bottom: a request becomes a feature with a named problem and a named bet, and after enough of them the pattern shows — how many were built over a problem nobody evidenced, how many bets were ever checked. It takes about fifteen minutes; say so at the start.

Input: $ARGUMENTS

**Product root.** `docs/product/` is the default location, not a fixed path. Before reading or writing, resolve the real root: a location declared in the repo's `CLAUDE.md` or `AGENTS.md` takes precedence, then an existing `docs/product/`, then an existing `product/` at the repo root; with none, create `docs/product/` on first write. Read every `docs/product/…` path in this skill against that root. If the root is still in the flat v1 layout (`specs/`, `insights/`, `interviews/`… directly under it, or dated files directly inside `opportunities/`), say so in one line and suggest `/migrate-layout` before writing anything. After saving a file under `opportunities/` or `features/`, refresh `tree.md`. Details in the `product-layout` skill.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Workflow

1. **Record the request as it arrived.** From the arguments, or by asking — one question at a time, only for what is missing:
   - **What was asked**, in the requester's words when the user has them.
   - **Who asked**, by role. If a matching file exists in `docs/product/stakeholders/`, use it.
   - **By when**, and whether the date is fixed or a wish. Turn a relative date ("in three weeks") into a calendar date and confirm it.
   - **What they saw that made them ask** — a lost deal, a complaint, a competitor, a number, a conversation. This is the most useful thing to capture and the one most often missing: when the user does not know, record `trigger: unknown` and name it as the first thing to ask the requester.

   Restate the request in one sentence and confirm it.

2. **Look up what the repo already knows — never ask for it.** Read `docs/product/overview.md` (the assumption registry: which registered assumptions this request touches), the briefs in `docs/product/opportunities/` (is this an answer to a problem already framed?), `docs/product/features/` (does a folder for this feature already exist — a previous request, an idea brief, a spec?), the personas, and recent files in `docs/product/evidence/insights/`. Say in two or three lines what bears on the request, each with its file. No product root yet → continue; the request can be the first file in it.

3. **Ask the three questions**, one at a time, each with a recommended answer drawn from step 2 ("my read: X, because your 07-12 insight says… — agree?"). Use plain words; the user does not need the vocabulary of discovery to answer them.
   - **Who has what problem today, and how do they get by?** The problem behind the request, for a specific kind of person, and the workaround in use. When an existing opportunity brief already states it, propose that one and move on. When nobody can say who has the problem, that is the finding: record it.
   - **What has to be true for this to work?** Two or three things at most, and which one would sink the request if it were false. That one is the bet.
   - **What would we see if it worked?** Something observable after it ships — a behavior, a number, a thing people stop doing — and roughly when. "They like it" is not an answer; propose a behavior instead. Ask what that looks like today: when nobody measures it yet, starting to count it is part of the work, and the reply says so.

   "I don't know" is an answer: it becomes an open assumption, not a reason to stop. Never extend the three questions into an interview — depth belongs to `/clarify-idea`.

4. **Fit it to the date.**
   - **The first version:** the smallest thing that is usable by the date and would let the bet show — what ships then, and what waits for later. A request is rarely all-or-nothing; the date usually fits a first level. When the first version the user picks leaves the bet out — it ships, and nothing observable about the bet ships with it — say so once, name what would have to be in it for the bet to show, and record the user's choice either way.
   - **A check before the date:** the cheapest way to test the bet in the time there is — five calls, one afternoon of doing it by hand for three customers, a page that measures who asks for it. If nothing fits, or the user chooses not to, record `checked before the date: no (declared)` — skipping the check is allowed; skipping it silently is not.

   The user decides both. Never argue the date itself: when the date cannot hold even the smallest version, say what would fit and leave the conversation with the requester to the user.

5. **Draft the reply to whoever asked.** One page, in the requester's language and without method vocabulary (no "opportunity", "assumption", "hypothesis"):
   - **What I understood** — the request, in one or two sentences.
   - **The problem we believe it solves** — for whom, and how they manage today.
   - **What we are betting on** — the one or two things that have to be true, said plainly.
   - **What you get by {date}** — the first version, and what comes after.
   - **How we will know it worked** — what we will look at, and when.
   - **What I need from you** — only when there is something: the trigger still unknown, a customer to talk to, a decision.

   Show the full reply in the conversation and iterate. It is a draft for the user to send; this skill sends nothing.

6. **Register the bet in the overview — the request keeps no list of its own.** `docs/product/overview.md` is the single assumption registry. For each thing that has to be true: when it matches an assumption already registered, reference that line; when it is new, propose appending it as `[feature: {slug}] [risk] {assumption}` — risk = `[value]`, `[usability]`, `[feasibility]`, or `[viability]` — and write nothing without the user's approval. An assumption referenced from another scope keeps its own tags (`[product]`, `[opportunity: {slug}]`). When no existing opportunity was named in step 3, the request records `opportunity: none (declared)` — say in one line that it belongs to no framed problem, and that `/frame-opportunity` frames it when it matters — and the problem itself is an assumption: reference the line that already states it, or propose `[feature: {slug}] [value] {the problem X exists for Y}` when none does. No overview yet → suggest `/start-product` in one line and keep the assumptions in the request, marked as pending registration.

7. **Save** to `docs/product/features/{slug}/request.md` once the user has seen it and agreed — the feature's folder, reused when it already exists; a new one is named after what is being built, not after the wording of the request:

   ```markdown
   ---
   created: {YYYY-MM-DD HH:MM}
   status: open | replied | shipped | checked
   requested by: {role}
   due: {YYYY-MM-DD} ({fixed | wish})
   trigger: {what they saw that made them ask} | unknown
   opportunity: {slug} | none (declared)
   checked before the date: {what, with whom} | no (declared)
   ---

   # Request: {title}

   ## As it arrived
   {The request, in the requester's words when available.}

   ## The problem behind it
   {Who has what problem today, and how they get by — with the file behind each fact, or "assumption".}

   ## The bet
   {References to docs/product/overview.md — the single assumption registry. The one that would sink the request goes first.}
   - [feature: {slug}] [{risk}] {assumption as registered}

   ## What ships by the date
   {The first version; what waits.}

   ## How we will know it worked
   {The observable signal, and when it will be looked at.}

   ## Reply
   {The reply as sent or as drafted.}

   ## What happened
   {Left empty. Filled after the date: what shipped, what was observed, whether the bet held.}
   ```

   `status:` starts as `open`, becomes `replied` once the user says the reply was sent, `shipped` when the first version is out, and `checked` once **What happened** is written. Offer, with approval and in one line, to start a file for the requester at `docs/product/stakeholders/{role-slug}.md` when none exists for that role: the role and what this request shows they have at stake, with how much they know marked as pending for `/stakeholder-review` to complete.

8. **Close in one line, by what is most uncertain:**
   - The reply is going to someone who decides → `/stakeholder-review` on the **Reply** section of the request file — the part the requester will actually read — with the requester as the stakeholder, to hear the questions before the meeting.
   - The idea is still vague → `/clarify-idea` naming this feature; it inherits what the request settled.
   - The idea is clear and the date is near → `/write-spec` naming the request.

   And say once that the request comes back after the date: writing **What happened** — the bet against the result — is where judgment gets calibrated; `/review-evidence` will flag it if it stays empty.

## Coming back after the date

Whenever the feature already has a `request.md`, this skill never starts over and never overwrites it. Past the `due:` date, or when the user says the first version shipped — whatever the `status:` says — it comes back to the bet: it shows the bet and the signal that were written down, asks what shipped and what was observed, and fills **What happened** — what held, what did not, and what the user would bet differently next time. For `real` observations only, propose annotating the assumption in the overview (`— confirmed/contradicted/weakened by [request file] (date)`), with approval. Then set `status: checked`. Before the date, with nothing shipped, it shows the request as it stands and asks what changed: a reply sent (`status: replied`), a new date, or a correction to the bet, edited in place. A second, different request about the same feature is appended to the file as a dated section with the same parts, after asking; a request that is `checked` stays as the record.

## Language

Conversation, the reply, and the saved file in the language of the conversation — section headings included; the reply follows the requester's register. Other skills find the sections of a request by their meaning (the reply, what happened), never by the English heading. Field names in the frontmatter, `status:` values, `fixed | wish`, `unknown`, `none (declared)`, `no (declared)`, and assumption tags are fixed English tokens in every language, like `source:` values.
