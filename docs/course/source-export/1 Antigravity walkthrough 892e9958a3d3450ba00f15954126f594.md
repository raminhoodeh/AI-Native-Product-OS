# 1. Antigravity walkthrough

<aside>
🪐

**The default platform for this OS.** Antigravity is Google's AI workspace - a folder-aware editor with a built-in agent that can read your files, run commands, and call MCPs. Pick this unless you already live in Claude Code.

</aside>

# Why Antigravity (and not the other thing)

- Folder-aware out of the box. The agent sees `commands/`, `context/`, `outputs/` as first-class.
- Built-in MCP support - no separate config file to babysit.
- Free tier is generous enough to get the OS running before paying for anything.

# Install (≈ 10 minutes)

1. **Download** Antigravity from Google's site. Sign in with the Google account you want this OS associated with (work or personal - pick the one your real meeting transcripts live in).
2. **Open Antigravity.** It will ask for a workspace folder. Create a new folder on your machine called `your-project-os` (lowercase, hyphenated). Point Antigravity at it.
3. **Create the three sub-folders** inside it: `commands/`, `context/`, `outputs/`. These mirror this Notion workspace one-for-one.
4. **Pick your default model** in Settings → Model. Frontier model. Don't agonize - you can swap in 30 seconds later.

# First-run check

Open the agent panel. Type: `list the files in this workspace`. If it can see your three empty folders, the platform is alive. That's Decision 1 done.

# What to do next

- Move on to [2. Business Info drafter](2%20Business%20Info%20drafter%20c9356d6e1590462bbe9eb0c4c9c2fa49.md) and [1. Voice Guide drafter](1%20Voice%20Guide%20drafter%20dd3f2abb7f0b44e4826f9efaf20e8c35.md) to load the first two files.
- Then connect Notion MCP so this workspace becomes part of the agent's reach.

# When it breaks

- *Agent can't see files* → wrong folder selected. Re-pick the workspace folder in Settings.
- *Model timeouts* → switch to a different frontier model in Settings; the OS doesn't care which one.
- *Login loop* → kill the app, clear the auth token, sign in again. Five-minute fix, not a strategy decision.

> *Setup errors are not failure. Setup errors are the medium. Push through them once and the platform is alive forever.*
>