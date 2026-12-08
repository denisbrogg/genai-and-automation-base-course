---
theme: default
colorSchema: dark
title: Automations
info: Chapter 2/5 - Automations
transition: slide-left
---

# Chapter 2/5 - Automations

---

## Recap

<!-- Reuse the survey-analysis prompt from L1. Ask what changes when the same task must run reliably for many responses. -->

---

# Part 1 - In-app automations & connectors

## In-app Automations

<!-- Brief examples: scheduled tasks, built-in connectors and actions. Explain that availability and permissions vary by product. -->

---

# Part 2 - Custom Workflows

## LLM vs. Workflows vs. Agents

<!-- Compare predictable, predefined steps (workflow) with model-driven choices (agent); use simple decision examples and discuss when not to use an agent. -->

---

## Workflow

<!-- Trigger -> inputs -> transformations/LLM -> conditions -> outputs; introduce retries, errors and human approval as practical design concerns. -->

---

## n8n

<!-- Placeholder for a short guided tour: nodes, connections, credentials and execution history. -->

---

## Practice

<!-- 70 min code-along: take a small anonymized/synthetic survey dataset, trigger the flow, process responses with an LLM, validate/structure results, and produce a summary/report. Keep the workflow small enough to finish and inspect. -->

---

## Testing

<!-- Use representative edge cases; check malformed/empty responses, model failures, duplicate runs and whether the summary is supported by the inputs. Add human review before sharing results. -->

---

# Part 3 - Costs and Risks

## Costs and Risks

<!-- Brainstorm prompts: cost per run and volume, retries/loops, API credential storage, least privilege, data sent to third parties, retention, access to outputs, logging sensitive data, prompt injection through untrusted inputs, and human approval for consequential actions. -->

---

## Human Review

<!-- Identify decisions that need review; distinguish a useful prototype from a production workflow with monitoring, ownership and recovery procedures. -->

---

## Next: Python

<!-- Preview that L3 will implement the same core analysis pipeline in Python, making API calls and handling tools/context explicitly. -->

---

# Recap & Next Steps

<!-- Optional setup: ensure Python environment/API access is ready for L3; never put API keys in notebooks committed to source control. -->

---