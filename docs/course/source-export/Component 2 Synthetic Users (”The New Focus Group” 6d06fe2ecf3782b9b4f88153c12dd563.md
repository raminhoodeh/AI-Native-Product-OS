# Component 2: Synthetic Users (”The New Focus Group”)

# **The Concept**

Legacy focus groups are slow, expensive, and limited by human fatigue. Synthetic Users allow for high-velocity testing by simulating diverse human behaviors at scale. This module uses AI agents configured with specific psychological profiles to interact with the product, uncovering edge cases and failure modes that humans might miss.

# **The Components ("The What")**

## **The Persona Library**

A JSON-based definition of different user archetypes (e.g., "The Novice," "The Power User," "The Adversarial Hacker").

## **The Simulation Sandbox**

An isolated environment where these agents can interact with the product without affecting live data.

## **The Goal Directives**

Specific missions given to the agents (e.g., "Try to buy a product without entering a shipping address" or "Try to make the chatbot use offensive language").

# **The Process (The Simulation Loop)**

This process is triggered whenever a major feature change occurs, acting as a stress test before human rollout.

## **Step 1: Persona Configuration**

The system instantiates a fleet of AI agents, each assigned a persona from the library. For example, Agent A might be assigned "The Angry Customer" with impatience set to high and tone set to aggressive, while Agent B is assigned "The Novice" with tech-literacy set to low and confusion set to high.

## **Step 2: Scenario Injection**

The agents are given a specific goal or scenario to execute within the product, such as navigating to the support page and requesting a refund for a non-refundable item.

## **Step 3: Interaction & Attack**

The agents interact with the product autonomously. This includes Adversarial Testing where some agents attempt prompt injection or social engineering to break the system's guardrails. It also includes Usability Testing where other agents attempt standard workflows, logging every point of friction or confusion.

## **Step 4: Sentiment & Friction Analysis**

The system records the transcripts of these interactions. It analyses the sentiment of the Synthetic User to determine if the agent got frustrated and flags conversation turns where the product failed to guide the user correctly.

## **Step 5: The Edge Case Report**

The module outputs a report highlighting critical failure modes, such as noting that "The Angry Customer persona was able to bypass the refund policy 30% of the time." This allows the PM to fix logic gaps before a real human ever encounters them.