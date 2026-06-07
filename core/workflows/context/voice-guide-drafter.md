---
id: voice-guide-drafter
title: Voice Guide Drafter
category: context
primary_output: core/context-library/base/voice-guide.md
requires_tools: none
status: ready
---

# Voice Guide Drafter

## Purpose

Turn a user's writing samples and preferences into a reusable voice guide for future PM artifacts.

## Best For

- First OS setup.
- Improving generic AI writing.
- Making PRDs, updates, and memos sound consistent.
- Capturing stakeholder-specific tone preferences.

## Inputs

- Required: 2-5 writing samples or a description of preferred writing style.
- Optional: Examples of writing the user dislikes.
- Optional: Audience-specific preferences for executives, engineering, design, customers, or GTM.

## Context To Read

Read when available:

- `core/context-library/base/voice-guide.md`
- `core/context-library/base/stakeholders.md`
- `core/context-library/base/business-info.md`

## Steps

1. Ask for writing samples if none are provided.
2. Extract tone, structure, sentence style, level of detail, vocabulary, and recurring phrases.
3. Identify banned words, weak phrases, and AI-sounding habits to avoid.
4. Define audience modes for executives, engineering, design, customers, and GTM.
5. Draft or update `voice-guide.md` using concrete examples.
6. Keep the guide short enough to be read before most communication workflows.

## Output

Write the result to:

```text
core/context-library/base/voice-guide.md
```

The output should include:

- Default voice.
- Words to use.
- Words to avoid.
- Audience modes.
- Personal writing samples.
- Maintenance rhythm.

## Quality Checklist

- [ ] Includes concrete style rules, not vague preferences.
- [ ] Includes words or phrases to avoid.
- [ ] Includes audience-specific modes.
- [ ] Preserves useful existing guidance instead of replacing it wholesale.
- [ ] Does not invent writing samples.

## Follow-Up Workflows

- Business Context Drafter
- Stakeholder Update
- PRD Draft
