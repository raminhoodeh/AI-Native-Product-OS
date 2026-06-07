# Master Cheatsheet - The Full Course

<aside>
🎯

**The one-line takeaway**

Your role isn't dying - the operating system underneath it is. Install the Stack (Model · Context · Orchestration · Governance · Human), run it through the Loop (Talk → Decide → Build → Observe → Iterate), and your career stops being fragile to every model drop and starts compounding with it.

</aside>

# The Whole Course in One Picture

**Old OS → New OS**

> **Idea → Design → Concept → Alpha/Beta → Live**
A pipeline. Linear. Months long. Documentation-heavy.
> 

> **Talk → Decide → Build → Observe → Iterate**
A loop. Circular. Hours long. Prototype-heavy.
> 
- **Talk** - to the problem, the user, the model (via data MCPs in plain English).
- **Decide** - with the info you have; waiting makes it stale.
- **Build** - don't draw it, build it. Building is cheaper than drawing now.
- **Observe** - instrument from day one; evals over checklists.
- **Iterate** - "Live" isn't a finish line. It's where learning is most expensive if you stop moving.

---

# The Stack - Your Permanent Cabinet

Five shelves. Every new model, paper, framework, or panic thread slots into one of these forever.

<aside>
⛽

**Model** - the raw intelligence. GPT, Claude, Gemini. The fuel. *(Lesson 2)*

</aside>

<aside>
🧠

**Context** - everything the AI needs to act like a teammate, not a confused intern. Your company, product, users, style, taste. *(Lesson 3)*

</aside>

<aside>
🎛️

**Orchestration** - directing a fleet of tools, agents, and automations. Work at scale, not one prompt at a time. *(Lesson 4)*

</aside>

<aside>
🛡️

**Governance** - evals, guardrails, observability, fallbacks, audit trails. The line between a demo and a product. *(Lesson 5)*

</aside>

<aside>
🧍

**Human** - you. Strategic vision, user empathy, product taste, communication, judgment. *(Lesson 6)*

</aside>

> Information stops being existential and starts being additive. You stop flinching. You start placing.
> 

---

# The One Property + Four Consequences

<aside>
🎲

**LLMs are probabilistic, not deterministic.**

Same input → different output. You're rolling a weighted set of dice. Not a bug - the engine. That single property pulls the thread on every layer above it.

</aside>

| **Consequence** | **What it forces** | **Layer** |
| --- | --- | --- |
| 1. Output varies | Feed the model your world → narrow the dice roll | Context *(L3)* |
| 2. Execution got cheap | Chain many calls with tools and loops | Orchestration *(L4)* |
| 3. You can't pass-fail a dice roll | Specify distributions. Ship like a drug trial, not a QA checklist | Governance *(L5)* |
| 4. Anyone can generate; few can judge | Taste, judgment, strategic vision, empathy | Human *(L6)* |

> **Context** narrows the dice. **Orchestration** multiplies the dice. **Governance** measures the dice. **Human** decides whether the roll was any good.
> 

---

# Old World → New World

| **Old World valued** | **New World values** |
| --- | --- |
| Alignment | Decision velocity |
| Documentation (the PRD) | Prototypes you can click |
| Checklists & stage-gates | Evals (continuous signal) |
| Coordination / RACI | Orchestration of AI teammates |
| Single source of truth | A living system |
| Consensus | Taste |
| Risk management | Intelligence management |

> The old values aren't wrong. The new world builds **upstairs** from them.
> 

---

# Layer 1 - Model *(Lesson 2)*

- **An LLM is a pattern-prediction machine** trained to guess the next token. Not a database. Not a search engine. Not a person.
- **Everything on this layer is a commodity.** Someone else built it. Your job is to *use* it.
- **The news is loudest about this layer, and your career depends on it the least.**

## Pro posture - light bulbs, not relationships

1. **Pick a default, stop agonizing.** Claude, GPT, or Gemini. Fluency with one > theoretical knowledge of all.
2. **Keep 1-2 in your back pocket** for specific jobs (long docs, reasoning, writing, local/private).
3. **Don't trust the leaderboard. Trust your evals.**
4. **Watch cost & latency as seriously as capability.**
5. **Stay one model back, on purpose,** for production stability.

## Jensen's lesson

He's not running a *Claude rollout.* He's running an **agent rollout.** The model is fuel - swap it when a better one shows up. The Stack is intact.

---

# Layer 2 - Context *(Lesson 3)*

- **Frontier model + empty shelf = slop.** The model performs to spec; the shelf above it was empty.
- **This is the first private floor of the Stack.** Everyone rents the same models. Only you can write your Identity, Product, User, Strategy, Templates, Design System.
- **Every fancy term** - embeddings, vector databases, retrieval, RAG - is just *how* context files get fetched. You don't need the plumbing. You need the files.

## The six files on the shelf

| **File** | **What it holds** |
| --- | --- |
| Identity & Voice | How you write. Words you use. Words you ban. |
| Product & Company Context | What you're building. Who for. What you've said no to. |
| User Context | Real quotes from real interviews. The sentence that changed your roadmap. |
| Strategy & Priorities | What matters this quarter. The bets. The explicit no's. |
| Templates & Workflows | Your PRD format, rollout plan, eval template - not the internet's. |
| Design System | Text-based design language - tokens, rules, brand. |

## Install in three phases

1. **Platform alive** - Antigravity (default) or Claude Code. New workspace.
2. **Context loaded** - drop the PM OS folder in; fill `business-info-template.md`, `voice-guide.md`, `strategy/`, `meetings/`, `metrics/`, `user-research/`.
3. **Tools connected** - MCPs (Model Context Protocol) to Notion, Figma, your warehouse.

> Setup errors are not failure. They are the medium. The only real flaw is waiting to feel ready.
> 

---

# Layer 3 - Orchestration *(Lesson 4)*

- **Probabilistic systems need loops, not straight lines.** One dice-roll is noise. A thousand chained dice-rolls is a product.
- Three limbs: **MCPs, workflow wiring, agents** (agents deferred to L5 - need governance underneath).
- **The loop is as much a filter as a builder.** It tells you when to *stop.* The old process almost never did.

## The five verbs - one Sunday morning end-to-end

| **Verb** | **Move** | **Artifact** |
| --- | --- | --- |
| **Talk** | Plain-English query to your warehouse via a data MCP. | A finding - numbers, phrases, cohort cut. |
| **Decide** | Paste findings into the PRD chat. Surgical revision only. | A tighter PRD. |
| **Build** | PRD + Figma + Identity file → working prototype in ~90 seconds. | A clickable component on [localhost](http://localhost). |
| **Observe** | Seed 3 good + 3 bad examples, generate 50 cases, run them. | A pass/fail file with one-line failure reasons. |
| **Iterate** | Feed failures + language findings back into Context files. | Richer `user.md` and `templates.md`. |

## Two failure modes to catch in yourself

- **Manual mode** - adopts the OS but types every prompt by hand. Got a Ferrari, pushes it down the road.
- **Over-orchestrated mode** - running seven agents, hasn't opened the actual app in three weeks. Lost contact with the product.

---

# Layer 4 - Governance *(Lesson 5)*

- **Loops without guardrails become liabilities at scale.** L4's eval proves the feature *works.* L5's governance proves it's *safe to point at real users.*
- **Governance runs *alongside* the Loop** - ~50ms inline, async on deploy. The Loop keeps its speed.
- **You cannot retrofit this after an incident.** Bad outputs deposit into your Context Layer on every loop close.

## Three categories of failure

| **Category** | **What's broken** | **Instrument** |
| --- | --- | --- |
| Content | Bad output - hallucination, offensive text, broken layout. | Evals + output classifier. |
| Behavioral | Bad input/intent - misuse, injection, scope creep. | Input classifier + refusal layer. |
| Economic | Cost runaway, infinite loops, rate-limit blowouts. | Rate limits + cost cap + observability. |

## The five instruments

<aside>
1️⃣

**Evals at scale** - functional + safety cases. Run on every deploy and every model swap. A failure blocks the deploy.

</aside>

<aside>
2️⃣

**Guardrails** - input classifier, output classifier, per-user rate limits + daily cost cap, refusal layer.

</aside>

<aside>
3️⃣

**Observability** - trace every call (input, output, model, latency, cost, guardrail hits). A dashboard you actually look at.

</aside>

<aside>
4️⃣

**Fallbacks** - timeout → safe default; guardrail trip → logged refusal; cap hit → graceful degradation; outage → backup model.

</aside>

<aside>
5️⃣

**Audit trail** - per-user, searchable. 90 days hot, 1 year cold, hard-delete after.

</aside>

## Minimum kit

| **Stage** | **Kit** |
| --- | --- |
| Staging / friends / internal demo | Evals + Guardrails. |
| Production / real users / brand you care about | All five. |

## The Air Canada reminder

Jake Moffatt, 2022. Chatbot fabricated a retroactive bereavement discount. 2024 tribunal ruled Air Canada liable. Bill: $650. The point isn't the money - it's that a multibillion-dollar company with a legal team **shipped without the Governance Layer.**

---

# Layer 5 - Human *(Lesson 6)*

- **The only layer that does not upgrade itself.** The only one the other four exist to serve.
- **The empty calendar is the proof, not the threat.** The Stack absorbed the old job shape. The hours are *available,* not empty.
- **Retire one phrase:** *task administrator.* **Replace with:** *outcome orchestrator.* Point the Stack at an outcome. Hold the outcome.

## The five durable skills

| **Skill** | **The move** | **Anchor** |
| --- | --- | --- |
| Strategic Vision | Choose the mountain, not the navigation. | Jensen's agent rollout - not a Claude rollout. |
| User Empathy | Feel what the user *meant,* not just what they said. | Bob Moesta's JTBD - Snickers competes with Red Bull. |
| Product Taste | Know which passing variant has *soul.* | Butterfield: minimise *thinking,* not clicks. |
| Communication | Make eight people believe the click. | 22-minute meeting with a prototype > 90-minute deck. |
| Judgment | Decide with incomplete info - and live with it. | Shreyas: unclear strategy in an execution costume. |

> Brian Chesky: *"Delegation without comprehension is abdication."*
> 

## Two kinds of AI PM - pick by the workday, not the title

|  | **Builder PM** | **Experience PM** |
| --- | --- | --- |
| Product | The model itself. | Features, surfaces, workflows, trust. |
| Tuesday | 400 outputs from last night's training run. | Three UI variants, a beta-user quote, a demo. |
| Portfolio | Training runs, eval suites, behaviour reports. | Clickable surfaces, user stories, trust guardrails. |

## The crab strategy

<aside>
🦀

Move **sideways into AI-in-your-domain,** not up into a frontier lab. Fintech → AI-in-fintech. Healthcare → AI-in-healthcare. **Domain is the moat. AI is the multiplier.**

</aside>

## Portfolio > Resume - three pillars

Resume + Portfolio + GitHub. Day-job proves you can operate. Side projects prove you can *ship.* The six-section write-up: **Problem · Architecture · Why this approach · Tradeoffs · Demo · What you'd improve.**

## The five-beat interview answer

**Wrong answer → Layer diagnosis → Lived specific → Rule → Receipts.**

Five interview categories: AI Product Sense · AI Product Execution · AI Technical (incl. vibe-coding) · **Behavioural (~35% - do not skip)** · Presentation.

## The One-Hour Rule (Marily Nika)

One non-negotiable hour a week. One new thing per hour. **52 hours a year of frontier exposure.** Fuel source: your AI Tools Database.

---

# The Six Rules - Full Spine

1. **Rule #1** *(L1)* - **Build something small this week.** Small reps beat big plans.
2. **Rule #2** *(L2)* - **Never confuse a Model Layer update with a Stack change.** The fuel swaps; the engine doesn't.
3. **Rule #3** *(L3)* - **The model is rented. Your context is owned.** Invest your hours into the layer that compounds.
4. **Rule #4** *(L4)* - **You are not the builder. You are the conductor.** Hands off the strings; attention up a level.
5. **Rule #5** *(L5)* - **Ship what you can measure. Hold what you cannot.** Ownership → discipline.
6. **Rule #6** *(L6)* - **You are the Context Layer.** Plainly / meta / ownership / discipline.

<aside>
✍️

**Rule #7 is yours.** The one rule not written down in this course - because it is not mine to write. It is the rule *you* extract from the next twelve months of actually doing this.

</aside>

---

# Anti-Fragility - Why the Stack Compounds

| **Property** | **Behavior under stress** |
| --- | --- |
| Fragile | Breaks. |
| Resilient | Survives. |
| **Anti-fragile** *(Taleb)* | **Gets better.** |
- Every model release → fuel, not earthquake.
- Every new governance tool → sharper instrumentation.
- A toolkit ages in six months. **An architecture compounds for ten years.**

---

# Master Jargon Index - Every Shelf

| **Term** | **Layer** | **One-liner** |
| --- | --- | --- |
| Token | Model | Chunk of text the model reads, predicts, and bills on. |
| Parameters | Model | Dials inside the model tuned during training. |
| Transformer | Model | The 2017 architecture underneath every modern LLM. |
| Context window | Model | How much text the model can see at once. |
| Embeddings | Model | Meaning represented as numbers in a math space. |
| Temperature | Model | Dial for how creative/random predictions are. |
| Chain-of-thought | Model | Making the model narrate reasoning before answering. |
| Multimodal | Model | Ingests text, images, audio, video. |
| Mixture of experts | Model | Committee of specialists + a router. |
| Distillation / Quantization | Model | Two ways of making a big model smaller and cheaper. |
| Fine-tuning | Model/Context | Extra training on your data to shift behavior. |
| PM OS | Context | A structured folder + commands that organises your context. |
| MCP | Context/Orchestration | Model Context Protocol - the live pipe from other apps. |
| Slash command | Context | A pre-written workflow that reaches for the right context. |
| Sub-agent panel | Context/Governance | Multiple AI perspectives reviewing one artifact. |
| The Loop | Orchestration | Talk → Decide → Build → Observe → Iterate. |
| Data MCP | Orchestration | Live pipe from your warehouse into the AI chat. |
| Surgical revision | Orchestration | OS-driven edit that only changes what new data forces. |
| Seed examples | Orchestration | 3 good + 3 bad outputs pasted inline to anchor evals. |
| Eval case / set | Orchestration/Governance | Test input + expected behaviour, committed and rerunnable. |
| Exposure surface | Governance | Where probabilistic material meets real users. |
| Input / Output classifier | Governance | Inline guardrails before the model runs / before the user sees output. |
| Refusal layer | Governance | System prompt section listing what the feature is *not* for. |
| Rate limit / cost cap | Governance | Per-user ceilings + daily spend ceiling. |
| Trace | Governance | Per-call record: input, output, model, latency, cost, hits. |
| Graceful degradation | Governance | Feature keeps a useful subset running when something fails. |
| Audit trail | Governance | Searchable per-user logs with defined retention. |
| Safety case | Governance | Eval targeting offensive input, injection, or scope creep. |
| Outcome orchestrator | Human | The 2027 job shape. Replaces *task administrator.* |
| Builder PM / Experience PM | Human | Close to the metal vs. close to the user. |
| Crab strategy | Human | Sideways into AI-in-your-domain. *(Marily Nika)* |
| One-Hour Rule | Human | One non-negotiable hour a week trying one new thing. |
| Anti-fragile | Human | Taleb's word for a system that *gets better* under stress. |

---

# The Stack - Final State

| **Layer** | **Status** | **Installed in** |
| --- | --- | --- |
| Model | Rented. Treated like an engine you swap. | Lesson 2 |
| Context | Loaded. Six files. Yours. | Lesson 3 |
| Orchestration | Running. Five verbs. One Sunday morning. | Lesson 4 |
| Governance | Wired. Five instruments. Production-safe. | Lesson 5 |
| **Human** | **Activated.** | **Lesson 6** |

---

# Quick-Recall Flashcards - All Six Lessons

- **Old OS?** Idea → Design → Concept → Alpha/Beta → Live.
- **New OS?** Talk → Decide → Build → Observe → Iterate.
- **The Stack?** Model · Context · Orchestration · Governance · Human.
- **Why LLMs are different?** Probabilistic, not deterministic.
- **Four consequences?** Narrow / multiply / measure / judge the dice.
- **PRD becomes?** The eval.
- **Scarce resource now?** Taste.
- **Old world's north star?** Risk management. **New world's?** Intelligence management.
- **Model loyalty?** None. Light bulbs, not relationships.
- **Three things pros balance?** Capability, cost, latency.
- **Six context files?** Identity & Voice, Product & Company, User, Strategy, Templates, Design System.
- **Default platform?** Antigravity. Alternative: Claude Code.
- **What's an MCP?** Model Context Protocol - live pipe from other apps into your AI environment.
- **Three install phases?** Platform alive → Context loaded → Tools connected.
- **Three limbs of orchestration?** MCPs, workflow wiring, agents.
- **The loop's deeper outcome?** Not shipping faster - knowing when to *stop.*
- **Three categories of failure?** Content, Behavioral, Economic.
- **Five Governance instruments?** Evals, Guardrails, Observability, Fallbacks, Audit Trail.
- **Four guardrails?** Input classifier, output classifier, rate limits + cost cap, refusal layer.
- **L4 eval vs L5 eval?** L4 proves it *works.* L5 proves it's *safe.*
- **Air Canada's bill?** $650 - but a multibillion-dollar company shipped without Governance.
- **Five durable human skills?** Vision, Empathy, Taste, Communication, Judgment.
- **Old phrase retired?** *Task administrator.* **New?** *Outcome orchestrator.*
- **Two kinds of AI PM?** Builder (close to the metal) vs Experience (close to the user).
- **Crab strategy?** Sideways into AI-in-your-domain.
- **Portfolio pillars?** Resume + Portfolio + GitHub.
- **Six sections of the write-up?** Problem, architecture, why this approach, tradeoffs, demo, what you'd improve.
- **Five interview beats?** Wrong answer → Layer diagnosis → Lived specific → Rule → Receipts.
- **Behavioural's share?** ~35%. Don't skip it.
- **One-Hour Rule?** One hour a week, one new thing. 52 hours a year of frontier exposure.
- **Why is the Stack anti-fragile?** Shocks upgrade it.
- **The handoff?** Ship one thing publicly in seven days.

---

# The Handoff - One Thing This Week

<aside>
🚀

**Ship one thing publicly in the next seven days.**

One feature. Open internet. URL a stranger can click. Not staging. Not the group chat. The *public* version of a thing you made. The smallest unit of motion that turns this course from theory into your Context Layer.

</aside>

---

<aside>
🎬

**This is the end of the course. It is the start of the practice.**

Five floors. One Stack. All yours. Model rented, Context loaded, Orchestration running, Governance wired, Human Layer activated. The vocabulary will age. The architecture will hold.

</aside>