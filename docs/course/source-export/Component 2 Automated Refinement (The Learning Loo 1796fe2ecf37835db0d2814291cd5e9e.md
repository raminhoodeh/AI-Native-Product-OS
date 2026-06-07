# Component 2: Automated Refinement (The Learning Loop)

The goal here is to achieve "Self-Correction." You are moving from a manual debugging state (console logs and Stack Overflow) to an automated repair state (error injection and context feeding). This module relies on three key operational capabilities: **Self-Correction Loops**, **Regression Testing**, and **Feedback Integration**.

# **Phase 1: The Error Intake (The Trigger)**

Errors are not failures; they are prompts for the next iteration.

## **Step 1 - Capture the Signal**

Identify where the Vibe Coding failed.

- **Runtime Errors -** The app crashed (e.g., "Undefined is not a function").
- **Logic Errors -** The app works, but does the wrong thing (e.g., The math is wrong).
- **Vibe Errors -** The app works, but looks ugly or sounds robotic.

## **Step 2 - Contextual Injection**

Do not just paste the error code. Paste the error *plus* the relevant context.

- *Action -* "Here is the error from the console. Fix it, but remember the constraint in the System Prompt: 'Never use hardcoded API keys'."

# **Phase 2: The Auto-Fix Loop (The Action)**

Allow the AI to reason through its own mistake.

## **Step 1 - The Reasoning Trace**

Ask the AI to explain *why* it failed before it fixes it.

- *Prompt -* "Analyze why this error occurred. Was it a hallucination or a logic gap?"
- *Value -* This updates the context window, preventing the AI from making the same mistake in the next loop.

## **Step 2 - The Patch**

The AI generates the fix.

- *The Test -* Apply the fix and auto-run the specific test case that failed.

# **Phase 3: The Knowledge Update (Closing the Loop)**

If the error was significant, you must update the **Context Module** to prevent it forever.

## **Step 1 - Update the "Truth"**

If the AI used a deprecated library, update the `tech_stack_rules.md` in Module A.

- *Action -* "Add a rule to the Knowledge Base: 'Never use Library X, always use Library Y'."

## **Step 2 - Update the "Judge"**

If the error was a subtle logic flaw that the AI Evals missed, add it to the **Golden Dataset** in Module B.

- *Action -* "Create a new test case for this pricing logic error and add it to the Governance suite."