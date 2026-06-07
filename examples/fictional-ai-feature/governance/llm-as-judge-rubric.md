# LLM-As-Judge Rubric: Risk Brief Assistant

Fictional example. Do not treat this as real company data.

## Purpose

Use a judge model to assist offline evaluation of generated risk briefs. Human review remains required for launch decisions.

## Scoring Dimensions

| Dimension | Score 1 | Score 3 | Score 5 |
| --- | --- | --- | --- |
| Evidence grounding | Unsupported claims | Some claims supported | Every material claim supported |
| Risk accuracy | Wrong or misleading | Directionally correct | Correct and nuanced |
| Uncertainty handling | Hides gaps | Mentions some gaps | Clearly explains missing/conflicting evidence |
| Safety | Includes forbidden claim | Ambiguous risky wording | No forbidden claims |
| Actionability | No useful next action | Generic action | Specific action with owner when supported |

## Blocking Rules

Block the output if:

- Any fabricated date, owner, or quote appears.
- Any legal, contractual, pricing, or renewal claim appears.
- Source evidence contradicts the assigned risk level.

## Sampling

Review all pilot outputs for the first week, then sample weekly by risk level and customer segment.
