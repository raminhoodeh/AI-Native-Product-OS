# Design System

## Purpose

Capture product design principles, UX rules, terminology, interaction patterns, and visual constraints so AI-generated prototypes and specs match the product experience.

## When The AI Should Read This

Read this before:

- Spec-to-prototype work
- PRDs with UX behavior
- Design reviews
- Customer-facing copy
- Navigation or IA changes
- Component or UI state definitions

## Fields To Fill

### Design Principles

- Principle 1:
- Principle 2:
- Principle 3:

### Product Language

| Concept | Preferred Term | Avoid | Notes |
| --- | --- | --- | --- |
|  |  |  |  |

### UI Patterns

| Pattern | When To Use | Notes |
| --- | --- | --- |
| Button |  |  |
| Modal |  |  |
| Drawer |  |  |
| Table |  |  |
| Empty state |  |  |
| Error state |  |  |

### States To Specify

For every meaningful workflow, define:

- Default state
- Loading state
- Empty state
- Error state
- Success state
- Permission denied state
- Offline or degraded state

### Accessibility Rules

- Keyboard access:
- Screen reader expectations:
- Contrast:
- Motion:
- Error copy:

### Visual Tokens

- Colors:
- Typography:
- Spacing:
- Icons:
- Border radius:
- Density:

## Good Example

```text
Principle: Dense but calm. This is an operations product, so users need fast scanning more than decorative storytelling.
Preferred term: "Route plan", not "journey".
Pattern: Use inline validation for schedule conflicts; reserve modals for destructive confirmation.
State rule: Every AI suggestion must show accepted, edited, dismissed, and failed states.
```

## Bad Example

```text
Make it modern and clean.
```

This does not define reusable design rules.

## Maintenance Rhythm

Update when:

- A new component pattern is introduced.
- User confusion reveals unclear language.
- Accessibility rules change.
- Brand or visual standards change.
