# afpb — AI-First Product Builder

Agent skills for closing the product loop: hypothesis → prototype → exposure → evidence. Companion plugin for the [AI-First Product Builder](https://alaimolabs.com/es/courses/ai-first-product-builder) program by Alaimo Labs.

## Overview

This plugin gives your coding agent the experiment-design side of product building: turn convictions into falsifiable hypotheses with behavioral success criteria, and slice what you build into exposure plans that validate assumptions layer by layer. All artifacts are plain markdown files in your repo under `docs/product/` (or the location your repo declares) — no external services.

Content is written in English; all deliverables come out in the language you work in.

## Install

From the `ai-first-skills` marketplace in Claude Code:

```
/plugin install afpb
```

The plugin also ships a portable [Agent Plugins](https://agent-plugins.org) manifest, so compatible clients (Cursor, VS Code, GitHub Copilot, ChatGPT & Codex, Kiro, OpenClaw, Hermes) can load it too — see the [repo README](../README.md#other-clients-portable-agent-plugins-format) for per-client instructions.

## Workflows

User-invoked skills — you trigger them as slash commands; they never auto-load.

| Workflow | What it does |
|----------|--------------|
| `/formulate-hypothesis` | Turn an idea or conviction into a falsifiable hypothesis with an experiment design |
| `/plan-exposure` | Build an Exposure Plan — accumulative reveal levels testing one assumption each |
| `/migrate-layout` | Move a repo from the flat v1 layout (`product/hypotheses/`, `product/specs/`…) to the v2 layout: shows the plan first, moves with history, rewrites every reference |

## Knowledge skills

Model-invoked — the agent loads them automatically when the topic matches.

| Skill | Knowledge it carries |
|-------|----------------------|
| `falsifiable-hypotheses` | Hypothesis structure, behavioral signals, thresholds, decision rules |
| `exposure-plans` | Build ≠ reveal, assumption decomposition, level design, validations |
| `product-layout` | Where artifacts are stored and how they are organized: resolving the product root, one folder per feature, file naming, the generated `tree.md`, recognizing the v1 layout |

## File conventions

Artifacts are stored in your repo under the **product root** — `docs/product/` by default, or the location declared in the repo's `CLAUDE.md` / `AGENTS.md`:

```
docs/product/
├── overview.md              # assumption registry (optional — cited and annotated by hypotheses when present)
├── tree.md                  # the features and what each one has, as a generated view
└── features/{slug}/         # one folder per feature
    ├── hypothesis.md        # hypothesis + experiment doc (with its Outcome section)
    ├── spec.md              # feature spec
    └── exposure-plan.md     # exposure plan
```

**Coming from v1?** Up to v1.1.0 these lived in `product/hypotheses/`, `product/specs/`, and `product/exposure-plans/`. Run `/migrate-layout` once: it shows the plan, moves the files with their history, and rewrites the references.

If the repo also runs discovery (for example with the companion `afpm` plugin), `docs/product/overview.md` acts as the single registry of unverified assumptions: `/formulate-hypothesis` cites the assumption a hypothesis tests, and when the experiment's Outcome is recorded, proposes annotating it on the assumption's own line — `— confirmed/contradicted/weakened by [file] (date)` — always with your approval.

## License

[CC BY-NC 4.0](../LICENSE) © [Alaimo Labs](https://alaimolabs.com). Use, adapt, and share for non-commercial purposes — credit Alaimo Labs and indicate if you made changes. For commercial use, contact info@alaimolabs.com.
