# As-Is / To-Be Analysis — Worked Example (reference only)

````markdown
# As-Is / To-Be Analysis — New Hire IT Provisioning

## 1. Metadata
| Field | Value |
|---|---|
| Subject | New hire IT equipment and access provisioning |
| Scope | Offer accepted → First productive login |
| Analysis lens | Process + capability |
| Decision this supports | Whether to invest in an IDaaS + asset orchestration platform in FY27 |
| Business owner | T. Novak (Head of Workplace IT) |
| Analyst | M. Kurilenko (BA) |
| Source evidence | 12 new-hire tickets, HR handoff log, 4 manager interviews |
| Version | v1.1 |
| Status | Reviewed |

## 2. AS-IS Steps
| ID | Step | Actor | Input | Output | Issue / metric |
|---|---|---|---|---|---|
| AS-01 | Offer accepted in ATS | HR | Candidate record | Hire record | — |
| AS-02 | HR emails IT with new hire details | HR | Hire record | Email ticket | 18% arrive < 2 business days before start |
| AS-03 | IT manually creates AD account | IT Admin | Email | AD user | Median 1.3 days |
| AS-04 | IT orders laptop | Procurement | Email | PO | 40% of orders exceed 5-day SLA |
| AS-05 | Manager files separate app-access ticket | Manager | Email | Ticket | 62% of new hires wait > 3 days for app access |
| AS-06 | New hire collects laptop on day 1 | IT Admin | PO + user | Laptop issued | 28% experience delay of ≥ 1 day |

## 3. TO-BE Steps
| ID | Step | Actor | Input | Output | Outcome target |
|---|---|---|---|---|---|
| TB-01 | Offer accepted event published | ATS | Hire record | Event `hire.accepted` | — |
| TB-02 | IDaaS provisions AD + app entitlements from role template | IDaaS | Event + role | Active identity + entitlements | < 1h, > 98% auto-success |
| TB-03 | Asset orchestrator triggers laptop order | Asset platform | Event | PO | 100% orders placed within 15 min of event |
| TB-04 | Logistics ships pre-imaged laptop to home / office | Vendor | PO | Laptop delivered | ≥ 95% delivered 2 days before start |
| TB-05 | Day-1 self-service onboarding wizard | New hire | Laptop + identity | First login | ≥ 90% productive by lunch day 1 |
| TB-06 | Manager exceptions routed to ticket only for deviations | Manager | Role deviation | Ticket | < 10% of hires need manager ticket |

## 4. Diagram

### 4.1 AS-IS
```mermaid
flowchart TD
    A1([AS-01 Offer accepted]) --> A2[AS-02 HR emails IT]
    A2 --> A3[AS-03 Create AD account manually]
    A3 --> A4[AS-04 Order laptop]
    A2 --> A5[AS-05 Manager files app-access ticket]
    A4 --> A6([AS-06 Laptop collected day 1])
    A5 --> A6
```

### 4.2 TO-BE
```mermaid
flowchart TD
    B1([TB-01 Offer accepted event]) --> B2[TB-02 IDaaS provisions identity + apps]
    B1 --> B3[TB-03 Asset orchestrator orders laptop]
    B3 --> B4[TB-04 Pre-imaged laptop shipped]
    B2 --> B5[TB-05 Day-1 self-service wizard]
    B4 --> B5
    B5 --> B6([TB-06 Manager exception ticket if needed])
```

## 5. Gap Delta
| ID | AS-IS ref | TO-BE ref | Gap type | Description | Severity | Dependencies | Recommended action | Owner |
|---|---|---|---|---|---|---|---|---|
| GAP-01 | AS-02 | TB-01 | Capability | No event-driven integration between ATS and downstream systems | H — blocks automation | None | Procure or build event bus | T. Novak |
| GAP-02 | AS-03 | TB-02 | Tooling | No IDaaS with role-based entitlement templates | H — 1.3-day median delay | GAP-01 | Evaluate IDaaS vendors in RFP | T. Novak |
| GAP-03 | AS-04/AS-06 | TB-03/TB-04 | Process | Laptop orders lack orchestration; 40% breach 5-day SLA | M — hire productivity | GAP-01 | Contract asset orchestrator | Procurement |
| GAP-04 | AS-05 | TB-02/TB-06 | Role | Manager owns access requests that should be role-driven | M — 62% delay | GAP-02 | Define role templates; update RACI | HR + IT |
| GAP-05 | — | TB-05 | Data | No canonical new-hire role catalogue | L — enabler | — | Build catalogue with HR | HR |

## 6. Phased Closure Plan
| Phase | Gaps | Rationale for sequencing | Target outcome | Governance checkpoint |
|---|---|---|---|---|
| Phase 1 (Q3 FY27) | GAP-05 | Foundational data; low-risk | Role catalogue v1 published | HR council 2027-08-15 |
| Phase 2 (Q4 FY27) | GAP-01 | Enables all automation | Event bus live for ATS events | Arch Review Board 2027-11-10 |
| Phase 3 (Q1 FY28) | GAP-02, GAP-04 | Identity automation + role model | IDaaS auto-provisions ≥ 90% of hires | Steering 2028-02-20 |
| Phase 4 (Q2 FY28) | GAP-03 | Asset orchestration last — depends on identity | ≥ 95% laptops delivered 2 days early | Steering 2028-05-15 |

## 7. Review and Sign-off
- **Reviewers:** T. Novak (Workplace IT), HR BP, Procurement Lead, Security
- **Validation evidence:** Ticket sample 2026-Q1; HR process walkthrough 2026-04-16
- **Sign-off status:** Approved — 2026-04-21
- **Change control:** Confluence /workplace/provisioning/as-is-to-be-v1.1
````
