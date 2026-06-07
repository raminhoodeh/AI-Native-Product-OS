# First Session

Use this guide for the first working session after installing the AI-Native Product Manager OS.

Target time: 30-45 minutes.

## Goal

By the end of the first session, you should have:

- Picked a runtime adapter.
- Filled the minimum context layer.
- Created one real product artifact.
- Reviewed that artifact from multiple perspectives.
- Run governance review if the artifact includes AI behavior.
- Updated the context layer based on what was missing.

## 1. Pick Runtime

Choose the adapter for your AI coder:

| Runtime | Start Here |
| --- | --- |
| Codex | `adapters/codex/AGENTS.md` |
| Claude Code | `adapters/claude-code/CLAUDE.md` |
| Cursor | `adapters/cursor/.cursorrules` |
| Antigravity | `adapters/antigravity/operating-instructions.md` |

If unsure, use the tool you already work in most often.

## 2. First Prompt

Paste this into your AI coder:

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

## 3. Fill Minimum Context

The AI coder should help you fill:

- `core/context-library/base/voice-guide.md`
- `core/context-library/base/business-info.md`
- `core/context-library/base/product-context.md`
- `core/context-library/base/user-context.md`
- `core/context-library/base/strategy-priorities.md`

Keep this practical. Partial but specific context is enough.

## 4. Create First Artifact

Run:

```text
core/workflows/product/prd-draft.md
```

Expected output:

```text
outputs/prds/<feature-name>-prd.md
```

Use a real feature, improvement, or product question. The OS becomes useful when it works on real product material.

## 5. Review First Artifact

Run:

```text
core/workflows/product/prd-review-panel.md
```

Expected output:

```text
outputs/prds/<feature-name>-review-panel.md
```

The review should include engineering, design, executive, legal, user research, customer voice, and skeptic perspectives when relevant.

## 6. Add Governance For AI Features

If the PRD includes AI behavior, generated output, agentic workflows, or high-risk automation, read:

```text
docs/setup/governance-install.md
```

Then run:

```text
core/workflows/governance/governance-review.md
```

Expected output:

```text
outputs/analyses/<feature-name>-governance-review.md
```

## 7. Iterate Context

Ask:

```text
What context was missing, unclear, or too generic while creating and reviewing this artifact?
```

Update the smallest relevant context file. Usually this is one of:

- `user-context.md`
- `strategy-priorities.md`
- `metrics.md`
- `stakeholders.md`
- `design-system.md`

## Done Criteria

The first session is complete when:

- One PRD exists in `outputs/prds/`.
- One review exists in `outputs/prds/`.
- If the PRD includes AI behavior, one governance review exists in `outputs/analyses/`.
- At least five base context files have useful, specific content.
- You know which context file needs the next update.
