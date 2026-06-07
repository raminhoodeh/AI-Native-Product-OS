# Adapter Workflow Index

Maintained from `core/workflows/` as part of Ramin Hoodeh's AI-Native Product Manager OS.

Regenerate with:

```text
python3 tools/generators/generate_adapters.py
```

| ID | Title | Category | Primary Output | Workflow |
| --- | --- | --- | --- | --- |
| `business-context-drafter` | Business Context Drafter | context | `core/context-library/base/business-info.md` | `core/workflows/context/business-context-drafter.md` |
| `voice-guide-drafter` | Voice Guide Drafter | context | `core/context-library/base/voice-guide.md` | `core/workflows/context/voice-guide-drafter.md` |
| `interview-guide` | Interview Guide | research | `outputs/research-synthesis/<topic>-interview-guide.md` | `core/workflows/research/interview-guide.md` |
| `user-research-synthesis` | User Research Synthesis | research | `outputs/research-synthesis/<topic>-synthesis.md` | `core/workflows/research/user-research-synthesis.md` |
| `prd-draft` | PRD Draft | product | `outputs/prds/<feature-name>-prd.md` | `core/workflows/product/prd-draft.md` |
| `prd-review-panel` | PRD Review Panel | product | `outputs/prds/<feature-name>-review-panel.md` | `core/workflows/product/prd-review-panel.md` |
| `spec-to-prototype` | Spec To Prototype | product | `outputs/prototypes/<feature-name>-prototype-brief.md` | `core/workflows/product/spec-to-prototype.md` |
| `decision-log` | Decision Log | strategy | `core/context-library/base/decision-log.md` | `core/workflows/strategy/decision-log.md` |
| `roadmap-update` | Roadmap Update | strategy | `outputs/roadmaps/<period>-roadmap-update.md` | `core/workflows/strategy/roadmap-update.md` |
| `strategy-memo` | Strategy Memo | strategy | `outputs/analyses/<topic>-strategy-memo.md` | `core/workflows/strategy/strategy-memo.md` |
| `stakeholder-update` | Stakeholder Update | communication | `outputs/status-updates/<topic>-stakeholder-update.md` | `core/workflows/communication/stakeholder-update.md` |
| `impact-sizing` | Impact Sizing | metrics | `outputs/analyses/<feature-name>-impact-sizing.md` | `core/workflows/metrics/impact-sizing.md` |
| `metrics-framework` | Metrics Framework | metrics | `outputs/analyses/<feature-name>-metrics-framework.md` | `core/workflows/metrics/metrics-framework.md` |
| `launch-checklist` | Launch Checklist | execution | `outputs/roadmaps/<feature-name>-launch-checklist.md` | `core/workflows/execution/launch-checklist.md` |
| `meeting-notes` | Meeting Notes | execution | `outputs/meeting-notes/<date>-<topic>.md` | `core/workflows/execution/meeting-notes.md` |
| `governance-review` | Governance Review | governance | `outputs/analyses/<feature-name>-governance-review.md` | `core/workflows/governance/governance-review.md` |
