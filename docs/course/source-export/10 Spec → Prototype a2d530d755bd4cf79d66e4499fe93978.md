# 10. Spec → Prototype

<aside>
🛠️

**Workflow.** Turns a PRD into a clickable HTML prototype that respects your design tokens. One self-contained file. Open it in a browser. Share it.

</aside>

# Inputs

- The PRD output from **4. PRD draft** (or a PRD pasted directly)
- [6. Design System](6%20Design%20System%2002e5a4816d9e4b8db8150a3e71bf3731.md) - color tokens, typography, component patterns
- [3. User Context](3%20User%20Context%20a5b5ede6dd184866b3361c801adcdfc3.md) - for native-sounding sample copy
- Optional: live Figma MCP pipe (see [Setup & Runtimes](Setup%20&%20Runtimes%201e53c3ba0a954ea19f2fc5115f53e198.md))

# Output destination

- **Saves to:** `outputs/prototypes/`

# The prompt

```
Using:
- the PRD above (or pasted below)
- my design-system.md (color tokens, typography, component patterns, things-the-brand-never-does)
- the figma-mcp connection if available

Build a clickable HTML prototype of [feature] that I can share with [audience: a teammate / users / an investor].

Constraints:
- Single self-contained .html file. No build step. Open it in a browser.
- Use ONLY the color tokens, typography, and component patterns in design-system.md.
- Match the visual brand voice - if design-system.md bans rounded buttons, don't use them.
- Wire the primary user flow end-to-end. Empty states are real. Error states are real. Don't ship lorem ipsum.
- Add one realistic dataset. Use phrases from user-context.md so the copy sounds native.
- At the bottom of the file, add a comment block listing every assumption you made that the PRD didn't specify.
```

# Before / After

**Before:** A PRD nobody can react to until engineering builds it three sprints later.

**After:** A clickable thing teammates and users can poke at on Tuesday.

> *The "assumptions" comment block at the bottom is where the next round of PRD work hides. Read it.*
>