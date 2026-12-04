---
layout: cover
marp: true
---

# Chapter 1/5 - Fundamentals

---

# Part 1 - Definitions

<!-- Audience gets to know AI and LLMs on a high level. Prefer intuitive diagrams over equations. -->

---

## What is AI

<!-- Define AI broadly; contrast rule-based systems with systems that learn from data. -->

---

## What is GenAI

<!-- Explain that generative models create new content from learned patterns; give a few modalities and examples. -->

---

## What are LLMs

<!-- Define large language models as models that generate/continue text, and clarify their strengths and limits at a high level. -->

---

## Anatomy of an LLM

<!-- Define token, tokenizer and tokenization; explain that tokens are not always whole words and token counts affect context and API cost. -->
<!-- Sketch the high-level path: text -> tokens -> embeddings -> transformer/attention -> output probabilities -> next-token generation. -->
<!-- Define inference, context window and temperature. Keep the explanation intuitive, without equations. -->

---

## Difference between LLMs

<!-- LLMs vs. SLMs, capabilities, trade-offs and representative examples; avoid implying that model size alone determines quality. -->

---

## Open Source vs. Closed Source

<!-- Clarify open weights vs. open source where relevant; compare control, hosting, cost, privacy and operational effort. -->

---

## Providers Comparison

<!-- Why would companies OS their LLM? Compare model quality, latency, cost, data handling, availability and ecosystem. -->

---

## Chat

<!-- Brief orientation here; revisit the API distinction hands-on in L3. -->

---

# Part 2 - Context Engineering

<!-- Introduce the idea that model results depend on the prompt and the information available at inference time. -->

---

## Prompting

<!-- Show how task, relevant context and desired output shape guide a response. -->

---

## In-context Learning (Prompt Engineering)

<!-- Cover task, context, constraints and output format; compare a weak and improved prompt; introduce zero-shot and few-shot examples. -->

---

## Common Tasks

<!-- Brief instructor demos: translation, summarization, drafting a document/presentation outline and brainstorming. Use these to show how the prompt changes with the desired output, not as separate long exercises. -->

---

## Survey

<!-- Keep the active exercise to 15-20 min: individually or in pairs, ask for a structured summary/category from one anonymized response; improve the prompt; compare outputs against a simple rubric (relevance, evidence, format). Use remaining practice time for group comparison, edge cases and discussion; one response is not enough to infer group trends. -->

---

## Retrieval Augmented Generation (RAG)

<!-- 20-second vocabulary mention only: retrieve relevant external information and provide it as context. Explicitly defer architecture and implementation. -->

---

## Tool Calling

<!-- One-sentence preview: the model can request a defined tool; the application executes it and returns the result. Detailed treatment is in L3. -->

---

# Part 3 - Risks

<!-- Frame risks as practical limitations to manage, not reasons to assume every output is unusable. -->

---

## Risks

<!-- Hallucinations, bias, unstable outputs and over-reliance; include verification and human review. -->

---

## Privacy

<!-- Brainstorm prompts: what data is sent to a provider? personal/confidential data, retention and training settings, consent, data minimization, anonymization, access control, provider terms and applicable policies. Avoid presenting this as legal advice. -->

---

## Good Practice

<!-- Do not paste secrets or sensitive data into unapproved tools; verify important claims; disclose AI assistance where required; use approved providers and human review for consequential decisions. -->

---

# Recap & Next Steps

<!-- Preview workflows and automation in L2. -->

---










