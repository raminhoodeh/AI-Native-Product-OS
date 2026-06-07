# 6. Design System

<aside>
🎨

**The visual language of the product, in text.**

Every AI coder and design tool you'll use can read markdown. None of them can read your designer's head. This file is what lets the machine make prototypes that look like *your* product, not like generic Tailwind.

</aside>

# How to fill this in

Three paths, in increasing fidelity:

1. **Brain-dump** - paste a description of your brand and a screenshot. Ask the model to draft the sections below.
2. **Code-base extraction** - if you have access to the actual code, ask Antigravity to read the design tokens and components and write this file for you.
3. **Figma MCP (Dev mode)** - the highest fidelity. Live pipe from Figma to your runtime. See [Setup & Runtimes](#).

---

# Brand voice in UI copy

*Tone of buttons, error messages, empty states. Distinct from the Voice Guide - that's how I write essays; this is how the product speaks.*

*[Your answer]*

# Color tokens

*Hex codes with semantic names. The model will use these by name in generated code.*

- `--color-primary`: *[hex]*
- `--color-background`: *[hex]*
- `--color-text`: *[hex]*
- `--color-accent`: *[hex]*
- `--color-error`: *[hex]*
- `--color-success`: *[hex]*

# Typography

*Font family, scale, weights.*

- **Headings:** *[font], [weight], scale […]*
- **Body:** *[font], [weight], [size]*
- **Code / mono:** *[font]*

# Spacing & shape

- **Base unit:** *[e.g. 8px]*
- **Border radius:** *[e.g. 12px on cards, 8px on buttons]*
- **Shadow style:** *[soft / sharp / none]*

# Component patterns

*The shapes that recur across the product. Cards, buttons, inputs - described by purpose, not pixels.*

- **Card:** *[…]*
- **Primary button:** *[…]*
- **Empty state:** *[…]*

# Things the brand never does

*The visual equivalent of "words I'd never use." Bans help the model more than rules.*

- *[…]*
- *[…]*

# Read by these Commands

- **Read by:** [10. Spec → Prototype](10%20Spec%20%E2%86%92%20Prototype%20a2d530d755bd4cf79d66e4499fe93978.md) - only the design tokens listed here are allowed in generated prototypes · [11. PRD review panel](11%20PRD%20review%20panel%20d1e3b14476b34d7b9dad4ca510113f3a.md) (Design perspective)
- **Live alternative:** [4. Figma MCP walkthrough](4%20Figma%20MCP%20walkthrough%20ef023f4d1e4643ae833ae657b6a7534e.md) - once connected, the runtime can read tokens straight from Figma instead of this file.

> *If you have Figma access, connecting the Figma MCP makes this file optional - the runtime reads design straight from the source. Keep this file as a fallback and as the description of the brand the Figma file can't capture.*
>