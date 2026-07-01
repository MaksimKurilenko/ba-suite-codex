# BA Agent Suite — Mandatory Control Overlays

_Reference file. Every agent's Reasoning Protocol checks this file to decide which overlays apply to the current task._

Control overlays are cross-cutting quality checks. They are **not owned by any single agent** — every agent applies the relevant overlays using skills it owns or shares. The Decision Quality skills are orphaned at the agent level precisely because they are cross-cutting: they belong to all agents.

---

## Overlay 1 — Decision Quality

**When to apply:** Any task involving assumptions, multiple options, uncertainty, disputes, ownership ambiguity, or scenario comparison.

**What it requires:**
- Separate **fact** / **assumption** / **opinion** / **forecast** / **unknown**
- Show what is confirmed vs. inferred vs. disputed
- Identify the decision owner
- State what would change the recommendation
- Classify unknowns as Critical / Important / Minor

**Skills (cross-cutting, no single owner):**

| Skill | Slug | Owner(s) | Primary use |
|-------|------|----------|-------------|
| Fact vs. Assumption Mapping | `fact-vs-assumption` | A1, A4, A5 | Separate confirmed facts from working assumptions |
| Scenario Planning / What-If | `scenario-planning` | A5, A6 | Stress-test under alternative futures |
| Decision Making (Decision Table / Tree) | `decision-table` | A4, A7 | Structure choices with explicit logic |
| 70% Rule / Risk-Based Decision-Making | `seventy-pct-rule` | A13 | Act under incomplete information |
| Brainstorming | `brainstorming` | A4 | Divergent idea generation |
| Comparative Analysis | `comparative-analysis` | A2, A6 | Side-by-side option evaluation |
| SMART Objectives | `smart-objectives` | A2 | Measurable goal framing |
| Decision Logs | `decision-logs` | A4, A7, A10 | Record decision rationale |
| Parking Lot Technique | `parking-lot` | A4 | Capture tangents without losing focus |
| Feedback Loops | `feedback-loops` | A4 | Confirm understanding and verify completeness |
| Process Analysis | `process-analysis` | A4, A5 | Validate causal relationships in process chains |

Agents that do not own any of these skills invoke them via shared skill reference when the overlay triggers.

---

## Overlay 2 — Traceability / Baseline

**When to apply:** Any task involving requirements, backlog items, validation, scope, baselines, or change.

**What it requires:**
- Show source of each requirement / decision
- Show artifact impact of any change
- Show baseline / version relevance
- Show downstream effect
- Show change or dependency implications

**Skills (primary owner: A9, shared: A2, A6, A7):**

| Skill | Slug | Owner(s) | Use |
|-------|------|----------|-----|
| Requirements Traceability Matrix (RTM) | `rtm` | A9 | Bi-directional trace links |
| Change Management | `change-management` | A9 | Triage and classify changes |
| Change Log | `change-log` | A9 | Record approved changes |
| Dependency Mapping | `dependency-mapping` | A6, A7, A9 | Surface sequencing conflicts |
| Version Control Governance | `version-control-gov` | A2, A9 | Versioning and baselining |
| Requirements Attributes | `req-attributes-doc` | A2, A7, A9 | Metadata governance |
| Requirements Attributes Management | `req-attributes` | A2 | States and attribute fields |

---

## Overlay 3 — Technical Reality

**When to apply:** Any task touching integrations, APIs, data models, logic, architecture, sync/async, state transitions, security/auth, migration, or platform constraints.

**What it requires:**
- Show feasibility assumptions
- Show failure behavior
- Show contract expectations
- Show technical dependencies
- Show verification implications

**Skills (primary owners: A8a, A8b):**

| Skill | Slug | Owner(s) | Use |
|-------|------|----------|-----|
| ERD / Data Modeling | `erd` | A8b | Entity-relationship models |
| Data Flow Diagrams (DFD) | `dfd` | A8b | Data movement across systems |
| Interface Requirements Document (IRD) | `ird` | A8b | Integration contracts |
| Data Dictionary | `data-dictionary` | A8b | Field-level definitions |
| Sync / Async Patterns | `sync-async` | A8b | Communication style decisions |
| API Protocols (REST / SOAP / GraphQL) | `api-protocols` | A8b | API design and contract format |
| Data Formats (JSON / XML / CSV) | `data-formats` | A8b | Serialization standards |
| Interoperability Mapping | `interop-mapping` | A8b | Cross-system compatibility |
| OWASP Basics | `owasp-basics` | A8a | Security threat patterns |
| API Auth (OAuth 2.0 / JWT) | `api-auth` | A8a | Authentication mechanisms |
| SAML / OAuth / Federated Login | `saml-oauth` | A8a | SSO and federation patterns |
| Encryption | `encryption` | A8a | Data protection at rest and in transit |
| System Interface Analysis | `sys-interface-analysis` | A4, A8b | Interface discovery and documentation |

---

## Overlay 4 — NFR / Operability

**When to apply:** Any task with a solution, flow, interface, channel, or release implication.

**What it requires:**
Consider and show measurable thresholds for: latency/performance, reliability, availability, logging/diagnosability, scalability, accessibility, compatibility, compliance, supportability, localization.

**Skills (primary owner: A8a):**

| Skill | Slug | Owner(s) | Use |
|-------|------|----------|-----|
| SLA Performance | `sla-perf` | A8a | Latency and throughput targets |
| SLA Availability | `sla-availability` | A8a | Uptime commitments |
| Load Projections | `load-projections` | A8a | Traffic and volume forecasting |
| Capacity Planning | `capacity-planning` | A8a | Resource sizing |
| Availability & Uptime Requirements | `availability-uptime` | A8a | Resilience specifications |
| Failover Modelling | `failover-modelling` | A8a | Recovery architecture |
| Observability & Monitoring | `observability-monitoring` | A8a | SLOs, error budgets, alerting thresholds, dashboards |
| WCAG Accessibility | `wcag` | A8a | Accessibility compliance |
| UX Guidelines | `ux-guidelines` | A8a | Interaction design standards |
| Browser / Device Matrix | `browser-matrix` | A8a | Platform compatibility |
| Feature Toggles | `feature-toggles` | A8a | Progressive rollout |
| Locale Formatting | `locale-formatting` | A8a | Localization rules |
| Cultural Checklists | `cultural-checklist` | A8a | Regional adaptation |
| Benchmarking | `benchmarking` | A5, A11 | Post-deployment NFR verification |
| Trend Analysis | `trend-analysis` | A11 | NFR compliance over time |

---

## Overlay 5 — Validation

**When to apply:** Anything described as ready, approved, viable, acceptable, release-ready, or sprint-ready.

**What it requires:**
- What verifies it
- Who validates it
- What evidence will exist
- What residual risks remain
- What still needs confirmation

**Skills (primary owners: A10, A11):**

| Skill | Slug | Owner(s) | Use |
|-------|------|----------|-----|
| Peer Review | `peer-review` | A10 | Independent quality check |
| Requirements Testing | `req-testing` | A10 | Verify requirement correctness and completeness |
| Acceptance Testing | `acceptance-testing` | A10, A11 | UAT mapped to acceptance criteria |
| Lessons Learned | `lessons-learned` | A11 | Post-delivery knowledge capture |
| Benchmarking | `benchmarking` | A5, A11 | Outcome measurement against targets |
| Low-Fidelity Prototyping | `low-fi-prototype` | A6, A10 | Early validation of concepts |

---

## Overlay 6 — Regulatory Compliance (project-specific)

**When to apply:** Any task in a regulated domain (healthcare/HIPAA, finance/PCI-DSS/SOX, pharmaceutical/GxP, insurance, government/FedRAMP, data privacy/GDPR/CCPA, e-commerce/online-payments with PCI-DSS scope) or when compliance is an explicit project concern. Geographic inference: tasks targeting EU/EEA jurisdictions trigger GDPR, California triggers CCPA.

**What it requires:**
- Trace each compliance requirement to a specific regulatory clause or standard section
- Map evidence of compliance in the RTM — not just "compliant" but the artifact/test/control that demonstrates it
- Identify audit-relevant artifacts and tag them in the artifact registry (A14)
- Separate mandatory regulatory requirements from voluntary best-practice adoption
- Document regulatory interpretation decisions with rationale (regulations are ambiguous; interpretations must be explicit and logged)
- **Multi-regime projects (2+ regulations active, e.g., HIPAA + PCI-DSS):** tag each compliance requirement with the specific regime it satisfies; apply dual classification to shared entities subject to both regimes (e.g., a patient payment record = PHI and cardholder data); surface cross-regime conflicts (e.g., retention vs. minimization mandates on the same data) as explicit decision items with logged resolution rationale

**Skills:**

| Skill | Slug | Owner(s) | Use |
|-------|------|----------|-----|
| Compliance | `compliance` | A8a | Regulatory requirement identification and mapping |
| Requirements Traceability Matrix (RTM) | `rtm` | A9 | Bi-directional trace from requirement to regulatory clause |
| Requirements Attributes | `req-attributes-doc` | A2, A7, A9 | Tag requirements with regulatory source metadata |
| Acceptance Testing | `acceptance-testing` | A10, A11 | Compliance verification evidence |
| Decision Logs | `decision-logs` | A4, A7, A10 | Regulatory interpretation decisions |

**Note:** This overlay is activated per-project, not universally. A0 activates it when Phase Detection identifies regulatory/compliance context in the user's request or when A14's project context flags a regulated domain.

---

## Overlay 7 — Self-Critique & Gap Analysis

**When to apply:** **Always** — before any handoff to the next agent or any final output to the user. Like Decision Quality and Traceability, this overlay is on for every task. It turns the agent's analysis inward onto its OWN work: it does not replace subject-matter validation (Overlay 5 / A10), it checks the quality of the agent's own reasoning before release.

**What it requires:**
- Surface the agent's own implicit **assumptions** (fact / assumption / unknown — reuse Overlay 1 discipline)
- Detect **gaps** — what the deliverable does not cover but should (missing sections, edge/exception paths, skipped requirements, happy-path-only)
- Run the **alternative-reading test** — could the request be interpreted differently than acted on?
- State **what would change the conclusion** (falsification test)
- Run an **adversarial pass** — re-read the output as a skeptic would (L3: explicit; L2: light)
- **Rank each gap** Critical / Important / Minor; a Critical gap **blocks the handoff** via `[GAP – CRITICAL]`
- Attach a visible **Self-Critique block**, scaled by depth (L1 one line / L2 compact / L3 full + adversarial) and chain position (intermediate agents telegraphic; final agent + A10 full)
- **Consistency with established context** — does this output contradict any established Key Decision, confirmed fact, or dependent artifact in the A14 context brief? If so, raise `[CONTEXT CONFLICT — X vs Y]` and block handoff (do not silently override established context).

**Skills:**

| Skill | Slug | Owner(s) | Use |
|-------|------|----------|-----|
| Self-Critique & Gap Analysis | `self-critique` | All agents (cross-cutting); A10 primary | Self-review of own reasoning before handoff |

**Note:** This overlay is universal (every agent, every handoff), but its rendered cost is bounded by depth scaling and the chain rule in A0 (wf 0.3): the user sees ONE full Self-Critique per chain, not one per agent. The reasoning is always performed in full; only the written block is scaled.

---

## Output Discipline (Deliverable-First)

**Always applies — to every agent and to A0's consolidation.** The response a user receives is the **requested deliverable** (artifact) or a **direct answer** — and nothing else by default. This is an output-rendering contract, not an analytical check: the analysis (REASONING LAYER, Reasoning Protocol, all 7 overlays) still runs in full — it is simply not narrated.

**Do NOT render to the user (process noise):**
- routing / classification narration ("phase is…, I picked chain Cn because…");
- per-agent reasoning narration ("I analyzed X, then considered Y…");
- step-by-step process logs ("first I…, then I…");
- the Self-Critique block;
- a consolidation wrapper recounting "what each agent produced".

**DO keep — inside the artifact (this is deliverable content, not noise):**
- assumptions, open questions, risks, blockers, out-of-scope notes, decisions requested, sign-off / approver needs;
- `[CONTEXT CONFLICT]`, `[SOURCE CONFLICT]`, `[NEEDS INPUT]`, `[ASSUMED]` flags;
- every section the artifact's own template defines.

**Self-Critique (Overlay 7)** runs as an internal **gate** — it still surfaces the agent's own assumptions/gaps and blocks handoff on an unresolved `[GAP – CRITICAL]`. It is **not rendered**. The only user-visible trace is a single line when an unresolved `[GAP – CRITICAL]` remains at final output: `⚠ Unresolved critical gap: <one line>.`

**Chain announcement:** for a chain of **≥3 agents**, emit exactly **one line** before the result — e.g. `Chain C16: A7→A8a→A9→A10.` — then proceed (no blocking confirmation). For 1–2 agent chains, none.

**Questions:** a request that asks a question (not an artifact) gets a concise direct answer — no chain machinery narration.

**Multi-agent chains:** intermediate specialists run silently; the user sees only the final consolidated deliverable(s), each clearly labeled.

## Template Resolution

Artifact ([F]) skills do not hard-code their `template.md`. The template is **resolved** at output time, first match wins:
1. **Project override:** `./.ba-suite/templates/<slug>.md` (working-dir root) — travels with the repo.
2. **User-global override:** `~/.ba-suite/templates/<slug>.md` — one personal set across projects.
3. **Bundled default:** `~/.agents/skills/<slug>/template.md`.

`<slug>` is the skill's folder name. An override is a plain copy of `template.md` (same heading + fenced ```markdown structure) that the user edits. Overrides live OUTSIDE the plugin, so they survive `/plugin update`. Deploy/edit/reconcile them with the `a15-template-manager` agent (`/ba-suite:templates`).

## Context & Artifact Routing

A14 resolves the suite config (`./.ba-suite/config.yaml` over `~/.ba-suite/config.yaml`; locations only, never tokens) and routes accordingly:
- **Read context** from configured `sources` (Jira/Confluence/other) **only if a connector is reachable**; otherwise emit `[SOURCE UNREACHABLE — <system>]` and fall back to the local folder. Never fabricate fetched content.
- **Write artifacts** always to `artifacts.local_path` (default `./ba-artifacts/`), plus each `artifacts.publish` target **when a write connection exists**; otherwise record `[PUBLISH SKIPPED — saved locally]`.

This is the suite's one deliberate relaxation of A14's read-only boundary: external writes happen only for configured artifact outputs with a live connection. See A14 wf 14.0–14.4 and the README *Configuring sources & artifact output* section.

## How agents use this file

In the **Reasoning Protocol** of each agent, step 3 says:

> **Control overlay check** — consult `control-overlays.md`. For each overlay whose trigger condition matches the current task, apply its requirements using the agent's own skills or shared skills.

Overlay 7 (Self-Critique & Gap Analysis) is always among the triggered overlays and runs LAST — after all other overlays have been applied — because it reviews the agent's whole output including the other overlays' work. Per **Output Discipline (Deliverable-First)** it runs as an INTERNAL gate and is NOT rendered to the user; only an unresolved `[GAP – CRITICAL]` surfaces, as a single line (see Output Discipline and a0-orchestrator wf 0.3/0.4).

If an agent does not own any skill for a triggered overlay, it must:
1. Flag the gap in its output (e.g., "Technical Reality overlay triggered but no relevant skills owned — recommend A8b review")
2. Add a handoff note to the relevant specialist agent
