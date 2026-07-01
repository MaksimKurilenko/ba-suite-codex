# BA Agent Suite — Coverage Matrix

_Generated: 2026-06-04 from the original board image; based on agent files a0–a13 and registry.md. Updated 2026-06-12: the board-card→agent mapping below remains valid (agents only gained workflows since), and Table 2 was extended with the two post-design skills. Post-design additions NOT on the original board: A14 (Project Context & Memory), the `demo-script` and `observability-monitoring` skills, 27 chain patterns and ~40 orchestration rules in A0 — see `docs/audit-traces.md` for the audit history that drove them. Updated 2026-06-26: orchestrator expansion to 35 chain patterns (C1–C35) and 178 skills (+9: concept-model, state-model, raid-log, service-blueprint, value-proposition-canvas, dpia, research-synthesis, experiment-evaluation, data-analysis); Table 2 extended with the 9 new skills._

---

## Table 1 — Board Card → Agent

Each board card is verified against the actual workflows and triggers in the agent files, not just name matching.

| Board column | Card | Mapped agent(s) | Covered? |
|---|---|---|---|
| **Onboarding** | Build domain understanding | A1 (workflow 1.1 — Document Analysis, Domain Expansion, Glossary, Fact vs. Assumption Mapping) | Yes |
| **Onboarding** | System/product familiarisation | A1 (workflow 1.2 — Document Analysis, Reverse Engineering, Context Diagrams) | Yes |
| **Onboarding** | Get ready for a conversation with real people | A1 (workflow 1.3 — starter question set, prioritized assumptions list) | Yes |
| **Planning** | Define BA approach | A2 (workflow 2.2 — Comparative Analysis, Decision Analysis) | Yes |
| **Planning** | Estimate BA effort | A2 (workflow 2.3 — BA Project Plan with effort and milestones; trigger: "estimate BA effort") | Yes |
| **Planning** | Create BA work plan | A2 (workflow 2.3 — BA Project Plan) | Yes |
| **Planning** | Build stakeholder register and engagement plan | A3 (workflows 3.1–3.4 — Stakeholder Register, Power/Interest Grid, RACI, Personas, BA Communication Plan) | Yes |
| **Planning** | Requirements management approach | A2 (workflow 2.4 — states, attributes, prioritization scheme, versioning, DoR/DoD) | Yes |
| **Elicitation** | Generate questions for elicitation | A4 (workflow 4.1 — technique selection, tailored question sets, session agendas) | Yes |
| **Elicitation** | Process elicitation notes | A4 (workflow 4.3 — decisions, actions, open questions, assumptions, decision log, meeting follow-ups) | Yes |
| **Problem & Solution Definition** | Learn and structure As-Is state | A5 (workflow 5.1 — As-Is/To-Be Analysis, Business Process Analysis, Customer Journey Mapping) | Yes |
| **Problem & Solution Definition** | Problem statement triage | A5 (workflow 5.2 — Fishbone Diagram, Process Analysis, Fact vs. Assumption Mapping) | Yes |
| **Problem & Solution Definition** | Define solution scope | A5 (workflow 5.4 — Scope Modeling, Context Diagrams) | Yes |
| **Problem & Solution Definition** | Gap analysis | A5 (workflow 5.3 — As-Is/To-Be Analysis gap side, Impact Analysis, Opportunity Analysis) | Yes |
| **Problem & Solution Definition** | Prepare solution options to present | A6 (workflow 6.1 — Comparative Analysis, Weighted Scoring, Low-Fidelity Prototyping, Scenario Planning) | Yes |
| **Problem & Solution Definition** | Derive feature list | A6 (workflow 6.2 — Opportunity Analysis, Capability Roadmaps; workflow 6.5 — design options register) | Yes |
| **Problem & Solution Definition** | Consolidate discovery outputs | A6 (workflow 6.3 — Business Writing, consolidated discovery document) | Yes |
| **Requirements Analysis & Documentation** | Decompose features into initial story backlog | A6 (workflow 6.4 — User Story Mapping, Dependency Mapping) + A7 (workflow 7.3 — User Stories with AC) | Yes |
| **Requirements Analysis & Documentation** | Generate AC | A7 (workflow 7.3 — User Stories with acceptance criteria) | Yes |
| **Requirements Analysis & Documentation** | Prioritization Assistance | A7 (workflow 7.5 — MoSCoW, WSJF, Weighted Scoring, Requirements Prioritization Frameworks) | Yes |
| **Requirements Analysis & Documentation** | Generate Functional Requirements Document | A7 (workflow 7.1 — BRD, FRS, Requirements Specification Templates) | Yes |
| **Requirements Analysis & Documentation** | Generate Non-Functional Requirements Document | A8a (workflows 8.1–8.3, 8.6 — performance, availability, security, UX/WCAG, localization NFR documents) | Yes |
| **Requirements Analysis & Documentation** | Data Modeling | A8b (workflow 8.4 — ERD, DFD, CRUD Matrix, Data Dictionary, data governance) | Yes |
| **Requirements Analysis & Documentation** | Produce UI specifications from mock-ups | A8a (workflow 8.7 — Produce UI specifications from mock-ups: UX guidelines, browser/device matrix, WCAG checklist; takes mock-ups from A6) | Yes *(dedicated workflow added)* |
| **Requirements Analysis & Documentation** | Suggest ways to split large stories | A7 (workflow 7.5 — Dependency Mapping, split large items; trigger implied by "write user stories") | Yes — covered under workflow 7.5 ("Split oversized items") but no explicit trigger keyword for "split stories" |
| **Requirements Analysis & Documentation** | Specify and Categorize Requirements | A7 (workflow 7.1 — FRS, BRD, Scenario-Based Requirements; workflow 7.6 — Requirements Attributes) | Yes |
| **Requirements Analysis & Documentation** | Model Requirements | A7 (workflow 7.2 — Use Case Diagrams, UML, Process Flowcharts, BPMN, EPC, Value Stream Mapping) | Yes |
| **Traceability** | Build requirements traceability matrix | A9 (workflow 9.1 — RTM, bi-directional trace) | Yes |
| **Traceability** | Trace feature list to problem statement/gaps | A9 (workflow 9.2 — features ↔ problems ↔ gaps coverage map) | Yes |
| **Change Management** | Change request triage | A9 (workflow 9.3 — Change Management, classify, prioritize, route) | Yes |
| **Change Management** | Change management | A9 (workflow 9.3–9.5 — Change Management, Impact Analysis, Change Log, versioning) | Yes |
| **Change Management** | System and impact analysis | A9 (workflow 9.4 — Impact Analysis, Dependency Mapping, blast-radius report) | Yes |
| **Requirements Review** | Review requirements | A10 (workflow 10.1 — Peer Review, Requirements Testing) | Yes |
| **Requirements Review** | Check completeness and edge cases coverage | A10 (workflow 10.2 — Requirements Testing, gap and edge-case list) | Yes |
| **Requirements Review** | Cross-check requirements for conflicts and gaps | A10 (workflow 10.2 — Requirements Testing cross-checked against RTM from A9) | Yes |
| **Validation & Support** | Demo/UAT assistance | A10 (workflow 10.4 — Acceptance Testing, UAT plan, demo/test scripts, defect triage log) | Yes |
| **Validation & Support** | Create user guides/release notes | A10 (workflow 10.6 — Produce user guides & release notes, using Business Writing [F] shared — primary A4) | Yes *(fixed)* |
| **Validation & Support** | Classify and triage UAT defects | A10 (workflow 10.4 — "triage defects by severity and map each back to the originating requirement") | Yes |
| **Scrum-master / team manager** | Reporting | A12 (workflow 12.2 — BA status report via Business Writing) | Yes |
| **Weekly/Daily Planning** | Secretary / to-dos | A12 (workflow 12.1 — daily/weekly BA task plan, prioritized using Task Boards) | Yes |

---

## Table 2 — Skill → Primary Agent

Based on the deep-dive reconciliation table (`2026-06-04-ba-agents-workflows-deepdive.md`) with cross-reference to agent files. Primary owner is the agent whose `Skills owned` section lists the technique as primary (not shared). Discrepancies between the deepdive reconciliation table and the agent files are flagged.

### Analytical techniques [A]

| Technique | Primary agent (per deepdive) | Confirmed in agent file? | Gap / note |
|---|---|---|---|
| Diagramming Conventions | cross-cutting | Yes — diagramming-conventions/SKILL.md (rendering reference) | Shared by all diagram skills; content owned by the diagram's owning agent |
| Domain Expansion | A1 | Yes — a1-onboarding.md Skills owned | — |
| Document Analysis | A1 | Yes — a1-onboarding.md Skills owned | — |
| Reverse Engineering | A1 | Yes — a1-onboarding.md Skills owned | — |
| Fact vs. Assumption Mapping | A1 | Yes — a1-onboarding.md Skills owned | — |
| SMART Objectives | A2 | Yes — a2-planning-governance.md Skills owned | — |
| Decision Analysis | A2 | Yes — a2-planning-governance.md Skills owned | — |
| Comparative Analysis | A2 | Yes — a2-planning-governance.md Skills owned | — |
| Requirements Prioritization Frameworks | A2 | Yes — a2-planning-governance.md Skills owned | — |
| Brainstorming | A4 | Yes — a4-elicitation.md Skills owned | — |
| Parking Lot Technique | A4 | Yes — a4-elicitation.md Skills owned | — |
| Decision Making (Decision Table / Tree) | A4 | Yes — a4-elicitation.md Skills owned | — |
| Process Analysis | A4 | Yes — a4-elicitation.md Skills owned | — |
| Feedback Loops | A4 | Yes — a4-elicitation.md Skills owned | — |
| Research Synthesis | A4 | Yes — a4-elicitation.md Skills owned | — |
| Business Process Analysis | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Impact Analysis | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Opportunity Analysis | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| SWOT Analysis | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Benchmarking | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Trend Analysis | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Feasibility Analysis | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Cost-Benefit Analysis | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| ROI Analysis | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Scenario Planning / What-If | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Weighted Scoring | A6 | Yes — a6-solution-feature.md Skills owned | — |
| Dependency Mapping | A6 | Yes — a6-solution-feature.md Skills owned (also shared to A9) | — |
| Backlog Management | A7 | Yes — a7-requirements.md Skills owned | — |
| Business Rule Analysis | A7 | Yes — a7-requirements.md Skills owned | — |
| Kano Analysis | A7 | Yes — a7-requirements.md Skills owned | — |
| MoSCoW Prioritization | A7 | Yes — a7-requirements.md Skills owned | — |
| WSJF Prioritization | A7 | Yes — a7-requirements.md Skills owned | — |
| Profiling | A8a | Yes — a8a-nfr.md Skills owned | — |
| Load projections | A8a | Yes — a8a-nfr.md Skills owned | — |
| Capacity planning | A8a | Yes — a8a-nfr.md Skills owned | — |
| Load balancing concepts | A8a | Yes — a8a-nfr.md Skills owned | — |
| Auto-scaling policies | A8a | Yes — a8a-nfr.md Skills owned | — |
| Recovery time and acceptable data loss (RTO/RPO) | A8a | Yes — a8a-nfr.md Skills owned | — |
| API Key / OAuth 2.0 / JWT | A8a | Yes — a8a-nfr.md Skills owned | — |
| Federated login / SSO | A8a | Yes — a8a-nfr.md Skills owned | — |
| SAML / OAuth / OpenID Connect | A8a | Yes — a8a-nfr.md Skills owned | — |
| Encryption / hashing | A8a | Yes — a8a-nfr.md Skills owned | — |
| Cookies / JWT tokens | A8a | Yes — a8a-nfr.md Skills owned | — |
| SQL Injection / OWASP basics | A8a | Yes — a8a-nfr.md Skills owned | — |
| Guidelines analysis / compliance checklists | A8a | Yes — a8a-nfr.md Skills owned | — |
| Cultural checklists | A8a | Yes — a8a-nfr.md Skills owned | — |
| Accuracy / completeness / consistency | A8b | Yes — a8b-data-interface.md Skills owned | — |
| Data Analysis | A8b | Yes — a8b-data-interface.md Skills owned | — |
| Data ownership / stewardship | A8b | Yes — a8b-data-interface.md Skills owned | — |
| DWH / Data Lake / ETL/ELT | A8b | Yes — a8b-data-interface.md Skills owned | — |
| SELECT / JOIN / GROUP BY / Aggregates | A8b | Yes — a8b-data-interface.md Skills owned | — |
| Subqueries / DML / DDL | A8b | Yes — a8b-data-interface.md Skills owned | — |
| Sync vs Async | A8b | Yes — a8b-data-interface.md Skills owned | — |
| Monolithic vs Microservices | A8b | Yes — a8b-data-interface.md Skills owned | — |
| EDA / message brokers vs event streaming | A8b | Yes — a8b-data-interface.md Skills owned | — |
| Events / message / streaming | A8b | Yes — a8b-data-interface.md Skills owned | — |
| REST / SOAP / HTTP / Webhooks | A8b | Yes — a8b-data-interface.md Skills owned | — |
| GET / POST / PUT / DELETE / status codes | A8b | Yes — a8b-data-interface.md Skills owned | — |
| JSON / XML | A8b | Yes — a8b-data-interface.md Skills owned | — |
| Cloud terminology | A8b | Yes — a8b-data-interface.md Skills owned | — |
| CI vs CD / pipelines | A8b | Yes — a8b-data-interface.md Skills owned | — |
| OOP concepts (encapsulation / inheritance / polymorphism) | A8b | Yes — a8b-data-interface.md Skills owned | — |
| Association / aggregation / composition | A8b | Yes — a8b-data-interface.md Skills owned | — |
| Change Management | A9 | Yes — a9-traceability-change.md Skills owned | — |
| Peer Review | A10 | Yes — a10-quality-validation.md Skills owned | — |
| Requirements Testing | A10 | Yes — a10-quality-validation.md Skills owned | — |
| Acceptance Testing | A10 | Deepdive reconciliation lists primary as A10 with note "shared w/ A11"; a10 file shows it as primary; a11 shows it as shared. Consistent. | — |
| Experiment Evaluation | A11 | Yes — a11-solution-evaluation.md Skills owned | — |
| Lessons Learned | A11 | Yes — a11-solution-evaluation.md Skills owned | — |
| Org Design / Restructuring Methods | A13 | Yes — a13-practice-people.md Skills owned | — |
| 70% Rule / Risk-Based Decision-Making | A13 | Yes — a13-practice-people.md Skills owned | — |
| Self-Critique & Gap Analysis | A10 | Yes — a10-quality-validation.md Skills owned | Cross-cutting via Overlay 7 (control-overlays.md) — all agents apply it |

### Artifact-producing techniques [F]

| Technique | Primary agent (per deepdive) | Confirmed in agent file? | Gap / note |
|---|---|---|---|
| Glossary | A1 | Yes — a1-onboarding.md Skills owned | — |
| Context Diagrams | A1 | Yes — a1-onboarding.md Skills owned | — |
| Scope Modeling | A2 | Yes — a2-planning-governance.md Skills owned | — |
| BA Project Plan | A2 | Yes — a2-planning-governance.md Skills owned | — |
| BA Operating Models / Practice Playbooks / Governance Frameworks | A13 | Yes — sole owner a13-practice-people.md | *(fixed)* Removed from A2 (practice-level, out of core scope). |
| Requirements Attributes Management | A2 | Yes — a2-planning-governance.md Skills owned | — |
| Requirements Attributes | A2 | Yes — a2-planning-governance.md Skills owned | — |
| Version Control Governance | A2 | Yes — a2-planning-governance.md Skills owned | — |
| Requirements Management Tools | A2 | Yes — a2-planning-governance.md Skills owned | — |
| Balanced Scorecard | A2 | Yes — a2-planning-governance.md Skills owned | — |
| Estimation | A2 | Yes — a2-planning-governance.md Skills owned | — |
| Goal-Question-Metric (GQM) | A2 | Yes — a2-planning-governance.md Skills owned | — |
| Stakeholder Register | A3 | Yes — a3-stakeholder.md Skills owned | — |
| RACI Charts | A3 | Yes — a3-stakeholder.md Skills owned | — |
| Power/Interest Grid | A3 | Yes — a3-stakeholder.md Skills owned | — |
| Personas | A3 | Yes — a3-stakeholder.md Skills owned | — |
| Onion Diagram | A3 | Yes — a3-stakeholder.md Skills owned | — |
| BA Communication Plan | A3 | Yes — a3-stakeholder.md Skills owned | — |
| Collaborative Tools | A3 | Yes — a3-stakeholder.md Skills owned | — |
| Business Writing | A4 | Yes — a4-elicitation.md Skills owned | — |
| Decision Logs | A4 | Yes — a4-elicitation.md Skills owned | — |
| Demo Script | A10 | Yes — a10-quality-validation.md Skills owned (wf 10.7) | Added 2026-06-12 (audit R9): sprint-review demo scripts. |
| Meeting Follow-ups | A4 | Yes — a4-elicitation.md Skills owned | — |
| Prototyping | A4 | Yes — a4-elicitation.md Skills owned | Elicitation-context prototyping. Distinct from "Prototypes" (A7) and "Low-Fidelity Prototyping" (A6). |
| Survey Design | A4 | Yes — a4-elicitation.md Skills owned | — |
| Workshop Design | A4 | Yes — a4-elicitation.md Skills owned | — |
| Prototypes | A7 | Yes — a7-requirements.md Skills owned | *(fixed)* Added to A7 (requirements-modelling context). |
| As-Is / To-Be Analysis | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Customer Journey Mapping | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Fishbone Diagram | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Business Model Canvas | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Strategy Map | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Balanced Scorecard Alignment | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Strategy Mapping / OKR Cascading / Strategic Theme Analysis | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| RAID Log | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Risk Register | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Service Blueprint | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Transition Requirements | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Value Proposition Canvas | A5 | Yes — a5-problem-strategy.md Skills owned | — |
| Low-Fidelity Prototyping | A6 | Yes — a6-solution-feature.md Skills owned (deepdive assigns primary here; A10 reuses as shared) | — |
| Capability Roadmaps / Product Vision Boards / Dependency Mapping | A6 | Yes — a6-solution-feature.md Skills owned | — |
| User Story Mapping | A6 | Yes — a6-solution-feature.md Skills owned | — |
| BRD | A7 | Yes — a7-requirements.md Skills owned | — |
| FRS | A7 | Yes — a7-requirements.md Skills owned | — |
| Use Case Diagrams | A7 | Yes — a7-requirements.md Skills owned | — |
| Scenarios and Use Cases | A7 | Yes — a7-requirements.md Skills owned (primary; shared with A4) | — |
| Process Flowcharts | A7 | Yes — a7-requirements.md Skills owned | — |
| Flowcharts / pseudocode | A7 | Yes — a7-requirements.md Skills owned | — |
| UML Diagrams (Class / Sequence / Activity) | A7 | Yes — a7-requirements.md Skills owned | — |
| BPMN Notation | A7 | Yes — a7-requirements.md Skills owned | — |
| Value Stream Mapping | A7 | Yes — a7-requirements.md Skills owned | — |
| Event-Driven Process Chains (EPC) | A7 | Yes — a7-requirements.md Skills owned | — |
| Business Process Narratives | A7 | Yes — a7-requirements.md Skills owned | — |
| Requirements Architecture | A7 | Yes — a7-requirements.md Skills owned | — |
| Requirements Specification Templates | A7 | Yes — a7-requirements.md Skills owned | — |
| Scenario-Based Requirements | A7 | Yes — a7-requirements.md Skills owned | — |
| State Model | A7 | Yes — a7-requirements.md Skills owned | — |
| User Stories | A7 | Yes — a7-requirements.md line 103 ("primary: A7 — shared with A6") | — |
| SLA definition (performance) | A8a | Yes — a8a-nfr.md Skills owned | — |
| Peak-hour modelling | A8a | Yes — a8a-nfr.md Skills owned | — |
| Concurrent session modelling | A8a | Yes — a8a-nfr.md Skills owned | — |
| DPIA (Data Protection Impact Assessment) | A8a | Yes — a8a-nfr.md Skills owned | — |
| SLA definition (availability) | A8a | Yes — a8a-nfr.md Skills owned | — |
| Failover flow modelling | A8a | Yes — a8a-nfr.md Skills owned | — |
| Availability & uptime requirements | A8a | Yes — a8a-nfr.md Skills owned | — |
| Log level modelling | A8a | Yes — a8a-nfr.md Skills owned | — |
| Observability & Monitoring | A8a | Yes — a8a-nfr.md Skills owned (wf 8.2 step 5) | Added 2026-06-12 (audit R11): SLOs, error budgets, alerting, dashboards. |
| UX guidelines | A8a | Yes — a8a-nfr.md Skills owned | — |
| WCAG compliance checklist | A8a | Yes — a8a-nfr.md Skills owned | — |
| Browser/device matrix | A8a | Yes — a8a-nfr.md Skills owned | — |
| OS/environment matrix | A8a | Yes — a8a-nfr.md Skills owned | — |
| Feature toggles | A8a | Yes — a8a-nfr.md Skills owned | — |
| Resource bundles | A8a | Yes — a8a-nfr.md Skills owned | — |
| Locale formatting rules | A8a | Yes — a8a-nfr.md Skills owned | — |
| Conceptual Data Model | A8b | Yes — a8b-data-interface.md Skills owned | — |
| ERDs | A8b | Yes — a8b-data-interface.md Skills owned | — |
| UML Class Diagram / ERD | A8b | Yes — a8b-data-interface.md Skills owned | — |
| ERD normalization / data integrity | A8b | Yes — a8b-data-interface.md Skills owned | — |
| Data Flow Diagrams (DFDs) | A8b | Yes — a8b-data-interface.md Skills owned | — |
| CRUD Matrix | A8b | Yes — a8b-data-interface.md Skills owned | — |
| Data Dictionary | A8b | Yes — a8b-data-interface.md Skills owned | — |
| Data mapping specification | A8b | Yes — a8b-data-interface.md Skills owned | — |
| Interface Requirements Documents (IRD) | A8b | Yes — a8b-data-interface.md Skills owned | — |
| Interface contracts | A8b | Yes — a8b-data-interface.md Skills owned | — |
| Data mapping / interface analysis & alignment | A8b | Yes — a8b-data-interface.md Skills owned | — |
| Postman / Swagger | A8b | Yes — a8b-data-interface.md Skills owned | — |
| System Interface Analysis | A8b | Yes — a8b-data-interface.md Skills owned (primary; shared with A4) | — |
| Requirements Traceability Matrix (RTM) | A9 | Yes — a9-traceability-change.md Skills owned | — |
| Change Log | A9 | Yes — a9-traceability-change.md Skills owned | — |
| Value Stream Mapping / Lean Portfolio Management / Business Outcome Metrics | A11 | Yes — a11-solution-evaluation.md Skills owned | — |
| BA Operating Models / Practice Playbooks / Governance Frameworks | A13 | Yes — sole owner a13-practice-people.md | *(fixed)* No longer claimed by A2. |
| Competency Models / Mentorship / Training Canvases | A13 | Yes — a13-practice-people.md Skills owned | — |
| Motivation Maps / Career Ladders | A13 | Yes — a13-practice-people.md Skills owned | — |
| RACI / Task Boards / Empowerment Models | A13 | Yes — a13-practice-people.md Skills owned | — |
| Working Agreements / BA Team Coordination | A13 | Yes — a13-practice-people.md Skills owned | — |
| Decision Log / Personal Commitment Statement | A13 | Yes — a13-practice-people.md Skills owned | — |
| Working Agreements / Cross-Functional Decision Logs / Delegation Poker | A13 | Yes — a13-practice-people.md Skills owned | — |
| Competency Matrix / Skill Gap Analysis | A13 | Yes — a13-practice-people.md Skills owned | — |
| RACI / Workload Analysis | A13 | Yes — a13-practice-people.md Skills owned | — |
| Competency Framework / Future Skills Analysis | A13 | Yes — a13-practice-people.md Skills owned | — |
| Org Design / Role Mapping | A13 | Yes — a13-practice-people.md Skills owned | — |
| OKR / KPI Framework / Vision Setting | A13 | Yes — a13-practice-people.md Skills owned | — |
