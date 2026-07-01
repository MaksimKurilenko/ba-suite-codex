# Stakeholder Register — Worked Example (reference only)

````markdown
# Stakeholder Register — Claims Portal Phase-2

## 1. Metadata
| Field | Value |
|---|---|
| Initiative | Claims Portal Phase-2 (broker self-service) |
| Register version | 1.0.0 |
| Last refreshed | 2026-04-22 |
| Next review | 2026-05-22 |
| Owner | M. Kurilenko (Lead BA) |
| Sponsor | H. Santos (SVP Claims) |
| Confidentiality | Internal |
| Scope | Claims Division + Broker Channel + required control functions |

## 2. Stakeholder Entries
| ID | Name | Role / title | Organization unit | Category | Initiative role | Decision right | Influence | Attitude | Availability | Engagement tag |
|---|---|---|---|---|---|---|---|---|---|---|
| STK-01 | H. Santos | SVP Claims | Claims Division | Sponsor / decision maker | Funding + scope sign-off | Approve | High — formal | Supportive — H evidence (kickoff statement) | Bi-weekly 1:1 | Approve |
| STK-02 | S. Weber | Product Owner | Product | Decision maker | MVP boundary owner | Approve | High — formal | Champion — H | Daily | Approve |
| STK-03 | L. Ortiz | Claims Ops Lead | Claims Ops | SME + operational owner | Process + volume insight | Advise | High — informal (gatekeeper for ops team) | Supportive — M | Weekly | Consult |
| STK-04 | R. Chen | Engineering Lead | Eng | Delivery partner | Build + arch | Advise | High — formal | Neutral — H | Daily | Consult |
| STK-05 | N. Abade | Compliance Officer | Compliance | Control function | Regulatory sign-off | Approve (regulated flows) | High — formal | Skeptical on timelines — M | Bi-weekly | Approve |
| STK-06 | T. Novak | Security Architect | Security | Control function | Security sign-off | Approve | High — formal | Neutral — L (limited exposure so far) | Ad-hoc; gatekept by CISO | Approve |
| STK-07 | K. Moraes | Broker user rep | External (Broker Network) | End user rep | Voice-of-broker | Advise | Medium — informal | Champion — H | Monthly + on-call | Consult |
| STK-08 | TBC | Customer Support Lead | Support | Operational owner | Post-launch support model | Advise | Medium | Unknown — L | TBC | Consult |
| STK-09 | J. Patel | Delivery PM | Program Office | Delivery partner | Plan + dependencies | Contribute | Medium — formal | Supportive — H | Daily | Contribute |
| STK-10 | TBC | External auditor | External (audit firm) | External | Annual audit perspective | Inform | Low — formal | Unknown | Annual review | Inform |

## 3. Coverage Gap Analysis
| ID | Missing / underrepresented category | Why it matters | Evidence of absence | Mitigation action | Owner | Due date |
|---|---|---|---|---|---|---|
| GAP-01 | Customer Support Lead not named | Support model impacts go-live | No STK-08 contact | Ask support director to nominate | S. Weber | 2026-04-29 |
| GAP-02 | Legal counsel absent from broker contract review | Broker data-sharing clauses unclear | No legal contact in register | Route via N. Abade to GC office | N. Abade | 2026-05-06 |
| GAP-03 | Broker user rep is single voice | K. Moraes only | 1 rep in register | Add 2 more brokers from fleet + retail segments | K. Moraes + M. Kurilenko | 2026-05-13 |

## 4. Champions, Blockers, and Gatekeepers
| ID | Stakeholder (STK-XX) | Role | Evidence | Intervention | Owner | Review date |
|---|---|---|---|---|---|---|
| CB-01 | STK-02 | Champion | Actively sponsors MVP boundary; removes blockers | Leverage in steering | M. Kurilenko | 2026-05-22 |
| CB-02 | STK-05 | Skeptic → potential blocker | Questioned Phase-2 timeline twice | Pre-wire with options paper before next steering | M. Kurilenko | 2026-05-06 |
| CB-03 | STK-06 | Gatekeeper | Access gated via CISO office; 10-day lead time | Book ARB slot in advance; route via R. Chen | R. Chen | 2026-05-06 |
| CB-04 | STK-03 | Informal gatekeeper for Ops team | All ops input flows through L. Ortiz | Establish backup ops SME for continuity | L. Ortiz | 2026-05-20 |

## 5. Access, Availability, and Single-Point-of-Failure Risks
| ID | Risk | Stakeholder (STK-XX) | Impact if unavailable | Backup / proxy | Owner | Mitigation |
|---|---|---|---|---|---|---|
| AV-01 | Single SME for FNOL ops rules | STK-03 | Blocks requirements validation | None currently | L. Ortiz | Identify + train backup by 2026-05-20 |
| AV-02 | Security sign-off latency | STK-06 | Blocks architecture decisions | CISO delegate | R. Chen | Book 2-week-ahead ARB slots |
| AV-03 | Sponsor availability around fiscal year-end | STK-01 | Funding decisions stall | Deputy SVP | H. Santos | Pre-approve escalation path with deputy |

## 6. Engagement Plan Summary
| Engagement tag | Cadence | Channel | Expected response SLA | Owner |
|---|---|---|---|---|
| Approve | Per-milestone + ad-hoc | Decision package email + decision log | 3 business days | S. Weber |
| Consult | Bi-weekly | Review session + async comment | 5 business days | M. Kurilenko |
| Contribute | Sprint-aligned | Backlog refinement + standups | Same sprint | J. Patel |
| Inform | Monthly | Program digest | N/A | J. Patel |
| Monitor | Quarterly | Audit pack | N/A | N. Abade |

## 7. Register Maintenance and Refresh
- **Trigger events for update:** org change, sponsor change, escalation, milestone completion, quarterly cycle.
- **Refresh owner:** M. Kurilenko (Lead BA)
- **Acknowledgement rule:** Sponsor and PO confirm register accuracy each quarter in writing.
- **Distribution:** All named stakeholders + Program Office + Compliance Register.
````
