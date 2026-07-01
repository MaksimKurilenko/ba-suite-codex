# BA Communication Plan — Worked Example (reference only)

````markdown
# BA Communication Plan — Order Management Replatform (OMR)

## 1. Metadata
| Field | Value |
|---|---|
| Plan owner | M. Kurilenko (Lead BA) |
| Sponsor | P. Janssen (COO) |
| Initiative / scope | Replace legacy OMS with cloud-native order platform over 3 releases. |
| Delivery model | Hybrid — SAFe ART with waterfall gating at release boundaries |
| Planning horizon | Rolling wave — 6 weeks detailed, 6 months indicative |
| Plan version | v1.0 |
| Effective from | 2026-04-22 |
| Next review | 2026-07-22 |
| Single source of truth | Confluence space OMR / Jira project OMR |

## 2. Audience Segments
| ID | Segment | Role type | Information need | Decision rights | Preferred channel |
|---|---|---|---|---|---|
| AUD-01 | OMR Steering Committee | Sponsor | Release scope, risk posture, budget | Approves scope change > 10% | Monthly steerco deck |
| AUD-02 | Product Owners (3) | Decision-maker | Backlog state, ready stories | Approves sprint scope | Jira + refinement |
| AUD-03 | Architecture Review Board | SME | NFR, integration decisions | Ratifies design decisions | ARB sync |
| AUD-04 | Warehouse Ops leads | User | Process changes, cutover plan | Consulted | Bi-weekly demo |
| AUD-05 | Compliance | SME | Retention, audit controls | Consulted | Email + register |

## 3. Forums and Cadence
| ID | Forum | Purpose | Cadence | Required participants | Output artefact | Owner |
|---|---|---|---|---|---|---|
| FOR-01 | Backlog Refinement | Validate ready stories | Weekly Tue 10:00 CET | BA, PO, Tech Lead | Updated Jira items | M. Kurilenko |
| FOR-02 | ARB | Ratify architecture decisions | Bi-weekly Thu 14:00 CET | ARB members | Architecture Decision Log | R. Chen |
| FOR-03 | Steering Committee | Release / budget decisions | Monthly first Wed | Steerco | Decision minutes | P. Janssen |
| FOR-04 | Ops Demo | Validate process fit | Bi-weekly Fri 15:00 CET | Ops leads, BA, PO | Demo feedback log | L. Ortiz |
| FOR-05 | Compliance Review | Validate controls | On demand + release gate | BA, Compliance | Compliance Register update | N. Abade |

## 4. Artefact-to-Forum Mapping
| ID | Artefact | Review forum | Channel | Approver | Turnaround SLA |
|---|---|---|---|---|---|
| ART-01 | User stories (ready) | FOR-01 | Sync + Jira | PO | Same meeting |
| ART-02 | Solution Design Document | FOR-02 | Async Confluence + sync ARB | ARB chair | 5 business days |
| ART-03 | Release Scope Pack | FOR-03 | Steerco deck | Sponsor | 3 business days pre-steerco |
| ART-04 | Process walkthroughs | FOR-04 | Demo + Miro | Ops Lead | Same meeting |
| ART-05 | Data retention note | FOR-05 | Email + register | Compliance Lead | 5 business days |

## 5. Communication Paths and SLAs
| ID | Trigger / event | Audience | Channel | Response window | Owner |
|---|---|---|---|---|---|
| PATH-01 | Scope change raised | AUD-01, AUD-02 | CR form + steerco | 10 business days | M. Kurilenko |
| PATH-02 | Ready-for-sprint handoff | AUD-02 | Jira refinement tag | 2 business days | BA on rotation |
| PATH-03 | Architecture decision needed | AUD-03 | ARB intake form | Next ARB (max 2 weeks) | R. Chen |
| PATH-04 | Release cutover comms | AUD-04, AUD-05 | Email + ops bulletin | 10 business days ahead | L. Ortiz |

## 6. Escalation Routes
| ID | Trigger condition | Level 1 owner | Level 2 owner | Time to escalate | Resolution forum |
|---|---|---|---|---|---|
| ESC-01 | Approval overdue > 5 business days | M. Kurilenko | P. Janssen | 2 business days after breach | FOR-03 |
| ESC-02 | ARB decision blocked by missing SME | R. Chen | CTO | 1 ARB cycle | Ad-hoc ARB |
| ESC-03 | Compliance question unresolved | N. Abade | CCO | 5 business days | FOR-05 |

## 7. Communication Risks and Mitigations
| ID | Risk | Cause | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| CR-01 | Approval latency from steerco monthly cadence | Cadence mismatch with sprint rhythm | H — blocks release | Introduce interim written approval channel for < 10% scope moves | P. Janssen |
| CR-02 | Warehouse SMEs in UTC+8 outside refinement hours | Time-zone spread | M — slow validation | Async Loom walkthroughs + bi-weekly sync at overlap hour | L. Ortiz |
| CR-03 | Confluence / SharePoint dual storage creates version drift | Tooling fragmentation | M — rework | Declare Confluence as single source; lock SharePoint to read-only mirror | M. Kurilenko |

## 8. Operational Signals and Leading Indicators
| ID | Indicator | Threshold | Response action | Owner |
|---|---|---|---|---|
| IND-01 | Stories declined at sprint entry | > 2 per sprint | Tighten Definition of Ready + rerun calibration | M. Kurilenko |
| IND-02 | Approval SLA breach rate | > 15% in a month | Trigger ESC-01 + re-examine cadence | P. Janssen |
| IND-03 | Late clarifications in same feature area | > 3 in a release | Add targeted elicitation session | BA on rotation |

## 9. Review, Approval, and Distribution
- **Plan approver:** P. Janssen (COO)
- **Approval date:** 2026-04-22
- **Distribution list:** AUD-01 through AUD-05, BA chapter leads
- **Revision trigger:** Release boundary, material org change, or 2+ IND thresholds breached in a quarter
- **Storage location:** Confluence / OMR / 01-Governance / ba-comm-plan-v1.0

````
