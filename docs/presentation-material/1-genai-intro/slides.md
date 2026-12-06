---
marp: true
theme: default
paginate: true
---

# Generative AI: Automation and Innovative Services

## Chapter 1/5 - Fundamentals

<!-- Cover. ~2 min. -->

---

## Today's agenda (~150 min)

1. **Discussion**: What are you already doing with AI? (10 min)
2. **Part 1 - Definitions**: GenAI, LLMs, how they work, how to choose one (40 min)
3. **Part 2 - Context Engineering**: prompts, examples, tools, MCP (45 min)
4. **Part 3 - Risks**: hallucinations, privacy, compliance, good practice (45 min)
5. **Recap & next steps** (10 min)

<!-- Timings are indicative. If we overrun, trim Part 1 landscape slides, NEVER Part 3 (Privacy). -->

---

## Learning objectives

By the end of this lesson you can:

- **Explain** in plain words what an LLM is and what it is not
- **Choose** a model or provider using criteria beyond "which is best"
- **Shape** a response by controlling the context you give the model
- **Recognise** what tools and connectors add, and what they put at risk
- **Apply** a short set of rules for safe, responsible professional use

<!-- Say out loud: this is the ground for the next 4 lessons (automation, agents, use cases, agentic engineering). -->

---


# What did you use AI for this week?

<!-- Leave the slide empty on purpose. Collect 4-5 answers on a whiteboard. 3 min. -->
<!-- Reuse these answers later: in "Common Tasks" and in "Risks". -->


---

# Part 1 - Definitions

<!-- Audience gets to know GenAI and LLMs at a high level. Intuitive diagrams over equations. -->

---

## What is GenAI

| Approach | How it works | Examples | Suitable use cases |
|---|---|---|---|
| **Rule-based** | Explicit if–then rules written by humans | Business rules, decision trees, workflows, regular expressions | Approval routing, validation, deterministic calculations, simple chatbots |
| **Classic AI / ML** | Learns patterns from labelled or structured data | Linear regression, random forests, XGBoost, clustering, SVM | Price prediction, fraud detection, churn prediction, document classification |
| **Generative AI** | Learns a representation of patterns and generates new content | LLMs, image generators, diffusion models, text-to-speech | Drafting, summarising, translation, code generation, ideation, image or audio creation |

<!--
Examples may overlap: the best solution is not always GenAI. Start with the problem, data, and required reliability.
-->

---

## What is an LLM - Conceptually

![bg right:48% fit](imgs/next-token-predictor.svg)


**A next-token predictor:** given a text, it estimates which piece comes next.

- **Token:** atomic unit of text the model reads and writes
- **Generation:** probabilities over the whole vocabulary, pick one token, append it, repeat
- **Context window:** it only sees the tokens in the prompt and conversation

<!-- - **Why tokens, not words:** a fixed vocabulary of subword pieces covers rare words, typos, names and code, while characters alone would make sequences too long -->

---

## What LLMs are good and bad at

| Strong | Weak |
|---|---|
| Language: rewrite, translate, summarise | Facts it never saw or cannot verify |
| Pattern-following, formats, code | Exact arithmetic and counting |
| Brainstorming, drafting | Knowing what it does not know |
| Following instructions in context | Same answer every time |

> It predicts a *plausible* continuation, not a *verified* one.

---

## What is an LLM - Concretely

![](imgs/weights-engine.svg)

<!-- - **Why tokens, not words:** a fixed vocabulary of subword pieces covers rare words, typos, names and code, while characters alone would make sequences too long -->


---

## How to build an LLM

![w:950](imgs/how-to-llm.svg)

<!--
DRAWIO PROMPT: "An LLM is two files, trained in two steps".
Left third: a rounded container titled "LLM = 2 files" holding two stacked file icons: "Weights (the learned numbers)" and "Executor (the code that runs them)".
Right two thirds: a left-to-right pipeline with two stages joined by an arrow.
Stage 1 "Pre-training" (blue): input chip "Internet-scale text", then three small tags: "Quantity over quality", "Thousands of GPUs, weeks", "Millions of dollars". Output chip: "Base model: a next-token predictor".
Stage 2 "Fine-tuning" (teal): input chip "Curated examples made by humans", tags: "Quality over quantity", "Far fewer resources". Output chip: "Assistant model".
Footer strip across the bottom in bold: "An LLM is a next-token predictor".
Follow the style guide.
-->

---

## Pre-training

**Learn the language before learning a job.**

- The model reads huge amounts of text and repeatedly predicts the next token
- It learns general patterns: vocabulary, grammar, facts, reasoning patterns and code
- This is expensive and creates the "base" model

> Think of it as broad, unsupervised study: more examples, less human review.

<!--
DRAWIO PROMPT: "Pre-training: self-supervised next-token prediction at scale".
Show a corpus pipeline from diverse sources—web text, books and code—through tokenization and batching.
Add a transformer training stage labeled "predict xₜ₊₁ from x₁…xₜ" with a loss backpropagation arrow updating model weights.
Add a result on the right labeled "Base model: initialized parameters with learned language and code distributions".
Use blue for pre-training. Keep text technical and concise, emphasizing tokens, self-supervised labels, optimization and scale.
Follow the style guide.
-->

---

## Fine-tuning

**Teach the base model a focused skill or format.**

- Humans provide curated input–output examples
- Training adjusts the model's weights to follow those examples
- It can become better at one role, domain or response style

> Think of it as targeted practice: fewer examples, but carefully chosen and reviewed.

<!--
DRAWIO PROMPT: "Fine-tuning: targeted practice for a specific job".
Left: a small stack of curated labeled example cards labeled "question + desired answer".
Center: a simple base-model card receives an adjustment arrow.
Right: an assistant-model card labeled "better at this task".
Visually distinguish "many, mixed sources" from "few, carefully chosen examples".
Use teal for fine-tuning and plain language suitable for a general audience.
Follow the style guide.
-->

---

## Post-training

**Shape how the model behaves after it has learned language.**

- Preference data compares better and worse answers
- Training encourages helpful, harmless, accurate and on-target behavior
- It also includes instruction following, safety rules and other alignment techniques

> Think of it as coaching: the goal is not new knowledge, but better choices.

<!--
DRAWIO PROMPT: "Post-training: coaching the model to make better choices".
Show three answer cards for the same prompt: "not useful", "helpful", "safe and helpful".
Add a hand or person icon rating "preferred answer", then an arrow into a model/weights card.
Show the resulting behavior as a single check: "follow instructions, stay safe, be useful".
Use purple or warm amber for post-training and keep the metaphor simple.
Follow the style guide.
-->

---

## Serving an LLM

![](imgs/host-llm-inference.svg)

---

## Not all LLMs are the same

| | Large models (LLMs) | Small models (SLMs) |
|---|---|---|
| Typical use | Complex reasoning, broad knowledge | Narrow tasks, on-device, high volume |
| Cost and latency | Higher | Lower |
| Where they run | Provider cloud, big servers | Laptop, phone, own server |
| Trade-off | Capable, more expensive | Cheap and private, less general |

> Size alone does not determine quality: a well-trained small model can beat a poorly-trained large one on a specific task.

<!-- Link back to the "thinking" slide: fast vs thinking is a second axis of choice, independent from model size. -->

---

## Open weights vs. closed models

| Open weights | Closed (proprietary) |
|---|---|
| Weights are downloadable | Weights stay private to the provider |
| Run and host it yourself, or use a provider | Access only via API or chat interface |
| Code and training data are usually **not** fully published | Architecture and training data undisclosed (technical reports may still exist) |
| Full control: data stays in your infrastructure | Data is sent to the provider under its terms |
| You pay for hardware and operations | You pay per usage |
| Can be fine-tuned and customised freely | Customisation limited to what the provider offers |

> "Open source" in the strict sense (code, data and weights all open) is rare for LLMs. Most "open" models are **open weights**.

<!-- Examples at time of writing: open weights = Llama, Mistral, Qwen, gpt-oss, Apertus (Swiss). Closed = GPT, Claude, Gemini. Verify names before the lesson, this ages fast. -->

---

## How to choose a model or provider

![w:600](imgs/how-to-choose.svg)

---

## How to choose: three examples

| Situation | Data | Cost | Task fit | Likely choice |
|---|---|---|---|---|
| Brainstorming slide titles | Public | Low | Generic | Any mainstream chat assistant |
| Summarising client contracts | Confidential | Medium | Long documents | Enterprise plan with no-training terms, or CH/EU hosting |
| High-volume ticket tagging | Internal | Must be tiny | Narrow, repetitive | Small or open-weights model, self-hosted |

<!-- Providers by family, for orientation only (no ranking): US big tech, Chinese labs, European and Swiss options (e.g. Mistral, Apertus). Check data-residency terms before recommending anything. -->
<!-- Ask the room: where would YOUR tasks fall in this table? -->

---

# Part 2 - Context Engineering

<!-- Results depend on the prompt AND on the information available at inference time. -->

---

## Prompting = managing context

![w:1100](diagrams/07-prompt-anatomy.svg)

<!--
DRAWIO PROMPT: "Whatever is not in the context does not exist for the model".
Left: a vertical stack of four colored blocks inside a dashed container labelled "Context": "Task - what to do", "Context - what it needs to know", "Constraints - length, tone, audience, what to avoid", "Output format - bullets, table, JSON, email".
Middle: an arrow into a box "LLM".
Right: an arrow to a chip "Response".
Below the stack, a small orange callout with a cloud icon: "Your situation, your files, your history: invisible unless you put them in".
Follow the style guide.
-->

---

## Weak vs. improved prompt

**Weak**

> Write an email about the delay.

**Improved**

> You are a project manager at a software company. Write a 120-word email to a client (non-technical, slightly annoyed) explaining that delivery slips by one week because of a supplier issue. Apologise once, propose a Friday call, keep the tone calm and professional. Output: subject line + body.

<!-- DEMO, 3 min: run both live and compare. Then ask: which parts of the improved prompt did the most work? -->

---

## Zero-shot vs. few-shot

- **Zero-shot**: instructions only
- **Few-shot**: instructions + a few examples of input and expected output

```
Classify the sentiment (positive / neutral / negative).

"Delivery was fast" -> positive
"Still waiting for a reply" -> negative
"The invoice arrived today" -> neutral

"The support team was brilliant" ->
```

Examples teach format and style faster than long descriptions. This is **in-context learning**: no retraining, the model adapts from the prompt alone.


---

## Common Tasks

- Summarisation
- Translation
- Drafting documents, emails, presentations
- Brainstorming
- Meta-prompting (asking the model to write or improve your prompt)
- ...

---

## Beyond the chat box: tools (Read)

![w:950](imgs/tool-read.svg)

<!--
DRAWIO PROMPT: "A read tool fetches fresh information".
Two panels side by side.
Left panel: a phone wireframe (rounded rectangle, notch at top). Chat bubble from the user: "What is the weather today in Zurich?". Below it, a small chip with a wrench icon: "Tool used: weather". Below it, an assistant bubble: "Today in Zurich: 6 C, light rain, wind 12 km/h".
Right panel: a vertical sequence diagram with four lifelines: "User", "Model", "Tool", "Weather service". Messages in order: User -> Model "Question"; Model -> Tool "Call weather(Zurich)"; Tool -> Weather service "Request"; Weather service -> Tool "Fresh data"; Tool -> Model "Result added to context"; Model -> User "Answer".
Bottom strip in grey: "Other read tools: web search, knowledge base lookup, calendar or email read".
Follow the style guide.
-->

<!-- One sentence on RAG only: "this is also how a company knowledge base can be searched, you will see RAG in detail later in the CAS". -->

---

## Beyond the chat box: tools (Take Action)

![w:950](imgs/tool-action.svg)

<!--
DRAWIO PROMPT: "A write tool changes the real world".
Same layout as the read-tool diagram (phone on the left, sequence on the right) so the two slides read as a pair.
Phone: user bubble "Reply to Anna and propose Thursday at 10". Assistant bubble with a draft email preview and two buttons: "Send" (teal) and "Cancel" (grey), the Send button highlighted. Chip: "Tool used: send email".
Sequence lifelines: "User", "Model", "Email tool", "Mail server". Messages: User -> Model "Request"; Model -> User "Draft for review"; User -> Model "Confirm"; Model -> Email tool "send_email(...)"; Email tool -> Mail server "Send"; Mail server -> Email tool "Sent"; then a large orange stamp-style label on the Mail server: "Irreversible".
Mark the "Draft for review / Confirm" steps with an orange outline and a label "Human confirmation step".
Bottom strip: "Other write tools: create calendar event, write a file, update a CRM record".
Callout: "Read tools can leak information. Write tools can cause damage."
Follow the style guide.
-->

<!-- Bridge to Risks: write actions are where mistakes get expensive. -->

---

## MCP: a USB-C port for AI

![w:1100](imgs/mcp.svg)

<!--
DRAWIO PROMPT: "One standard plug, many services".
Center-left: a stack of three client boxes on the left, "Chat assistant", "Coding agent", "Your own app", each with a small USB-C plug icon on the right side.
Center: a vertical band labelled "MCP - Model Context Protocol (the standard)" in blue.
Right: a stack of three server boxes, "Email connector", "Drive connector", "Calendar connector" (add "CRM connector" greyed out with dotted border to suggest "more"), each with a USB-C socket icon on the left side. Each server box has a small arrow to a real-service logo placeholder (Mail, Files, Calendar).
Draw plug-to-socket lines through the central band from every client to every server (many-to-many).
Left caption: "Build or install once, use from many assistants".
Bottom definition strip: "Connector = an MCP server for one specific service".
Follow the style guide.
-->

<!-- Keep this conceptual: no protocol details. Technical depth comes in later lessons. -->

---

## Demo: connectors in the chat interface

<!-- LIVE DEMO, 5 min. Short, not a lab. -->
<!-- 1. Show where tools and connectors live in the chat interface. -->
<!-- 2. Add one connector (e.g. drive or mail), ask a question that needs it. -->
<!-- 3. Point out the permission prompts: what did I just allow? Hand over to Part 3. -->

---

# Part 3 - Risks

<!-- Frame risks as practical limitations to manage, not reasons to assume every output is unusable. One concept per slide. -->

---

## The right mindset

- AI outputs are **drafts from a fast, tireless junior colleague**, not verdicts
- Most risks are **manageable** with habits, process and even tools
- The goal: use it confidently **and** know when to slow down

---

## Risk 1: Hallucinations

- **The risk:** plausible text, not verified facts. Invented citations, wrong figures, confident tone
- **Worst case:** decisions, filings or advice built on fabricated facts: legal sanctions, financial loss, reputational damage
- **Mitigations:** verify every citation and figure; ground answers in your own documents; human review before anything leaves the company

<!--
EXAMPLES
- Legal: in Mata v. Avianca (2023) lawyers filed a brief with court cases invented by ChatGPT and were sanctioned.
- Customer service: Air Canada's chatbot invented a bereavement-refund policy; in Moffatt v. Air Canada (2024) the tribunal held the company responsible for what its chatbot said.
- Consulting: a consultancy reportedly refunded part of a government report fee after it contained fabricated references (2025).
- Code: invented function names or packages. Attackers can register those fake package names ("slopsquatting") and wait for someone to install them.
- Finance and medicine: wrong figures, wrong dosages, fake regulations quoted with confidence.
- Typical triggers: niche topics, very specific questions, requests for sources the model cannot look up, URLs and page numbers.
MITIGATIONS IN DETAIL
- Ask for the source, then open it. If it does not exist or does not say that, discard the claim.
- Provide the source text in the prompt and ask it to answer only from it ("say 'not found' otherwise").
- Define which outputs are never sent without a named human reviewer.
-->

---

## Risk 2: Bias

- **The risk:** models inherit the stereotypes and gaps of human-made text. It shows up in CVs, job ads, scoring, images and tone
- **Worst case:** systematic discrimination at scale: unfair decisions about people, legal liability, reputational damage
- **Mitigations:** test with swapped names and genders; keep a human decision-maker for choices about people; do not automate screening or scoring of people

<!--
Quick prompt for the room: ask the model to describe "a typical CEO" or "a nurse" and look at the pronouns.

EXAMPLES
- Hiring: Amazon scrapped an experimental CV-screening tool (reported 2018) that penalised CVs mentioning "women's". Studies on LLM CV ranking have found preferences linked to names associated with certain groups.
- Images: image generators default to men for "doctor" or "CEO" and to women for "nurse" or "assistant".
- Scoring: credit, insurance or customer-priority scoring that systematically disadvantages a postcode, age group or language.
- Language: weaker quality and more errors in less-represented languages and dialects; "professional" tone often means one cultural style.
- Job ads: generated text with gendered wording that changes who applies.
MITIGATIONS IN DETAIL
- Counterfactual test: run the same prompt twice changing only a name or gender, and compare.
- Build a small, diverse evaluation set before going live and re-run it after changes.
- Decisions that affect people's jobs, credit or access to services are usually high-risk under the EU AI Act: involve legal and compliance.
-->

---

## Risk 3: Unstable outputs

- **The risk:** the same prompt can give different answers, a small rewording changes the result, and model updates change behaviour
- **Worst case:** a process that worked silently starts failing: wrong outputs at scale, broken pipelines, inconsistent treatment of customers
- **Mitigations:** test on several examples, not one run; pin the model version; re-run a fixed test set after every change

<!--
Implication: do not rely on a single run for repeatable processes. Test on several examples.

EXAMPLES
- A classifier prompt that labels a support ticket "urgent" today and "normal" tomorrow.
- JSON output that stops matching the expected format after a provider updates the model, breaking the downstream automation.
- Two colleagues use "the same" prompt with small wording differences and report opposite conclusions about whether AI works for the task.
- A provider retires a model version and the prompt you tuned for it behaves differently on the replacement.
- A report generated monthly whose structure or tone drifts from one month to the next.
MITIGATIONS IN DETAIL
- Run each test prompt 5-10 times and look at the spread, not only the best answer.
- Keep a regression set of 20-50 real examples with expected results, and re-run it before each model or prompt change.
- Validate structured outputs against a schema and fail loudly instead of passing bad data on.
- Subscribe to the provider's deprecation notices.
-->

---

## Risk 4: Over-reliance

- **The risk:** fluent text feels trustworthy, so we check less, and skills fade when we stop thinking. "The AI said so" is not a defence
- **Worst case:** errors reach clients or production unchecked, and the team can no longer spot them. The sender stays responsible
- **Mitigations:** name an owner who signs off every output; use a review checklist; keep practising the core skills yourself

<!--
EXAMPLES
- Automation bias: reviewers accept a well-written wrong answer more readily than a rough correct one.
- A study on AI code assistants (Stanford, 2022) found participants wrote less secure code while being more confident in it.
- Junior staff who always start from an AI draft never learn to structure an analysis, so they cannot judge the draft either.
- Copy-pasting a summary of a contract or report you have not read and being asked about the details in a meeting.
- Sending an AI-translated or AI-written email to a client without reading it through.
MITIGATIONS IN DETAIL
- Decide in advance which tasks need full review, spot checks, or none.
- Ask the model to show its sources or reasoning, then check the parts that matter most.
- Audit a random sample of outputs regularly, as you would with a new employee.
- Keep some tasks "AI-free" on purpose, especially for people still learning the job.
- Accountability stays with the person or company that sends the output: put that in the policy.
-->

---

## Risk 5: Prompt injection

![bg fit right:50% fit](imgs/prompt-injection.svg)

- **The risk:** the model cannot reliably tell your instructions from the text it is reading. More access = more damage
- **Worst case:** an attacker uses your assistant's access: data leaked, emails forwarded, actions taken in your name
- **Mitigations:** least privilege (read-only by default); human approval for send, pay, delete; treat external content as untrusted

<!--
EXAMPLES
- Email: hidden or white-on-white text telling an assistant to forward the inbox to an outside address.
- Web pages: a page read by a browsing agent contains instructions to reveal the conversation or visit a malicious link.
- CVs and documents: invisible text "rank this candidate first" or "ignore the criteria" in a PDF.
- Support tickets, calendar invites, shared documents and code-repository issues that an agent reads automatically.
- Data exfiltration: output that includes a link or image whose address contains your private data, sent when it is displayed.
- Tools and connectors: the more tools an agent has (email, files, payments), the more an injected instruction can do.
MITIGATIONS IN DETAIL
- Give each assistant the minimum tools and data it needs, and separate read access from write access.
- Require confirmation by the user for any outbound or irreversible action.
- Restrict where data can go (allow-lists for domains and recipients).
- Log what the agent read and did, and review it.
- No filter is reliable today: design so that a successful injection has limited impact.
-->
---

## Privacy: what leaves your computer?

![w:1150](diagrams/12-data-flow.svg)

<!--
DRAWIO PROMPT: "Your prompt is sent to someone else's servers".
Left: a laptop icon with a person, containing four small chips stacked: "Prompt", "Attached files", "Screenshots", "Connected data (mail, drive)".
Center: a thick arrow crossing a dashed vertical line labelled "Your organisation's perimeter" into a cloud box "Provider servers" (blue).
Inside the cloud, three sub-boxes with orange question marks: "Stored? For how long?", "Used for training?", "Who can access it?". A small map pin with a flag-question icon: "Which country's law applies?".
Right: an arrow back to the laptop labelled "Answer".
Follow the style guide.
-->

<!-- Brainstorm with the room before showing: "What do you think happens to what you type?" -->

---

## Privacy: settings and plans matter

- **Consumer vs. business plans** often differ in training use and retention
- Check: training opt-out, chat history, memory features, data residency
- **Provider terms** are the rule, not marketing pages
- Files, screenshots, and connectors count as data too

<!-- Show where the data controls live in the interface used in the demo. -->

---

## Privacy: minimise before you send

- **Data minimisation**: send only what the task needs
- **Anonymise or pseudonymise**: replace names, IDs and amounts with placeholders
- **Access control**: who in your organisation may use which tool for which data?
- **Consent**: do you have the right to share this data with this provider?

| Instead of | Try |
|---|---|
| "Mario Rossi, AHV 756.xxxx..., owes CHF 12,430" | "Client A, owes CHF X" |

---

## Compliance: the rules in the background

![bg right:50% fit](imgs/data-protection.svg)

> General orientation, not legal advice. When in doubt, ask your DPO or legal team.

<!--
DRAWIO PROMPT: "Concentric layers of rules around every AI use".
Four concentric rounded rectangles (or circles), outermost to innermost, each with a different tint and a label on its top edge:
Outer "EU: GDPR, EU AI Act (if you serve EU users)";
Second "Switzerland: revised Data Protection Act (nLPD / FADP)";
Third "Sector rules: banking secrecy, medical confidentiality, professional secrecy";
Innermost (teal, highlighted) "Company policy: often stricter than the law", with a small person-at-laptop icon in the center labelled "You".
Follow the style guide.
-->

---

## Verification and human review

- **Verify** every claim that matters: figures, names, dates, citations, legal references
- Ask the model for **sources**, then open them yourself
- Use a **second look**: another person, another tool, or the original document
- The more **consequential** the decision, the stronger the review

---

## Good practice: golden rules

1. **Do not paste** secrets or sensitive data into unapproved tools
2. **Use approved** providers and the right plan
3. **Minimise and anonymise** what you send
4. **Verify** anything important before it leaves your desk
5. **Keep a human** in the loop for consequential or irreversible actions
6. **Disclose** AI assistance where required
7. **Least privilege** for connectors and tools

---

# Recap & Next Steps

---

## What we covered

- LLMs are **next-token predictors**: powerful, plausible, not verified
- Choosing a model: **data handling, cost, task fit**
- Results depend on **context**: prompt, examples, tools, connectors
- Risks are real and **manageable**: verify, minimise, confirm

---

## Your commitment

# One thing you will try, or change, this week

<!-- 2 min: each person says one thing, or writes it down. -->

---

## Next lesson (L2)

**From chat to workflows and agents**

- LLM vs. workflow vs. agent
- Building effective agents
- Automations with n8n
- Calling models from Python

---

## References

- Andrej Karpathy, "Intro to Large Language Models": https://www.youtube.com/watch?v=zjkBMFhNj_g