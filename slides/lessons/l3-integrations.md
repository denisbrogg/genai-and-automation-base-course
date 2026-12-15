---
theme: default
colorSchema: dark
title: Integrations
info: Chapter 3/5 - Integration
transition: slide-left
---

<div class="absolute inset-0 -z-10 bg-slate-900"></div>
<div class="relative z-10 text-white">
  <div class="text-sm uppercase tracking-widest text-cyan-300">GenAI Course - Lesson 03</div>
  <h1 class="mt-16 text-2xl font-bold">Code Integration</h1>
  <h2>AI Engineering Primer</h2>
  <div class="mt-10 flex items-center gap-3 text-lg">
    <span class="rounded-full bg-white/10 px-4 py-2">Evolution of code</span>
    <span class="text-slate-400">→</span>
    <span class="rounded-full bg-white/10 px-4 py-2">Navigate the OpenAI API</span>
    <span class="text-slate-400">→</span>
    <span class="rounded-full bg-white/10 px-4 py-2">Live Coding Session</span>
  </div>
</div>

<div class="absolute bottom-10 right-14 text-sm text-slate-400">Denis Broggini - 2026</div>

---

## Evolution of Code

<br>
<img src="./l3-code-integr/karpathy-ycomb.png" class="mx-auto max-h-90" />
<br>
Source: <a href="https://www.youtube.com/watch?v=LCEmiRjPEtQ">Software is changing (again) - A. Karpathy @ Y Combinator - Jun 2025</a>


<!-- Karpathy's talk summary in key points; connect the ideas to practical coding with an LLM rather than treating it as a separate general talk. -->

---

## OpenAI Library (Python)

<br>

Resources:

- https://platform.openai.com/chat/edit?models=gpt-6.3-astra
- https://developers.openai.com/api/docs/guides/text
- https://developers.openai.com/api/docs/guides/structured-outputs?api-mode=responses
- https://www.anthropic.com/research/building-effective-agents

---
layout: two-cols
---

## Coding Session

<br>
<br>

#### Building Blocks

<br>


1. Simple LLM Call
2. Structured output example


::right::

<br>
<br>
<br>

#### From Lesson 2: Automations

<br>


"Read the incoming emails. Spam or phishing emails are ignored. Requests of support are answered with an agent, request of refund under 50 CHF are automatically executed, otherwise they are inserted in the system waiting for human approval. Lastly, potential lead emails are sent to our sales representative."

<!-- whiteboard session with tns -->

3. Vanilla implementation
4. Langgraph implementation
5. Comparison
