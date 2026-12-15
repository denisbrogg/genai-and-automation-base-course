---
theme: default
colorSchema: dark
title: Generative AI - Automation and Innovative Services
info: Chapter 2/5 - Automations
transition: slide-left
duration: 150min
---

<div class="absolute inset-0 -z-10 bg-slate-900"></div>
<div class="relative z-10 text-white">
  <div class="text-sm uppercase tracking-widest text-cyan-300">GenAI Course - Lesson 02</div>
  <h1 class="mt-16 text-2xl font-bold">Automations</h1>
  <div class="mt-10 flex items-center gap-3 text-lg">
    <span class="rounded-full bg-white/10 px-4 py-2">Automation Concepts</span>
    <span class="text-slate-400">→</span>
    <span class="rounded-full bg-white/10 px-4 py-2">In-App Automations</span>
    <span class="text-slate-400">→</span>
    <span class="rounded-full bg-white/10 px-4 py-2">LLM APIs</span>
    <span class="text-slate-400">→</span>
    <span class="rounded-full bg-white/10 px-4 py-2">Low-code Automations</span>
  </div>
</div>

<div class="absolute bottom-10 right-14 text-sm text-slate-400">Denis Broggini - 2026</div>


---
---

# By the end, you can…

<br><br>

1. **Distinguish** prompts, workflows and agents, and pick the simplest one that does the job
2. **Identify** automation opportunities in your day to day job
3. **Experiment** with in-app features as well as with low-code tools
4. **Build** a working n8n automation that calls an LLM, and call an LLM from code


---
layout: section
---

# 01 · Automation Concepts

Prompts vs. Workflows vs. Agents

<!-- Cambiano nel livello di autonomia: chi decide il prossimo passo? Tu, il codice, o l'LLM. -->

---
layout: two-cols
---

## Single Prompt

<br><br>

- **One** input → **one** LLM call → **one** output
- *You* are the glue: copy, paste, check, repeat
- Great for: one-off, creative, exploratory tasks
- Limits: no access to your systems, no memory of your process, manual every time
- Example: "Summarize this email in 3 bullets"

::right::

<br><br>
<br><br>


<img src="./l2-automations/imgs/single-prompt.svg" class="mx-auto mt-4 max-h-115 max-w-full object-contain" />

<!-- You decide every step. Ask the room: what did you do with ChatGPT last week that you did more than twice? -->

---
layout: two-cols
---

## Workflow

<br><br>

- **Fixed sequence of steps**, designed by you
- The LLM is *one step* among others: code, APIs, databases
- Predictable, testable, cheap, auditable
- Great for: repeatable processes where the steps are known
- Example: new email → classify → route → log

::right::


<img src="./l2-automations/imgs/workflow.svg" class="mx-auto mt-4 max-h-115 max-w-full object-contain" />

<!-- Same boxes you will build in n8n later. -->

---
layout: two-cols
---

## Agent

<br><br>

- The **LLM decides** the next step, in a loop
- Has a *goal*, *tools* and *memory*
- Looks at results, reflects, retries
- Great for: open-ended tasks where steps can't be known in advance
- Trade-off: flexible, but **less predictable, slower, costlier**

::right::

<img src="./l2-automations/imgs/react-agent.svg" class="mx-auto mt-4 max-h-115 max-w-full object-contain" />

<!-- ReAct: Thought, Action, Observation. Ref: Anthropic "Building effective agents". -->

---

## The Difference is the Autonomy

<br><br>

| Approach | Who decides the next step? | Cost, latency & risk | Driver |
|---|---|---|---|
| **Single Prompt** | You | Low | You drive |
| **Workflow** | The code at design time | Medium | Code drives |
| **Agent** | The LLM at runtime | High | LLM drives |

<br><br>

**More autonomy → more flexibility, more risk**  
*Use the simplest one that works.*

<!-- Anthropic: workflows = predefined code paths, agents = LLM dynamically directs. Start simple, add autonomy only when needed. -->

---

## Which one do I need?

<br><br>

- Is the path **known in advance**?
  - **No** → **Agent** (add guardrails and a step limit)
  - **Yes** → Is it a **single step**?
    - **Yes** → **Single Prompt / Skill**
    - **No** → **Workflow**

<!-- VISUAL
Type: decision tree, left to right (full-width, 1800 x 700).
Start node (amber): "New task".
Q1 diamond: "Path known in advance?"
- "no" edge → violet rounded rect "Agent" (with small rose caption "add guardrails + step limit").
- "yes" edge → Q2 diamond "Single step?"
  - "yes" → cyan card "Single Prompt".
  - "no" → emerald chain icon "Workflow".
Colors: each outcome uses its engine color, decisions are neutral diamonds.
Emphasis: path to Workflow drawn slightly thicker (most business automations end here).
-->

---

## Quick exercise · Prompt, workflow or agent?

<br>

1. Summarize this PDF I just received
2. Every Monday, build a report from a Sheet and post it to Slack
3. Triage incoming support tickets and notify the right team
4. "Research this competitor and write me a briefing"
5. Draft a reply to a difficult customer email

<!-- VISUAL
Type: sorting board (full-width, 1800 x 800), designed to be used live.
Top row: 5 numbered task cards (surface, amber number badge 1 to 5) with the short task text.
Bottom: three empty columns (drop zones, dashed outline) titled "Single Prompt" (cyan), "Workflow" (emerald), "Agent" (violet), each with its small engine icon.
No arrows. Emphasis: clean, lots of empty space in the columns.
-->

<!-- Solution: 1 prompt, 2 workflow, 3 workflow (LLM classifies, code routes), 4 agent, 5 prompt. Discuss 3 and 4: where is the border? 2 min vote, 3 min discussion. -->

---

## Automation = Trigger + Engine + Action

<br>

- **Trigger**: schedule, event / webhook, form, chat message, button
- **Engine**: a prompt, a workflow or an agent, *swappable*
- **Action**: write, send, create, update
- It runs **without you in the loop**

<!-- VISUAL
Type: "autonomous factory" analogy, full-width (1800 x 800), flat illustration style (no 3D).
Left: conveyor belt entering the factory carrying 4 small amber trigger icons: clock "Schedule", envelope "Email", webhook "Event", button "Click".
Center: a factory building outline (surface fill, slate stroke) with a sign "Automation". Inside, one large slot labeled "Engine" with three interchangeable machine modules side by side: cyan "Prompt", emerald "Workflow", violet "Agent". Small swap arrows between them.
Right: conveyor belt leaving with 3 emerald outputs: Sheet row, message bubble, ticket.
Top caption: "Raw events in → finished work out".
Emphasis: the Engine slot with the three swappable modules.
-->

<!-- Analogia fabbrica autonoma: la fabbrica lavora anche quando non ci sei, tu decidi cosa entra, quale macchina lo lavora e cosa esce. -->

---
layout: two-cols
---

## Exercise - Spot the opportunity

<br><br>

- **Repetitive**: you do it at least weekly
- **Text-heavy**: inputs and outputs are language
- **Clear "done"**: you can say what a good result looks like
- **Error-tolerant**: a mistake is cheap, or a human reviews it
- **Mini exercise (5')**: write 3 tasks from your own week and place them on the matrix

::right::

<img src="./l2-automations/imgs/automation-matrix.svg" class="mx-auto mt-4 max-h-115 max-w-full object-contain" />


<!-- Participants keep their 3 tasks: we reuse them for "Your turn" in the next section and for the final n8n challenge. -->


---
layout: section
---

# 02 · In-app Automations

Automate without leaving the chat

<!-- demo chatgpt -->
<!-- demo copilot -->


---
layout: two-cols
---

## Demo 1 · ChatGPT

1. Create a **Project** with standing instructions
2. Add a **connector** (Drive / mail / calendar)
3. Run it once by hand and check the result
4. Turn it into a **scheduled task**: "Every Monday 8:00, summarize…"
5. See what it produced

*Tip: never paste confidential data. Use dummy or public material.*

::right::

<!-- VISUAL
Type: annotated screenshot board, side visual (800 x 900). Replace placeholders with real screenshots on the day.
Elements: 3 screenshot frames stacked (surface, rounded, 1.5 px slate stroke), each with a numbered amber circle callout (1 to 3) pinned on the relevant UI element: 1 = Project instructions field, 2 = Connectors menu, 3 = Scheduled task settings (time picker).
Between frames: small down arrows. Each frame has a 14 px muted caption under it.
Emphasis: callout circles are the only strong color; screenshots slightly dimmed (80% opacity).
-->

<!-- Live demo ~8 min. Have a backup screen recording. -->

---
layout: two-cols
---

## Demo 2 · Microsoft Copilot

1. **Meeting recap** in Teams: summary + action items
2. **Outlook**: summarize a long thread, draft the reply
3. **Excel**: ask questions about a table in plain language
4. *Optional*: build a small agent with the low-code agent builder

*Same logic as before: trigger + instructions + output.*

::right::

<!-- VISUAL
Type: before/after strip, side visual (800 x 900).
3 rows, one per use case (Teams, Outlook, Excel), each row: left "Input" card (muted: "60-min transcript", "24-mail thread", "2,000-row table") → cyan sparkle arrow → right "Output" card (emerald stroke: "5 action items", "3-line summary + draft", "chart + answer").
Small app icon (generic, no brand logos) at the left of each row: video, envelope, grid.
Emphasis: the sparkle arrows; outputs are the highlighted elements.
-->

<!-- Demo ~8 min. Mention licensing: Copilot features depend on the company's Microsoft plan. -->


---

## Exercise - The Automation card

Pick **one** task from your matrix and build it in ChatGPT or Copilot:



### Automation: ______

| | |
|---|---|
| **Trigger** | What starts it? |
| **Input** | What data comes in? |
| **Engine** | Prompt / Workflow / Agent? |
| **Output** | What comes out, where? |
| **Human check** | Who reviews it, when? |

---

## What in-app can't do

| | In-app | Custom |
|---|---|---|
| Triggers | Few, mostly schedule | Any: webhook, mail, form, DB |
| Integrations | The vendor's ecosystem | Any |
| Control & logging | Limited | Full |
| Model | Vendor | Any |
| Cost model | Vendor-defined | Per use |

<br>

→ When you outgrow the chat window, you go through the **API**.

<!-- Short slide: it is the bridge to the next section. -->


---
layout: section
---

# 03 · LLM APIs

Same model, no chat window

---
layout: two-cols
---

## The chat is just one of many clients

<br><br>

- The chat app is an *app on top of an API*
- A call = **model** + **messages** + parameters
- The answer = **text** + **usage** (tokens in / out)
- Anything can be a client: 
  - n8n
  - a Python script
  - your own app

::right::

<img src="./l2-automations/imgs/api.svg" class="mx-auto mt-4 max-h-115 max-w-full object-contain" />

---
layout: two-cols
---

## Tokens = money

<br><br>

- You pay for **input tokens + output tokens**
- Output is usually priced higher
- Cost = tokens × price × **number of runs**
- Cheap levers: smaller model, shorter prompts, capped output
- Always set a **spend limit** on the key

::right::

<img src="./l2-automations/imgs/token-pricing.svg" class="mx-auto mt-4 max-h-115 max-w-full object-contain" />

<!-- Costs belong here (notes: "Costs"). Show the usage object from the previous slide and do the multiplication live. -->


---
layout: section
---

# 04 · Custom Automations - n8n

Design workflows via UI


---

## Live Example 1 - Time Tracker Agent

<br><br>

**Goal:** Insert tedious time records on time management software with a prompt

---

## Live Example 2 - Automated Support

<br><br>

**Goal:** Operate autonomous support platform

<br><br>

"Read the incoming emails. Spam or phishing emails are ignored. Requests of support are answered with an agent, request of refund under 50 CHF are automatically executed, otherwise they are inserted in the system waiting for human approval. Lastly, potential lead emails are sent to our sales representative."

<!-- whiteboard session with tns -->

