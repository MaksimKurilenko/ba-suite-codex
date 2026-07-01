# Onion Diagram — Worked Example (reference only)

````markdown
# Onion Diagram — Claims Portal MVP

## 1. Metadata
| Field | Value |
|---|---|
| Initiative / product | Claims Portal MVP |
| Core / nucleus | Claims Portal delivery squad |
| Purpose of layering | Governance layers and access pathways |
| Prepared by | M. Kurilenko (BA) |
| Date | 2026-04-22 |
| Version | v1.0 |
| Source material | Stakeholder register v2, sponsor interview, ARB charter |
| Confidentiality | Internal |

## 2. Layer Definitions
| Layer | Label | Definition | Engagement depth |
|---|---|---|---|
| L1 | Core delivery | Claims Portal squad (PO, BA, Eng, QA, Design) | Daily, full detail |
| L2 | Enterprise / adjacent | Claims Ops, Policy IT, Payments IT, Content Platform | Weekly, working-level |
| L3 | Extended / governance | ARB, Compliance, Security, Data Governance | Biweekly, decision-focused |
| L4 | External / environmental | Regulator, Fraud vendor, Legal counsel | Formal, summarized |

## 3. Stakeholders by Layer
| ID | Layer | Stakeholder | Role | Engagement owner | Notes |
|---|---|---|---|---|---|
| S-01 | L1 | S. Weber | Product Owner | M. Kurilenko | Decision authority on MVP scope |
| S-02 | L1 | R. Chen | Eng Lead | M. Kurilenko | Owns technical decisions |
| S-03 | L2 | L. Ortiz | Claims Ops Lead | S. Weber | Primary user voice |
| S-04 | L2 | Policy IT SME | Integration owner | R. Chen | Policy Admin interface owner |
| S-05 | L3 | Architecture Review Board | Governance body | R. Chen | Ratifies SSO and integration decisions |
| S-06 | L3 | N. Abade | Compliance lead | M. Kurilenko | Retention and DPA decisions |
| S-07 | L3 | J. Patel | Security lead | R. Chen | Threat model and SIEM review |
| S-08 | L4 | State insurance regulator | External body | Legal | Filings and retention rules |
| S-09 | L4 | Fraud Scoring Vendor | External vendor | Procurement | DPA in progress |

## 4. Gatekeepers, Approval Paths, and Bottleneck Risks
| ID | Layer boundary | Gatekeeper | Access friction | Impact | Primary route | Contingency / fast-path |
|---|---|---|---|---|---|---|
| G-01 | L2 → L3 (ARB) | ARB Chair | Monthly cadence; SSO decision waits | H — blocks build | ARB 2026-05-06 | Pre-brief chair; request written-vote path |
| G-02 | L3 → L4 (Regulator) | Legal counsel | External turnaround 15 business days | M — schedule risk | Formal filing | Early engagement via compliance |
| G-03 | L2 boundary | Policy IT SME | Single SME, holiday coverage gap | M — knowledge loss | Weekly sync | Document interface; nominate backup SME |
| G-04 | L3 (Compliance) | N. Abade | Retention policy not finalized | M — scope risk | Compliance review 2026-05-02 | Provisional scope with change trigger |

## 5. Diagram
```mermaid
flowchart TB
    subgraph L4["L4 — External / Environmental"]
        direction TB
        subgraph L3["L3 — Extended / Governance"]
            direction TB
            subgraph L2["L2 — Enterprise / Adjacent"]
                direction TB
                subgraph L1["L1 — Core Delivery"]
                    CORE(("Claims Portal Squad"))
                end
                OPS["Claims Ops"]
                POLICY["Policy IT"]
                PAY["Payments IT"]
                CONTENT["Content Platform"]
            end
            ARB["Architecture Review Board"]
            COMP["Compliance"]
            SEC["Security"]
            DG["Data Governance"]
        end
        REG["State Regulator"]
        VEND["Fraud Vendor"]
        LEGAL["Legal Counsel"]
    end
```

## 6. Engagement Plan by Layer
| Layer | Cadence | Format | Information depth | Owner |
|---|---|---|---|---|
| L1 | Daily | Standup + working sessions | Full detail | M. Kurilenko |
| L2 | Weekly | Working group | Working-level artefacts | S. Weber |
| L3 | Biweekly | Steering / ARB | Decision-focused summary | R. Chen |
| L4 | As-needed | Formal submission / email | Summary + attachments | Legal |

## 7. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | Confirm ARB written-vote path for SSO decision if cadence slips | R. Chen | 2026-04-29 |
| Q-02 | Nominate backup SME for Policy IT interface | Policy IT Mgr | 2026-05-02 |

## 8. Review and Sign-off
- **Reviewers:** S. Weber (PO), Sponsor (T. Novak), R. Chen (Eng Lead)
- **Review deadline:** 2026-04-26
- **Sign-off status:** Draft
- **Channel for corrections:** Reply-all on stakeholder-map review thread.
````
