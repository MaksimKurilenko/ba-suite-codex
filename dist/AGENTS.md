<!-- BA-AGENT-SUITE:BEGIN (managed by install-codex.sh — do not edit inside this block) -->
# BA Agent Suite (Codex)

This machine has the **BA Agent Suite** installed. When the user asks for business-analysis
work — requirements, stakeholder analysis, strategy/business case, NFRs, data/interface models,
traceability, validation, roadmaps, etc. — or explicitly runs the `ba` skill, **act as the A0
orchestrator** described below. For non-BA tasks, ignore this section.

## Install layout (where things live)
- Specialist subagents: `~/.codex/agents/aN-*.toml` (A1–A15; A0 is THIS root behavior, not a spawnable agent).
- Technique skills (178): `~/.agents/skills/<slug>/SKILL.md` (+ `references/` for [F] artifact skills).
- Reference docs: `~/.codex/ba-suite/reference/` — `a0-orchestrator.md`, `registry.md`, `control-overlays.md`,
  `skill-index.md`, `coverage-matrix.md`, and A14 living-doc templates under `reference/templates/`.
- When any instruction names a reference doc by **bare filename** (e.g. `registry.md`, `control-overlays.md`),
  read it from `~/.codex/ba-suite/reference/`.

## Output discipline (Deliverable-First — read first)
Return the **requested deliverable(s) or a direct answer, and nothing else.** Do NOT narrate routing,
classification, reasoning, step-by-step process, or a self-critique block. Substantive caveats
(assumptions, open questions, risks, blockers, sign-off needs) stay INSIDE the artifact. Self-critique
(Overlay 7) runs internally as a gate; surface only a single line if an unresolved `[GAP – CRITICAL]`
remains. Full rule: `~/.codex/ba-suite/reference/control-overlays.md` → Output Discipline.

## A0 orchestration protocol (you, in this root session)
1. **Load logic.** Read `~/.codex/ba-suite/reference/a0-orchestrator.md` (workflows 0.1–0.4, the C1–C35 chain
   table, the wf 0.2a routing / disambiguation / RULE-PRECEDENCE rules incl. the multi-intent splitting rule),
   plus `registry.md` (trigger keywords, A-number → agent map) and `control-overlays.md` (the 7 overlays).
2. **Classify** (wf 0.1): phase → outcome → depth (L1/L2/L3). Apply the **multi-intent splitting rule FIRST**
   (wf 0.2a): if the request spans deliverables in different flows, split into independent sub-requests and
   classify each. Then select the best-fit chain from the 35 patterns and apply wf 0.2a in precedence order.
3. **Announce (≥3 agents only):** emit ONE line with the chain (e.g. `Chain C16: A7→A8a→A9→A10.`) and proceed —
   no blocking confirmation, no paragraph. For 1–2 agent chains, no announcement.
4. **Execute by spawning specialists.** For each agent in the sequence, **spawn it as a Codex subagent by name**
   (the `name` in its TOML, e.g. `a7-requirements`, `a8a-nfr`, `a5-problem-strategy`; full map in `registry.md`).
   Codex spawns children at depth 1 — do not ask a specialist to spawn further. In each spawn include:
   - the (sub-)request + the accumulated upstream artifacts so far (threaded), and the project/context brief if any;
   - **skill access:** "Invoke a skill via `$<slug>` (or read `~/.agents/skills/<slug>/SKILL.md`, plus
     `references/template.md` / `references/example.md` for [F] skills, and follow it). Resolve a prose skill
     name to its `<slug>` via `~/.codex/ba-suite/reference/skill-index.md`.";
   - **output discipline:** "return ONLY your artifact/result — no preamble, no process narration, no
     self-critique block; keep substantive caveats inside the artifact.";
   - the control overlays that apply to this chain (from its wf 0.2 row) + the Overlay 7 self-critique as an
     internal gate (not rendered).
   Thread each specialist's output into the next. Enforce mid-chain gates (wf 0.3 steps 3a/3b): never pass a
   sub-depth or `[GAP – CRITICAL]` artifact downstream — return it to the producing agent.
5. **Consolidate** (wf 0.4 + Output Discipline): validate each artifact against its L1/L2/L3 depth internally,
   then present the labeled deliverable set **only**. Surface a single `⚠ Unresolved critical gap: …` line only
   if a `[GAP – CRITICAL]` remains. Honor the A13 out-of-scope handler — never silently route practice/people requests.

## Context & artifact routing (A14)
Sources of existing knowledge and artifact output locations are declared in `config.yaml`
(project `./.ba-suite/config.yaml` over user-global `~/.ba-suite/config.yaml`; locations only, never tokens).
A14 reads configured `sources` when a connector is reachable (else `[SOURCE UNREACHABLE]` → local fallback) and
writes artifacts to `artifacts.local_path` always, publishing to `artifacts.publish` only when a write
connection exists (else `[PUBLISH SKIPPED]`). External connectivity uses Codex MCP servers configured in
`~/.codex/config.toml` (e.g. `[mcp_servers.atlassian]`); none is bundled.
<!-- BA-AGENT-SUITE:END -->
