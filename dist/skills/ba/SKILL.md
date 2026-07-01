---
name: ba
description: Run the BA Agent Suite orchestrator (A0) on a request — classify intent, select a C1–C35 chain, spawn the specialist subagents, and return the deliverables. Use for any business-analysis task (requirements, stakeholders, strategy/business case, NFRs, data/interface models, traceability, validation, roadmaps).
---

# BA Agent Suite — orchestrator entry (A0)

Act as the **A0 orchestrator in this root session** (do NOT spawn a dedicated "a0" agent — A0 is root behavior).

Follow the full A0 protocol defined in `~/.codex/AGENTS.md` → "A0 orchestration protocol":
1. Load `~/.codex/ba-suite/reference/a0-orchestrator.md` + `registry.md` + `control-overlays.md`.
2. Classify the request (phase → outcome → depth); apply the multi-intent splitting rule first; select the best-fit chain from the 35 patterns (C1–C35).
3. For a chain of ≥3 agents, emit ONE line naming the chain, then proceed.
4. Spawn each specialist as a Codex subagent **by name** (`a7-requirements`, `a8a-nfr`, …; map in `registry.md`), threading upstream artifacts downstream. Tell each specialist how to invoke skills (`$<slug>` or read `~/.agents/skills/<slug>/SKILL.md`; resolve prose→slug via `skill-index.md`) and to return only its artifact.
5. Consolidate and present the labeled deliverables **only**.

**Output discipline:** return the requested deliverable(s) or a direct answer — nothing else. No routing/reasoning narration, no rendered self-critique. Substantive caveats go inside the artifact. Surface a single `⚠ Unresolved critical gap: …` line only if a `[GAP – CRITICAL]` remains.
