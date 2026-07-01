# Decision Log — Worked Example (reference only)

````markdown
# Decision Log — Marketplace Payments Migration

## 1. Metadata
| Field | Value |
|---|---|
| Log owner | M. Kurilenko (Lead BA) |
| Scope | Migrate marketplace payments from legacy gateway to new PSP |
| Governance context | Payments Steering Committee |
| Log version | v1.3 |
| Period covered | 2026-02-01 to 2026-04-22 |
| Generated on | 2026-04-22 |
| Source evidence | PSC minutes 2026-02-14, 2026-03-21, 2026-04-18; ARB 2026-03-05; email thread "PSP contract" |
| Storage location | Confluence / Payments / Decision Log |

## 2. Decision Index
| ID | Title | Date decided | Status | Owner | Revisit date |
|---|---|---|---|---|---|
| DEC-01 | Select PSP-X as primary provider | 2026-02-14 | Final | A. Brandt (CPO) | None |
| DEC-02 | Retain legacy gateway for 90 days post-cutover | 2026-03-05 | Final | R. Chen (Eng Lead) | 2026-07-31 |
| DEC-03 | SCA flow implemented in-app (not redirect) | 2026-03-21 | Provisional | R. Chen | 2026-05-15 |
| DEC-04 | Defer multi-currency settlement to Phase 2 | 2026-03-21 | Final | A. Brandt | 2026-09-01 |
| DEC-05 | Use tokenized vault owned by PSP | 2026-04-18 | Final | N. Abade (Compliance) | None |

## 3. Decision Records
| ID | Decision statement | Options considered | Rationale | Evidence cited | Dissent | Authority status |
|---|---|---|---|---|---|---|
| DEC-01 | Select PSP-X as the primary provider for marketplace payments | PSP-X, PSP-Y (rejected: higher fees), Build internal (rejected: 18-month runway) | Lowest total cost and fastest time to value within regulated scope | RFP scoring 2026-02-10 | None | Confirmed |
| DEC-02 | Retain legacy gateway for 90 days post-cutover as fallback | Hard cutover (rejected: rollback risk) | Bounded blast radius for production incidents | ARB risk assessment 2026-03-05 | None | Confirmed |
| DEC-03 | Implement SCA in-app rather than via PSP-hosted redirect | Redirect flow (reduces in-house PCI scope) | UX conversion concerns from A/B test; in-app consistent with brand | A/B test report 2026-03-18 | N. Abade noted PCI scope expansion risk | Provisional — ratify at ARB 2026-05-15 |
| DEC-04 | Defer multi-currency settlement to Phase 2 | Include in MVP | Engineering capacity and regulatory review timeline | PSC 2026-03-21 | L. Ortiz (Ops) flagged FX reporting burden | Confirmed |
| DEC-05 | Use tokenized vault owned by PSP rather than self-hosted vault | Self-hosted vault (rejected: PCI scope) | Reduces PCI DSS scope; aligns with enterprise risk posture | Compliance memo 2026-04-15 | None | Confirmed |

## 4. Impact and Traceability
| Decision ID | Impacted artefact | Type | Change required | Owner | Update status |
|---|---|---|---|---|---|
| DEC-01 | Solution Design Doc v1 | Design | Replace gateway references with PSP-X | R. Chen | Done |
| DEC-01 | Backlog epic EP-14 | Backlog | Rewrite to reflect PSP-X integration | M. Kurilenko | Done |
| DEC-02 | Runbook RB-22 | Operations | Add dual-rail fallback steps | L. Ortiz | Pending |
| DEC-03 | User Stories US-201, US-202, US-203 | Requirement | Update AC for in-app SCA flow | M. Kurilenko | Done |
| DEC-04 | Product roadmap Q4 | Roadmap | Move multi-currency to Phase 2 lane | A. Brandt | Done |
| DEC-05 | PCI DSS scope document | Policy | Reduce scope to tokenized references | N. Abade | Pending |

## 5. Assumptions and Open Questions
| ID | Linked decision | Description | Confidence | Owner | Due date |
|---|---|---|---|---|---|
| ASM-01 | DEC-01 | PSP-X meets 99.95% SLA across EU / UK regions | M | R. Chen | 2026-05-31 |
| ASM-02 | DEC-03 | In-app SCA conversion lift > 4% vs redirect | M | A. Brandt | 2026-05-15 |
| ASM-03 | DEC-04 | Phase 2 funding approved in H2 planning | L | A. Brandt | 2026-07-15 |
| ASM-04 | DEC-05 | PSP token format supports refund chaining | H | R. Chen | 2026-05-10 |

## 6. Reversals and Supersessions
| New ID | Supersedes | Reason | Date | Evidence of change | Owner |
|---|---|---|---|---|---|
| DEC-05 | Earlier informal "self-hosted vault" direction from 2025-12 | Compliance memo reframed PCI scope economics | 2026-04-18 | Compliance memo 2026-04-15; PSC minutes | N. Abade |

## 7. Next-Step Actions
| ID | Action | Linked decision | Owner | Due date | Completion signal |
|---|---|---|---|---|---|
| ACT-01 | Ratify DEC-03 at ARB | DEC-03 | R. Chen | 2026-05-15 | ARB minutes recorded |
| ACT-02 | Update RB-22 dual-rail runbook | DEC-02 | L. Ortiz | 2026-05-06 | Runbook v2 published |
| ACT-03 | Close PCI DSS scope reduction ticket | DEC-05 | N. Abade | 2026-05-20 | Scope doc v3 approved |
| ACT-04 | Validate A/B test conversion uplift | DEC-03, ASM-02 | A. Brandt | 2026-05-15 | Report in PSC pack |

## 8. Escalations and Risks
| ID | Description | Trigger | Route / forum | Owner | Status |
|---|---|---|---|---|---|
| ESC-01 | DEC-03 pending ARB ratification | ARB not held by 2026-05-15 | ARB + PSC | R. Chen | Open |
| ESC-02 | ASM-03 Phase 2 funding uncertainty | No funding line by 2026-07-15 | H2 planning board | A. Brandt | Open |

## 9. Review, Distribution, and Revisit Plan
- **Reviewer:** A. Brandt (CPO)
- **Review date:** 2026-04-22
- **Distribution list:** PSC members, ARB members, Payments squad leads, Compliance
- **Revisit cadence:** Provisional decisions reviewed at each PSC; all Final decisions revisited at Phase 2 entry
- **Next review:** 2026-05-15 (aligned with ARB + DEC-03 ratification)
````
