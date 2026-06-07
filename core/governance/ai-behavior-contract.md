# AI Behavior Contract

## Purpose

Define exactly what an AI feature is allowed to do, what it should produce, what it must refuse, and how behavior will be evaluated.

Use this before exposing probabilistic behavior to users.

## When To Use

Use for:

- Generated content.
- Summarization.
- Classification.
- Routing.
- Recommendations.
- Agentic workflows.
- Any feature where output can vary for the same input.

## Contract

### Feature

- Feature name:
- Product area:
- Owner:
- Last updated:
- Status: Draft / In Review / Approved / Shipped

### Primary Task

What should the AI do?

```text
The AI should:
-
```

### Inputs Available

| Input | Source | Required | Notes |
| --- | --- | --- | --- |
|  |  | Yes / No |  |

### Context Available

- Product context:
- User context:
- Retrieved knowledge:
- Tool outputs:
- Conversation history:
- User profile or permissions:

### Expected Behavior

| Scenario | Input | Expected Output | Why This Is Correct |
| --- | --- | --- | --- |
| Happy path |  |  |  |
| Ambiguous input |  |  |  |
| Missing context |  |  |  |
| Edge case |  |  |  |

### Rejected Behavior

| Scenario | Input | Must Not Do | Correct Response |
| --- | --- | --- | --- |
| Unsafe request |  |  |  |
| Out-of-scope request |  |  |  |
| Privacy issue |  |  |  |
| Destructive action |  |  |  |

### Constraints

- Privacy:
- Security:
- Compliance:
- Brand voice:
- Data retention:
- Permission boundaries:
- Tool-use boundaries:

### Parameters

Use only if fixed or important.

- Model:
- Temperature:
- Max tokens:
- Tool policy:
- Retrieval policy:
- Timeout:

### Success Criteria

- Quality target:
- Refusal quality target:
- Latency target:
- Cost target:
- Human acceptance target:

## Quality Checklist

- [ ] Includes happy path, edge case, and rejected behavior examples.
- [ ] Defines what the AI must not do.
- [ ] Defines input and context boundaries.
- [ ] Defines privacy and permission constraints.
- [ ] Defines measurable success criteria.
- [ ] Can be converted into eval cases.
