# Requirements Architecture — Worked Example (reference only)

````markdown
# Requirements Architecture — Customer Self-Service Portal (CSSP) Initiative

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | RA-0003 |
| Version | 0.4 |
| Status | In review |
| Date issued | 2026-06-10 |
| Initiative / system | Customer Self-Service Portal — Phase 1 |
| Author | M. Kurilenko, Lead BA |
| Reviewers | T. Okonkwo (Solution Architect), R. Patel (Product Owner), L. Svensson (QA Lead) |
| Approvers | R. Patel (Product Owner), T. Okonkwo (Solution Architect) |
| Linked artifacts | BRD-0021 v1.2, SHR-0014 Stakeholder Register, FRS-0055 (draft), NFR-0008, RTM-0003 (planned), PROC-0017 AS-IS/TO-BE, DD-2026-01 Data Dictionary |

## 2. Architecture Overview
- **Initiative summary:** Replace the legacy phone-based customer service channel with a web self-service portal allowing customers to manage accounts, raise and track service requests, and access a knowledge base — targeting a 40% reduction in call-centre volume within 12 months of go-live.
- **Purpose of this architecture:** Define how the requirement set is layered, which models cover which viewpoint, and establish the traceability backbone to support RTM construction (handoff to A9).
- **Scope of requirement set:** Customer-facing web portal (authenticated and unauthenticated journeys), integration with CRM (Salesforce), notification service, and knowledge base. Out of scope: mobile app, back-office agent desktop.
- **Key constraints affecting structure:** GDPR data-minimisation obligations cut across all viewpoints; Salesforce API rate limits affect functional and non-functional requirements; the organisation's feature-team structure maps directly to five product capabilities.

## 3. Requirement Levels and Relationships
| ID | Requirement level | BABOK type | Description | Depends on | Feeds into |
|---|---|---|---|---|---|
| RL-01 | Business Requirements | Business Requirements | Goals: 40% call reduction, NPS +15 pts, cost-per-contact -30% within 12 months; measured via operational KPIs in BRD-0021 | — | RL-02, RL-03 |
| RL-02 | Stakeholder Requirements | Stakeholder Requirements | Customer needs (self-serve account management, 24/7 availability, mobile-friendly), call-centre agent needs (visibility of portal activity), compliance needs (GDPR consent, audit trail) per SHR-0014 | RL-01 | RL-03, RL-04 |
| RL-03 | Solution Requirements — Functional | Solution Requirements (Functional) | System behaviours: account management, service-request lifecycle, knowledge base search, notification triggers, Salesforce sync — specified in FRS-0055 | RL-01, RL-02 | RL-05 |
| RL-04 | Solution Requirements — Non-Functional | Solution Requirements (Non-Functional) | Performance (p95 < 2 s), availability (99.5%), security (OWASP Top 10, GDPR), WCAG 2.2 AA accessibility, Salesforce API rate limits — specified in NFR-0008 | RL-01, RL-02 | RL-05 |
| RL-05 | Transition Requirements | Transition Requirements | Data migration from legacy CRM, customer communication plan, staff retraining, parallel-run period, cutover checklist — partially captured in migration backlog | RL-03, RL-04 | — |

## 4. Model Inventory
| ID | Viewpoint | Model / artifact | Owner agent / team | Artifact ID / location | Coverage status | Notes |
|---|---|---|---|---|---|---|
| MI-01 | Business Requirements | Business Requirements Document | ba-requirements / Product Owner | BRD-0021 v1.2 | Full | KPIs and success measures baselined; approved by sponsor |
| MI-02 | Business Requirements | Business Model Canvas | ba-strategy / Strategy team | BMC-0004 | Partial | Value proposition and channels complete; revenue streams TBC — Finance |
| MI-03 | Stakeholder Requirements | Stakeholder Register + Personas | ba-stakeholder / BA team | SHR-0014, PER-0007 | Full | All stakeholder groups mapped; 4 customer personas validated in user research |
| MI-04 | Solution Requirements — Functional | Functional Requirements Specification | ba-requirements / BA team | FRS-0055 (draft v0.3) | Partial | Account management and knowledge base sections draft; service-request lifecycle in progress; notification triggers not yet started — TBC M. Kurilenko |
| MI-05 | Solution Requirements — Functional | User Story Backlog | ba-requirements / Product Owner | Jira CSSP-Epic-01 to 05 | Partial | Epics defined; stories written for Epics 01–03 only; Epics 04–05 pending sprint planning |
| MI-06 | Solution Requirements — Non-Functional | NFR Register | ba-nfr / Engineering Lead | NFR-0008 v0.2 | Full | Performance, security, accessibility, and availability specified; Salesforce rate-limit constraint included |
| MI-07 | Solution Requirements — Functional | AS-IS / TO-BE Process Models | ba-process / BA team | PROC-0017 | Full | 5 customer journeys modelled in BPMN; swim-lane owners confirmed |
| MI-08 | Transition Requirements | Migration Plan | ba-process / Migration team | MIG-DRAFT-001 | Gap | No formal artifact exists; migration stories exist in backlog but are unstructured and unowned — GAP-01 |
| MI-09 | Transition Requirements | Training and Cutover Plan | ba-stakeholder / Change Management | TRAIN-DRAFT-001 | Gap | Draft outline only; no acceptance criteria or schedule — GAP-02 |

## 5. Structure and Grouping Scheme
- **Selected scheme:** Capability-based grouping
- **Justification:** The organisation's five feature teams map directly to five product capabilities (Account Management, Service Requests, Knowledge Base, Notifications, Platform/Integrations). Aligning the requirement set to these capabilities minimises handoff friction and enables each team to own its portion of the RTM end-to-end.
- **Alternatives considered and rejected:**
  - Business journey (customer lifecycle): Rejected because journeys cross capability boundaries, making ownership ambiguous and increasing coordination overhead.
  - Feature-based grouping: Rejected because features within a capability would require constant cross-reference — capabilities provide a more stable grouping boundary for a 12-month delivery horizon.
- **Grouping structure:**
  - **CAP-01 — Account Management:** Self-registration, login/SSO, profile management, password reset, GDPR consent management. Models: FRS-0055 §3.1, PROC-0017 journeys J1–J2, Jira CSSP-Epic-01.
  - **CAP-02 — Service Requests:** Create, track, update, and close service requests; Salesforce sync; SLA countdown display. Models: FRS-0055 §3.2 (in progress), PROC-0017 journeys J3–J4, Jira CSSP-Epic-02.
  - **CAP-03 — Knowledge Base:** Search, browse, article rating, related-article suggestions. Models: FRS-0055 §3.3, PROC-0017 journey J5, Jira CSSP-Epic-03.
  - **CAP-04 — Notifications:** Email and SMS triggers for service-request lifecycle events. Models: FRS-0055 §3.4 (not started — GAP-03), Jira CSSP-Epic-04 (stories pending).
  - **CAP-05 — Platform and Integrations:** Salesforce CRM sync, authentication (SSO/IdP), data dictionary, API gateway. Models: FRS-0055 §3.5 (partial), NFR-0008, IRD-0022 (planned).

## 6. Traceability Backbone
| ID | From (level / artifact) | To (level / artifact) | Link type | Status | Notes |
|---|---|---|---|---|---|
| TB-01 | Business Requirements (RL-01) — BRD-0021 | Stakeholder Requirements (RL-02) — SHR-0014, PER-0007 | Decomposition | Confirmed | Each BRD objective traces to at least one stakeholder group in SHR-0014; validated in BA workshop 2026-05-28 |
| TB-02 | Stakeholder Requirements (RL-02) — SHR-0014 | Solution Requirements — Functional (RL-03) — FRS-0055 | Realisation | Partial | CAP-01 to 03 traced; CAP-04 (notifications) not yet realised — see GAP-03 |
| TB-03 | Stakeholder Requirements (RL-02) — SHR-0014 | Solution Requirements — Non-Functional (RL-04) — NFR-0008 | Realisation | Confirmed | Compliance stakeholder needs fully realised in NFR-0008 security and GDPR sections |
| TB-04 | Solution Requirements — Functional (RL-03) — FRS-0055 | Transition Requirements (RL-05) — MIG-DRAFT-001 | Dependency | Broken | Migration plan does not exist as a formal artifact; functional requirements for data migration (FR-0055-§5) have no transition counterpart — GAP-01 |
| TB-05 | Solution Requirements — Non-Functional (RL-04) — NFR-0008 | Transition Requirements (RL-05) — TRAIN-DRAFT-001 | Dependency | Partial | Accessibility (WCAG 2.2 AA) transition requirements (staff training on accessible authoring) partially in TRAIN-DRAFT-001; platform cutover NFRs not addressed — GAP-02 |
| TB-06 | Solution Requirements (RL-03, RL-04) | Test Evidence — Test Plan TP-0003 (planned) | Validation | Planned | RTM-0003 not yet constructed; planned for sprint 4 — TBC QA Lead L. Svensson |

## 7. Gaps and Overlaps
| ID | Type | Viewpoint affected | Description | Risk | Recommended action | Owner | Target date |
|---|---|---|---|---|---|---|---|
| GAP-01 | Gap | Transition Requirements | No formal Migration Plan artifact exists. Data migration requirements in FRS-0055 §5 have no transition-level counterpart, breaking the TB-04 traceability chain. | High | ba-process to produce MIG-0001 Migration Requirements doc from migration backlog stories by sprint 3. | Migration team lead | 2026-06-30 |
| GAP-02 | Gap | Transition Requirements | Training and Cutover Plan (TRAIN-DRAFT-001) is an outline only. Platform cutover NFRs (RTO/RPO) are not reflected in any transition artifact. | Medium | ba-stakeholder to expand TRAIN-DRAFT-001 into a full Transition Requirements artifact covering cutover checklist, RTO/RPO, and staff retraining schedule. | Change Management | 2026-07-14 |
| GAP-03 | Gap | Solution Requirements — Functional | FRS-0055 §3.4 (Notifications) has not been started. CAP-04 has no functional requirements, only placeholder backlog stories. | High | ba-requirements to complete FRS-0055 §3.4 before sprint 4 story refinement. No RTM entry can be created for CAP-04 until resolved. | M. Kurilenko (Lead BA) | 2026-06-24 |
| GAP-04 | Overlap | Solution Requirements — Functional | User Story Backlog (Jira) and FRS-0055 both describe service-request validation rules for CAP-02 without a clear authority relationship. Risk of divergence as stories are refined. | Medium | Designate FRS-0055 as the authority for validation rules; Jira stories to reference FRS IDs. Document decision in RA-0003 CH-01. | Product Owner + Lead BA | 2026-06-17 |

## 8. Coverage Summary for RTM Handoff
- **Ready for RTM construction:** Partial
- **Viewpoints with full coverage:** Business Requirements (RL-01), Stakeholder Requirements (RL-02), Solution Requirements — Non-Functional (RL-04)
- **Viewpoints with partial coverage:** Solution Requirements — Functional (RL-03) — CAP-01 to 03 ready; CAP-04 blocked by GAP-03; CAP-05 partially ready
- **Viewpoints with gaps (not ready):** Transition Requirements (RL-05) — blocked by GAP-01 and GAP-02
- **Handoff conditions:** RTM-0003 construction can begin for CAP-01, CAP-02, CAP-03, and CAP-05 immediately. CAP-04 and all Transition Requirements columns must await resolution of GAP-01, GAP-02, and GAP-03 (target 2026-06-30).

## 9. Open Questions and Change Log
| Type | ID | Description | Owner | Due date / version introduced |
|---|---|---|---|---|
| Open question | OQ-01 | Should IRD-0022 (API gateway interface spec) be owned by ba-data-systems or ba-solution-architect? Ownership ambiguity creates a risk to CAP-05 coverage. | T. Okonkwo | 2026-06-17 |
| Open question | OQ-02 | Does GDPR Art. 17 (right to erasure) create a separate Transition Requirement for legacy CRM data purge? Legal counsel input needed. | Compliance / Legal | 2026-06-24 |
| Change | CH-01 | Added GAP-04 (overlap between Jira and FRS-0055 for service-request validation rules) and designated FRS-0055 as the authority artifact. | M. Kurilenko | v0.4 |
| Change | CH-02 | Expanded MI table to include MI-07 (process models) and MI-08/MI-09 (transition drafts) following architecture review session 2026-06-08. | M. Kurilenko | v0.3 |

## 10. Approval and Sign-off
| Approver | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| R. Patel | Product Owner | Approved with conditions | 2026-06-10 | Conditional on GAP-03 resolution before sprint 4 refinement |
| T. Okonkwo | Solution Architect | Pending | TBC — review 2026-06-17 | Awaiting OQ-01 resolution on IRD-0022 ownership |
````
