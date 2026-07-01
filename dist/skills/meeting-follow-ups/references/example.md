# Meeting Follow-Up — Worked Example (reference only)

````markdown
# Meeting Follow-Up — Claims Portal MVP Scope Review

## 1. Meeting Metadata
| Field | Value |
|---|---|
| Date & time | 2026-04-22, 14:00 CET |
| Duration | 60 min |
| Meeting type | Decision |
| Purpose | Lock MVP scope for Claims Portal ahead of Q3 build kickoff. |
| Facilitator | M. Kurilenko (BA) |
| Attendees | S. Weber (Product Owner), L. Ortiz (Claims Ops Lead), R. Chen (Eng Lead), N. Abade (Compliance) |
| Source material | Zoom transcript + chat log |
| Confidentiality | Internal |

## 2. Executive Recap
- **Purpose:** Lock MVP scope for Claims Portal.
- **Key decisions:** Defer broker self-service to phase 2; include FNOL and claim status only in MVP; mandatory SSO via existing IdP.
- **Top actions:** R. Chen — spike on IdP token lifetime — due 2026-04-29; S. Weber — update backlog epics to reflect phase split — due 2026-04-25.
- **Critical open questions:** Is regulated document retention in scope for MVP? (owner: N. Abade)
- **Escalations:** Security Architect absence — ratification of SSO decision required at next Architecture Review Board.

## 3. Decisions
| ID | Decision | Rationale | Alternatives considered | Dissent | Owner | Authority status |
|---|---|---|---|---|---|---|
| D-01 | Broker self-service excluded from MVP | Capacity constraint; broker volume < 8% of claims | Include read-only broker view | L. Ortiz (noted risk to ops workload) | S. Weber | Confirmed |
| D-02 | SSO via existing IdP is mandatory for MVP | Aligns with enterprise identity standard | Standalone auth with later migration | None | R. Chen | Provisional — ratify at ARB 2026-05-06 |

## 4. Action Items
| ID | Action | Owner | Due date | Completion criteria | Dependencies | Destination artifact |
|---|---|---|---|---|---|---|
| A-01 | Spike on IdP token lifetime and refresh behavior | R. Chen | 2026-04-29 | Written finding posted to arch channel with recommendation | D-02 | Architecture Decision Log |
| A-02 | Update backlog epics to reflect MVP / phase-2 split | S. Weber | 2026-04-25 | Epics re-tagged; phase-2 epics moved to deferred swim lane | D-01 | Jira — Claims Portal board |
| A-03 | Confirm regulated document retention scope | N. Abade | 2026-05-02 | Written answer with policy reference | None | Compliance Register row CR-118 |

## 5. Open Questions
| ID | Question | Owner | Resolution forum | Due date |
|---|---|---|---|---|
| Q-01 | Is regulated document retention in scope for MVP? | N. Abade | Compliance review sync | 2026-05-02 |
| Q-02 | Which broker segments are prioritized for phase 2? | S. Weber | Product council | 2026-05-13 |

## 6. Risks and Dependencies
| ID | Description | Type | Owner | Impact | Mitigation route |
|---|---|---|---|---|---|
| R-01 | IdP token lifetime may force re-auth inside claim flows | Risk | R. Chen | M — user friction | A-01 spike outcome drives mitigation |
| R-02 | ARB ratification of SSO decision | Dependency | R. Chen | H — blocks build | Scheduled ARB 2026-05-06 |

## 7. Parked Items
| ID | Description | Disposition | Owner | Routing |
|---|---|---|---|---|
| P-01 | Broker self-service read-only view | Defer | S. Weber | Phase-2 discovery backlog |
| P-02 | Mobile app parity | Defer | S. Weber | Roadmap review Q4 |

## 8. Artifact Updates Required
| Artifact | Change required | Linked item IDs | Owner | Due date |
|---|---|---|---|---|
| Jira — Claims Portal board | Re-tag epics; split MVP vs phase-2 | D-01, A-02 | S. Weber | 2026-04-25 |
| Architecture Decision Log | Add provisional SSO decision row | D-02, A-01 | R. Chen | 2026-04-29 |
| Compliance Register CR-118 | Record retention question and due answer | Q-01, A-03 | N. Abade | 2026-05-02 |
| RAID register | Add R-01 and R-02 | R-01, R-02 | J. Patel | 2026-04-23 |

## 9. Correction Window
- **Recipients:** All attendees + T. Novak
- **Correction deadline:** 2026-04-24, 17:00 CET
- **Default status if no challenges:** Record treated as authoritative after the deadline.
- **Channel for corrections:** Reply-all to the follow-up email thread.
````
