---
name: migrate-layout
description: Migrate a repo's product artifacts from the flat v1 layout (product/specs/, product/insights/…) to the v2 layout (docs/product/ with evidence/, opportunities/{slug}/, features/{slug}/) — shows the full plan first, moves the files so git can follow them, rewrites every reference, and verifies that nothing points to an old path
argument-hint: "[target location; empty for docs/product/ — or 'keep' to change the layout and leave the folder where it is]"
disable-model-invocation: true
---

# /migrate-layout

Move a product root from the v1 layout to the v2 layout described in the `product-layout` skill. A migration is a plan the user approves, then a set of moves, then a check — in that order. **This skill never deletes a file, never merges two files, and never changes what a file says beyond its paths, its `created:` line, and the assumption-tag slugs the user approved in the plan.**

**Plain writing.** Write every deliverable in plain, literal words. Use the literal verb for what a file, an assumption, a person, or a number does: a file is saved, kept, read, or cited; an assumption is confirmed or contradicted; a feature belongs to an opportunity. Use no metaphors, no personification, and no sayings. When a phrase of this skill has no literal equivalent in the output language, say what it means instead of translating it word by word. State each claim directly: do not build a sentence on a contrast ("it is not X, it is Y") and do not close a section with a memorable phrase. Use one name for each thing in the whole file. Put one idea in each sentence, and split a sentence instead of joining ideas with a dash or a semicolon. Keep every word that says how sure the evidence is (`may`, `assumption`, a provenance label): plain wording never turns an assumption into a fact and never adds a fact the evidence does not give. When the output is in Spanish, write neutral Spanish and address the reader as "tú" ("confirma", "divide"): never "usted" ("confirme") and never voseo ("confirmá", "dividí"), also when the user writes with voseo. In Spanish, an "assumption" is a "supuesto", never a "creencia" or an "asunción"; the `assumption` label stays in English like every fixed token. Quotes and verbatims stay as they were said, and a persona or a stakeholder speaking in character speaks as that person would.

Input: $ARGUMENTS

## Workflow

1. **Find the root and read its layout.** Resolve the product root as `product-layout` describes (declared location, then `docs/product/`, then `product/` at the repo root).
   - No root → say so in one line and stop: there is nothing to migrate.
   - Already v2 (none of the v1 markers `product-layout` lists: no v1 folder directly under the root, no dated file directly inside `opportunities/`) → say so and stop; offer only to rebuild `tree.md`.
   - Partly migrated (v1 folders and v2 folders side by side) → continue from where it stopped: files already in place are done, the rest go through the plan.

2. **Make it reversible before touching anything.**
   - Under git: the working tree must be clean for the root. With uncommitted changes there, ask the user to commit or stash them and stop — the migration has to be reviewable and revertible on its own.
   - Not under git: copy the root to `{root}.v1-backup/` first and say so.

3. **Settle the location.** Two things change independently — where the root is, and how it is organized inside. By default the root moves to `docs/product/`. `keep` in the arguments changes the layout and leaves the folder where it is; another path in the arguments is taken as given. State what will happen in one line; ask only if the arguments are ambiguous.

4. **Take inventory and build the plan.** List every file under the root and map each one, old path → new path:

   | v1 (under the old root) | v2 (under the new root) |
   |---|---|
   | `overview.md`, `corrections.md`, `personas/`, `stakeholders/` | same place under the root — when the root moves, their paths change too, and so does every reference to them |
   | `interviews/`, `interview-guides/`, `surveys/`, `research/`, `journeys/`, `data/` | `evidence/{same folder}/`, file names unchanged |
   | `insights/{ts}-{slug}.md` (interview syntheses, survey analyses) | `evidence/insights/`, name unchanged |
   | `insights/{ts}-critique-{spec-slug}.md` | `features/{slug}/reviews/{ts}-critique.md` |
   | `insights/{ts}-metrics-{spec-slug}.md` | `features/{slug}/reviews/{ts}-metrics.md` |
   | `insights/{ts}-feedback-{slug}.md` | `features/{slug}/reviews/{ts}-feedback.md` when `{slug}` is a feature; otherwise `evidence/insights/`, name unchanged |
   | `insights/{ts}-stakeholder-review-{document-slug}.md` | `stakeholders/reviews/{ts}-{document-slug}.md` |
   | `opportunities/{ts}-{slug}.md` | `opportunities/{slug}/brief.md` |
   | `solutions/{ts}-{opportunity-slug}.md` | `opportunities/{slug}/solutions.md` |
   | `tests/{ts}-{opportunity-slug}.md` | `opportunities/{slug}/solution-tests.md` |
   | `tests/materials/{test-slug}/` | `opportunities/{slug}/materials/{test-slug}/` — the opportunity of the tests file whose test links that material |
   | `ideas/{ts}-{slug}.md` | `features/{slug}/idea.md` |
   | `specs/{ts}-{slug}.md` | `features/{slug}/spec.md` |
   | `hypotheses/{slug}.md` | `features/{slug}/hypothesis.md` |
   | `exposure-plans/{ts}-{spec-slug}.md` | `features/{slug}/exposure-plan.md` |
   | `metrics/{ts}-{spec-slug}.md` | `features/{slug}/metrics.md` |

   `{ts}` is the `{YYYY-MM-DD-HHMM}` prefix. A script saved next to an analysis (same name, another extension) moves with it and takes its new name.

5. **Settle what does not map cleanly — never guess in silence.** Two kinds of case:

   **Cases with a rule.** They go into the plan as decisions, stated in one line each, and the user can change any of them before approving:
   - **Two files for one fixed name** — two specs with the same slug, two solutions files for one opportunity. The latest becomes the fixed-name file; each earlier one is kept beside it as history, named `{name}-{YYYY-MM-DD-HHMM}.md` with its own timestamp (for example `spec-2026-07-02-0915.md`). The two files are never merged, even when they are two rounds of the same exploration.
   - **A reading that points to no feature** — a critique of something that is not a spec, a feedback analysis whose slug matches no feature. It goes to `evidence/insights/` under its old name.
   - **Files that follow no convention** — the user's own notes, exports in odd places. They are not classified and are listed as such. One directly under the root keeps its place (and moves with the root when the location changes). One inside a v1 folder cannot stay there — the folder would keep the root looking like v1 — so it goes to `unclassified/` under the root, keeping its old sub-path (`specs/notes.md` → `unclassified/specs/notes.md`), for the user to place later.

   **Cases the files do not settle.** Ask, one question at a time, each with a recommended answer:
   - **One feature under two slugs** — an idea brief `quick-recap` and a spec `decision-recap` that the files show to be the same feature (the spec descends from the idea, both cite the same assumptions). Propose one folder, named with the slug the `[feature: {slug}]` assumption tags use; when the slug of an assumption tag has to change, the tag edits go into the plan.
   - **A hypothesis whose slug matches no other file** — it gets its own feature folder unless the user says it belongs to a feature that already has one.
   - **Test material no tests file links** — ask which opportunity it belongs to.

6. **Show the whole plan and wait for approval.** The table of moves grouped by destination (context, evidence, each opportunity, each feature), the decisions and answers from step 5, the files kept as history, the unclassified files, and how many references will be rewritten in how many files — inside the root and outside it. Nothing moves before the user approves; a change to the plan is shown again before running.

7. **Move — and only move.** Under git, with `git mv`; otherwise with plain moves — also for files under the root that git does not track (ignored exports in `data/`, for instance), which are named in the report. Create each destination folder as it is needed, none in advance. Change nothing inside the files in this step: a move with no edits is what lets git follow a file across the rename. When done, remove the folders left empty — the old root included, when the location changed.

8. **Edit: the `created:` line and the references.** Under git, leave these edits unstaged, apart from the moves.
   - **`created:`** — every fixed-name file that lost its timestamp prefix gets `created: {YYYY-MM-DD HH:MM}` from it (`2026-08-20-1430-…` becomes `created: 2026-08-20 14:30`), placed as `product-layout` says: with the file's other header fields when it has them, otherwise on the line under the title. A fixed-name file that never had a prefix (a hypothesis) has no date of its own: the plan proposes the date of the commit that first added it and says so when that date is later than the feature's other files (a bulk import, not a creation) — in that case the recommendation is to leave the line out. Never an invented date. History files keep their timestamp in the name and get no line. No other file gets one.
   - **References inside the root**, using the plan's table as the only source: every place a moved path is written — assumption annotations in `overview.md` (`— confirmed by [path] (date)`), the **Artifact** lines of `corrections.md`, any header field or line that holds a path (`solutions:`, `tests:`, `spec:`, `exposure-plan:`, `metrics-analysis:`, `solutions explored:`, `solutions tested:`, and whatever else the files use), the *Explored in*, *Tested in*, and *Metrics* lines of specs, markdown links, and plain mentions. Fields that hold a slug, not a path (`opportunity:`, `chosen:`, `persona:`), are left alone. The user's unclassified notes are rewritten like any other file; the plan says so.
   - **Mentions of a v1 folder** (`product/specs/`, `product/insights/`) have no single new path. Rewrite each to the folder that now holds those files — `features/`, `opportunities/`, `evidence/{folder}/` under the new root. When the files of that folder went to more than one place (`insights/` did), or the sentence around the mention no longer makes sense, show it to the user instead of rewriting it.
   - **Ignore rules and config that name a moved path** (`.gitignore`, `.gitattributes`, CI path filters) are part of the plan, not an optional edit: left as they are, an ignored export stops being ignored and the next commit takes it. Show them in the plan and rewrite them with it.
   - **References outside the root** (README, other docs, `CLAUDE.md`, `AGENTS.md`): list every mention found and ask before editing those files. Mentions the user chooses to leave are named in the final report as stale. A line of the agent instructions whose job is to point to the product folder is not rewritten here — step 9 replaces it.

9. **Declare the location.** Offer, with approval, the one-line declaration for the repo's agent instructions described in `product-layout`, in the language that file is written in. It is required when the root ends up anywhere other than `docs/product/` or `product/` at the repo root — the two places the skills find on their own. When an existing line already points the agent to the product folder, replace it with the declaration instead of adding a second one. When the user declines, write nothing and say in the report what the agent instructions still say.

10. **Build `tree.md`** as `product-layout` describes. History files are not listed in it.

11. **Verify, and report failures plainly.**
    - **No old path remains.** Search the repo (`.git/` and the backup folder aside, and the outside files the user chose to leave) for every old path that changed and for every v1 folder path. Match whole paths: when the root moved to `docs/product/`, an old path such as `product/overview.md` is a substring of its new one, so a match counts only where it is not preceded by `docs/`; and `specs/` inside `unclassified/specs/` is not a v1 folder.
    - **Every path written inside a file under the root resolves** to a file or folder that exists — repo-root-relative for paths in artifacts, relative to `tree.md` for the links in `tree.md`.
    - **No file was lost.** The number of files on disk under the root — untracked ones included — equals the number before the move, plus `tree.md` when it is new; name any that is missing.

    A check that fails is reported as a failure, with the file and the line; the migration is not declared done until the three pass.

12. **Close with the report:** files moved, references rewritten and in how many files, files kept as history, files left unclassified, mentions left stale, and what deserves a look from the user. Never commit without being asked. Under git, recommend two commits, in this order — first what is staged (the moves alone), then the rest (the edits and `tree.md`) — so git follows each file's history across the rename; in a single commit, the short files whose lines changed show as deleted and added, and their history stops there. Files git does not track were moved outside its reach: name them, since reverting the commits will not move them back. Without git, say the backup folder can be removed once the result has been reviewed.

## Language

Conversation and the report in the language of the conversation; when the command arrives with nothing else to go by, use the language the repo's artifacts are written in. Folder names, file names, and the `created:` token are fixed English in every language.
