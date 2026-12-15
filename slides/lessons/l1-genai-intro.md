---
theme: default
colorSchema: dark
title: Generative AI - Automation and Innovative Services
info: Chapter 1/5 - Fundamentals
transition: slide-left
duration: 150min
---

<div class="absolute inset-0 -z-10 bg-slate-900"></div>
<div class="relative z-10 text-white">
  <div class="text-sm uppercase tracking-widest text-cyan-300">GenAI Course - Lesson 01</div>
  <h1 class="mt-16 text-2xl font-bold">LLM Fundamentals</h1>
  <div class="mt-10 flex items-center gap-3 text-lg">
    <span class="rounded-full bg-white/10 px-4 py-2">LLMs</span>
    <span class="text-slate-400">→</span>
    <span class="rounded-full bg-white/10 px-4 py-2">Context</span>
    <span class="text-slate-400">→</span>
    <span class="rounded-full bg-white/10 px-4 py-2">Tools</span>
    <span class="text-slate-400">→</span>
    <span class="rounded-full bg-white/10 px-4 py-2">Responsible use</span>
  </div>
</div>

<div class="absolute bottom-10 right-14 text-sm text-slate-400">Denis Broggini - 2026</div>


---
---

# By the end, you can…

<br><br>

1. **Explain** what an LLM is and is not
2. **Choose** a model or provider using more than "which is best?"
3. **Shape** an answer by controlling its context
4. **Recognise** what tools add and what they put at risk
5. **Apply** practical rules for responsible professional use


---
layout: section
---

# 01 · Definitions

From a simple idea of GenAI to a practical model choice.

---

## What is GenAI
<br>
<div class="mt-8 grid grid-cols-3 gap-5">
  <div class="rounded-2xl border border-slate-700 bg-slate-800/70 p-5 text-slate-100">
    <div class="text-sm font-semibold text-slate-300">RULE-BASED</div>
    <div class="mt-3 text-xl font-bold">Explicit rules</div>
    <div class="mt-3 text-sm opacity-70">Humans write the if–then logic.</div>
    <div class="mt-5 border-t pt-3 text-sm"><b>Good for</b><br>Validation, routing, deterministic calculations</div>
    <div class="mt-3 text-xs opacity-60">Business rules · workflows · regular expressions</div>
  </div>
  <div class="rounded-2xl border border-slate-700 bg-slate-800/70 p-5 text-slate-100">
    <div class="text-sm font-semibold text-slate-300">CLASSIC ML</div>
    <div class="mt-3 text-xl font-bold">Learn patterns</div>
    <div class="mt-3 text-sm opacity-70">Models learn from structured or labelled data.</div>
    <div class="mt-5 border-t pt-3 text-sm"><b>Good for</b><br>Forecasting, fraud, churn, classification</div>
    <div class="mt-3 text-xs opacity-60">Regression · trees · clustering</div>
  </div>
  <div class="rounded-2xl border border-cyan-500/50 bg-cyan-950/40 p-5 text-slate-100">
    <div class="text-sm font-semibold text-cyan-300">GENERATIVE AI</div>
    <div class="mt-3 text-xl font-bold">Generate content</div>
    <div class="mt-3 text-sm opacity-70">Models learn patterns and produce new content.</div>
    <div class="mt-5 border-t pt-3 text-sm"><b>Good for</b><br>Drafting, summarising, translation, ideation</div>
    <div class="mt-3 text-xs opacity-60">LLMs · image · audio · video</div>
  </div>
</div>

<div class="mt-5 text-sm opacity-70">Start from the problem, data and required reliability—not from the AI tool.</div>

---
layout: two-cols
---

## LLMs - Conceptually

<br><br>

Given the text so far, it estimates which piece of text is likely to come next.

- **Token:** a piece of text the model reads and writes
- **Generation:** predict, append, repeat
- **Context window:** the tokens available in the current request

<div class="mt-5 rounded-lg bg-cyan-950/50 p-3 text-sm text-cyan-100"><b>Plausible continuation</b> is not the same as verified truth.</div>

::right::

<img src="./l1-genai-intro/imgs/next-token-predictor.svg" class="mx-auto mt-4 max-h-115 max-w-full object-contain" />

---
layout: center
---

## LLMs - Physically

<br>

<img src="./l1-genai-intro/imgs/weights-engine.svg" class="mx-auto mt-4 max-h-105 max-w-full object-contain" />

---
layout: default
---

## Building an LLM: three training stages

<img src="./l1-genai-intro/imgs/how-to-llm.svg" class="mx-auto mt-6 max-h-110 max-w-full object-contain" />

---
layout: two-cols
---

## Pre-training

<br><br>

- Predict the next token across huge text collections (TeraBytes of text)
- Learn language, facts, code and patterns
- Produce a **base model**

<div class="mt-3 rounded-xl bg-blue-950/50 p-4 text-sm text-slate-100 text-align-center">
  Analogy: Learn to speak.
</div>

::right::

<img src="./l1-genai-intro/imgs/next-token-predictor.svg" class="mx-auto mt-4 max-h-90 max-w-full object-contain" />

---
layout: two-cols
---

## Fine-tuning

<br><br>


- Humans curate input–output examples
- Training adjusts weights to follow examples
- The model can improve at a role, task or style

<br>

<div class="mt-3 rounded-xl bg-blue-950/50 p-4 text-sm text-slate-100 text-align-center">
  Analogy: Study specific subject / train specific task
</div>
<div class="mt-3 rounded-xl bg-purple-950/50 p-4 text-sm text-slate-100 text-align-center">
  Note: There are multiple types of fine tuning. Some update the whole model, some just compute delta-weights.
</div>

::right::

<br><br>

<img src="./l1-genai-intro/imgs/fine-tuning.svg" class="mx-auto mt-4 max-h-90 max-w-full object-contain" />

---
layout: two-cols
---

## Post-training

<br><br>

### Coach how the model responds

- Preference data compares better and worse answers
- Training encourages helpful, safe, on-target behaviour
- Instruction-following and safety techniques shape responses

<div class="mt-3 rounded-xl bg-blue-950/50 p-4 text-sm text-slate-100 text-align-center">
  Analogy: Refines conduct
</div>

::right::

<br><br>

<img src="./l1-genai-intro/imgs/rlhf.svg" class="mx-auto mt-4 max-h-90 max-w-full object-contain" />


---
layout: default
---

## Serving a model: computation at inference time

<img src="./l1-genai-intro/imgs/host-llm-inference.svg" class="mx-auto mt-6 max-h-110 max-w-full object-contain" />

---
layout: two-cols
---

## Model size

<br>

**Large Language Models**

- Complex tasks and broad knowledge
- Often higher cost and latency
- Usually run in provider cloud

<br>

**Small Language Models**

- Narrow tasks, on-device, high volume
- Often lower cost and latency
- Can run on a laptop or own server

<div class="mt-5 text-sm opacity-70">A well-trained small model can beat a poorly trained large one on a specific task.</div>

::right::

<img src="./l1-genai-intro/imgs/model-size-comparison.svg" class="mx-auto mt-3 max-h-105 max-w-full object-contain" />


---

## Fluent is not the same as reliable

<div class="mt-9 grid grid-cols-2 gap-5">
  <div class="rounded-2xl bg-emerald-950/40 p-7 text-slate-100">
    <div class="text-xl font-bold text-emerald-300">Often strong at</div>
    <ul class="mt-4 space-y-2">
      <li>Rewriting, translating, summarising</li>
      <li>Following patterns and output formats</li>
      <li>Brainstorming, drafting, code suggestions</li>
      <li>Using instructions in the current context</li>
    </ul>
  </div>
  <div class="rounded-2xl bg-amber-950/40 p-7 text-slate-100">
    <div class="text-xl font-bold text-amber-300">Needs checking for</div>
    <ul class="mt-4 space-y-2">
      <li>Facts it cannot verify</li>
      <li>Exact arithmetic and counting</li>
      <li>Knowing when it is wrong</li>
      <li>Consistent answers every time</li>
    </ul>
  </div>
</div>

<div class="mt-5 text-center text-lg font-semibold">It predicts a plausible continuation, not a verified one.</div>

---

## Open weights and closed models

<div class="mt-9 grid grid-cols-2 gap-5">
  <div class="rounded-2xl border border-cyan-500/40 bg-cyan-950/25 p-6 text-slate-100">
    <div class="text-sm uppercase tracking-wider text-cyan-300">Open weights</div>
    <ul class="mt-4 space-y-3">
      <li>Weights can be downloaded</li>
      <li>Can be self-hosted or used through a provider</li>
      <li>More control; you operate the infrastructure</li>
      <li>Code and training data are not necessarily open</li>
    </ul>
  </div>
  <div class="rounded-2xl border border-slate-700 bg-slate-800/70 p-6 text-slate-100">
    <div class="text-sm uppercase tracking-wider text-slate-300">Closed / proprietary</div>
    <ul class="mt-4 space-y-3">
      <li>Weights remain with the provider</li>
      <li>Access via API or chat interface</li>
      <li>Provider manages the infrastructure</li>
      <li>Customisation and data terms vary by plan</li>
    </ul>
  </div>
</div>

<div class="mt-5 text-sm opacity-70">"Open source" in the strict sense—code, data and weights—is uncommon. "Open" often means open weights.</div>

---
layout: default
---

## Choosing a model: start with your constraints

<img src="./l1-genai-intro/imgs/how-to-choose.svg" class="mx-auto mt-6 max-h-110 max-w-full object-contain" />

---

## Three situations, three different choices

<div class="mt-9 space-y-4">
  <div class="grid grid-cols-[1.4fr_1fr_1fr_1.7fr] items-center gap-3 rounded-xl bg-slate-800 p-4 text-slate-100">
    <b>Brainstorm slide titles</b><span>Public data</span><span>Low cost</span><span>Any mainstream assistant</span>
  </div>
  <div class="grid grid-cols-[1.4fr_1fr_1fr_1.7fr] items-center gap-3 rounded-xl bg-cyan-950/50 p-4 text-cyan-100">
    <b>Summarise client contracts</b><span>Confidential</span><span>Medium</span><span>Approved enterprise plan or suitable hosting</span>
  </div>
  <div class="grid grid-cols-[1.4fr_1fr_1fr_1.7fr] items-center gap-3 rounded-xl bg-slate-800 p-4 text-slate-100">
    <b>Tag many support tickets</b><span>Internal</span><span>Very low</span><span>Small or open-weights model may fit</span>
  </div>
</div>

<div class="mt-5 text-sm opacity-70">Check task fit, provider terms, data residency and total operating cost. No provider ranking implied.</div>

---
layout: section
---

# 02 · Context engineering

The answer depends on what the model can see and what you ask it to do.

---

## A prompt is a compact work brief

<div class="mt-9 grid grid-cols-4 gap-4">
  <div class="rounded-xl border-t-4 border-cyan-500 bg-cyan-950/50 p-6 text-slate-100"><div class="text-xs uppercase tracking-wider text-cyan-300">Task</div><div class="mt-2 font-semibold">What should it do?</div></div>
  <div class="rounded-xl border-t-4 border-blue-500 bg-blue-950/50 p-6 text-slate-100"><div class="text-xs uppercase tracking-wider text-blue-300">Context</div><div class="mt-2 font-semibold">What does it need to know?</div></div>
  <div class="rounded-xl border-t-4 border-violet-500 bg-violet-950/50 p-6 text-slate-100"><div class="text-xs uppercase tracking-wider text-violet-300">Constraints</div><div class="mt-2 font-semibold">Audience, tone, limits</div></div>
  <div class="rounded-xl border-t-4 border-amber-500 bg-amber-950/50 p-6 text-slate-100"><div class="text-xs uppercase tracking-wider text-amber-300">Output</div><div class="mt-2 font-semibold">Bullets, table, email, JSON</div></div>
</div>

<div class="my-10 flex items-center justify-center gap-5 text-2xl font-semibold">
  <div class="rounded-xl bg-slate-800 px-5 py-3 text-slate-100">Your context</div><span class="text-cyan-300">→</span><div class="rounded-xl bg-slate-900 px-5 py-3 text-white">LLM</div><span class="text-cyan-300">→</span><div class="rounded-xl bg-cyan-950/50 px-5 py-3 text-cyan-100">Response</div>
</div>

<div class="mt-2 text-center text-base opacity-70">Your situation, files and history are invisible unless you provide them.</div>

---
layout: two-cols
---

## Improve the brief, improve the answer

<br>
<br>
<br>

<div class="mt-8 rounded-xl bg-slate-800 p-6 text-lg text-slate-100">"Write an email about the delay."</div>

::right::

<br>
<br>
<br>



<div class="mt-8 rounded-xl bg-cyan-950/40 p-6 text-slate-100">
You are a project manager at a software company. Write a 120-word email to a non-technical, slightly annoyed client explaining that delivery slips by one week because of a supplier issue. Apologise once, propose a Friday call, and keep the tone calm and professional. Output: subject line + body.
</div>

<!-- Demo: run both prompts and ask which details did the most work. -->

---
layout: two-cols
---

## Zero-shot vs. few-shot
<br>
<br>

<div class="mt-6 rounded-xl bg-slate-800 p-6 text-slate-100">
  <div class="text-xs uppercase tracking-wider opacity-60">Zero-shot</div>
  <div class="mt-2 text-lg font-semibold">Instructions only</div>
  <div class="mt-2 text-sm">Classify the sentiment as positive, neutral or negative.</div>
</div>

<div class="mt-6 rounded-xl bg-cyan-950/40 p-6 text-slate-100">
  <div class="text-xs uppercase tracking-wider text-cyan-300">Few-shot</div>
  <div class="mt-2 text-lg font-semibold">Instructions + examples</div>
  <div class="mt-3 space-y-1 font-mono text-sm">
    <div>"Delivery was fast" → positive</div>
    <div>"Still waiting for a reply" → negative</div>
    <div>"The invoice arrived today" → neutral</div>
  </div>
</div>

::right::



---

## Chain-of-thought: break a task into steps

<div class="mt-5 text-lg text-slate-200">For multi-step tasks, ask for a concise, checkable explanation—not just a final answer.</div>

<div class="mt-6 grid grid-cols-3 gap-4 text-slate-100">
  <div class="rounded-xl border-t-4 border-cyan-500 bg-cyan-950/50 p-5">
    <div class="text-xs uppercase tracking-wider text-cyan-300">1 · Understand</div>
    <div class="mt-2 font-semibold">What do we need to find?</div>
    <div class="mt-2 text-sm">Vegetarian meals for 3/8 of 48 guests</div>
  </div>
  <div class="rounded-xl border-t-4 border-blue-500 bg-blue-950/50 p-5">
    <div class="text-xs uppercase tracking-wider text-blue-300">2 · Work it out</div>
    <div class="mt-2 font-semibold">Calculate in small steps</div>
    <div class="mt-2 font-mono text-sm">48 ÷ 8 = 6<br>6 × 3 = 18</div>
  </div>
  <div class="rounded-xl border-t-4 border-emerald-500 bg-emerald-950/50 p-5">
    <div class="text-xs uppercase tracking-wider text-emerald-300">3 · Check</div>
    <div class="mt-2 font-semibold">Does the result fit?</div>
    <div class="mt-2 text-sm">18 out of 48 is 3/8</div>
  </div>
</div>

<div class="mt-5 rounded-xl bg-slate-800 p-5 text-slate-100">
  <span class="text-xs uppercase tracking-wider text-cyan-300">Prompt</span>
  <div class="mt-2">“An event has 48 guests. If 3/8 choose vegetarian meals, how many should we prepare? Show the calculation and check the result.”</div>
</div>

<div class="mt-4 text-center text-sm opacity-70">A clear explanation is useful to review, but it does not guarantee the answer is correct or reveal the model’s private reasoning.</div>

---

## Common tasks: useful starting points

<br>
<br>
<br>


<div class="mt-8 grid grid-cols-3 gap-4 text-center">
  <div class="rounded-2xl bg-cyan-950/50 p-6 text-xl font-semibold text-cyan-100">Summarise</div>
  <div class="rounded-2xl bg-blue-950/50 p-6 text-xl font-semibold text-blue-100">Translate</div>
  <div class="rounded-2xl bg-violet-950/50 p-6 text-xl font-semibold text-violet-100">Draft</div>
  <div class="rounded-2xl bg-amber-950/50 p-6 text-xl font-semibold text-amber-100">Brainstorm</div>
  <div class="rounded-2xl bg-emerald-950/50 p-6 text-xl font-semibold text-emerald-100">Transform</div>
  <div class="rounded-2xl bg-slate-800 p-6 text-xl font-semibold text-slate-100">Improve a prompt</div>
</div>

<div class="mt-5 text-center text-sm opacity-70">Choose a task where the output can be reviewed against a clear goal.</div>

---
layout: default
---

## Tools (read)

<img src="./l1-genai-intro/imgs/tool-read.svg" class="mx-auto mt-6 max-h-110 max-w-full object-contain" />

<!-- A knowledge-base lookup is one way to retrieve relevant company information; RAG is covered later in the CAS. -->

---
layout: default
---

## Tools (action)

<img src="./l1-genai-intro/imgs/tool-action.svg" class="mx-auto mt-6 max-h-110 max-w-full object-contain" />

<div class="mt-2 text-center text-sm font-semibold text-amber-300">Read tools can expose information. Write tools can cause damage.</div>

---
layout: default
---

## MCP: a portable toolkit

<img src="./l1-genai-intro/imgs/mcp.svg" class="mx-auto mt-6 max-h-110 max-w-full object-contain" />

---
layout: center
text-align: center
---


# Live demo - ChatGPT Plugins

<!-- Keep this to a short live demonstration, not a lab. -->

---
layout: section
---

# 03 · Risks

Use AI confidently—and know when to slow down.

---

## Treat outputs as drafts, not verdicts

<br><br><br>

<div class="mt-8 grid grid-cols-3 gap-4">
  <div class="rounded-2xl bg-cyan-950/40 p-6 text-slate-100"><div class="text-sm uppercase tracking-wider text-cyan-300">Mindset</div><div class="mt-3 text-xl font-semibold">Fast junior colleague</div><div class="mt-3 text-sm">Useful, tireless, and still needs review.</div></div>
  <div class="rounded-2xl bg-slate-800 p-6 text-slate-100"><div class="text-sm uppercase tracking-wider text-slate-300">Practice</div><div class="mt-3 text-xl font-semibold">Match checks to impact</div><div class="mt-3 text-sm">The more consequential the output, the stronger the review.</div></div>
  <div class="rounded-2xl bg-slate-900 p-6 text-white"><div class="text-sm uppercase tracking-wider text-cyan-300">Goal</div><div class="mt-3 text-xl font-semibold">Confidence + care</div><div class="mt-3 text-sm text-slate-300">Manage risks with habits, process and tools.</div></div>
</div>

---

## 1 · Reliability & Information Integrity

<br><br><br>

<div class="mt-5 grid grid-cols-3 gap-4">

  <div class="rounded-xl bg-rose-950/50 p-5 text-slate-100">
    <div class="text-xs uppercase text-rose-300">Risks</div>
    <div class="mt-2 font-semibold">Plausible output, not verified facts</div>
    <div class="mt-2 text-sm">
      <ul class="list-disc pl-4">
        <li>Hallucinations</li>
        <li>Misinformation & disinformation</li>
        <li>Lack of transparency</li>
      </ul>
    </div>
  </div>

  <div class="rounded-xl bg-amber-950/50 p-5 text-slate-100">
    <div class="text-xs uppercase text-amber-300">What could go wrong</div>
    <div class="mt-2 font-semibold">False information drives real decisions</div>
    <div class="mt-2 text-sm">
      An AI assistant invents legal references or incorrect
      financial figures. An employee includes them in a client
      report without verification.
    </div>
  </div>

  <div class="rounded-xl bg-emerald-950/50 p-5 text-slate-100">
    <div class="text-xs uppercase text-emerald-300">Mitigations</div>
    <div class="mt-2 font-semibold">Verify before trusting</div>
    <div class="mt-2 text-sm">
      <ul class="list-disc pl-4">
        <li>Ground answers in trusted sources and documents</li>
        <li>Verify citations, facts and figures</li>
        <li>Validate outputs against independent sources</li>
        <li>Require human review for consequential decisions</li>
      </ul>
    </div>
  </div>

</div>

---

## 2 · Security & Misuse

<br><br><br>

<div class="mt-5 grid grid-cols-3 gap-4">

  <div class="rounded-xl bg-rose-950/50 p-5 text-slate-100">
    <div class="text-xs uppercase text-rose-300">Risks</div>
    <div class="mt-2 font-semibold">AI systems can be manipulated or exploited</div>
    <div class="mt-2 text-sm">
      <ul class="list-disc pl-4">
        <li>Prompt injection</li>
        <li>Insecure code generation</li>
        <li>Malicious use (phishing, fraud, social engineering)</li>
      </ul>
    </div>
  </div>

  <div class="rounded-xl bg-amber-950/50 p-5 text-slate-100">
    <div class="text-xs uppercase text-amber-300">What could go wrong</div>
    <div class="mt-2 font-semibold">An assistant misuses its own permissions</div>
    <div class="mt-2 text-sm">
      A malicious instruction hidden in a document tricks
      an AI agent into exposing confidential files or
      performing an unauthorised action.
    </div>
  </div>

  <div class="rounded-xl bg-emerald-950/50 p-5 text-slate-100">
    <div class="text-xs uppercase text-emerald-300">Mitigations</div>
    <div class="mt-2 font-semibold">Limit the blast radius</div>
    <div class="mt-2 text-sm">
      <ul class="list-disc pl-4">
        <li>Apply least-privilege access</li>
        <li>Separate trusted instructions from untrusted content</li>
        <li>Sandbox generated code and tool execution</li>
        <li>Require approval for sensitive actions</li>
        <li>Monitor and log agent activity</li>
      </ul>
    </div>
  </div>

</div>

<div class="mt-5 rounded-lg bg-amber-950/50 p-3 text-sm text-amber-100">
  Design for limited impact even if a security filter fails.
</div>

---

## 3 · Privacy, Data & Intellectual Property

<br><br><br>

<div class="mt-5 grid grid-cols-3 gap-4">

  <div class="rounded-xl bg-rose-950/50 p-5 text-slate-100">
    <div class="text-xs uppercase text-rose-300">Risks</div>
    <div class="mt-2 font-semibold">Sensitive information crosses boundaries</div>
    <div class="mt-2 text-sm">
      <ul class="list-disc pl-4">
        <li>Data leakage</li>
        <li>Privacy violations</li>
        <li>Intellectual property infringement</li>
        <li>Third-party data handling risks</li>
      </ul>
    </div>
  </div>

  <div class="rounded-xl bg-amber-950/50 p-5 text-slate-100">
    <div class="text-xs uppercase text-amber-300">What could go wrong</div>
    <div class="mt-2 font-semibold">Confidential data ends up outside the organisation</div>
    <div class="mt-2 text-sm">
      An employee uploads customer records or proprietary
      source code to an unapproved AI service. The information
      may be retained or processed outside expected boundaries.
    </div>
  </div>

  <div class="rounded-xl bg-emerald-950/50 p-5 text-slate-100">
    <div class="text-xs uppercase text-emerald-300">Mitigations</div>
    <div class="mt-2 font-semibold">Control what goes in and what comes out</div>
    <div class="mt-2 text-sm">
      <ul class="list-disc pl-4">
        <li>Classify and minimise input data</li>
        <li>Use approved enterprise AI tools</li>
        <li>Review retention, training and access settings</li>
        <li>Apply anonymisation and access controls</li>
        <li>Check licensing and IP requirements</li>
      </ul>
    </div>
  </div>

</div>

<div class="mt-5 rounded-lg bg-cyan-950/50 p-3 text-sm text-cyan-100">
  Follow your organisation's data-classification, privacy
  and intellectual property policies.
</div>

---

## 4 · Fairness & Ethics

<br><br><br>

<div class="mt-5 grid grid-cols-3 gap-4">

  <div class="rounded-xl bg-rose-950/50 p-5 text-slate-100">
    <div class="text-xs uppercase text-rose-300">Risks</div>
    <div class="mt-2 font-semibold">Models can reproduce and amplify social biases</div>
    <div class="mt-2 text-sm">
      <ul class="list-disc pl-4">
        <li>Bias and discrimination</li>
        <li>Stereotype amplification</li>
        <li>Homogenisation of perspectives and outputs</li>
      </ul>
    </div>
  </div>

  <div class="rounded-xl bg-amber-950/50 p-5 text-slate-100">
    <div class="text-xs uppercase text-amber-300">What could go wrong</div>
    <div class="mt-2 font-semibold">Unequal treatment becomes systematic</div>
    <div class="mt-2 text-sm">
      An AI screening tool consistently ranks otherwise
      equivalent candidates differently based on gender,
      ethnicity or other protected characteristics.
    </div>
  </div>

  <div class="rounded-xl bg-emerald-950/50 p-5 text-slate-100">
    <div class="text-xs uppercase text-emerald-300">Mitigations</div>
    <div class="mt-2 font-semibold">Test for unequal outcomes</div>
    <div class="mt-2 text-sm">
      <ul class="list-disc pl-4">
        <li>Evaluate representative and diverse datasets</li>
        <li>Run counterfactual and subgroup tests</li>
        <li>Measure outcomes across relevant groups</li>
        <li>Document limitations and known biases</li>
        <li>Keep human oversight in sensitive decisions</li>
      </ul>
    </div>
  </div>

</div>

---

## 5 · Human & Organizational Risks

<br><br><br>

<div class="mt-5 grid grid-cols-3 gap-4">

  <div class="rounded-xl bg-rose-950/50 p-5 text-slate-100">
    <div class="text-xs uppercase text-rose-300">Risks</div>
    <div class="mt-2 font-semibold">People delegate too much to AI</div>
    <div class="mt-2 text-sm">
      <ul class="list-disc pl-4">
        <li>Over-reliance and automation bias</li>
        <li>Loss of critical thinking and skills</li>
        <li>Unclear accountability</li>
        <li>Insufficient human oversight</li>
      </ul>
    </div>
  </div>

  <div class="rounded-xl bg-amber-950/50 p-5 text-slate-100">
    <div class="text-xs uppercase text-amber-300">What could go wrong</div>
    <div class="mt-2 font-semibold">Human judgement becomes a rubber stamp</div>
    <div class="mt-2 text-sm">
      An employee accepts an AI-generated recommendation
      without checking it, assuming the system is more accurate.
      Nobody takes ownership when the decision causes harm.
    </div>
  </div>

  <div class="rounded-xl bg-emerald-950/50 p-5 text-slate-100">
    <div class="text-xs uppercase text-emerald-300">Mitigations</div>
    <div class="mt-2 font-semibold">Keep humans accountable</div>
    <div class="mt-2 text-sm">
      <ul class="list-disc pl-4">
        <li>Define clear ownership and accountability</li>
        <li>Establish human review checkpoints</li>
        <li>Train users on AI limitations</li>
        <li>Maintain independent decision-making skills</li>
        <li>Audit outputs and decisions periodically</li>
      </ul>
    </div>
  </div>

</div>

<!-- https://www.tio.ch/dal-mondo/attualita/1951239/rapporto-guerra-intelligence-nave-chatbot -->

---

## Real-world examples of GenAI risks


<div class="mt-5 text-sm">

| Category | What happened | Article |
|:--|:--|:--|
| **Reliability & Information Integrity** | Deloitte delivered a $440,000 government report containing AI-generated fabricated references and citations. | [The Guardian](https://www.theguardian.com/australia-news/2025/oct/06/deloitte-ai-report-australian-government-refund) |
| **Security & Misuse** | A prompt injection vulnerability in Microsoft 365 Copilot could expose confidential information without user interaction. | [SC Media – EchoLeak](https://www.scworld.com/) |
| **Privacy, Data & IP** | Samsung employees uploaded confidential source code and internal information to ChatGPT. | [OECD AI Incidents Monitor](https://oecd.ai/en/incidents) |
| **Fairness & Ethics** | Bloomberg testing found racial and gender biases in AI-generated recruitment recommendations. | [Bloomberg](https://www.bloomberg.com/) |
| **Human & Organizational Risks** | An intelligence report allegedly misidentified a Chinese vessel after an analyst relied on an AI chatbot. | [Ticinonline](https://www.tio.ch/dal-mondo/attualita/1951239/rapporto-guerra-intelligence-nave-chatbot) |

</div>

<div class="mt-6 rounded-lg bg-slate-800/60 p-4 text-sm text-slate-200">
  These are not hypothetical risks: generative AI failures and misuse have already created real-world security, financial, reputational and operational consequences.
</div>

---
layout: center
class: text-center
background: '#101827'
---

<div class="text-sm uppercase tracking-widest text-cyan-300">Recap</div>

# LLMs are powerful plausible text generators — not automatically verified

<div class="mx-auto mt-8 grid max-w-4xl grid-cols-3 gap-4 text-left text-white">
  <div class="rounded-xl bg-white/10 p-5"><div class="text-cyan-300">Choose</div><div class="mt-2">Data · cost · task fit</div></div>
  <div class="rounded-xl bg-white/10 p-5"><div class="text-cyan-300">Shape</div><div class="mt-2">Prompt · examples · tools</div></div>
  <div class="rounded-xl bg-white/10 p-5"><div class="text-cyan-300">Protect</div><div class="mt-2">Verify · minimise · confirm</div></div>
</div>

---

## Next lesson ·  From chat to workflows

<br><br><br>

<div class="mt-8 grid grid-cols-2 gap-4">
  <div class="rounded-xl bg-slate-800 p-5 text-slate-100"><div class="text-xs uppercase tracking-wider text-slate-300">L2</div><div class="mt-2 text-xl font-semibold">Automations</div><div class="mt-2 text-sm opacity-70">Human + LLM, workflow or agent?</div></div>
  <div class="rounded-xl bg-cyan-950/50 p-5 text-slate-100"><div class="text-xs uppercase tracking-wider text-cyan-300">Build toward</div><div class="mt-2 text-xl font-semibold">A working process</div><div class="mt-2 text-sm opacity-70">n8n, evaluation and human review</div></div>
</div>

---
---

# References

<div class="mx-auto mt-6 max-w-3xl text-left">

- Andrej Karpathy, [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g)

</div>
