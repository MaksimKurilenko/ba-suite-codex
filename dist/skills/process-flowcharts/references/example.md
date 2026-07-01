# Process Flowchart — Worked Example (reference only)

````markdown
# Process Flowchart — Customer Onboarding (Retail Banking)

## 1. Metadata
| Field | Value |
|---|---|
| Process name | Retail Customer Account Onboarding |
| Scope | Application submitted → Account active |
| Variant | As-is |
| Detail level | L3 detailed |
| Process owner | P. Singh (Head of Onboarding) |
| Modeler | M. Kurilenko (BA) |
| Source evidence | 5 branch observations, KYC SOP v4, CRM logs Q1-2026 |
| Version | v0.9 |
| Status | Reviewed |

## 2. Actors and Handoffs
| ID | Actor / role | Type | Responsibilities | Handoff to |
|---|---|---|---|---|
| ACT-01 | Applicant | External | Submits application, provides ID documents | ACT-02 |
| ACT-02 | Branch Officer | Internal | Intake, document capture, initial review | ACT-03 |
| ACT-03 | KYC Analyst | Internal | Identity verification, sanctions screen | ACT-04 |
| ACT-04 | Core Banking System | System | Account creation, card issuance | ACT-01 |

## 3. Steps and Decisions
| ID | Type | Label | Actor | Input | Output | Rule / reference |
|---|---|---|---|---|---|---|
| STEP-01 | Start | Application received | ACT-02 | Branch walk-in or online form | New application record | — |
| STEP-02 | Task | Capture ID documents | ACT-02 | Applicant ID, proof of address | Document set | KYC SOP §2 |
| STEP-03 | Decision | Documents complete? | ACT-02 | Document set | Yes / No | BR-01 |
| STEP-04 | Task | Request missing documents | ACT-02 | Gap list | Applicant notification | KYC SOP §3 |
| STEP-05 | Task | Run KYC and sanctions screen | ACT-03 | Document set | Screen result | BR-02 |
| STEP-06 | Decision | Screen clear? | ACT-03 | Screen result | Clear / Hit | BR-03 |
| STEP-07 | Wait | Queue for compliance review | ACT-03 | Hit record | Compliance decision | SLA 2 business days |
| STEP-08 | Task | Create account and issue card | ACT-04 | Approved application | Active account | System rule CB-07 |
| STEP-09 | End | Account active | ACT-04 | Active account | Welcome notification | — |

## 4. Exceptions and Loops
| ID | Triggered at | Exception / loop description | Re-entry step | Owner |
|---|---|---|---|---|
| EX-01 | STEP-04 | Applicant does not return with documents within 10 days | Application expired (closed) | ACT-02 |
| EX-02 | STEP-07 | Compliance review rejects | Application declined (closed) | ACT-03 |
| EX-03 | STEP-05 | System outage blocks sanctions screen | Manual screen per SOP §6 | ACT-03 |

## 5. Business Rules and Derived Requirements
| ID | Source step | Type | Statement |
|---|---|---|---|
| BR-01 | STEP-03 | Rule | Required documents: photo ID, proof of address ≤ 3 months old |
| BR-02 | STEP-05 | Control | Sanctions screen against OFAC, EU, UN lists; result logged |
| BR-03 | STEP-06 | Rule | Any hit → route to compliance; no auto-approval |
| DR-01 | STEP-04 | Requirement | System must auto-send document request with 10-day expiry timer |
| DR-02 | STEP-07 | Requirement | SLA dashboard must track compliance review queue age |

## 6. Diagram
```mermaid
flowchart TD
    S1([STEP-01 Application received]) --> T1[STEP-02 Capture ID documents]
    T1 --> D1{STEP-03 Documents complete?}
    D1 -->|No| T2[STEP-04 Request missing documents]
    T2 -.->|EX-01 No return in 10d| X1([Application expired])
    T2 --> T1
    D1 -->|Yes| T3[STEP-05 Run KYC and sanctions screen]
    T3 --> D2{STEP-06 Screen clear?}
    D2 -->|Hit| W1[/STEP-07 Queue for compliance review/]
    W1 -.->|EX-02 Rejected| X2([Application declined])
    W1 -->|Approved| T4[STEP-08 Create account and issue card]
    D2 -->|Clear| T4
    T4 --> E1([STEP-09 Account active])
    T3 -.->|EX-03 System outage| T3
```

## 7. Pain Points and Control Observations
| ID | Step | Observation | Metric / proxy | Recommendation | Owner |
|---|---|---|---|---|---|
| PP-01 | STEP-04 | 28% of applications loop on missing documents | CRM logs 2026-Q1 | Add upfront document checklist with live validation | P. Singh |
| PP-02 | STEP-07 | Compliance queue averages 3.4 days vs 2-day SLA | Dashboard QK-12 | Staff one additional analyst; add hit-score auto-triage | N. Abade |
| PP-03 | STEP-05 | Manual fallback EX-03 used 14 times in Q1 without log trail | Incident log | Mandate logging template; add uptime SLA to vendor | R. Chen |

## 8. Review and Sign-off
- **Reviewers:** P. Singh (Head of Onboarding), N. Abade (Compliance), R. Chen (Eng Lead)
- **Validation evidence:** 5 branch walkthroughs 2026-04-10 → 04-14; CRM log sample matched 47 of 50 cases
- **Sign-off status:** Pending — awaiting compliance ratification 2026-04-28
- **Change control:** Confluence /onboarding/flowcharts/retail-v0.9
````
