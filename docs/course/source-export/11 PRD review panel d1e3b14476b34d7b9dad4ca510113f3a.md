# 11. PRD review panel

<aside>
👥

**Decisions.** Six critical perspectives plus a Ralph Wiggum devil's-advocate pass - before a single human reviewer sees the doc.

</aside>

# Inputs

- The PRD output from **4. PRD draft** (or a PRD pasted directly)
- [4. Strategy & Priorities](4%20Strategy%20&%20Priorities%204df0c900abc24cad878059514cd3cf59.md) - the Executive perspective grounds here
- [11. Decision Log](11%20Decision%20Log%200ca682bd01ec459782dc16652ddcb7c9.md) - to avoid relitigating settled questions

# Output destination

- **Saves to:** `outputs/review-panels/`

# The prompt

```
Take the PRD above and review it from six distinct perspectives. For each, give:
- The strongest concern this role would raise
- One concrete change they'd request
- A single line from the PRD that would make them nervous

Roles:
1. Engineering (feasibility, edge cases, scope)
2. Design (UX coherence, flow, visual weight)
3. Executive (strategic fit, opportunity cost)
4. Legal / Trust & Safety (risk, policy, misuse)
5. User (does this actually match what they said they wanted?)
6. Skeptic (what's the strongest case that this feature shouldn't exist?)

Bonus - "Ralph Wiggum" pass: hunt for logical gaps, contradictions, and claims I haven't backed. Aggressive devil's advocate energy.
```

# Before / After

**Before:** You ship the PRD to a human reviewer who finds the same five problems every other reviewer would have found.

**After:** Six free reviewers caught it first. The human reviewer surfaces the things only a human can.

> *The Skeptic and Ralph Wiggum passes are the most valuable. Run them even when the rest feel like overkill.*
>