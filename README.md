# AI-Native Product Manager OS

The installable workspace for Ramin Hoodeh's AI-Native Product OS course.

[Maven course](https://maven.com/raminhoodeh/ai-product/) · [Udemy course](https://www.udemy.com/course/from-product-manager-to-ai-product-manager/)

## What This Is

The AI-Native Product Manager OS is a local, installable operating system for modern product work.

It is designed to be downloaded, opened in an AI coder, filled with your own context, and used as a repeatable workspace for PRDs, research synthesis, strategy, stakeholder communication, prototypes, evals, governance, launch readiness, and career evidence.

This is not a prompt library.

It is the practical companion to the course: the place where the course's ideas become files, workflows, review loops, and artifacts you can run on your own machine.

## The Course Idea

The course starts from a simple premise:

```text
Your role is not being replaced.
The operating system underneath the role is being replaced.
```

Traditional product management was built around a mostly linear process:

```text
Idea -> Design -> Concept -> Alpha/Beta -> Live
```

AI-native product work runs on a faster loop:

```text
Talk -> Decide -> Build -> Observe -> Iterate
```

That loop sits on the five-layer AI Product Stack:

```text
Model -> Context -> Orchestration -> Governance -> Human
```

The model is rented. Your context is owned. The workflows compound. Governance makes AI behavior measurable. The human layer supplies judgment, taste, empathy, strategy, and communication.

This repo is the installable version of that stack.

## Who It Is For

Use this OS if you are:

- A product manager learning how to become AI-native.
- A course learner who wants the workspace that goes with the lessons.
- A PM, founder, designer, researcher, or operator who wants an AI coder to work from durable context instead of one-off prompts.
- A product leader who wants AI-assisted work to stay reviewable, governed, and portable across tools.

You do not need to be a software engineer. You do need to be willing to operate in a real local workspace and let the AI read structured context before it writes.

## What You Can Do With It

Once installed, the OS helps you run product workflows such as:

- Draft and review PRDs.
- Synthesize user research.
- Prepare interview guides.
- Write strategy memos and roadmap updates.
- Turn a spec into a prototype brief.
- Draft stakeholder updates.
- Size impact and define metrics.
- Capture meeting notes and decisions.
- Review AI features for evals, guardrails, cost, latency, fallbacks, audit trail, rollout gates, and kill criteria.
- Maintain a career impact log.

Each workflow reads the relevant context, produces a durable artifact, and writes the output locally.

## How To Install

1. Download or clone this repository.
2. Open the folder in an AI coder such as Codex, Claude Code, Cursor, Antigravity, or another local AI development environment.
3. Read [INSTALL.md](INSTALL.md).
4. Choose your runtime with [docs/setup/runtime-selection.md](docs/setup/runtime-selection.md).
5. Run your first guided session with [FIRST_SESSION.md](FIRST_SESSION.md).

For the shortest path:

```text
INSTALL.md
docs/setup/runtime-selection.md
FIRST_SESSION.md
SETUP_CHECKLIST.md
```

## The First Prompt

After opening the repo in your AI coder, start with:

```text
Read README.md, OS_MANIFEST.md, core/context-library/base/README.md, and core/workflows/workflow-routing.md.

Help me install my AI-Native Product Manager OS.

First, ask me only the minimum questions needed to fill:
- core/context-library/base/voice-guide.md
- core/context-library/base/business-info.md
- core/context-library/base/product-context.md
- core/context-library/base/user-context.md
- core/context-library/base/strategy-priorities.md

Then help me run core/workflows/product/prd-draft.md for one real feature or product improvement.
```

## Repository Map

```text
ai-native-pm-os/
  core/                 Universal OS source of truth
  adapters/             Runtime-specific instructions for AI coders
  docs/                 Course mapping, concepts, setup, and maintenance
  examples/             Fictional reference examples
  tools/                Validators, generators, and release tooling
  outputs/              Local generated work, ignored by default
```

## Core OS

`core/` contains the runtime-neutral product operating system.

| Folder | Purpose |
| --- | --- |
| `core/context-library/` | Your owned context: voice, product, users, strategy, metrics, stakeholders, decisions, design system, meetings, and career evidence |
| `core/workflows/` | Repeatable PM workflows for research, product, strategy, metrics, execution, communication, and governance |
| `core/templates/` | Artifact templates for PRDs, launches, roadmaps, interviews, retrospectives, OKRs, and pitch decks |
| `core/governance/` | Behavior contracts, evals, guardrails, risk registers, cost/latency worksheets, rollout gates, audit trails, and kill criteria |
| `core/review-panels/` | Reviewer personas for multi-perspective critique |
| `core/output-schemas/` | Expected structures for generated artifacts |

## Runtime Adapters

This OS is model- and runtime-neutral. The core files stay the same; adapters tell each AI coder how to use them.

Supported adapters:

- Codex: [adapters/codex/AGENTS.md](adapters/codex/AGENTS.md)
- Claude Code: [adapters/claude-code/CLAUDE.md](adapters/claude-code/CLAUDE.md)
- Cursor: [adapters/cursor/.cursorrules](adapters/cursor/.cursorrules)
- Antigravity: [adapters/antigravity/operating-instructions.md](adapters/antigravity/operating-instructions.md)

Use [adapters/adapter-map.md](adapters/adapter-map.md) for the full map.

If workflows change, regenerate adapter wrappers:

```text
python3 tools/generators/generate_adapters.py
```

## Governance Comes Built In

AI product work is probabilistic. A good demo is not enough.

For AI features, use [docs/setup/governance-install.md](docs/setup/governance-install.md) and run:

```text
core/workflows/governance/governance-review.md
```

The governance layer helps define:

- Expected and rejected AI behavior.
- Functional, safety, refusal, edge-case, and regression evals.
- Guardrails and fallback behavior.
- Cost and latency controls.
- Audit trail and human review.
- Rollout gates and kill criteria.

The operating principle is:

```text
Ship what you can measure. Hold what you cannot.
```

## Examples

The [examples](examples/README.md) folder shows what a filled OS can look like without exposing real company data.

- [examples/fictional-company](examples/fictional-company/README.md) shows a filled context library.
- [examples/fictional-ai-feature](examples/fictional-ai-feature/README.md) shows a PRD, review panel, governance assets, and governance review.

Copy the structure, not the fictional content.

## Privacy And Local Work

This OS is built to be local-first.

- Put generated work in `outputs/`.
- Put private experiments, credentials, and local-only material in `.local/`.
- Do not put real company data into distributable examples.
- Do not commit credentials, service-account files, cookies, private keys, or dependency folders.

`outputs/` and `.local/` are ignored by default.

## Validate The Install

Run:

```text
python3 tools/validators/pm_os_validate.py
```

Expected output:

```text
PM OS validation passed.
```

The validator checks required files, workflow metadata, adapter sync, governance references, fictional-example labeling, Markdown links, privacy patterns, and ignored local surfaces.

## Build A Release Package

To create a clean distributable zip:

```text
python3 tools/release/build_release.py
```

Release packages are written to `dist/`, which is ignored by git.

## Course Connection

This repo is intended to sit beside Ramin Hoodeh's AI-Native Product OS course as the working environment for the course.

The lessons teach the map:

- Model
- Context
- Orchestration
- Governance
- Human

The OS gives you the installable workspace:

- Context files you own.
- Workflows your AI coder can run.
- Governance assets that make AI behavior measurable.
- Examples that show the expected shape.
- Validators and release tooling that keep the system portable.

The aim is not to make PMs prompt faster. The aim is to help PMs operate with a better system.

## Creator

Created by [Ramin Hoodeh](https://www.linkedin.com/in/raminhoodeh/) as the installable companion to the AI-Native Product OS course.

Course pages:

- [Maven: AI Product](https://maven.com/raminhoodeh/ai-product/)
- [Udemy: Transition from Product Manager to AI Product Manager](https://www.udemy.com/course/from-product-manager-to-ai-product-manager/)

## Rule

Do not start from a blank prompt.

Install the OS, load your context, run the loop, observe what was missing, and improve the system.
