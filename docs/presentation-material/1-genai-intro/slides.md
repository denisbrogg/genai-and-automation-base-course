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

<!-- Single visual, Define AI broadly; contrast rule-based systems with systems that learn from data. -->

---

## What is GenAI

<!-- Explain that generative models create new content from learned patterns; give a few modalities and examples. -->

---

## What are LLMs

<!-- Define large language models as models that generate/continue text, and clarify their strengths and limits at a high level. -->

- Two files: weights and executor
- Pre-training: next token predictor trained on internet knowledge (quantity over quality, thousands of GPUs, days of training time, millions of dollars of compute cost)
- Fine-tuning: swap the training data used to train the same next token predictor, this time on curated examples made by humans (quality over quantity, less resources)
---

## Anatomy of an LLM

<!-- Define token, tokenizer and tokenization; explain that tokens are not always whole words and token counts affect context and API cost. -->
<!-- Sketch the high-level path: text -> tokens -> embeddings -> transformer/attention -> output probabilities -> next-token generation. -->
<!-- Define inference, context window and temperature. Keep the explanation intuitive, without equations. -->


---

## Difference between LLMs

<!-- LLMs vs. SLMs, capabilities, trade-offs and representative examples; avoid implying that model size alone determines quality. -->

---

## Open Source vs. Closed Source LLMs

<!-- Clarify open weights vs. open source where relevant; compare control, hosting, cost, privacy and operational effort. -->

Open Source: weights, architecture, code and paper are public for everyone to use, host and work on

Closed Source: weights, architecture, code and paper are proprietary, can be only used through API or chat web interface.

<!-- the above as a comparison table -->

---

## Providers Comparison

<!-- Compare model quality, latency, cost, data handling, availability and ecosystem. -->

<!-- could be a matrix with big tech US, chinese competitors, swiss / EU alternatives -->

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

<!-- Leave empty to engage with the audience and ask what they do everyday with context learning -->

---

## Common Tasks

- Summarization
- Translation
- Drafting document / email / presentation
- Brainstorming
- Meta-prompting
- ...

---

## Retrieval Augmented Generation (RAG)

<!-- two pictures horizontal, or single visual that fit into a slide -->

<!-- Wireframe of a phone with a question that makes sense for an internal search for a simple RAG usecase.-->

<!-- Simple sequence diagram  user query -> knowledge base search -> context retrieved -> answer -->

---

## Tool Calling (read)


<!-- two pictures horizontal, or single visual that fit into a slide -->

<!-- Wireframe of a phone with a question that triggers the weather tool and replies based on fresh data: "What is the weather today in Zurich?"-->

<!-- Simple sequence diagram  user query -> tool selection -> tool execution -> context retrieved -> answer -->

---

## Tool Calling (write)


<!-- same as above but make an example of a tool *doing* something like writing a file or sending an email -->

---

##  MCP

Service that provides a collection of tools

<!-- simple visual of MCP plugging into chat / agent -->
<!-- sequence diagram -->

---

##  Context Engineering: Practice

<!-- Navigate the chat interface, identify tools -->
<!-- Find the MCP section, explore servers, add one, make it do stuff e.g. email analysis -->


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

## References

- https://www.youtube.com/watch?v=zjkBMFhNj_g










