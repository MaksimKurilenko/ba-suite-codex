# BA Project Plan — Worked Example (reference only)

````markdown
# BA Project Plan — Customer Onboarding Digitization (COD)

## 1. Metadata
| Field | Value |
|---|---|
| Project / initiative | Customer Onboarding Digitization — replace paper KYC flow with digital onboarding |
| BA lead | M. Kurilenko |
| Delivery model | Hybrid — agile build under waterfall governance gates |
| Planning horizon | Rolling wave — 8 weeks detailed, 5 months indicative |
| Baseline version | v1.0 |
| Baseline date | 2026-04-22 |
| Next baseline review | 2026-06-15 |
| Sponsor | K. Okafor (Head of Retail Banking) |

## 2. Milestones and Governance Gates
| ID | Milestone / gate | Type | Planned date | Approver | Input artefacts |
|---|---|---|---|---|---|
| MS-01 | Discovery Gate | Gate | 2026-05-06 | Programme Director | DEL-01, DEL-02 |
| MS-02 | Requirements Baseline | Gate | 2026-06-10 | Solution Architect | DEL-03, DEL-04 |
| MS-03 | Release 1 Build Start | Milestone | 2026-06-17 | Release Manager | DEL-05 |
| MS-04 | UAT Entry | Gate | 2026-08-19 | QA Lead | DEL-06 |
| MS-05 | Release 1 Go-Live | Milestone | 2026-09-09 | Sponsor | DEL-07 |

## 3. BA Activities and Schedule
| ID | Activity | Purpose | Start | End | Owner | Dependencies |
|---|---|---|---|---|---|---|
| ACT-01 | Stakeholder interviews (Retail, Compliance, Ops) | Discover current-state pain points | 2026-04-22 | 2026-05-03 | M. Kurilenko | None |
| ACT-02 | As-is process modelling (BPMN) | Baseline current flow | 2026-04-29 | 2026-05-10 | T. Adeyemi (BA) | ACT-01 |
| ACT-03 | Regulatory elicitation with Compliance | Identify KYC controls | 2026-05-03 | 2026-05-13 | M. Kurilenko | ACT-01 |
| ACT-04 | To-be process and story mapping | Define future state | 2026-05-10 | 2026-05-27 | T. Adeyemi | ACT-02, ACT-03 |
| ACT-05 | Story writing + AC for Release 1 | Backlog readiness | 2026-05-20 | 2026-06-07 | BA team | ACT-04 |
| ACT-06 | Refinement support (sprint rhythm) | Sprint-ready backlog | 2026-06-10 | 2026-08-12 | BA team | ACT-05 |
| ACT-07 | UAT scenario authoring | UAT entry readiness | 2026-07-22 | 2026-08-15 | M. Kurilenko | ACT-05 |
| ACT-08 | Cutover comms and runbook BA input | Release readiness | 2026-08-19 | 2026-09-05 | T. Adeyemi | ACT-07 |

## 4. Deliverables and Artefacts
| ID | Deliverable | Classification | Linked milestone | Owner | Reviewer | Approver | Due date |
|---|---|---|---|---|---|---|---|
| DEL-01 | Stakeholder Map | Mandatory | MS-01 | M. Kurilenko | BA Chapter | Programme Director | 2026-05-03 |
| DEL-02 | As-is Process Model | Mandatory | MS-01 | T. Adeyemi | Process Owner | Programme Director | 2026-05-06 |
| DEL-03 | Regulatory Requirements Note | Mandatory | MS-02 | M. Kurilenko | Compliance | Solution Architect | 2026-05-27 |
| DEL-04 | To-be Process + Story Map | Mandatory | MS-02 | T. Adeyemi | PO, Arch | Solution Architect | 2026-06-07 |
| DEL-05 | Release 1 Backlog (stories + AC) | Mandatory | MS-03 | BA team | PO, Tech Lead | PO | 2026-06-14 |
| DEL-06 | UAT Scenario Pack | Mandatory | MS-04 | M. Kurilenko | QA Lead | QA Lead | 2026-08-15 |
| DEL-07 | Cutover BA Pack | MVP | MS-05 | T. Adeyemi | Release Manager | Sponsor | 2026-09-05 |
| DEL-08 | Requirements Traceability Matrix | Mandatory | All | M. Kurilenko | BA Chapter | Solution Architect | Updated at each gate |

## 5. Capacity and Dependency Plan
| ID | Resource / dependency | Type | Availability / SLA | Used by | Risk if unavailable |
|---|---|---|---|---|---|
| CAP-01 | BA Lead (M. Kurilenko) | Internal | 0.8 FTE | ACT-01, ACT-03, ACT-07 | H — critical path |
| CAP-02 | BA (T. Adeyemi) | Internal | 1.0 FTE | ACT-02, ACT-04, ACT-08 | H — critical path |
| CAP-03 | Compliance SME (N. Abade) | SME | 4 hrs/week during ACT-03 | ACT-03 | M — regulatory gap |
| CAP-04 | Solution Architect review | Internal | 5 business days | MS-02, MS-03 | M — gate delay |
| CAP-05 | Vendor KYC API docs | Vendor | TBC — ordered 2026-04-25 | ACT-04, ACT-05 | H — blocks story writing |

## 6. Review and Approval Routing
| ID | Artefact | Review forum | Review SLA | Approval forum | Approval SLA |
|---|---|---|---|---|---|
| REV-01 | DEL-01, DEL-02 | BA Chapter review | 3 business days | Programme board | 2 business days |
| REV-02 | DEL-03 | Compliance forum | 5 business days | Gate meeting | Same day |
| REV-03 | DEL-04 | ARB | 5 business days | Gate meeting | Same day |
| REV-04 | DEL-05 | Refinement | Same meeting | PO async | 2 business days |
| REV-05 | DEL-06 | QA review | 3 business days | QA sign-off | 2 business days |
| REV-06 | DEL-07 | Release checkpoint | 2 business days | Go/No-Go | Same day |

## 7. Traceability and Change Handling
| Area | Approach | Tool / storage | Owner |
|---|---|---|---|
| Requirement traceability | Two-way RTM from requirement to story to test; updated at each sprint close | Jira + Confluence RTM page | M. Kurilenko |
| Requirement versioning | Baseline at gates (MS-01, MS-02); deltas tracked in change log between gates | Confluence versioning | M. Kurilenko |
| Change control | CR raised in Jira, triaged weekly; > 10% scope delta routed to Steering | Jira CR project | T. Adeyemi |
| Impact assessment | BA drafts within 3 business days; architect and PO co-sign | Jira CR ticket | M. Kurilenko |

## 8. Risks, Assumptions, and Issues
| ID | Type | Description | Likelihood | Impact | Mitigation / next step | Owner |
|---|---|---|---|---|---|---|
| RAI-01 | Risk | Vendor KYC API docs delayed | M | H | Pre-order 2026-04-25; escalate if no docs by 2026-05-06 | M. Kurilenko |
| RAI-02 | Assumption | Compliance SME available 4 hrs/week through ACT-03 | - | H if violated | Re-confirm weekly; escalate at miss | N. Abade |
| RAI-03 | Risk | Architect review SLA drifts beyond 5 days | M | M | Book review slots at baseline; use ESC to CTO | M. Kurilenko |
| RAI-04 | Issue | Paper KYC retention policy unclear | - | M | Route to Compliance forum 2026-05-06 | N. Abade |

## 9. Baseline Approval and Replanning Triggers
- **Baseline approver:** K. Okafor (Sponsor)
- **Approval date:** 2026-04-22
- **Storage location:** Confluence / COD / 02-BA-Plan / ba-project-plan-v1.0
- **Replanning triggers:** Gate slip > 10 business days; scope delta > 15%; loss of CAP-01 or CAP-02; vendor dependency (CAP-05) unresolved by 2026-05-10
- **Reporting cadence:** Weekly BA status in programme report; gate-by-gate plan-vs-actual in steerco deck
````
