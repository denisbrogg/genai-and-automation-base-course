---
theme: default
colorSchema: dark
title: Integrations
info: Chapter 3/5 - Integration
transition: slide-left
---

# Chapter 3/5 - Integration

---

## Recap

<!-- Trace one response through the workflow; identify what the platform handled and what the developer still needs to specify. -->

---

# Part 1 - Coding 3.0

<!-- Connect AI-assisted coding ideas to the API and Python practice in this lesson. -->

---

## Karpathy's talk summary in key points

<!-- Karpathy's talk summary in key points; connect the ideas to practical coding with an LLM rather than treating it as a separate general talk. -->

---

## Chat vs. API

<!-- Compare explicit messages/context, programmatic inputs/outputs, credentials, cost, latency and control. Connect the API to the coding work in this lesson. -->

---

## OpenAI Library (Python)

<!-- Short code-along: environment, package, client, messages, response. Use environment variables for secrets; do not print or commit keys. -->

---

## Context

<!-- Build on the initial call: system/developer/user instructions as applicable, conversation state, structured output, streaming, and handling incomplete/error responses. -->

---

## Practice

<!-- Incremental code-along: pass one anonymized response and the L1 prompt to the API; inspect and validate the returned structured result. -->

---

# Part 2 - Building Effective Agents

<!-- Read selected ideas from Anthropic's Building Effective Agents: start with the simplest adequate system, compose clear steps, evaluate, and add complexity only when needed. Relate concepts to the survey workflow. -->

---

## Tool Calling

<!-- Define tool schema, model request, application-side execution and result handoff. Emphasize that the model requests a tool; application code controls execution. -->

---

## Practice

<!-- 80 min code-along using a prepared notebook, interleaved with short explain-then-implement steps: load a small anonymized/synthetic dataset; call the model; validate structured outputs; optionally expose one bounded tool (e.g. aggregate counts); summarize results; save/export a report. Include error handling and a quick evaluation check. -->

---

## Review

<!-- Check outputs against source responses, handle failures/rate limits, estimate call costs, keep secrets out of notebooks/repositories, and avoid sending identifiable responses without approval. -->

---

# Recap & Next Steps

<!-- The pipeline is ready to be exposed through a small web app in L4. -->

---