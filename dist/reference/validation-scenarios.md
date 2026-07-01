# BA Agent Suite — Validation Scenarios

_Generated: 2026-06-04. Five lifecycle-spanning scenarios used to verify end-to-end routing coherence._

---

## Scenario 1 — "Kick off analysis in a new domain"

**User request (example):** "I've just joined a digital-lending project. Here are the architecture docs and some meeting notes. Help me get up to speed and prepare for my first stakeholder sessions."

### A0 Orchestrator route

Intent signals matched: "new domain", "get up to speed", "understand the domain" → **A1**; implied need for planning and stakeholder context → **A2**, **A3**.

Ordered chain: **A1 → A2 → A3**

| Step | Agent | What it does in this scenario |
|---|---|---|
| 1 | A1 — Onboarding & Domain Immersion | Ingests architecture docs and meeting notes; produces domain brief, glossary, assumptions log, context diagram, and conversation-ready stakeholder briefing. |
| 2 | A2 — BA Planning & Governance | Uses domain brief to frame BA scope and objectives, select approach, build work plan, and define RM approach and KPI framework. |
| 3 | A3 — Stakeholder & Engagement | Uses domain brief (A1) and BA scope (A2) to enumerate stakeholders, build register, draw power/interest grid, assign RACI, create personas, and produce engagement and communication plan. |

### Key skills invoked

Domain Expansion [A], Document Analysis [A], Reverse Engineering [A], Fact vs. Assumption Mapping [A], Glossary [F], Context Diagrams [F], SMART Objectives [A], BA Project Plan [F], Requirements Attributes Management [F], Stakeholder Register [F], Onion Diagram [F], Personas [F], BA Communication Plan [F], Power/Interest Grid [F]

### End-to-end artifacts produced

- Domain brief (sector, processes, terminology)
- Controlled glossary
- Assumptions and facts log
- System capability summary and context diagram
- Conversation-ready stakeholder briefing
- BA scope and objectives statement
- Chosen BA approach document
- BA work plan / activity backlog
- RM approach document (states, attributes, prioritization scheme, versioning, DoR/DoD)
- KPI / metrics framework
- Stakeholder register
- Power/interest grid and RACI matrix
- User personas
- Engagement and communication plan

---

## Scenario 2 — "Elicit and document a new feature"

**User request (example):** "We need to add a real-time loan-status notification feature. I have the stakeholder list. Please prepare the elicitation sessions, run them, then write up the requirements."

### A0 Orchestrator route

Intent signals: "prepare elicitation", "write requirements", "user stories", "acceptance criteria" → **A4**, **A7** (plus A6 for feature decomposition).

Prior artifacts available: stakeholder register and personas (A3), domain brief and glossary (A1), RM approach (A2) — chain starts after those are available.

Ordered chain: **A4 → A6 → A7 → A8a / A8b**

| Step | Agent | What it does in this scenario |
|---|---|---|
| 1 | A4 — Elicitation | Plans sessions (interview product owner, workshop with dev and ops leads); generates tailored question sets; facilitates sessions; processes notes into structured elicitation summary, decision log, seed scenarios. |
| 2 | A6 — Solution & Feature Definition | Translates elicitation output into a feature list (real-time notification capability); builds initial epic/story backlog with dependency map; consolidates discovery. |
| 3 | A7 — Requirements Analysis & Documentation | Authors BRD/FRS; writes user stories with acceptance criteria; models process (BPMN); captures business rules; prioritizes with MoSCoW; maintains decision log and requirement attributes. |
| 4 | A8a — NFR Specification | Specifies notification delivery SLAs, availability requirements, push-auth security (JWT/OAuth), WCAG for notification UI. |
| 4 | A8b — Data & Interface Specification | Specifies notification event schema, API contracts (REST/webhook), CRUD matrix for notification entities, data dictionary. |

### Key skills invoked

Brainstorming [A], Parking Lot Technique [A], Decision Making (Decision Table/Tree) [A], Business Writing [F], Decision Logs [F], Feedback Loops [A], User Story Mapping [F], Dependency Mapping [A], BRD [F], FRS [F], User Stories [F], BPMN Notation [F], Business Rule Analysis [A], MoSCoW Prioritization [A], SLA definition (performance) [F], API Key / OAuth 2.0 / JWT [A], ERDs [F], Interface contracts [F]

### End-to-end artifacts produced

- Elicitation plan (question sets, agendas)
- Structured elicitation summary (decisions, open questions, assumptions)
- Feature list and initial epic/story backlog with dependency map
- Consolidated discovery document
- BRD and FRS
- User stories with acceptance criteria
- BPMN process model
- Business rule catalogue
- Prioritized requirements backlog
- Performance & notification SLA requirements
- Security requirements (auth patterns, encryption)
- WCAG compliance checklist
- ERD (notification entities)
- Interface contracts and API specification (REST/webhook)

---

## Scenario 3 — "Assess an incoming change request"

**User request (example):** "The business wants to add multi-currency support to the lending platform. This was not in scope. Please assess the impact and route the change."

### A0 Orchestrator route

Intent signals: "change request", "impact analysis", "what does this change affect" → **A9**; strategic scope re-framing may trigger **A5**; requirement text updates → **A7**; NFR/data impact → **A8a / A8b**.

Ordered chain: **A9 → A5 (conditional) → A7 → A8b**

| Step | Agent | What it does in this scenario |
|---|---|---|
| 1 | A9 — Traceability & Change Management | Triages the change request (classify: scope extension, high urgency); uses live RTM to identify all affected artifacts; produces impact assessment report (blast radius: affected requirements, test cases, data entities, interface contracts). Routes: scope re-framing → A5; requirement text updates → A7; data/interface updates → A8b. |
| 2 | A5 — Problem, Scope & Strategy (conditional) | If the change extends scope, re-runs gap analysis and updates the solution scope model and context diagram to include multi-currency. |
| 3 | A7 — Requirements Analysis & Documentation | Receives routed change; updates BRD/FRS and user stories for currency handling; maintains decision log and bumps requirement version attributes. |
| 4 | A8b — Data & Interface Specification | Updates ERD (currency entities, exchange-rate tables), data dictionary, CRUD matrix, and API contracts to reflect multi-currency data flows. |

### Key skills invoked

Change Management [A], Impact Analysis [A], Dependency Mapping [A], Requirements Traceability Matrix (RTM) [F], Change Log [F], Version Control Governance [F], Scope Modeling [F], As-Is/To-Be Analysis [F], BRD [F], FRS [F], Requirements Attributes [F], ERDs [F], Data Dictionary [F], Interface contracts [F]

### End-to-end artifacts produced

- Triaged and classified change request with priority and routing
- Impact assessment report (affected artifacts, re-work estimate, risk level)
- Updated solution scope model (if scope changed)
- Updated BRD/FRS with multi-currency requirements
- Updated user stories with revised acceptance criteria
- Updated decision log and requirements attributes
- Updated change log and new versioned baseline
- Updated ERD, data dictionary, and API specification

---

## Scenario 4 — "Prepare UAT and get requirements signed off"

**User request (example):** "Development is almost done. We need to run UAT with the business, get sign-off on the requirements, and baseline everything before go-live."

### A0 Orchestrator route

Intent signals: "UAT", "sign-off", "baseline the requirements", "validate requirements with stakeholders" → **A10**; A9 needed to cut the official baseline post-sign-off.

Ordered chain: **A9 (RTM readiness check) → A10 → A9 (baseline cut)**

| Step | Agent | What it does in this scenario |
|---|---|---|
| 1 | A9 — Traceability & Change Management | Checks RTM for coverage completeness; flags any orphaned requirements or untested items before review begins; ensures the baselined requirement set is ready for A10. |
| 2 | A10 — Quality Review & Validation | Reviews requirements for completeness, consistency, and testability (Requirements Testing, Peer Review); validates ambiguous requirements using low-fidelity prototypes; builds UAT plan and test scripts from acceptance criteria; triages defects by severity; compiles formal approval package; prepares sign-off documentation for RACI-designated approvers; captures approver decision, date, and conditions. |
| 3 | A9 — Traceability & Change Management | On receipt of sign-off instruction from A10, cuts the official baseline and archives prior version; records sign-off reference in change log. |

### Key skills invoked

Requirements Traceability Matrix (RTM) [F], Peer Review [A], Requirements Testing [A], Low-Fidelity Prototyping [F], Acceptance Testing [A], Decision Logs [F], Change Log [F], Version Control Governance [F]

### End-to-end artifacts produced

- RTM coverage map (orphans, untested items flagged — from A9 pre-check)
- Review findings report (defects, ambiguities, inconsistencies)
- Gap and edge-case list
- Validated requirements (stakeholder-confirmed)
- UAT plan and test scripts
- Defect triage log with requirement references
- Approved, baselined requirements with formal sign-off record (approver, decision, date, conditions)
- Updated change log with sign-off reference
- New versioned official baseline (cut by A9)

---

## Scenario 5 — "Evaluate the solution after launch"

**User request (example):** "The lending platform went live three months ago. We need to know whether it's delivering the expected value, what users think, and what to fix or improve next."

### A0 Orchestrator route

Intent signals: "post-launch", "solution evaluation", "benefit realization", "lessons learned" → **A11**; lessons feed back to **A2** and residual problems to **A5**.

Ordered chain: **A11 → A2 (feedback loop) → A5 (conditional)**

| Step | Agent | What it does in this scenario |
|---|---|---|
| 1 | A11 — Solution Evaluation | Compares live system behavior against acceptance criteria and KPI framework (from A2); benchmarks observed performance (throughput, uptime, error rates) against targets; analyses provided user satisfaction data; tracks projected vs. actual benefit realization using Balanced Scorecard and Trend Analysis; identifies residual gaps and solution limitations; captures structured lessons learned. |
| 2 | A2 — BA Planning & Governance | Receives lessons-learned record and recommended next actions to inform the next planning cycle; updates BA Operating Model if process improvements are needed. |
| 3 | A5 — Problem, Scope & Strategy (conditional) | If significant residual gaps are identified, receives the limitation list and re-frames the problem or defines scope for a follow-on initiative. |

### Key skills invoked

Acceptance Testing [A] (shared with A10), Benchmarking [A], Goal-Question-Metric (GQM) [F], Value Stream Mapping / Lean Portfolio Management / Business Outcome Metrics [F], Balanced Scorecard [F], Trend Analysis [A], Lessons Learned [A]

### End-to-end artifacts produced

- Performance assessment (pass/fail/partial verdict per AC and KPI, with evidence)
- User satisfaction report (themes, persona-segmented breakdown)
- Benefit realization report (projected vs. actual outcomes, trend lines, Balanced Scorecard update)
- Limitation list (descoped functionality, quality deficits, new problems)
- Lessons-learned record with recommended follow-on actions
- (Feedback) Updated BA work plan or new planning-cycle inputs (A2)
- (Conditional) New problem statement / scope framing for follow-on initiative (A5)

---

## Validation Checklist

Each item is evaluated against the actual content of the agent files.

| # | Checklist item | Result | Evidence / notes |
|---|---|---|---|
| 1 | All 6 BABOK knowledge areas (BAPM, Elicitation & Collaboration, RLCM, Strategy Analysis, RADD, Solution Evaluation) appear across the agent files' `babok_knowledge_areas` front-matter. | **PASS** | BAPM: A0, A1, A2, A3, A12, A13. Elicitation & Collaboration: A3, A4. RLCM: A2, A9, A10. Strategy Analysis: A1, A5, A6. RADD: A6, A7, A8a, A8b. Solution Evaluation: A10, A11. All six present. |
| 2 | Every board card above maps to at least one agent. | **PASS** *(fixed)* | All 41 cards map. The previously-unanchored "Create user guides/release notes" card is now covered by A10 workflow **10.6 — Produce user guides & release notes** (uses Business Writing [F], shared — primary A4), with the deliverable added to A10's Outputs. |
| 3 | No scenario requires a capability with no owning agent. | **PASS** | All five scenarios chain only through agents that exist (A1–A12). No scenario requires A13 (out of scope) for automation. All techniques invoked trace to a Skills owned section in an agent file. |
| 4 | Every "Handoffs → AX" in every agent file names an agent that actually exists as a file. | **PASS** *(fixed)* | The broken `→ A8` handoff in a9-traceability-change.md has been split into `→ A8a` (NFR impact) and `→ A8b` (data/interface impact). All handoff targets now name existing files. |
| 5 | The A0 orchestrator's routing rules reference only agents that exist. | **PASS** | A0's routing table (lines 58–71 of a0-orchestrator.md) routes to: A1, A2, A3, A4, A5, A6, A7, A8a, A8b, A9, A10, A11, A12. All exist. A13 is not in the routing table (consistent with it being out of scope). A0's lifecycle sequence line (workflow 0.2 step 1) references A13 only as a note that it is "out of scope for automation" — not as a routing target. |

---

## Summary of Gaps and Broken Handoffs — ALL RESOLVED (2026-06-04)

| Severity | File | Issue | Resolution |
|---|---|---|---|
| Broken handoff | `a9-traceability-change.md` | `→ A8` named a non-existent agent. | Split into `→ A8a` (NFR) and `→ A8b` (data/interface); routing step in workflow 9.3 likewise updated. |
| Coverage gap | user guides / release notes | Board card not anchored in any active workflow. | Added A10 workflow **10.6 — Produce user guides & release notes** + Output; removed the deflecting "out of scope" note. |
| Discrepancy — skill ownership | Prototypes | Missing from A7 owned list. | Added `Prototypes` to A7 Skills owned. A4 retains `Prototyping` (distinct elicitation-context entry). |
| Discrepancy — dual primary | BA Operating Models / Practice Playbooks / Governance Frameworks | Claimed primary by both A2 and A13. | A13 is sole primary (practice-level, out of core scope); removed from A2 workflow/outputs/owned with a pointer note. |
| Consistency | Acceptance Testing | Mutually marked shared by A10 and A11. | A10 is sole primary (validation context); A11 marks it `(shared — primary: A10)`. |
