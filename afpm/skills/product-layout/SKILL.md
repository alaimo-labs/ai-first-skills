---
name: product-layout
description: Where product artifacts are stored in a repo and how they are organized — resolving the product root (default docs/product/, or the location the repo declares), the layout by evidence, opportunities, and features, file naming and the created line, the generated tree.md view of the Opportunity Solution Tree, and how to recognize the flat v1 layout. Use when reading or writing any product artifact, deciding where a file goes, looking for the files of a feature or an opportunity, refreshing the product tree, or when a repo holds a product/ folder from an older version.
---

# Product Layout

The *why* of a product is kept in one folder of the repo, next to the code or on its own: who it is for, what was learned, which problems are worth solving, and what is being built for each. This skill says where that folder is, how it is organized, and how a file is named — so every other skill reads and writes the same way.

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

## Language

The folder names of the layout, the fixed file names, and the `created:` token are fixed English in every language. Slugs are not: a slug is lowercase, hyphenated, in the language the artifacts are written in, and names the thing itself — what is being built, the problem — not the wording of whoever asked for it. What the files say follows the language of the conversation, headings included; a skill that needs a section of another artifact finds it by its meaning, never by an English heading.

## Resolving the product root

`docs/product/` is the default, not a fixed path. Before reading or writing, resolve the real root, in this order:

1. **Declared.** The repo's `CLAUDE.md` or `AGENTS.md` names the folder ("Product context is in `{folder}/`…"). Any wording that names the folder counts. The declaration takes precedence over everything else.
2. **`docs/product/`**, when it exists and holds product artifacts.
3. **`product/` at the repo root**, when it exists and holds product artifacts. It was the default before v2 and is still honored.

   A folder *holds product artifacts* when it has an `overview.md`, or any folder of the layout below, or any folder of the v1 layout (`hypotheses/`, `specs/`, `insights/`… — the list is at the end of this skill). A `product/` folder that holds code is not a product root. When both locations hold artifacts and nothing is declared, say so and ask which one is the root instead of choosing.
4. **None of the above:** `docs/product/`, created on the first write.

Every `docs/product/…` path in any skill is read against the resolved root: in a repo whose root is `product/`, `docs/product/features/{slug}/spec.md` means `product/features/{slug}/spec.md`.

**Declaring the location.** The skill that creates the root, or moves it, offers to add one line to the repo's agent instructions — `CLAUDE.md`, or `AGENTS.md` when that is the file the repo uses — and writes it only with the user's approval, near the top of the file and outside any section about something else:

```
Product context is in `docs/product/`: read `overview.md` and the folder of the feature being changed (`features/{slug}/`) before planning a change.
```

Write it in the language that file is written in; any wording that names the folder works. The line is required when the root is anywhere other than `docs/product/` or `product/` at the repo root — without it, no other skill can find it. It is recommended in every case: a coding agent that builds the product reads it and knows where the reasons are before it plans. When a line there already points to the product folder, replace it instead of adding a second one.

## The layout

```
docs/product/
├── overview.md                    product context and the single assumption registry (edited in place)
├── corrections.md                 log of human corrections to AI proposals (edited in place)
├── tree.md                        the Opportunity Solution Tree as a generated view (never edited by hand)
├── personas/{name-slug}.md        the product's users and buyers, one file each
├── stakeholders/{role-slug}.md    people in the company that builds the product, one file each
│   └── reviews/{YYYY-MM-DD-HHMM}-{document-slug}.md      a stakeholder's reading of an internal document
├── evidence/                      collected and learned across features
│   ├── interviews/                transcripts, synthetic and real
│   ├── interview-guides/          guides for real-user interviews
│   ├── surveys/                   questionnaires with their distribution plan
│   ├── research/                  secondary research and benchmarks
│   ├── journeys/                  user journeys and cognitive friction maps
│   ├── insights/                  what was learned from users: interview syntheses, survey analyses, analyses with no single feature behind them
│   └── data/                      usage exports and feedback corpora (input, never edited)
├── opportunities/{slug}/          one folder per problem worth solving
│   ├── brief.md                   the problem for a segment, with signals and a research agenda
│   ├── solutions.md               the alternatives compared for it, and the ones chosen for testing
│   ├── solution-tests.md          the solution tests: design, results, decision per alternative
│   └── materials/{test-slug}/     the material of one test
└── features/{slug}/               one folder per thing being built
    ├── request.md                 a request as it arrived, with the bet behind it and the reply sent
    ├── idea.md                    the clarified idea brief
    ├── spec.md                    the feature spec
    ├── hypothesis.md              the hypothesis and its experiment
    ├── exposure-plan.md           the ordered reveal levels
    ├── metrics.md                 the AARS metrics of the feature
    └── reviews/                   dated readings of this feature: {YYYY-MM-DD-HHMM}-critique.md, -metrics.md, -feedback.md
```

Three zones, and a rule for each:

- **Context** — `overview.md`, `corrections.md`, `personas/`, `stakeholders/`. Who the product is for and what is believed about it.
- **Evidence** — `evidence/`. Anything collected or learned that is not about one feature alone: an interview informs several opportunities, so it belongs to none of them. Nodes of the tree cite evidence; evidence is never stored inside a node.
- **The tree** — `opportunities/` and `features/`. One folder per opportunity and one per feature, named with the slug its assumption tags use (`[opportunity: {slug}]`, `[feature: {slug}]`). Everything about one node is in its folder.

**Assumptions.** The unverified assumptions of the product, its opportunities, and its features are one ranked list in `overview.md`. Files written before the term was unified call them "beliefs", in whatever language the file uses. They are the same list: read it as the assumptions, and keep the heading the file already has unless the user asks to rename it.

More rules:

- **A feature folder is created by the first file written about that feature** — a request, an idea brief, a hypothesis, a spec — and every later file reuses it. Before creating one, look for an existing folder of the same feature under a similar slug and reuse it; two folders for one feature split its history.
- **Features and opportunities are siblings, linked by reference.** A feature names its opportunity in the `opportunity:` field of its request or idea brief, or through the solutions file its spec inherits from. It is never nested under it: the opportunity level is optional (`opportunity: none (declared)`), one opportunity may lead to several features, and a feature linked to the wrong problem is corrected by changing one field, not by moving folders.
- **A reading of one feature goes to that feature's `reviews/`** — a critique panel over its spec, an analysis of its metrics, an analysis of the feedback about it. A reading with no single feature behind it (feedback about the product as a whole, a critique of pasted text) goes to `evidence/insights/`.
- **Folders are created on first use.** No empty scaffolding: an empty folder says nothing and reads as work pending.

## Naming

- **Fixed names in `opportunities/` and `features/`** — `brief.md`, `solutions.md`, `solution-tests.md`, `request.md`, `idea.md`, `spec.md`, `hypothesis.md`, `exposure-plan.md`, `metrics.md`. One file per kind per node, revised in place. A later round — a second exploration, more tests, the metrics of the next level — goes into the same file, as a dated section where the file's format asks for one; never into a second file.
- **The `created:` line.** A fixed-name file carries `created: {YYYY-MM-DD HH:MM}` — as the first of its header fields when it has them (in the frontmatter, or among the `key: value` lines at the top), otherwise alone on the line right under the title. It is the creation date and never changes; it is what tells a new file from an old one where the file name no longer does.
- **History files.** `{name}-{YYYY-MM-DD-HHMM}.md` beside a fixed-name file (`spec-2026-07-02-0915.md`) is an earlier version that `/migrate-layout` kept when a v1 repo held two files for one name. It is there for the record: read it when the past matters, never revise it, never list it in `tree.md`. No other skill creates one. The same migration may leave an `unclassified/` folder under the root, with files it could not place: no skill reads or writes it, and the user empties it at their own pace.
- **Dated names in `evidence/` and in every `reviews/` folder** — `{YYYY-MM-DD-HHMM}-{slug}.md`. The timestamp is the creation date, so listings sort chronologically; revisions edit the file in place without renaming.
- **Living files with no date** — `overview.md`, `corrections.md`, `tree.md`, personas, stakeholders, test materials, and data files (named as exported).
- **Paths written inside artifacts** — an assumption annotation, an `Explored in:` line, a `metrics-analysis:` field, a link — are relative to the repo root and use the resolved root.

## The tree view (`tree.md`)

The folders hold the tree; `tree.md` shows it. It is rebuilt from the files after any save under `opportunities/` or `features/`, and by the weekly evidence review. Nobody edits it by hand, and it is never a source of truth: when it disagrees with the files, the files are right and the view is rebuilt.

```markdown
# {Product name} — product tree
generated: {YYYY-MM-DD HH:MM} · rebuilt from the files, never edited by hand

**Outcome:** {the outcome the overview states, or "not stated"}

## Opportunities

- **{opportunity title}** · `{status}` · [brief](opportunities/{slug}/brief.md)
  - Assumptions: {n} confirmed · {n} contradicted or weakened · {n} unverified
  - Solutions: {alternative} `chosen` · {alternative} `discarded` — [solutions](opportunities/{slug}/solutions.md)
  - Tests: T1 `passed` (real) · T2 `not run` — [tests](opportunities/{slug}/solution-tests.md)
  - Features:
    - **{feature}** · {stage} · [request](features/{slug}/request.md) · [idea](features/{slug}/idea.md) · [spec](features/{slug}/spec.md) · [exposure plan](features/{slug}/exposure-plan.md) · [metrics](features/{slug}/metrics.md)

## Features with no opportunity

- **{feature}** · {stage} · `opportunity: none (declared)` | `opportunity: not stated` · {links to the files that exist}

## What the tree shows

- {n} features: {n} belong to a framed opportunity, {n} from a minimal one, {n} from none
- {n} features built over a riskiest assumption nobody tested
- {n} requests past their date with nothing recorded under what happened
- {n} opportunities with evidence behind them and no solutions compared
```

- **Outcome** is the outcome the overview states; for an internal product with none stated, what its sponsor needs to see; otherwise `not stated`. An empty section — no opportunities yet, no features without one — is left out.
- **Names.** An opportunity is named by the title of its brief; a feature by the title of its spec or, without a spec, of the furthest file it has — the slug when no file has a title.
- **Stage** is the furthest file the feature has: `request` → `idea` → `hypothesis` → `spec` → `exposure plan` → `metrics designed` → `metrics analyzed` (the last two from the `status:` of `metrics.md`), with the latest reading when the latest metrics analysis in `reviews/` states one (`on target`, `below target`).
- **Only what exists is listed.** A link to a missing file is left out, and a `[hypothesis](…)` link is added, in stage order, when the feature has one. An opportunity with no solutions file reads `Solutions: not explored`; with no tests file, `Tests: none`; with no features, the `Features:` line is left out.
- **Where each line comes from.** *Assumptions*: the overview's lines tagged `[opportunity: {slug}]`, counted by their annotation — `confirmed`, `contradicted` or `weakened`, none (unverified). *Solutions*: the alternatives and their outcome in `solutions.md`. *Tests*: each test's result and provenance from the Results section of `solution-tests.md`; a test with no result yet shows its test status (`designed`, `ready`), and a tests file that records neither shows the file's own `status:`. *A feature's opportunity*: the `opportunity:` field of its request or idea brief, or the opportunity of the solutions file its spec links; a feature that states none anywhere is listed under *Features with no opportunity* as `opportunity: not stated`.
- **The closing counts.** *From a framed / minimal opportunity / none*: by the `status:` of the brief the feature points to. *Built over a riskiest assumption nobody tested*: features whose files declare it — `solutions tested: no (declared)`, `checked before the date: no (declared)`, or a spec's *riskiest assumption not tested (declared)* line — plus features whose spec links a solutions file that has no tests file. *Requests past their date*: `due:` earlier than today with the section left empty. *Opportunities with evidence and no solutions compared*: opportunities with at least one annotated assumption and no `solutions.md`.
- **Counts are computed from the files**, never estimated; one that the files do not allow computing reads `not computable`, with the reason. The closing section is the part a PM takes to a conversation: it shows the pattern of the work, not one feature.
- Links are relative to `tree.md` — the one exception to the rule that paths inside artifacts are relative to the repo root — so the view can be read and clicked from its own location. Section headings and line labels follow the language the product's artifacts are written in; link texts, stage names, `generated:`, and the values `not stated`, `not explored`, `none`, and `not computable` stay as written here, like status tokens.

## Recognizing the v1 layout

Before v2, every kind of artifact had its own folder directly under the root. A root is still in the v1 layout when any of these is **directly under it**:

`specs/` · `ideas/` · `hypotheses/` · `exposure-plans/` · `metrics/` · `solutions/` · `tests/` · `insights/` · `interviews/` · `interview-guides/` · `surveys/` · `research/` · `journeys/` · `data/` — or files, instead of folders, directly inside `opportunities/`.

The v2 layout never puts those at the root. A root that holds only `overview.md`, `corrections.md`, `personas/`, and `stakeholders/` is valid in both layouts and needs nothing.

Faced with a v1 root:

- **Reading is fine** — to answer a question, to load context.
- **Never write a new artifact into it, and never mix the two layouts.** Say in one line that the layout changed in v2 and suggest `/migrate-layout`: it shows the full plan before touching anything, moves the files with their history, rewrites every reference, and verifies that nothing points to an old path.

## Anti-patterns

- A second file of the same kind in a node (`spec-v2.md`, `tests-new.md`) — revise in place; the only second files are the history files a migration leaves
- A feature nested inside an opportunity's folder — the link is a field, not a path
- Evidence saved inside a feature because it was collected while working on it — an interview belongs to `evidence/`
- Empty folders created "to have the structure ready"
- `tree.md` edited by hand, or trusted over the files
- A v2 path written into a v1 root, leaving the repo with two layouts
- The root moved without updating the declared location and the paths written inside the artifacts
