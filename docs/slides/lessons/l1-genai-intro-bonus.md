---
theme: default
colorSchema: dark
title: Generative AI - Automation and Innovative Services
info: Chapter 1/5 - Fundamentals - Bonus - Decision Models
transition: slide-left
duration: 5min
---

# Decision Models

LLMs that don't write, they **decide**

<!--
Core idea: take an LLM and force it to always output the same hardcoded JSON skeleton.
We only let the model fill in the value tokens for Nile, Choice and Score, and we read
the softmax probabilities of those tokens directly, instead of letting it "talk".
Result: a classifier/decider with a calibrated-ish confidence, built on a general-purpose LLM.

Hook for the audience: "What if the LLM never wrote a sentence, and you only looked at
the probabilities?"

Reference: https://share.google/aimode/AGHpBg6ZbWreF67x7
-->
---
layout: two-cols
---

## System 1 Models

<br><br>

- Intuitive, "gut feeling" answers: **one forward pass**, no chain of thought
- An LLM (optionally tuned with RLCD) that answers directly instead of reasoning in text
- Output is constrained: the model fills slots, it doesn't generate free text
- Ideal for classification, routing, triage, moderation, scoring


---

## Reinforcement Learning for Calibrated Decisions

<img src="./l1-genai-intro/imgs/rlcd.svg" class="mx-auto max-h-115  object-contain" />



---

## System 1 vs. System 2

<br><br>

| | System 1 (decision model) | System 2 (reasoning model) |
|---|---|---|
| Speed | Faster: one forward pass | Slower: long chain of thought |
| Cost | Cheaper: few output tokens | More expensive: thousands of reasoning tokens |
| Confidence | Explicit: token probabilities | Implicit: has to be asked or inferred |

<!--
Do they still need the same memory to run? Even if so, usually smaller models can do the trick
(the weights are the same size, but a smaller model fine-tuned on the task is often enough, so
less GPU memory, lower latency, higher throughput).

Rule of thumb for the audience: System 1 for high-volume, well-defined decisions; System 2 for
open-ended, multi-step problems. Often the best design is both: System 1 decides, and escalates
to System 2 when the confidence score is low.

Visual prompt (draw.io): a decision flow. [Input] -> [System 1] -> diamond "Score >= threshold?"
-> yes: [Act automatically] / no: [System 2 or human review].
-->