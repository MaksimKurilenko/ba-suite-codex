# Glossary — Worked Example (reference only)

````markdown
# Glossary — Claims Portal Programme

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | GLS-0005 |
| Version | 1.0 |
| Status | Approved |
| Date issued | 2026-04-22 |
| Domain / scope | Personal-lines insurance claims — Claims Portal programme |
| Glossary owner | M. Kurilenko, Lead BA |
| Contributing SMEs | L. Ortiz (Claims Ops), N. Abade (Compliance), SIU Lead, Underwriting Policy Manager |
| Linked artifacts | BRD-0042, FRS-0077, Data Dictionary DD-2026-02, UI copy guide UXC-2026, BRC-0019 |

## 2. Terminology Governance
- **Canonical source hierarchy:** 1. FCA Handbook / GDPR, 2. Underwriting policy UW-2026-03, 3. Data Dictionary DD-2026-02, 4. Product copy guide UXC-2026.
- **Deprecation policy:** Deprecated terms remain visible for 12 months after sunset date; legacy artifacts may reference them but new artifacts must use the canonical term.
- **Review cadence:** Monthly (first Tuesday) owned by M. Kurilenko.
- **Adoption enforcement:** `frs-lint` CI job warns on anti-terms; DoR checklist item requires that all new stories and FRS pages use canonical terms only.

## 3. Term Entries
| ID | Canonical term | Category | Definition | Example / usage | Synonyms (accepted) | Anti-terms / deprecated | Boundary notes | Related terms | Source | Owner | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GLS-T-001 | FNOL (First Notice of Loss) | Process | The first report by a policyholder that a loss or event has occurred and may give rise to a claim. | "The policyholder submits an FNOL via the portal." | First Notification of Loss | Claim intake, Loss report | Not a formal claim until accepted; pre-claim state | GLS-T-002, GLS-T-008 | Claims Ops playbook v2026-02 | L. Ortiz | Active |
| GLS-T-002 | Claim | Business | A formally accepted FNOL with an assigned claim number, under active adjudication. | "Claim CLM-00123 is in IN_REVIEW state." | — | Case (deprecated) | Distinct from FNOL; exists only after ClaimCenter acceptance | GLS-T-001, GLS-T-005 | ClaimCenter glossary | L. Ortiz | Active |
| GLS-T-003 | Policyholder | Role | The individual named on a personal-lines policy and authorized to submit and manage claims under that policy. | "A policyholder signs in via SSO." | Insured individual (when primary) | Customer (too broad), Broker, Third party | Distinct from Broker (intermediary) and Third-party claimant (GLS-T-009) | GLS-T-009 | UW policy UW-2026-03 | Underwriting | Active |
| GLS-T-004 | Policy | Business | The insurance contract that governs coverage, including perils, limits, and deductibles for one or more insured individuals. | "Policy P-887654 is ACTIVE." | Contract of insurance | Cover (too colloquial) | Distinct from Quote (pre-sale) | GLS-T-003 | UW policy UW-2026-03 | Underwriting | Active |
| GLS-T-005 | Active policy | Data | A policy whose `status` is ACTIVE, within the coverage period and with premiums current. | "FNOL is only accepted against an ACTIVE policy." | — | In-force (non-canonical) | See Policy.status enum in DD-2026-02 | GLS-T-004 | DD-2026-02 | L. Ortiz | Active |
| GLS-T-006 | Lapsed policy | Data | A policy whose coverage has ended due to non-payment, within the grace window where reinstatement is permitted. | "A LAPSED_≤30d policy triggers reinstatement offer." | — | Cancelled (different meaning) | Distinct from Expired (end-of-term) and Cancelled (voluntary termination) | GLS-T-004, GLS-T-007 | UW policy UW-2026-03 | Underwriting | Active |
| GLS-T-007 | Expired policy | Data | A policy whose coverage period has ended and the reinstatement grace window has elapsed. | "EXPIRED policies cannot initiate FNOL." | — | Closed | — | GLS-T-006 | UW policy UW-2026-03 | Underwriting | Active |
| GLS-T-008 | Fraud score | Data | A numeric value in [0.0, 1.0] produced by the fraud-detection service at intake, indicating likelihood of fraudulent claim. | "fraudScore ≥ 0.7 routes to SIU." | — | Risk score (overloaded — used elsewhere for UW risk) | Distinct from underwriting risk score | GLS-T-001 | Fraud policy FR-2025-09 | SIU Lead | Active |
| GLS-T-009 | Third-party claimant | Role | A person who is not the policyholder but submits a claim under a policy (e.g., liability claimant). | "Third-party claimant out of scope for Release 1." | TPC | Policyholder (incorrect) | Not authorized to use the policyholder portal | GLS-T-003 | UW policy UW-2026-03 | Underwriting | Active |
| GLS-T-010 | SIU (Special Investigations Unit) | Role | Team responsible for investigating FLAGGED claims. | "FLAGGED claims route to SIU queue." | — | Fraud team (ambiguous) | — | GLS-T-008 | Fraud policy FR-2025-09 | SIU Lead | Active |
| GLS-T-011 | Draft (FNOL draft) | Business | An unsubmitted FNOL saved by the policyholder but not yet transmitted to ClaimCenter. | "Draft auto-withdraws after 30 days of inactivity." | — | Unsubmitted claim (misleading — it is not yet a claim) | Distinct from Claim (GLS-T-002) | GLS-T-001, GLS-T-002 | FRS-0077 | M. Kurilenko | Active |

## 4. Deprecated and Legacy Term Map
| Deprecated term | Last accepted in | Replaced by | Reason | Sunset date | Owner |
|---|---|---|---|---|---|
| Case | Legacy ClaimCenter UI (pre-2024) | GLS-T-002 Claim | Ambiguity across insurance + legal case usage | 2027-04-22 | L. Ortiz |
| In-force | UW policy UW-2024 | GLS-T-005 Active policy | Alignment with data dictionary | 2027-04-22 | Underwriting |
| Risk score | Multiple legacy docs | GLS-T-008 Fraud score (in fraud context) OR "underwriting risk score" (in UW context) | Overloaded across domains | 2027-04-22 | SIU Lead |
| Customer | Marketing assets (pre-2025) | GLS-T-003 Policyholder (in claims context) | Too broad for claims domain | 2027-04-22 | S. Weber |

## 5. Cross-Artifact Alignment
| Term (GLS-T-<NNN>) | Data dictionary field | UI copy label | Process step name | Interface field | Alignment status |
|---|---|---|---|---|---|
| GLS-T-001 FNOL | ClaimIntake (entity) | "Report a claim" | FNOL intake | POST /claims | Aligned |
| GLS-T-002 Claim | Claim (entity) | "My claim" / "Claim #" | Claim processing | /claims/{claimNumber} | Aligned |
| GLS-T-005 Active policy | Policy.status = ACTIVE | "Your active policy" | Policy validation | Policy.status | Aligned |
| GLS-T-008 Fraud score | ClaimIntake.fraudScore | — (not shown to policyholder) | Fraud scoring | Internal fraud API | Aligned |
| GLS-T-011 Draft | FNOLDraft (entity) | "Draft" | Draft lifecycle | — | Drift — UI also shows "Saved" in one screen; fix via AD-02 |

## 6. Open Questions and Disputes
| ID | Type | Description | Terms involved | Owner | Resolution forum | Due date |
|---|---|---|---|---|---|---|
| OQ-01 | Conflict | Claims Ops uses "Case" informally; should we allow as synonym? | GLS-T-002 | L. Ortiz | BA guild | 2026-05-06 |
| OQ-02 | Missing term | Need canonical term for automated fallback path (R-08 in DT-0014) | — | M. Kurilenko | Arch Review | 2026-05-09 |
| OQ-03 | Ambiguity | "Evidence" used by Compliance (retention) and by QA (test evidence) with different meanings | — | N. Abade + QA Lead | BA guild | 2026-05-13 |

## 7. Adoption and Rollout
| ID | Action | Owner | Due date | Status |
|---|---|---|---|---|
| AD-01 | Publish glossary v1.0 + add `frs-lint` anti-term rules | M. Kurilenko | 2026-04-29 | Open |
| AD-02 | Update portal UI copy to replace "Saved" with "Draft" | UX Lead | 2026-05-13 | Open |
| AD-03 | Add DoR item: "new stories use canonical glossary terms only" | Scrum Master | 2026-04-29 | Open |
| AD-04 | Monthly review cadence kick-off | M. Kurilenko | 2026-05-05 | Open |

## 8. Sign-off
| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| L. Ortiz | Claims Ops | Approved | 2026-04-22 | — |
| N. Abade | Compliance | Approved | 2026-04-22 | — |
| Underwriting Policy Manager | Underwriting | Approved | 2026-04-22 | — |
| UX Lead | UX | Approved with conditions | 2026-04-22 | AD-02 must complete before public launch |
````
