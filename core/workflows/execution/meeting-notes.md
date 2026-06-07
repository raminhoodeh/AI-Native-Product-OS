---
id: meeting-notes
title: Meeting Notes
category: execution
primary_output: outputs/meeting-notes/<date>-<topic>.md
requires_tools: none
status: ready
---

# Meeting Notes

## Purpose

Turn a transcript, rough notes, or meeting recap into structured notes with decisions, action items, risks, and follow-up.

## Best For

- Customer calls.
- Product reviews.
- Planning meetings.
- Stakeholder syncs.
- Retrospectives.
- Decision meetings.

## Inputs

- Required: Transcript, rough notes, or summary.
- Optional: Meeting title, date, attendees, desired output format.

## Context To Read

Read when relevant:

- `core/context-library/base/meetings.md`
- `core/context-library/base/stakeholders.md`
- `core/context-library/base/strategy-priorities.md`
- `core/context-library/base/decision-log.md`
- `core/context-library/base/user-context.md`

## Steps

1. Identify meeting purpose, date, and attendees.
2. Extract key points without preserving unnecessary transcript noise.
3. Separate decisions from discussion.
4. Extract action items with owner and due date when available.
5. Capture risks, disagreements, and unresolved questions.
6. Link implications to PRDs, roadmap, decisions, or user context.
7. Suggest context updates if important new information was discovered.

## Output

Write the result to:

```text
outputs/meeting-notes/<date>-<topic>.md
```

The output should include:

- Meeting metadata.
- Summary.
- Decisions.
- Action items.
- Risks or concerns.
- Open questions.
- Follow-up.

## Quality Checklist

- [ ] Decisions are separated from discussion.
- [ ] Action items include owners when known.
- [ ] Dates are explicit when known.
- [ ] Risks or disagreements are not smoothed over.
- [ ] Important context updates are flagged.

## Follow-Up Workflows

- Decision Log
- Stakeholder Update
- PRD Draft
- Roadmap Update
