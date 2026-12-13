# AI Agent Engineering

**English edition · V2 · 14 modules · 56 lessons · 31 interactive labs**
[Português](../README.md) · [Download both editions as a ZIP](https://github.com/verissimonathan/agentic-systems-engineering/archive/refs/heads/main.zip) · [English HTML source](index.html) · [Python workshop](ada.py)

How does an agent resume after a crash without sending the same report twice? Which memories can it use? What happens when the agent runs another AI program such as Claude Code or Codex?

Follow a request through **Agentic Chat** to study the *harness*, the software that prepares context, coordinates the model, checks tool calls and verifies the effects of each action.

![Course home page with the 14 modules and a map of Agentic Chat components](preview.png)

## Getting started

1. Download and extract the ZIP. Open **en/index.html** in a browser. The GitHub file viewer displays the HTML source.
2. Start at lesson 1 for the whole case study or go straight to lesson 5 for the harness.
3. Predict what will happen before changing a lab control. Compare the result with the TypeScript excerpts in the lesson.
4. Solve the exercise, compare your solution and mark the lesson complete. Use the 56 flashcards for review.
5. In lessons 53–56, run the Python project and extend it against the acceptance tests.

The course works **offline**, with no server, AI account or packages to install. Keep the folder structure intact to switch between English and Portuguese at the current lesson. GitHub links, papers and online documentation need an internet connection. Links to the original private codebase require access to that repository.

Progress and notes stay in local browser storage when available, separately for each language. Use **Download notes** to save a Markdown copy before changing browsers, moving files or clearing local storage.

**Audience and prerequisites.** Familiarity with programming, APIs and SQL helps. Product examples are in TypeScript. The workshop uses Python. Allow roughly 40–59 hours if you read the code, complete the exercises and implement the extensions.

## Choose a learning path

| Goal | Lessons |
| --- | --- |
| Understand the harness and its limits | 1, 5, 6, 9–12, 33–36 |
| Investigate context and memory | 13–20, 49 |
| Study permissions and isolation | 21–24, 29–32, 41–44 |
| Diagnose production failures | 45–52 |
| Build a small replica | 53–56 |

## Curriculum

| Module | Lessons | What you will investigate |
| --- | --- | --- |
| 01 · Agent fundamentals | 01–04 | People, agents, conversations, executions and environments |
| 02 · Harness engineering | 05–08 | Who prepares a request, accepts an action and verifies delivery |
| 03 · Agent loop | 09–12 | State transitions, repeated actions, continuation and corrections |
| 04 · Context engineering | 13–16 | Prompt assembly, token budgets, compaction and caching |
| 05 · Memory engineering | 17–20 | Scope, evidence, contradictions, retrieval and forgetting |
| 06 · Tools, MCP and skills | 21–24 | Discovery, contracts, approvals and reusable procedures |
| 07 · Inference and models | 25–28 | APIs, CLIs, judges, costs and fallback paths |
| 08 · Sandboxes and runtime | 29–32 | Connected computers, Linux users, resources and worktrees |
| 09 · Nested harnesses | 33–36 | Two loops, reusable sessions, compaction and reconnection |
| 10 · Multi-agent orchestration | 37–40 | Routing, consultations, missions, parallelism and routines |
| 11 · Identity and governance | 41–44 | Instruction origin, confidentiality and version-bound approval |
| 12 · Durable execution | 45–48 | Outbox, queue fairness, crash recovery and replay |
| 13 · Evals and observability | 49–52 | Memory effectiveness, cost per success, latency and regression tests |
| 14 · Build your platform | 53–56 | A runnable agent and ten acceptance criteria for your extended implementation |

## Labs to try

- **Lesson 5 — inside a run.** Inspect Lia’s request, model events, tool call and the result Ada produces.
- **Lesson 15 — context inspector.** Divide tokens among the system prompt, skills, tools, memory, history and results. Find where the input stops fitting.
- **Lessons 17 and 18 — memory.** Record a statement, contradict it, switch agents and check who can retrieve the fact.
- **Lessons 34 and 36 — sessions.** Change session age, input size and disconnection time. Compare resuming work with starting fresh.
- **Lessons 51 and 52 — operations.** Diagnose three latency incidents and evaluate a candidate release against quality, cost and policy criteria.

The labs use fictional data and simplified rules. The course includes a glossary, worked solutions, interactive diagrams and comparative reading about LangGraph, Letta, OpenClaw, CrewAI, Temporal and agent SDKs.

## Workshop · Pocket Ada

The [English ada.py](ada.py) is the same file offered inside the English course. Use **Python 3.10 or later** with the standard library. The program uses SQLite in a temporary folder and recreates its data on each run.

From the extracted repository root, run the commands below. On Windows, use `py` instead of `python3` if needed.

```bash
python3 en/ada.py 1
python3 en/ada.py 11
python3 en/ada.py 12
```

| Stages | Experiment |
| --- | --- |
| 1–4 | Observe a deterministic model, bound the loop, validate tools and persist the request |
| 5–8 | Select context, filter memories, search by terms and simulate a computer |
| 9–10 | Check a version-specific approval and consult another agent with a depth limit |
| 11 | Interrupt the worker after recording the receipt and resume without duplicating the effect |
| 12 | Run nine automated tests. This is also the default when no stage number is supplied |

In stage 11, **crash after effect** is intentional. Expect the final state `done` and one receipt for `r1`. In stage 12, look for `OK` in the test summary.

The replica uses a deterministic model, a simulated computer and a local destination. It never executes model-supplied commands and provides no real process isolation. The capstone asks you to extend this foundation to test concurrency, recovery, authorization and external effects.

## Source and license

Independent study of [verissimonathan/agentic-chat at revision 7a1bc50](https://github.com/verissimonathan/agentic-chat/tree/7a1bc507dfc32ae6a74cffd37d7c7f92da78576e). The HTML embeds excerpts from the original code and links to source lines, tests and architecture decisions in that revision. Lia, Ada, Ivo and the exercises are teaching examples.

Based on agentes.chat by AGENTESCHAT, LLC (https://agentes.chat)

agentes.chat — Copyright (C) 2026 AGENTESCHAT, LLC and contributors.

Distributed under **AGPL-3.0-only** with the original project’s additional terms. See [LICENSE](../LICENSE), [NOTICE](../NOTICE) and [TRADEMARKS.md](../TRADEMARKS.md). This independent educational material is not an official publication of AGENTESCHAT, LLC.
