# BA Operating Model — Worked Example (reference only)

````markdown
# BA Operating Model — Acme Financial Services BA Practice

## 1. Metadata
| Field | Value |
|---|---|
| Practice owner | S. Novak (BA Practice Lead) |
| Sponsor | H. Ramirez (CIO) |
| Organisational scope | Acme FS — Retail, Corporate, and Wealth IT |
| Model intent | Standardization + scale enablement for 45-BA practice |
| Version | v1.0 |
| Effective from | 2026-05-01 |
| Next mandatory review | 2026-11-01 |
| Supersedes | v0.9 pilot (2025-10) |

## 2. Roles and Decision Rights
| ID | Role | Accountable for | Decisions owned | Consulted on | Reports to |
|---|---|---|---|---|---|
| ROL-01 | Lead BA | Programme-level requirements quality | Artefact set selection; Definition of Ready | Solution design, release scope | Programme Director |
| ROL-02 | Senior BA | Feature-level requirements | Story slicing, AC format | Architecture decisions | Lead BA |
| ROL-03 | BA | Backlog item readiness | AC detail, elicitation plan | - | Senior BA |
| ROL-04 | BA Practice Lead | Practice health and standards | Methodology, competency framework | All BA hiring | CIO |
| ROL-05 | BA Chapter Coach | Skill uplift, exemplar quality | Training curriculum | Coaching plans | BA Practice Lead |

## 3. Lifecycle Stages and Gates
| ID | Stage | Entry criteria | Exit criteria | Mandatory controls | Gate approver |
|---|---|---|---|---|---|
| STG-01 | Discovery | Approved initiative brief + sponsor named | Problem statement, stakeholder map, scope boundary agreed | Discovery peer review | Programme Director |
| STG-02 | Requirements Definition | Discovery exit + funding envelope | Baselined BRD or story set, traceability matrix started | BRD peer review, compliance sign-off | Solution Architect |
| STG-03 | Solution Design Support | Baselined requirements | Story-level ACs for release slice, NFRs tagged | ARB endorsement | ARB Chair |
| STG-04 | Build Support | Sprint entry ready | Sprint-ready stories in Jira with tests linked | Refinement checklist | Lead BA |
| STG-05 | Release Readiness | UAT plan approved | UAT pass + cutover runbook | Release gate review | Release Manager |

## 4. Artefact and Template Library
| ID | Artefact | Lifecycle stage | Mandatory / Optional | Owner | Quality criteria | Template location |
|---|---|---|---|---|---|---|
| ART-01 | Stakeholder Map | STG-01 | Mandatory | BA | RACI + influence levels populated | practice.acme/templates/stakeholder-map |
| ART-02 | BRD | STG-02 | Mandatory for regulated programmes; Optional elsewhere | Lead BA | All sections populated; no TBDs at baseline | practice.acme/templates/brd |
| ART-03 | User Stories + AC | STG-02, STG-04 | Mandatory | BA | INVEST pass + 3 AC categories | practice.acme/templates/story |
| ART-04 | Requirements Traceability Matrix | STG-02 to STG-05 | Mandatory | Senior BA | All functional reqs mapped to tests | practice.acme/templates/rtm |
| ART-05 | Process Model (BPMN) | STG-01 or STG-02 | Mandatory where process changes | BA | Validated with process owner | practice.acme/templates/bpmn |
| ART-06 | Decision Log | All stages | Mandatory | Lead BA | Rationale + owner for each entry | practice.acme/templates/decision-log |

## 5. Governance and Control Mechanisms
| ID | Control | Trigger | Forum | Cadence | Owner | Evidence |
|---|---|---|---|---|---|---|
| GOV-01 | Artefact peer review | Any Mandatory artefact reaching draft | BA Chapter review | Weekly | BA Chapter Coach | Review log row |
| GOV-02 | Stage gate review | Stage exit | Programme governance | Per programme cadence | Programme Director | Gate decision record |
| GOV-03 | Compliance check | Regulated scope detected | Compliance forum | Per release | Compliance Lead | Compliance register entry |
| GOV-04 | Exception request | Tailoring outside Flexible rules | Practice Council | Monthly | BA Practice Lead | Exception log |
| GOV-05 | Practice health review | Quarterly | BA Leadership | Quarterly | BA Practice Lead | Health scorecard |

## 6. Non-Negotiable vs Flexible Rules
| ID | Rule | Classification | Rationale | Tailoring allowance |
|---|---|---|---|---|
| RUL-01 | RTM maintained for any regulated scope | Non-negotiable | Regulatory audit evidence | None |
| RUL-02 | Decision Log maintained for all programmes | Non-negotiable | Governance audit trail | None |
| RUL-03 | Stage-gate peer review before exit | Non-negotiable | Quality floor | None |
| RUL-04 | BPMN notation for process models | Flexible | Readability preference | Substitutes allowed: plain-English flow, Visio swimlane |
| RUL-05 | BRD format for agile programmes | Flexible | Lean delivery preference | Story + epic narrative acceptable |

## 7. Adoption Roadmap
| ID | Milestone | Activities | Target date | Owner | Success measure |
|---|---|---|---|---|---|
| ADP-01 | Pilot in Wealth Programme | Coach 6 BAs; apply full model | 2026-06-30 | BA Chapter Coach | 100% gate compliance |
| ADP-02 | Rollout to Retail | Training + exemplar library | 2026-09-30 | BA Practice Lead | > 80% artefact conformance |
| ADP-03 | Rollout to Corporate | Training + coaching tour | 2026-12-15 | BA Practice Lead | > 80% artefact conformance |
| ADP-04 | Community of Practice launch | Monthly CoP + retro loop | 2026-07-15 | BA Chapter Coach | > 70% BA participation |
| ADP-05 | Version 1.1 review | Evidence-based revisions | 2026-11-01 | BA Practice Lead | Retro actions incorporated |

## 8. Measurement and Continuous Improvement
| ID | KPI | Definition | Source | Baseline | Target | Review cadence | Owner |
|---|---|---|---|---|---|---|---|
| KPI-01 | Peer-review defect density | Defects / 100 requirements | Review log | 7.8 | < 4 | Quarterly | BA Practice Lead |
| KPI-02 | Stage-gate first-pass rate | Gates passed without rework / total | Gate records | 62% | > 85% | Quarterly | Programme Directors |
| KPI-03 | Late-clarification rate | Late clarifications / stories in sprint | Jira | 18% | < 8% | Monthly | Lead BAs |
| KPI-04 | Template conformance | Artefacts using current template / mandatory artefacts | Audit sample | 54% | > 90% | Quarterly | BA Chapter Coach |
| KPI-05 | Exception volume | Exception requests / quarter | Exception log | TBC — baseline at Q3 | Stable or declining | Quarterly | BA Practice Lead |

## 9. Approval, Versioning, and Distribution
- **Model approver:** H. Ramirez (CIO)
- **Approval date:** 2026-04-22
- **Version history:** v0.9 pilot (2025-10) → v1.0 approved (2026-04-22)
- **Change-control forum:** Practice Council (monthly)
- **Distribution channel:** practice.acme intranet + CoP onboarding pack
- **Exception process:** Submit exception via GOV-04 with rationale, scope, and duration; decision within 2 weeks
````
