# 2. Claude Code walkthrough

<aside>
🧑‍💻

**The alternative platform.** Claude Code is Anthropic's terminal-native agent. Pick this if you already live in the terminal, or if you want tighter control over which files the agent reads.

</aside>

# When to pick Claude Code over Antigravity

- You already work in the terminal and want the agent next to your shell.
- You want explicit, file-by-file control over what the agent sees.
- Your company is standardized on Anthropic for compliance reasons.

If none of those apply, use 1. Antigravity walkthrough instead. The OS runs identically on either.

# Install (≈ 10 minutes)

1. **Install** via `npm install -g @anthropic-ai/claude-code` (or follow Anthropic's current install command - check their docs).
2. **Authenticate** with `claude login`. You'll need an Anthropic API key with credits on it.
3. **Create the workspace folder**: `mkdir your-project-os && cd your-project-os` (lowercase, hyphenated).
4. **Create the three sub-folders**: `mkdir commands context outputs`. Mirror this Notion workspace one-for-one.
5. **Start the agent**: `claude` from inside the folder. The agent now has the folder as its working directory.

# First-run check

In the Claude Code session, type: `list the files in this workspace`. If it sees your three empty folders, the platform is alive. That's Decision 1 done.

# Config file

Claude Code reads `CLAUDE.md` at the workspace root if present. Drop a short one in there:

```
# This is my AI PM OS workspace.
# - commands/ holds prompt templates
# - context/ holds the files that ground every command
# - outputs/ holds the dated artifacts the commands produce
# Always read context/ before drafting anything in outputs/.
```

# When it breaks

- *API key not authorized* → `claude logout`, then `claude login` with a fresh key.
- *Agent ignores the folder shape* → confirm `CLAUDE.md` is at the workspace root, not nested.
- *Slow responses* → check Anthropic status page; the OS doesn't care, switch back to Antigravity for the day if needed.

> *The platform is rented. Your folder shape is owned. Either runtime works - don't conflate "my agent" with "my OS."*
>