# 6. Stakeholder email

<aside>
📧

**Workflow.** Drafts short comms in your voice, calibrated to the recipient. PRD updates, decision asks, status notes - anything that lives in someone's inbox.

</aside>

# Inputs

- [1. Voice Guide](1%20Voice%20Guide%2043663b1b95f84264aaafc564d250d440.md)
- [5. Templates & Workflows](5%20Templates%20&%20Workflows%20d0bc5068d5cc47d1b6fde60141a1aa6d.md) - your email shape
- The thing the email is about (PRD, decision, update, ask) - pasted in

# Output destination

- **Saves to:** `outputs/stakeholder-emails/`

# The prompt

```
Using my voice-guide.md and my email shape from templates-and-workflows.md:

Write a [length: short / medium] email to [recipient - name + role + relationship to me].

Context: [paste the thing - PRD, decision, update, ask].

Goal of the email: [what I want them to do or know].

Constraints:
- Open with one sentence. No preamble.
- 2-3 sentence context max.
- The ask or update lives in its own paragraph or a short bulleted list.
- Sign off in one line.
- Match the voice in voice-guide.md exactly. No "leverage." No "circle back." No "wanted to flag."

Output only the email body. I'll write the subject line.
```

# Before / After

**Before:** "I hope this email finds you well…" then four paragraphs of preamble before the ask.

**After:** A six-line email that lands in one beat. Sounds like you. Recipients reply faster.

> *If you find yourself rewriting the output to match a recipient's specific quirks, those quirks belong in the email shape in* [5. Templates & Workflows](5%20Templates%20&%20Workflows%20d0bc5068d5cc47d1b6fde60141a1aa6d.md)*.*
>