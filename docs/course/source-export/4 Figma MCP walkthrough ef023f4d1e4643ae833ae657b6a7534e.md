# 4. Figma MCP walkthrough

<aside>
🎨

**Optional but high-leverage.** Figma MCP gives the agent read access to your design system - components, tokens, frames. Worth installing the moment you start using [10. Spec → Prototype](10%20Spec%20%E2%86%92%20Prototype%20a2d530d755bd4cf79d66e4499fe93978.md) seriously.

</aside>

# When you need this

- You're running [10. Spec → Prototype](10%20Spec%20%E2%86%92%20Prototype%20a2d530d755bd4cf79d66e4499fe93978.md) and want prototypes that match real components, not generic Tailwind defaults.
- Your `design-system.md` file is getting out of sync with the actual Figma library and you want the agent to read tokens directly.
- A designer hands you a frame and you want the agent to spec it, not eyeball it.

If none of those apply yet, skip this walkthrough and come back when you do.

# Install in Antigravity (≈ 5 minutes)

1. Open Antigravity → Settings → MCP Servers.
2. Click *Add MCP Server* → search for **Figma**.
3. Authorize via Figma's OAuth flow. Grant access to the team or file scope you actually need (don't grant org-wide unless you have to).
4. Confirm *Connected*.

# Install in Claude Code (≈ 5 minutes)

1. Run `claude mcp add figma`.
2. Authorize via the OAuth link.
3. Confirm with `claude mcp list`.

# First-run check

In the agent, type: `using Figma MCP, read the file <paste-figma-url> and list the top-level frames`. If you get a real frame list, the pipe is live.

# How to actually use it with the OS

- Before running [10. Spec → Prototype](10%20Spec%20%E2%86%92%20Prototype%20a2d530d755bd4cf79d66e4499fe93978.md), ask the agent: *read the Figma file at <url> and list the design tokens, then update `context/design-system.md` to match.* This keeps the design-system Context file fresh.
- During Spec → Prototype, the agent can pull component shapes directly instead of guessing.

# When it breaks

- *MCP connects but returns empty frames* → permission scope too narrow. Re-authorize with broader file access.
- *Tokens look wrong* → the Figma library you authorized isn't the production one. Check the team URL.
- *Slow* → Figma MCP is heavier than Notion's. Don't use it for every Command - only for design-driven ones.

> *Design lives in Figma. The OS lives in Notion. Figma MCP is the bridge - install it the day you start shipping prototypes, not before.*
>