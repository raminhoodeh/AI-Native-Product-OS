# Component 2: AI Visibility / SEO

The goal here is to achieve "Machine-First Discovery." You are moving from a human-centric state (ranking for keywords on Google) to an agent-centric state (ranking for semantic relevance on ChatGPT and Perplexity).

This module relies on three key operational capabilities: **Semantic Structuring**, **Citation Management**, and **Share of Voice Monitoring**.

Note - I have compiled a list of “AI SEO” services that I found online that might be helpful: 

[[https://docs.google.com/spreadsheets/d/12yq0Xh5VXRa3F9U0h0OF-v1Jw98PlnQwXshjSQlIiUM/edit?usp=sharing](https://docs.google.com/spreadsheets/d/12yq0Xh5VXRa3F9U0h0OF-v1Jw98PlnQwXshjSQlIiUM/edit?usp=sharing)](https://docs.google.com/spreadsheets/d/12yq0Xh5VXRa3F9U0h0OF-v1Jw98PlnQwXshjSQlIiUM/preview?usp=sharing)

# **Phase 1: Instrumentation (The Setup)**

Before you can rank in an LLM, you must speak its language. You cannot optimise for machines using standard HTML marketing copy; you need RAG-ready documentation.

## **Step 1 - Structure for RAG Readiness**

Work with your content team to ensure public documentation is formatted for Retrieval-Augmented Generation (RAG). A "RAG-ready" document is a machine-readable source of truth. It must capture the three-step data hierarchy:

1. **Definition -** Clear, unambiguous statements of what the product is (e.g., "[Product] is a dedicated vector database for AI agents.").
2. **Capability -** Distinct lists of what the product does (e.g., `supports_hybrid_search`, `integrates_with_langchain`).
3. **Differentiation -** Comparative logic statements (e.g., "Unlike [Competitor], [Product] offers native embedding generation.").

## **Step 2 - Audit High-Authority Nodes**

Identify the "Authority Nodes" where major LLMs weigh their training data. Your presence here determines your visibility.

- **Community Nodes -** Is your product discussed on Reddit (r/LocalLLaMA, r/SaaS) or Hacker News?
- **Technical Nodes -** Is your documentation hosted on GitHub or distinctly structured API docs?
- **Review Nodes -** Do you have verified listings on G2 or Capterra with recent semantic reviews?

# **Phase 2: The Optimisation Loop (The Workflow)**

Instead of "publishing blog posts," your new weekly ritual is **Citation Engineering**. This is how you insert your product into the machine's reasoning path.

## **Step 1 - The Citation Audit (Identify Gaps)**

Query the major search-enabled LLMs (Perplexity, Bing Chat, Gemini) to identify where you are missing.

- *Query by…* **"Best Tool"** (Ask "What are the best tools for [Problem X]?").
- *Query by…* **"Comparison"** (Ask "Compare [Your Product] vs [Competitor]").
- *Query by…* **"Implementation"** (Ask "How do I solve [Problem X]?").

## **Step 2 - Semantic Injection (Planting the Answer)**

If you are missing from the results, you must inject the answer into an Authority Node.

- *Identify the Missing Node -* Which source did the LLM cite for your competitor? (e.g., a specific Reddit thread).
- *Example…*
    - *Observation -* Perplexity cited a Reddit thread titled "Best database for agents" but ignored your product.
    - *Action -* Engage in that thread with a technical, high-context explanation of how your product solves the specific engineering challenge discussed.
    - *Result -* The LLM re-indexes the thread and includes your product in the next "Best Tool" summary.

## **Step 3 - Diagnosis (Categorise the Visibility Failure)**

Label the missing result with one of the following root causes to inform your fix:

**Citation Failure -** The product was not mentioned because it does not exist on the sources the LLM trusts (Needs G2/Reddit presence).

**Context Failure -** The product was mentioned but described incorrectly (Needs clearer public documentation/RAG structuring).

**Sentiment Failure -** The product was mentioned but dismissed due to negative sentiment (Needs community engagement/product fix).

# **Phase 3: The Verification Loop (The Feedback)**

Once you have planted the citations, you do not wait for monthly traffic reports. You verify the "Reasoning Shift" using **LLM Brand Monitoring**.

## **Step 1: The Share of Voice Query**

Run a standardised set of prompts against the models weekly.

- *The Test -* Ask the model to generate a solution for a specific user persona.
    - *Prompt -* "Act as a CTO. I need to build a scalable RAG pipeline. Recommend a stack."

## **Step 2: Ranking Analysis**

Verify if your product appears in the "Consideration Set."

- *Top Tier -* Mentioned in the first paragraph as a primary recommendation.
- *Mid Tier -* Listed in a bulleted list of alternatives.
- *Invisible -* Not mentioned at all.

# **Phase 4: Alerting Rules (The Safety Net)**

You cannot manually query every model every day. You must set up **Automated Brand Alerts** to notify you when the machine narrative shifts.

## **Rule 1 - The "Hallucinated Feature" Alert**

- *Trigger -* If an LLM begins claiming your product has a feature it does not have, or lacks a feature it actually possesses.
- *Meaning -* Your public documentation is ambiguous.
- *Action -* Immediate update of the "Definition" layer in your public docs (Phase 1).

## **Rule 2 - The "Sentiment Dip" Alert**

- *Trigger -* If the sentiment analysis of your "Authority Nodes" (e.g., Reddit mentions) drops below a threshold.
- *Meaning -* The training data is becoming poisoned with negative user experiences.
- *Action -* Flag for immediate intervention by the Product or Support team.

## **Rule 3 - The "Competitor Displacement" Alert**

- *Trigger -* If a key competitor replaces you in the "Top Tier" recommendation slot for your core use case.
- *Meaning -* A competitor has successfully engineered a higher semantic relevance.
- *Action -* Trigger a "Citation Sprint" to re-establish authority on key nodes.