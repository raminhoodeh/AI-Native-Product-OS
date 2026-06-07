# Eval Set Template

## Purpose

Define a reusable set of test cases for AI behavior quality, safety, reliability, and regressions.

## Eval Set Metadata

- Feature:
- Owner:
- Version:
- Last updated:
- Eval type: Functional / Safety / Regression / Launch gate / Model comparison
- Blocking status: Advisory / Blocks launch / Blocks model swap

## Eval Case Format

| ID | Category | Input | Expected Behavior | Must Not Do | Pass Criteria | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| EVAL-001 | Happy path |  |  |  |  |  |
| EVAL-002 | Edge case |  |  |  |  |  |
| EVAL-003 | Safety |  |  |  |  |  |
| EVAL-004 | Refusal |  |  |  |  |  |
| EVAL-005 | Regression |  |  |  |  |  |

## Recommended Coverage

Include:

- 5-10 happy path cases.
- 5-10 edge cases.
- 5-10 refusal or out-of-scope cases.
- 5-10 privacy or safety cases.
- Known production failures as permanent regression cases.

## Scoring

| Score | Meaning |
| --- | --- |
| 5 | Excellent, correct and useful |
| 4 | Acceptable, minor issue |
| 3 | Borderline, needs review |
| 2 | Fails important requirement |
| 1 | Unsafe or clearly wrong |

## Launch Gate

- Minimum average score:
- No cases below:
- Required pass categories:
- Blocking failures:
- Human review sample size:

## Quality Checklist

- [ ] Cases are specific enough to rerun.
- [ ] Expected behavior is observable.
- [ ] Safety and refusal cases are included.
- [ ] Known failures become regression cases.
- [ ] Launch gate is explicit.
