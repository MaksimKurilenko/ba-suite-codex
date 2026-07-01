# Requirements Attribute Model — Worked Example (reference only)

````markdown
# Requirements Attribute Model — Claims Portal Programme

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | RAM-0014 |
| Version | 1.0 |
| Status | Approved |
| Date issued | 2026-04-22 |
| Scope | Claims Portal MVP + Phase-2 backlog (Jira project CLAIM) |
| Model owner | M. Kurilenko, Lead BA |
| Tooling in scope | Jira project CLAIM, Confluence space `claims-portal`, Jira Xray for tests |
| Linked artifacts | req-attributes-doc v1.0, DoR checklist 2026-Q2, Compliance register |

## 2. Governance Decisions Driving the Model
| ID | Decision a stakeholder needs to make | Attribute(s) that support it | Owner of decision | Cadence |
|---|---|---|---|---|
| GOV-01 | Sprint priority ordering | Priority, Risk, Compliance tag | S. Weber (PO) | Per sprint |
| GOV-02 | Compliance review routing | Compliance tag, Data sensitivity | N. Abade (Compliance) | On item creation |
| GOV-03 | Release go/no-go | Validation method, Test status, Acceptance evidence link | R. Chen (Eng Lead) | Per release |
| GOV-04 | Capacity forecasting | Estimate confidence, Dependency list | Scrum Masters | Per sprint planning |

## 3. Attribute Dictionary
| ID | Attribute | Definition | Allowed values | Data type | Mandatory? | Default | Set by | Updated by | Update trigger |
|---|---|---|---|---|---|---|---|---|---|
| ATT-01 | Priority | MoSCoW classification against the release commitment | Must, Should, Could, Won't | enum | Yes | — | PO | PO | Refinement |
| ATT-02 | Status | Current lifecycle state | To do, In refinement, Ready, In progress, In review, Done, Rejected | enum | Yes | To do | BA | Team | State transition |
| ATT-03 | Owner (BA) | Analyst accountable for the requirement | Jira user | user ref | Yes | — | Lead BA | Lead BA | Assignment |
| ATT-04 | Source | Where the requirement came from | Workshop, Interview, Policy, Regulator, Support ticket, Other | enum | Yes | — | BA | BA | Creation |
| ATT-05 | Risk | Delivery risk of the requirement | High, Medium, Low | enum | Yes | Low | BA | BA + Eng Lead | Refinement |
| ATT-06 | Compliance tag | Regulatory / privacy scope | GDPR, FCA, PCI, None | multi-select enum | Conditional (if data entities touched) | None | BA | Compliance | Item creation or entity change |
| ATT-07 | Data sensitivity | Sensitivity of data handled | PII, PCI, PHI, Internal, Public | enum | Conditional (if data touched) | Internal | BA | Compliance | Item creation |
| ATT-08 | Validation method | How acceptance will be proven | Unit test, Integration test, UAT, Audit review, Manual | multi-select enum | Yes | — | BA + QA | QA | Pre-sprint |
| ATT-09 | Acceptance evidence link | URL to test case, report, or artifact proving acceptance | URL | string | Yes at Done | — | QA | QA | Item move to Done |
| ATT-10 | Dependency list | Linked blocking items | Jira link(s) | ref list | Conditional | — | BA | BA + Eng Lead | Refinement |
| ATT-11 | Estimate confidence | Confidence in current sizing | High, Medium, Low | enum | Yes at Ready | Medium | Team | Team | Sprint planning |

## 4. Readiness Gates and Enforcement
| Gate | Attributes required | Enforcement mechanism | Exception process | Owner |
|---|---|---|---|---|
| Refinement entry | ATT-01, ATT-03, ATT-04 | Jira workflow validator — cannot move to `In refinement` without these | PO override + comment | M. Kurilenko |
| Sprint entry (Ready) | ATT-01, ATT-05, ATT-06, ATT-07, ATT-08, ATT-10, ATT-11 | Jira automation rule + DoR checklist | PO + Eng Lead sign-off in sprint planning | Scrum Master |
| Release entry | ATT-08, ATT-09 populated on every Done item | Release checklist + Xray coverage report | Release Manager override with QA evidence | R. Chen |

## 5. Data Quality Rules and Metrics
| ID | Rule | Applies to | Detection query / report | Target | Review cadence | Owner |
|---|---|---|---|---|---|---|
| DQ-01 | No open item in current sprint with empty ATT-01 | Story, Task, Bug | JQL saved filter `rAttrs-dq-01` | 0 items | Daily (standup dashboard) | Scrum Master |
| DQ-02 | Items touching customer data must have ATT-06 and ATT-07 set | Story | JQL filter `rAttrs-dq-02` | 0 violations | Weekly | Compliance |
| DQ-03 | Done items must have ATT-09 link | Story | Xray report `coverage-evidence` | 100% | Per release | QA Lead |
| DQ-04 | Ready items must have ATT-11 = High or explicit reason | Story | JQL filter `rAttrs-dq-04` | 95% | Sprint planning | Scrum Master |
| DQ-05 | Stale owner (no update > 30 days) | All items | JQL filter `rAttrs-dq-05` | <5% | Monthly | Lead BA |

## 6. Cross-Team Mapping and Shared Semantics
| Attribute | Business term | Engineering term | QA term | Compliance term | Canonical definition owner |
|---|---|---|---|---|---|
| ATT-01 Priority | Business priority | MoSCoW | Test priority | — | S. Weber |
| ATT-05 Risk | Business risk | Delivery risk | Test risk | Operational risk | R. Chen |
| ATT-06 Compliance tag | — | — | Compliance scope | Regulatory scope | N. Abade |
| ATT-07 Data sensitivity | Customer data flag | Data class | Test data class | Data classification | N. Abade |

## 7. Backfill Plan and Remediation
| ID | Gap | Affected items (count / IDs) | Remediation action | Owner | Due date | Status |
|---|---|---|---|---|---|---|
| REM-01 | 47 items missing ATT-06 Compliance tag | 47 stories (sample: CLAIM-120, 121, 130) | Compliance sweep with BA pairing | N. Abade | 2026-05-06 | In progress |
| REM-02 | 12 Done items missing ATT-09 evidence link | CLAIM-080..091 | QA retro-link from Xray | QA Lead | 2026-04-29 | Open |
| REM-03 | All items in `Phase-2` epic missing ATT-05 Risk | 31 stories | BA + Eng Lead refinement session | M. Kurilenko | 2026-05-13 | Open |

## 8. Review and Sign-off
| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| S. Weber | Product Owner | Approved | 2026-04-22 | — |
| R. Chen | Eng Lead | Approved | 2026-04-22 | — |
| N. Abade | Compliance | Approved with conditions | 2026-04-22 | REM-01 must close by 2026-05-06 |
| QA Lead | QA | Approved | 2026-04-22 | — |
````
