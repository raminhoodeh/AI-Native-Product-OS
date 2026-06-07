# 9. Interview prep

<aside>
🎙️

**Workflow.** A one-pager for an upcoming user call: questions grounded in past calls, hypotheses you're trying to falsify, the signal you're listening for. Walk in with a plan, leave with a transcript.

</aside>

# Inputs

- [3. User Context](3%20User%20Context%20a5b5ede6dd184866b3361c801adcdfc3.md) - recurring phrases, pain points
- [7. Meetings](7%20Meetings%207d7bac8e1270497abc933604c0f4981a.md) → recent user calls
- [4. Strategy & Priorities](4%20Strategy%20&%20Priorities%204df0c900abc24cad878059514cd3cf59.md) - the current bet

# Output destination

- **Saves to:** `outputs/interview-preps/`

# The prompt

```
I have a user call coming up with [user - name, role, what we know about them so far, e.g. "active for 6 weeks, 4 sessions/week, hasn't invited anyone"].

Using:
- my user-context.md (recurring phrases, pain points, the sentence that changed the roadmap)
- the last [N] user calls in meetings/user-research/
- the bet I'm currently testing: [feature / hypothesis]

Draft an interview prep one-pager:

1. Top 3 questions, each grounded in a real pattern from past calls (cite which call)
2. The one hypothesis I'm trying to falsify, written as a question I won't lead with
3. Two follow-up prompts for if they go quiet
4. The signal I'm listening for that would make me change the roadmap
5. Three of MY assumptions to actively try to break in this call

Constraints:
- Open-ended questions only. No yes/no.
- No "would you" hypotheticals - use "tell me about the last time you…" instead.
- Surface any direct contradictions between this user's profile and our recurring-phrases file.
```

# Before / After

**Before:** A list of generic interview questions you'd ask any user.

**After:** A prep doc that knows the patterns from your last 10 calls and goes hunting for the contradiction this user might surface.

> *After the call, drop the transcript into* [7. Meetings](7%20Meetings%207d7bac8e1270497abc933604c0f4981a.md)*. Re-run 3. User research synthesis to fold the new signal into* [3. User Context](3%20User%20Context%20a5b5ede6dd184866b3361c801adcdfc3.md)*.*
>