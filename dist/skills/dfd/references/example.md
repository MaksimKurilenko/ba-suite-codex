# Data Flow Diagram — Worked Example (reference only)

````markdown
# Data Flow Diagram — Claims Portal FNOL Intake (Level 1)

## 1. Metadata
| Field | Value |
|---|---|
| Scope | Claims Portal — FNOL intake subsystem |
| Level | Level 1 |
| Notation | Yourdon-DeMarco |
| Prepared by | M. Kurilenko (BA) |
| Date | 2026-04-22 |
| Version | v1.0 |
| Source material | FNOL walkthrough, integration catalog, fraud vendor contract |
| Confidentiality | Internal |

## 2. External Entities, Processes, and Data Stores
| ID | Element | Type | Owner | Description |
|---|---|---|---|---|
| EE-01 | Policyholder | External entity | Claims Ops | Submits first notice of loss |
| EE-02 | Fraud Scoring Vendor | External entity | Fraud vendor | Returns risk score |
| EE-03 | Policy Admin System | External entity | Policy IT | Authoritative policy data |
| P-01 | Validate FNOL | Process | Claims Portal Eng | Checks required fields, policy validity |
| P-02 | Enrich & Score | Process | Claims Portal Eng | Enriches claim, calls fraud service |
| P-03 | Persist Claim | Process | Claims Portal Eng | Creates claim record |
| DS-01 | Claims Store | Data store | Claims Ops | Persisted claim records |
| DS-02 | Audit Log | Data store | Security | Append-only audit events |

## 3. Data Flows
| ID | From | To | Data label (meaning) | Payload summary | Sensitivity | Mode |
|---|---|---|---|---|---|---|
| F-01 | EE-01 | P-01 | FNOL submission | Policy #, loss details, contact, photos | PII | Real-time |
| F-02 | P-01 | EE-03 | Policy validation request | Policy #, date of loss | Internal | Real-time |
| F-03 | EE-03 | P-01 | Policy/coverage snapshot | Coverage limits, status | Internal | Real-time |
| F-04 | P-01 | P-02 | Validated claim draft | Normalized claim | PII | Real-time |
| F-05 | P-02 | EE-02 | Fraud score request | Claim summary (minimized) | PII | Real-time |
| F-06 | EE-02 | P-02 | Fraud score response | Score, reasons | Internal | Real-time |
| F-07 | P-02 | P-03 | Enriched claim | Claim + score | PII | Real-time |
| F-08 | P-03 | DS-01 | Persist claim | Claim record | PII | Real-time |
| F-09 | P-03 | DS-02 | Audit event | Actor, timestamp, action | Regulated | Event |

## 4. Trust Boundaries and Sensitivity Annotations
| ID | Boundary or flow | Concern | Detail | Control or follow-up |
|---|---|---|---|---|
| T-01 | F-05 | Minimization | Only necessary fields sent to third-party vendor | Field allow-list; mask PII where not required |
| T-02 | F-01 | Trust | Public-facing entry; unauthenticated at submit | Rate limit, bot protection, CAPTCHA review |
| T-03 | DS-01 | Retention | Claims retained per regulation | Confirm retention window with Compliance (N. Abade) |
| T-04 | F-09 | Regulated | Audit log required for claim decisions | Append-only store; tamper-evident hashing |

## 5. Derived Requirements
| ID | Requirement type | Statement | Source flow(s) | Owner |
|---|---|---|---|---|
| DR-01 | Security | All inbound submissions must be rate-limited to 10/min per IP | F-01 | R. Chen |
| DR-02 | Privacy | Fraud vendor payload limited to allow-listed fields | F-05 | N. Abade |
| DR-03 | Retention | Claims data retained 7 years; PII minimized after closure | F-08 | N. Abade |
| DR-04 | Monitoring | Audit events shipped to SIEM within 60 seconds | F-09 | J. Patel |
| DR-05 | Interface | Policy lookup must time out after 3s and fall back to degraded flow | F-02, F-03 | R. Chen |

## 6. Diagram
```mermaid
flowchart LR
    EE1["Policyholder"]
    EE2["Fraud Scoring Vendor"]
    EE3["Policy Admin System"]

    P1(("P-01 Validate FNOL"))
    P2(("P-02 Enrich & Score"))
    P3(("P-03 Persist Claim"))

    DS1[("DS-01 Claims Store")]
    DS2[("DS-02 Audit Log")]

    EE1 -- "F-01: FNOL (PII)" --> P1
    P1 -- "F-02: Policy lookup" --> EE3
    EE3 -- "F-03: Coverage snapshot" --> P1
    P1 -- "F-04: Validated draft" --> P2
    P2 -- "F-05: Score request (min.)" --> EE2
    EE2 -- "F-06: Score response" --> P2
    P2 -- "F-07: Enriched claim" --> P3
    P3 -- "F-08: Persist claim" --> DS1
    P3 -- "F-09: Audit event" --> DS2
```

## 7. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | Does fraud vendor accept field-level allow-list or require fixed schema? | Legal / R. Chen | 2026-05-02 |
| Q-02 | Confirm retention window for closed claims and PII minimization trigger | N. Abade | 2026-05-06 |

## 8. Review and Sign-off
- **Reviewers:** S. Weber (PO), R. Chen (Eng Lead), N. Abade (Compliance), J. Patel (Security)
- **Review deadline:** 2026-04-28
- **Sign-off status:** Draft
- **Channel for corrections:** Reply-all on DFD review thread.
````
