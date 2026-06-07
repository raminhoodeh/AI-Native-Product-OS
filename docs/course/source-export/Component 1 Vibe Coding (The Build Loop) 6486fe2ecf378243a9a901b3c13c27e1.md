# Component 1: Vibe Coding (The Build Loop)

The goal here is to achieve "Direct Execution." You are moving from a mediation state (writing specs for others to build) to a creation state (building the software yourself through natural language). This module relies on three key operational capabilities: **Intent Specification**, **Agentic Code Generation**, and **Outcome Verification**.

# **Phase 1: Instrumentation (The Setup)**

Before you can Vibe Code, you must connect your environment to the **Context Module**. You cannot build effectively if the AI doesn't know who you are or what you are building.

## **Step 1 - Load the Constitution**

In your AI IDE (e.g., Cursor, Windsurf), you must initialize the session with the assets created in **Module A**.

1. **System Prompt Injection -** Paste the "System Prompt" from Module A into the "Rules for AI" or ".cursorrules" file. This ensures the code generated adheres to your tech stack and security constraints.
2. **Context Mounting -** Mount the `Knowledge Base` folder so the AI has read-access to your Brand Guidelines and API Schemas.

## **Step 2 - Define the "Vibe"**

"Vibe" is not just aesthetic; it is the behavioral signature of the product.

- **Visual Vibe -** "Use the 'Playful' color palette from the Knowledge Base. Use large, rounded borders."
- **Interaction Vibe -** "The UI should feel snappy. Use optimistic UI updates. No loading spinners unless absolutely necessary."

# **Phase 2: The Generation Loop (The Workflow)**

Instead of "Writing Jira Tickets," your new workflow is **Prompt-Driven Development**.

## **Step 1 - The Intent Prompt**

Write a prompt that focuses on the *Outcome*, not the *Implementation*.

- *Bad Prompt -* "Create a `div` with class `container` and add a button." (Too specific, micromanaging).
- *Good Prompt -* "Build a pricing page based on the 'Enterprise' persona in the Knowledge Base. Use a toggle for monthly/yearly billing. The goal is to drive upgrades."

## **Step 2 - The Generation**

Let the AI Agent generate the file structure, the component code, and the logic.

- *Observation -* Watch the "Diff" (the code changes) being applied in real-time.
- *The Shift -* You are now a Reviewer, not a Typist.

## **Step 3 - Visual Verification**

Do not read the code line-by-line yet. Look at the running application (Localhost).

- *The Check -* Does it *feel* right? Does it solve the user problem defined in the prompt?
- *Action -* If yes, commit. If no, proceed to Sub-Module 2 (Refinement).

# **Phase 3: The Verification Loop (Governance Check)**

Before you consider the "Build" complete, you must run a quick check against **Module B (Governance)**.

## **Step 1 - Synthetic Stress Test**

Ask the AI to generate a synthetic user scenario to test the new feature immediately.

- *Prompt -* "Act as the 'Confused Novice' persona. Try to use this new pricing toggle. Report any friction."
- *Result -* The AI might report: "The toggle is too small on mobile."

## **Step 2 - The Fix**

Feed this feedback immediately into the next prompt.