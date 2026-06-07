# 7. Strategy memo

<aside>
📋

**Workflow.** A one-page memo arguing for or against a specific bet, grounded in metrics, competition, and explicit no's. The doc you write before a strategy meeting so the meeting has something to react to.

</aside>

# Inputs

- [4. Strategy & Priorities](4%20Strategy%20&%20Priorities%204df0c900abc24cad878059514cd3cf59.md)
- [8. Metrics](8%20Metrics%20c999813d892f4ff6891088c92e94144a.md)
- [9. Competitive Landscape](9%20Competitive%20Landscape%20aa1fd3c0221145a2a82f1dfc6e76f6f8.md)
- [1. Voice Guide](1%20Voice%20Guide%2043663b1b95f84264aaafc564d250d440.md)

# Output destination

- **Saves to:** `outputs/strategy-memos/`

# The prompt

```
Using:
- my strategy-and-priorities.md (this quarter's bets, North Star, explicit no's)
- my metrics.md (current numbers, trend)
- my competitive-landscape.md (the wedge)
- my voice-guide.md

Draft a one-page strategy memo arguing for or against: [the bet / decision / direction].

Sections:
1. The claim (one sentence)
2. Why now (3 bullets, grounded in metrics or competitive moves)
3. What this trades against (reference an explicit no or an existing bet)
4. What we'd need to see in 90 days to know we were right
5. The one risk that scares me

Constraints:
- No bullets in section 1 or 5.
- No "synergy", "leverage", "strategic". The voice-guide bans apply here.
- Every claim about numbers cites a specific metric from metrics.md.
```

# Before / After

**Before:** A memo that argues by adjective. "We should do this because it's strategic."

**After:** A memo that argues by trade-off. The "what this trades against" section is where the strategy actually shows up.

> *If section 5 is hard to write, the bet probably isn't a real bet - it's a consensus opinion.*
>