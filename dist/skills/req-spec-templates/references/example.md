# Requirements Specification Template Pack — Worked Example (reference only)

````markdown
# Requirements Specification Template Pack — Claims Portal Programme (Regulated)

## 1. Metadata
| Field | Value |
|---|---|
| Pack ID | TP-0005 |
| Version | 1.0 |
| Status | Approved |
| Date issued | 2026-04-22 |
| Delivery context | Regulated (FCA + GDPR) B2C insurance product |
| Pack owner | M. Kurilenko, Lead BA |
| Authoring audience | BAs, POs, tech writers supporting Claims Portal programme |
| Reviewing audience | Eng Leads, QA Lead, Compliance, SecOps |
| Linked artifacts | RAM-0014 attribute model, DoR/DoD v2026-Q2, Confluence space `claims-portal` |

## 2. Templates Included in the Pack
| ID | Template | Deliverable it produces | Authoring role | Reviewer roles | Mandatory in context? |
|---|---|---|---|---|---|
| TMP-01 | BRD template | Business Requirements Document | Lead BA | Sponsor, Compliance | Yes |
| TMP-02 | FRS template | Functional Requirements Specification | BA + PO | Eng Lead, QA Lead, SecOps | Yes |
| TMP-03 | User story template | Backlog story | PO | BA, Eng | Yes |
| TMP-04 | IRD template | Interface Requirements Document | BA + Tech Lead | Provider owner, Consumer owner, SecOps | Conditional (interface work) |
| TMP-05 | Scenario pack template | Scenario / use case set | BA | QA | Conditional (high-risk flows) |
| TMP-06 | Glossary entry template | Glossary term | BA | Domain SME | Yes (for new terms) |

## 3. Template Structure Specification (per template)
| Template ID | Section # | Section name | Purpose | Mandatory? | Author guidance / example | Common defects the field prevents |
|---|---|---|---|---|---|---|
| TMP-01 | 2 | Problem Statement | Frame the business problem without solution language | Yes | "Policyholders cannot file FNOL outside hours" — not "We need a portal" | Solution-biased intake |
| TMP-01 | 3 | Objectives & Measures | Quantified success criteria | Yes | KPI + baseline + target + date | Unmeasurable objectives |
| TMP-02 | 3 | Functional Requirements | Trigger + inputs + rules + outputs + exceptions | Yes | One row per FR with all five columns | "System handles errors appropriately" |
| TMP-02 | 7 | Error catalog | Named codes + user messages | Yes | E-NNNN + "<message>" | Implicit error behavior |
| TMP-03 | — | Acceptance Criteria | Gherkin G/W/T per flow | Yes | Given / When / Then + one exception | AC omitted or prose-only |
| TMP-04 | 5 | Security controls | Auth, authz, transport, PII | Yes | One row per control | Implicit security assumptions |
| TMP-05 | — | Recovery scenario | Post-failure path | Conditional (high-risk) | Every error path cites recovery steps | Error-only coverage |

## 4. Mandatory Field Matrix
| Field | TMP-01 | TMP-02 | TMP-03 | TMP-04 | TMP-05 | Rationale |
|---|---|---|---|---|---|---|
| Owner | M | M | M | M | M | Accountability routing |
| Priority (MoSCoW) | M | M | M | — | — | Ordering |
| Acceptance evidence link | — | M | M | M | M | Testability |
| Compliance tag | C | C | C | C | C | Review routing |
| Source / provenance | M | M | M | M | M | Traceability |
| Data sensitivity | C | C | C | C | C | Privacy routing |
| Linked upstream artifact | — | M (BRD) | M (FR) | M (FRS) | M (FR) | Traceability chain |

Legend: M = Mandatory, C = Conditional, — = Not applicable.

## 5. Quality Checklist (per template)
| Template | Checklist item | Gate (DoR / DoD / Review) | Owner |
|---|---|---|---|
| TMP-01 | Problem stated in business language, no solution phrasing outside Section 7 | DoR | BA |
| TMP-01 | Every objective has baseline, target, measurement owner, date | DoR | BA |
| TMP-02 | Every FR row has trigger, inputs, processing rules, outputs, exception | DoR | BA + QA |
| TMP-02 | All errors catalogued with codes and user messages | DoR | BA + QA |
| TMP-02 | Trace links to BRD items populated | DoD | BA |
| TMP-03 | INVEST compliance; AC covers happy + exception + business rule | DoR | PO + BA |
| TMP-04 | Provider and consumer owners both named | DoR | BA |
| TMP-04 | Contract test plan populated | DoD | Tech Lead |
| TMP-05 | Coverage includes happy, alt, error, recovery | Review | BA + QA |

## 6. Tool Mapping and Automation
| Template | Tool | Location / path | Field mapping notes | Automation (lint / macro) | Owner |
|---|---|---|---|---|---|
| TMP-01 | Confluence | Space `claims-portal`, parent `BRDs` | Page properties: Owner, Status, Version, LinkedBRD | Page-properties report; lint macro for empty mandatory cells | M. Kurilenko |
| TMP-02 | Confluence | Space `claims-portal`, parent `FRSs` | Tables map to trace macros | Coverage lint script `frs-lint` in CI | M. Kurilenko |
| TMP-03 | Jira | Project CLAIM, Story issue type | Custom fields: Priority, Risk, Compliance tag, Acceptance evidence URL | Jira automation rule `story-dor-validator` | Scrum Master |
| TMP-04 | Confluence + Pact repo | `claims-portal/IRDs` + `claims-portal-cc-pact` | IRD ID ↔ Pact contract tag | Contract test gate in CI | M. Iqbal |
| TMP-05 | Confluence | `claims-portal/Scenarios` | — | None | QA Lead |

## 7. Rollout Plan and Governance
| ID | Action | Owner | Due date | Status |
|---|---|---|---|---|
| RO-01 | Publish pack + 1h walk-through for BA chapter | M. Kurilenko | 2026-04-29 | Open |
| RO-02 | Migrate in-flight BRD/FRS artifacts to v1.0 | BA team | 2026-05-13 | Open |
| RO-03 | Monthly template-quality sampling (10 random items) | QA Lead + BA | 2026-05-31 (first sample) | Open |
| RO-04 | Retrospective on template defects to feed v1.1 | M. Kurilenko | 2026-08-31 | Open |

## 8. Review and Sign-off
| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| Head of BA Chapter | BA Chapter lead | Approved | 2026-04-22 | — |
| QA Lead | QA | Approved | 2026-04-22 | — |
| N. Abade | Compliance | Approved with conditions | 2026-04-22 | Add explicit retention-policy field to TMP-01 in v1.1 |
| R. Chen | Eng Director | Approved | 2026-04-22 | — |
````
