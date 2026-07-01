# Org Role Mapping — Worked Example (reference only)

````markdown
# Org Role Mapping — Claims Delivery Group

## 1. Metadata
| Field | Value |
|---|---|
| Function / initiative | Claims Delivery Group (Portal + Ops Tech + Platform + BA) |
| Strategic outcome supported | Faster, clearer cross-stream decisions to achieve MVP ship date and FY26 OKRs |
| Prepared by | M. Kurilenko (BA) |
| Date | 2026-04-22 |
| Version | v1.0 |
| Source material | Org design v1, 12 interviews, RACI audit, OKR pack |
| Confidentiality | Internal |

## 2. Role Charters
| ID | Role | Mission | Responsibilities | Decision rights | Artefact ownership | Backup coverage |
|---|---|---|---|---|---|---|
| R-01 | Head of Claims Delivery | Ensure claims tech capacity delivers strategy | Roadmap alignment, budget, exec escalation | Budget ≤ $1M; strategic roadmap | OKRs, roadmap | Deputy (TBC) |
| R-02 | Portal Product Lead | Own Claims Portal outcomes | Backlog priority, release scope | MVP/R2 scope; within budget | Portal roadmap, backlog | Ops Product Lead |
| R-03 | Ops Tech Lead | Own internal ops tooling | Ops backlog priority, release readiness | Ops tooling scope | Ops tooling roadmap | Portal Product Lead |
| R-04 | Platform Lead | Provide shared services | Platform roadmap, schema stewardship | Schema changes; shared service APIs | Platform ADRs, schema catalog | Senior platform eng |
| R-05 | BA Lead | Requirements quality and standards | BA artefact standards, elicitation cadence | BA method, templates | BA playbook | Senior BA |
| R-06 | Portal Eng Manager | Deliver portal build | Staffing, on-call, eng quality | Tech choices within architecture principles | Squad charter, on-call rota | Ops Eng Manager |
| R-07 | Ops Eng Manager | Deliver ops tooling | Staffing, on-call, eng quality | Tech choices within architecture principles | Squad charter | Portal Eng Manager |
| R-08 | Platform Eng Manager | Operate platform | Staffing, on-call, SLO | Platform tech choices | Runbooks, SLO report | Senior platform eng |

## 3. Decision Rights (RACI-style)
| Decision | Driver (D) | Approver (A) | Consulted (C) | Informed (I) |
|---|---|---|---|---|
| Portal MVP scope | R-02 | R-01 | R-04, R-05, R-06 | R-03 |
| Shared DB schema change | R-04 | ARB | R-02, R-03, Data Steward | R-01 |
| Fraud vendor contract renewal | Procurement | CFO | R-02, R-04, Legal | R-01 |
| On-call rotation change | R-06/R-07/R-08 | R-01 | R-05 | Squads |
| BA artefact standard update | R-05 | R-01 | R-02, R-03 | All BAs |
| Platform request prioritization | R-04 | R-01 | R-02, R-03 | Squads |

## 4. Interaction Contracts
| ID | Interaction | Parties | Cadence | SLA / output | Escalation path |
|---|---|---|---|---|---|
| IX-01 | Platform intake triage | R-04 + stream leads | Weekly | Triaged within 5 business days | R-01 |
| IX-02 | Roadmap alignment | R-01, R-02, R-03, R-04, R-05 | Monthly | Published roadmap deltas | COO |
| IX-03 | Cross-stream change board | R-02, R-03, R-04 | Biweekly | Signed change record | R-01 |
| IX-04 | Requirement validation sync | R-02, R-05 + POs/BAs | Weekly | Backlog updates with AC | R-01 |
| IX-05 | Incident review | R-06/R-07/R-08 | Per incident | Post-mortem within 5 days | R-01 |
| IX-06 | BA standards guild | R-05 + BAs | Biweekly | Updated standards | R-01 |

## 5. Diagram
```mermaid
flowchart TD
    R1["R-01 Head of Claims Delivery"]
    R1 --> R2["R-02 Portal Product Lead"]
    R1 --> R3["R-03 Ops Tech Lead"]
    R1 --> R4["R-04 Platform Lead"]
    R1 --> R5["R-05 BA Lead"]

    R2 --> R6["R-06 Portal Eng Manager"]
    R3 --> R7["R-07 Ops Eng Manager"]
    R4 --> R8["R-08 Platform Eng Manager"]

    R2 -. IX-03 change board .- R4
    R3 -. IX-03 change board .- R4
    R2 -. IX-04 requirements sync .- R5
    R6 -. backup .- R7
```

## 6. Gaps, Overlaps, and Coverage Risks
| ID | Type | Description | Owner | Remediation |
|---|---|---|---|---|
| G-01 | Single-point-of-failure | R-01 has no named deputy | COO | Appoint deputy by 2026-05-06 |
| G-02 | Gap | No explicit owner for fraud vendor relationship | Procurement | Assign vendor manager |
| G-03 | Overlap | R-02 and R-03 both claim release-calendar authority | R-01 | R-01 arbitrates; update charter |
| G-04 | Gap | BA coverage for ops tooling below threshold | R-05 | Assign second BA |

## 7. Hiring, Onboarding, and Governance Implications
| ID | Area | Implication | Owner |
|---|---|---|---|
| IM-01 | Hiring | 2 platform engineers needed to staff R-08 | R-04 / HR |
| IM-02 | Onboarding | Update onboarding pack with new roles and RACI | R-05 |
| IM-03 | Governance | Add "Platform Lead approval" gate to schema change workflow | R-04 |
| IM-04 | Compensation | Review on-call uplift for platform rota | HR |

## 8. Success Measures for the Role Map
| ID | Measure | Target | Review cadence | Owner |
|---|---|---|---|---|
| M-01 | Decision latency for cross-stream changes | < 5 business days | Monthly | R-01 |
| M-02 | Unresolved ownership tickets | < 2 open | Biweekly | R-01 |
| M-03 | Onboarding clarity score | ≥ 4/5 | Per new joiner | R-05 |
| M-04 | Handoff defects between Portal and Platform | -50% vs baseline | Quarterly | R-04 |

## 9. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | Name deputy for R-01 | COO | 2026-05-06 |
| Q-02 | Confirm vendor manager for Fraud Scoring Vendor | Procurement | 2026-05-13 |
| Q-03 | Second BA for Ops Tech stream | R-05 | 2026-05-20 |

## 10. Review and Sign-off
- **Reviewers:** COO, HR Business Partner, R-01, R-05
- **Review deadline:** 2026-05-13
- **Sign-off status:** Draft
- **Channel for corrections:** Reply-all on org role-mapping thread.
````
