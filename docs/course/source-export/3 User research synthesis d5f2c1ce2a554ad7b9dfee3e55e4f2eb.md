# 3. User research synthesis

<aside>
🔍

**Workflow.** Surfaces patterns hiding in raw user conversations - recurring phrases, pain points, surprises you missed. First step in the natural workflow: research → PRD → review → ship.

</aside>

# Inputs

- 2-4 raw user conversations: transcripts, Slack threads, support tickets, meeting notes
- Source: [7. Meetings](7%20Meetings%207d7bac8e1270497abc933604c0f4981a.md) → `user-research/`
- Existing patterns: [3. User Context](3%20User%20Context%20a5b5ede6dd184866b3361c801adcdfc3.md)

# Output destination

- **Updates:** [3. User Context](3%20User%20Context%20a5b5ede6dd184866b3361c801adcdfc3.md)
- **Saves to:** `outputs/research-syntheses/`

# The prompt

```
Here are [N] raw user conversations related to [your project / feature bet]:

[Transcript / notes 1]
[Transcript / notes 2]
[Transcript / notes 3]

Synthesize:
1. Top 3 recurring pain points, with a direct quote under each.
2. Top 5 phrases users keep using (in their exact words, not a paraphrase).
3. 2 surprises - things I probably missed or under-weighted.
4. Any pattern that supports or contradicts my current bet on [feature name].

Use only what's in the transcripts. Do not invent.
```

# Before / After

**Before:** A folder of meeting transcripts you keep meaning to read.

**After:** A synthesis you can act on - and a "surprises" section that often catches signal you had weeks ago and never processed.

> *Run weekly if you're talking to users weekly. The "do not invent" constraint is doing real work - keep it.*
>