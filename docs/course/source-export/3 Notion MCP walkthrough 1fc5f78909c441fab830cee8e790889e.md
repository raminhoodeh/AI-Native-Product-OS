# 3. Notion MCP walkthrough

<aside>
🔗

**The pipe between this workspace and your runtime.** Notion MCP gives the agent live read/write access to your Notion pages - which means the OS that lives here can be read, edited, and operated by the agent without copy-paste.

</aside>

# Why this is non-negotiable

This Notion workspace is the canonical OS - Commands, Context Library, Outputs. If the agent can't reach it, you're back to copying prompt text into a blank tab. Notion MCP closes that gap.

# Install in Antigravity (≈ 5 minutes)

1. Open Antigravity → Settings → MCP Servers (or hit `⌘K` and search "MCP").
2. Click *Add MCP Server* → search for **Notion**.
3. Click *Authorize*. You'll be redirected to Notion's OAuth flow.
4. Pick the workspace this OS lives in. **Grant access to the entire OS subtree** (the wrapper page and everything under it). Read + write.
5. Back in Antigravity, the MCP shows as *Connected*.

# Install in Claude Code (≈ 5 minutes)

1. Run `claude mcp add notion` (or follow Anthropic's current MCP install command).
2. Authorize via the OAuth link it prints.
3. Pick the workspace and grant subtree access.
4. Confirm with `claude mcp list` - Notion should show as *connected*.

# First-run check

In the agent, type: `using Notion MCP, read the page titled "Install the AI-Native Product OS" and summarize it`. If you get a real summary back, the pipe is live.

# What changes after this is connected

- The agent can read any Command verbatim and apply it without you copy-pasting.
- The agent can append new artifacts to the Outputs sub-folders directly.
- Voice Guide updates propagate immediately to every downstream Command.

# When it breaks

- *MCP shows "connected" but agent can't read pages* → the OAuth grant didn't include the subtree. Re-authorize and explicitly select the wrapper page.
- *"Page not found" on a page you can see* → it lives outside the granted subtree. Either move the page in or expand the grant.
- *Stale content* → most MCPs cache. Ask the agent to "reload" the page explicitly.

> *Without Notion MCP, the OS is a beautiful diagram. With it, the OS is operational.*
>