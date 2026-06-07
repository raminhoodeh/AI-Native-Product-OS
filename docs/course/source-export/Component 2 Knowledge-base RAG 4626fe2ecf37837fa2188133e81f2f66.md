# Component 2: Knowledge-base / RAG

Instead of a "Background" folder full of PDFs, you will curate a **Knowledge Base** for Retrieval-Augmented Generation (RAG). This grounds the AI in your company’s proprietary "Truth," preventing hallucinations and ensuring it builds something that actually fits your business.

# **Step 1: The Audit (Gathering the Truth)**

Identify the data that currently lives in your head or scattered documents. You need to gather three types of "Truth":

1. **Proprietary Data -** Past performance reports, customer feedback logs, and analytics exports.
2. **Brand Truth -** The official Brand Guidelines (Hex codes, fonts, tone of voice examples).
3. **Technical Truth -** API documentation, database schemas, and existing codebases.

# **Step 2: The Curation (Cleaning the Data)**

AI models can be confused by "noise." You must curate this data into clean, machine-readable formats.

- *Bad Context -* A 50-page meeting transcript with pleasantries and off-topic jokes.
- *Good Context -* A summarised bulleted list of "Key Decisions" and "Feature Requirements" extracted from that meeting.

# **Step 3: The Architecture (Structuring for Retrieval)**

Organise these assets into a specific folder structure (e.g., `/context`) in your project directory so your AI tools can "see" them.

- `/context/brand_guidelines.md` (Colors, Copy rules)
- `/context/tech_stack_rules.md` (Linting rules, Architecture preferences)
- `/context/user_personas.json` (Structured data on who the users are)
- `/context/api_schemas/` (The rigid structure of your backend)

# **Step 4: Integration (The "Ref" Tag)**

When you are in the **Central Engine** (Vibe Coding), you do not just ask "Build a landing page." You reference your Knowledge Base:

- *"Build a landing page for the persona defined in `@user_personas.json`, using the color palette from `@brand_guidelines.md`."*