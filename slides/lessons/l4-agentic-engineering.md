---
theme: default
colorSchema: dark
title: Agentic Engineering
info: Chapter 4/5 - Agentic Engineering
transition: slide-left
---

# Chapter 4/5 - Agentic Engineering

---

## Recap L1-L2-L3

<!-- Show the same task at three levels: prompt, n8n workflow and Python/API pipeline. -->

---

# Part 1 - Theory

<!-- Fit the agent/tool vocabulary and spec-driven development into the planned 30 min theory block; keep product-specific details brief. -->

---

## Coding Agents

<!-- Define an agentic coding assistant and its interaction loop at a high level; distinguish it from autocomplete and a chat-only assistant. -->

---

## Tools

<!-- Claude Code, Copilot, Cursor, Antigravity: compare interaction model, IDE/terminal access, approval controls and fit. Keep product details current and avoid a feature-by-feature catalogue. -->

---

## Agent Loop

<!-- Context, tools, file edits and command execution; explain permissions, review diffs and run tests rather than trusting changes blindly. -->

---

## Concepts

<!-- Brief vocabulary tour: tools, MCP, skills, hooks and subagents. Define each at a high level, note that implementations vary by product, and avoid promising a hands-on for each. -->

---

## MCP

<!-- Name and one-sentence purpose: a protocol for connecting AI applications to external tools/data. No setup or deep dive; explicitly outside the course scope. -->

---

## Vibe Coding vs. SDD

<!-- Contrast starting from an informal prompt with agreeing on requirements, constraints and acceptance criteria first. Show a tiny example spec for the survey-analysis app. -->

---

## Spec

<!-- Placeholder: define the smallest useful web app, its inputs/outputs, non-goals and a testable "done" checklist before asking the coding agent to implement it. -->

---

# Part 2 - Hands-on

<!-- Apply the preceding spec and coding-agent workflow to one small app prototype. -->

---

## App

<!-- 70 min guided exercise: build a small web app that calls an LLM and presents a useful view/query over the anonymized survey-analysis results. Keep the scope to one happy path plus basic input/error handling; provide a starter project and preconfigured environment if setup time is a risk. -->

---

## Build

<!-- Plan -> inspect generated changes -> run -> test -> refine. Instructor provides a known-good starting repository/template if setup would consume too much time. -->

---

## Test

<!-- Test normal and empty/invalid input; inspect API errors; verify secrets are environment variables; check that raw survey responses are not exposed unintentionally. -->

---

# Part 3 - Future of SW Engineering

<!-- Transition from the prototype to how AI changes software engineering work. -->

---

## Impact

<!-- Discuss changing tasks and skills, not "developers are obsolete": specification, review, testing, architecture, debugging and domain knowledge. -->

---

## Production

<!-- Brainstorm what is missing: authentication/authorization, privacy, observability, evaluation, reliability, cost controls, maintenance and ownership. Clearly distinguish prototype from production. -->

---

## Recap & Next Steps

<!-- Recap the course and leave room for feedback or assessment logistics. -->

---