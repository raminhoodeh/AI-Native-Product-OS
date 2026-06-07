---
id: user-research-synthesis
title: User Research Synthesis
category: research
primary_output: outputs/research-synthesis/<topic>-synthesis.md
requires_tools: none
status: ready
---

# User Research Synthesis

## Purpose

Turn interviews, notes, support feedback, surveys, or sales calls into decision-ready user insights.

## Best For

- Synthesizing qualitative research.
- Finding patterns across interviews.
- Updating PRD evidence.
- Identifying user problems and open questions.

## Inputs

- Required: Research notes, transcripts, quotes, survey responses, or feedback items.
- Optional: Topic, target segment, research goal, or decision to inform.
- Optional: Existing research synthesis or prior assumptions.

## Context To Read

Read when relevant:

- `core/context-library/base/user-context.md`
- `core/context-library/base/product-context.md`
- `core/context-library/base/strategy-priorities.md`
- `core/context-library/supporting/research/`
- `core/context-library/frameworks/strategy/jtbd-canvas.md`

## Steps

1. Identify the research source, sample, segment, and method.
2. Extract raw observations without over-summarizing too early.
3. Group observations into themes.
4. Separate evidence-backed findings from hypotheses.
5. Pull representative quotes and note their source.
6. Explain product implications and recommended next steps.
7. Update `user-context.md` only if the user asks or the workflow is being run as part of context maintenance.

## Output

Write the result to:

```text
outputs/research-synthesis/<topic>-synthesis.md
```

The output should include:

- Research question.
- Source and sample.
- Top findings.
- Evidence and quotes.
- Segment differences.
- Product implications.
- Open questions.
- Recommended follow-up.

## Quality Checklist

- [ ] Does not overclaim from a small sample.
- [ ] Distinguishes finding, quote, inference, and recommendation.
- [ ] Preserves dissenting or contradictory evidence.
- [ ] Links insights to product or strategy decisions.
- [ ] Avoids inventing user quotes.

## Follow-Up Workflows

- PRD Draft
- Interview Guide
- Strategy Memo
- Metrics Framework
