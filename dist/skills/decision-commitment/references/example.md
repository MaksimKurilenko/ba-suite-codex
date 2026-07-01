# Decision Log Entry & Commitment — Worked Example (reference only)

````markdown
# Decision Log Entry & Commitment — SSO via Enterprise IdP for Claims Portal MVP

## 1. Decision Metadata
| Field | Value |
|---|---|
| Decision ID | D-052 |
| Decision title | Claims Portal MVP will authenticate via Enterprise IdP (OIDC) |
| Decision level | Program |
| Date decided | 2026-04-22 |
| Decision forum | Claims Portal MVP Scope Review |
| Decision owner (accountable) | R. Chen (Eng Lead) |
| Decision executor (who performs next action) | R. Chen (spike), M. Kurilenko (ARB submission) |
| Status | Provisional — pending ratification |
| Authority status | Provisional — ratify at Architecture Review Board 2026-05-06 |
| Confidentiality | Internal |

## 2. Context & Problem Statement
- **Context:** Claims Portal MVP needs user authentication before sprint entry 2026-04-29. Enterprise identity standard mandates OIDC via central IdP. Stand-alone auth would require later migration.
- **Problem or question answered:** How will users authenticate in MVP, and does the MVP carry migration debt?
- **Trigger:** Sprint 12 entry 2026-04-29; Security Architect absent from scope review.

## 3. Options Considered
| OPT ID | Option | Pros | Cons | Chosen? |
|---|---|---|---|---|
| OPT-01 | Enterprise IdP (OIDC) from day 1 | Aligns with standard; no migration debt | Depends on IdP token lifetime fit for claim flows | Y |
| OPT-02 | Stand-alone auth with later migration | Faster MVP | Creates migration project; two-step auth confusion | N |
| OPT-03 | Use federated guest identity (social) | Low friction | Fails enterprise identity standard; non-compliant | N |

## 4. Decision Statement
- **Decision:** Claims Portal MVP will authenticate users via Enterprise IdP (OIDC) with Authorization Code + PKCE, using the existing central IdP configuration.
- **Rationale:** Aligns with enterprise identity standard (§IAM-01); eliminates migration debt; initial feasibility confirmed by Platform team; only residual concern is IdP token lifetime versus claim flow duration, which is a solvable spike.
- **Evidence anchors:** IAM Standard §IAM-01 v3.1; Platform IdP integration guide v2.4; Eng spike preliminary note 2026-04-20; Scope review transcript 2026-04-22.

## 5. Reversibility & Residual Risk
| Field | Value |
|---|---|
| Reversibility | Medium |
| Cost of reversal | ~€120K + 2 sprints (auth swap + user re-onboarding) |
| Residual risk after decision | M — IdP token lifetime may force re-auth mid-claim flow |
| Mitigation / control applied | Spike (A-01) on token lifetime + refresh flow; decision provisional until ARB ratification |
| Review trigger | ARB rejection; spike verdict red; or token lifetime < 15 min confirmed |

## 6. Impacted Artefacts & Change Set
| IMP ID | Artefact | Change required | Owner | Due date | Status |
|---|---|---|---|---|---|
| IMP-01 | Architecture Decision Log | Add ADR-031 for SSO choice with rationale and status | R. Chen | 2026-04-29 | Pending |
| IMP-02 | SRS v1.5 | Replace §7.3 (auth) with OIDC-based requirements; add token-lifetime NFR | M. Kurilenko | 2026-04-25 | Pending |
| IMP-03 | Jira — Claims Portal board | Create epic CLM-200 "SSO Integration"; remove stand-alone auth stories | S. Weber | 2026-04-25 | Pending |
| IMP-04 | Backlog BL-CLM-205 | Spike: IdP token lifetime and refresh behavior | R. Chen | 2026-04-29 | Pending |
| IMP-05 | Stakeholder comms | Inform Support and Ops about SSO UX change | L. Ortiz | 2026-04-28 | Pending |
| IMP-06 | Compliance Register CR-122 | Note that SSO inherits enterprise-IAM audit trail; no new control required | N. Abade | 2026-05-02 | Pending |

## 7. Commitment Statement (executor-signed)
| Field | Value |
|---|---|
| Committed by | R. Chen (Eng Lead) |
| Immediate next action | Launch spike BL-CLM-205 on IdP token lifetime + refresh flow |
| Support required | Platform team availability (2 engineer-days); IAM team for test tenant; ARB slot on 2026-05-06 |
| Blockers visible today | IAM team capacity for test tenant provisioning not yet confirmed |
| First checkpoint date | 2026-04-29 (spike mid-point) |
| Due date | 2026-05-06 (ARB ratification + spike result) |
| What will be true when this is done | ADR-031 logged and ratified; token-lifetime NFR added to SRS; spike verdict written and posted to arch channel |
| Escalation path if blocked | Delivery PMO → CTO if IAM access not granted by 2026-04-25 |

## 8. Change History, Digest & Distribution
| CH ID | Date | Change type | Summary | By whom | Link to prior state |
|---|---|---|---|---|---|
| CH-01 | 2026-04-22 | Created | Initial entry — provisional pending ARB | M. Kurilenko | — |

**Digest for dependent teams:**
- What changed: Claims Portal MVP auth is Enterprise IdP (OIDC), not stand-alone.
- Why it changed: Aligns with enterprise identity standard and avoids post-MVP migration.
- Who owns next action: R. Chen runs spike BL-CLM-205; M. Kurilenko submits ADR-031 to ARB 2026-05-06.
- What dependent teams must do now: Support plans for SSO UX; Compliance confirms audit trail inheritance; Platform reserves IAM test-tenant capacity.
- Where to raise objections: Reply-all to this decision thread before 2026-04-24 17:00 CET; otherwise raised at ARB 2026-05-06.

- **Recipients:** Claims Portal squad, Platform team, IAM team, Architecture Review Board members, Compliance, Support Lead, Delivery PMO
- **Correction window:** 2026-04-24, 17:00 CET
- **Decision log storage:** decision-log://D-052/
````
