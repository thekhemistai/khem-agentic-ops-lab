# OpenClaw / Khem Case Study

**Related:** [[../README.md]] · [[workflow-map.md]] · [[../src/lead_triage.py]]

---

## Summary

Khem is my private agentic operations lab: an internal AI operator built around multi-agent delegation, memory, approval rules, browser/desktop tooling, and workflow protocols. It is not a public product and it is not a replacement for human judgment. It is the environment where I learn how agent systems actually behave under real work pressure.

The practical lesson is simple: AI value does not come from a model alone. It comes from the harness around the model: what it can see, what tools it can use, what it is allowed to change, how it remembers decisions, and where a human approval gate is required.

## Problem

Most AI demos assume a clean prompt, a clean answer, and a clean user. Real operations are messier:

- tasks arrive through chat, email, browser sessions, files, and half-finished notes
- the operator needs memory without leaking private context into every task
- browser and desktop tools fail in boring ways: stale tabs, login prompts, timeouts, and permission dialogs
- workers need bounded instructions or they burn time, tokens, and trust
- public actions need approval, while local prep work should keep moving

The lab exists to practice that real operating layer.

## System Shape

The operating pattern is:

1. Main operator receives rough intent.
2. The task is clarified only when the missing information changes risk.
3. Work is routed to the smallest useful lane: main operator, implementation worker, research worker, reviewer, memory worker, or security/risk worker.
4. Tools are used with narrow scope: files, browser, shell, local apps, memory, and external services only when needed.
5. The output is verified before it becomes a public action, client artifact, or durable memory.
6. Important results are written back to the correct source of truth.

## What I Built Around It

- A working operator identity and protocol system for deciding how work moves from intent to artifact
- Memory routing between live task state, project contracts, daily logs, and long-term notes
- Delegation rules for bounded worker agents instead of one giant context window doing everything
- Browser and desktop automation fallbacks for logged-in workflows, UI checks, and web research
- Approval boundaries around money, credentials, public messaging, account edits, and destructive actions
- Public-facing positioning through AiBusinessCopilot, which applies the same workflow thinking to small-business operations

## Why It Matters

Agentic AI is not only prompt writing. The hard parts are operational:

- keeping context clean
- choosing the right tool for the task
- separating private lab knowledge from client-safe output
- recovering when automation fails
- creating enough proof that a human can trust the result

That is the lane I am building in: operations-side AI systems that turn rough business problems into usable workflows.

## What I Would Improve Next

- Publish more public-safe demos that show the workflow pattern without exposing private infrastructure
- Add a small deployed LLM tool with a clear approval boundary
- Record a short walkthrough video of one workflow running end to end
- Build more GitHub-visible practice around tests, pull requests, and CI

## Takeaway

The strongest proof is not a title. It is an artifact someone can inspect. Khem/OpenClaw is the private lab; this repo is one public-safe window into the operating style behind it.

---

## See Also

- [[../README.md|Khem Agentic Ops Lab]]
- [[workflow-map.md|Lead triage workflow map]]
- [[../src/lead_triage.py|Lead triage script]]

