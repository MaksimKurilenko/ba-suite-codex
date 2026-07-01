# DPIA — Worked Example (reference only)

```markdown
# DPIA — Aster Health Patient Portal: Appointment Booking and Medical-History Feature

## 1. Metadata
| Field | Value |
|---|---|
| Assessment date | 2026-06-26 |
| Author / assessor | M. Kurilenko, Senior BA |
| System / feature assessed | Patient Portal v2 — Appointment Booking and Medical History display; processes patient PII and special-category health data under GDPR |
| Applicable regime(s) | GDPR (EU/EEA patients); UK GDPR (UK patients) |
| DPO / legal reviewer | N. Abade, DPO (sign-off pending) |
| Version / status | v0.1 draft for DPO review |
| Review date | TBC — DPO review meeting 2026-07-04 |

## 2. Data Inventory and Flows
| Data category | Source | Storage location | Recipients / processors | Retention period |
|---|---|---|---|---|
| Full name, date of birth, email, phone | Patient self-registration form | Aster CRM (AWS eu-west-1, encrypted at rest) | Internal clinical staff; appointment-reminder SaaS (Processor A — DPA signed) | 10 years post last clinical contact (statutory) |
| NHS / insurance number | Patient registration form | Aster EHR database (AWS eu-west-1, encrypted at rest) | Internal billing team only | 10 years post last clinical contact (statutory) |
| Appointment history and upcoming appointments | Booking engine | Aster EHR database (AWS eu-west-1) | Treating clinicians; patient via portal | 10 years post last clinical contact (statutory) |
| Medical history summary (diagnoses, medications) | EHR integration (read-only API) | EHR database (AWS eu-west-1, encrypted at rest) | Treating clinicians; patient via portal (read-only) | 10 years post last clinical contact (statutory) |
| Portal authentication credentials (hashed) | Patient self-registration | Auth service (AWS eu-west-1) | Internal security/ops team (break-glass only) | Duration of account plus 1 year post deletion |
| Audit log (who viewed what, when) | Application audit module | Audit log store (AWS eu-west-1, immutable) | DPO, security team, legal (on request) | 6 years |

_Cross-border transfers: Appointment-reminder SaaS (Processor A) is US-based. Transfer mechanism: Standard Contractual Clauses (SCCs — Module 2, Controller-to-Processor), signed 2025-11-14. No other cross-border transfers. UK data routed to UK GDPR-compliant configuration — confirmed by Processor A DPA addendum._

## 3. Lawful Basis and Necessity
| Processing activity | Personal data involved | Lawful basis | Necessity rationale | Flag |
|---|---|---|---|---|
| Patient registration and account creation | Name, DOB, email, phone, authentication credentials | Contract (Art. 6(1)(b)) | Account creation requires identity verification to establish patient record; cannot be reduced further without losing clinical safety | |
| Displaying medical history to authenticated patient | Medical history summary (diagnoses, medications) — special category | Explicit consent (Art. 9(2)(a)) + Healthcare provision (Art. 9(2)(h)) | Patient access to own records; dual basis to cover both patient-initiated and clinician-initiated display | ⚑ Needs DPO/legal review — dual Art. 9 basis to be confirmed |
| Sharing appointment data with treating clinicians | Appointment history, name, NHS/insurance number | Healthcare provision (Art. 9(2)(h)); legal obligation (Art. 6(1)(c) — clinical records duty) | Clinicians require appointment context for safe care; no less-invasive alternative | |
| Sending appointment reminders via Processor A (US) | Name, email, appointment date/time | Contract (Art. 6(1)(b)) + Legitimate interests (Art. 6(1)(f)) for operational continuity | Reminders reduce missed appointments and improve patient outcomes; opted-out patients excluded | ⚑ Needs DPO/legal review — legitimate-interests balancing test required |
| Audit logging of portal access | Portal session identifiers, access timestamps, data items viewed | Legal obligation (Art. 6(1)(c)) — accountability requirement (GDPR Art. 5(2)) | Mandatory for demonstrating compliance; no less-invasive approach satisfies accountability obligation | |
| NHS / insurance number storage | NHS / insurance number | Legal obligation (Art. 6(1)(c)) — statutory clinical records duty | Statutory requirement; cannot be minimised | |

## 4. Risks to Data Subjects
| DPR ID | Risk description | Likelihood | Severity | Mitigation(s) | Residual risk |
|---|---|---|---|---|---|
| DPR-01 | Unauthorised access to medical history via insecure portal session (session hijacking or credential theft) | Med | High | MFA enforced at login; session tokens short-lived (15 min idle expiry); TLS 1.3 in transit; OWASP ASVS L2 security review completed | Med |
| DPR-02 | Processor A (appointment-reminder SaaS) suffers data breach exposing patient name, email, and appointment data | Low | High | SCC in place; Processor A ISO 27001 certified; DPA requires 72-hour breach notification; Aster conducts annual processor audit | Med |
| DPR-03 | Medical history displayed to wrong patient due to authentication bug (e.g., IDOR vulnerability) | Low | High | Backend enforces patient-ID scope on every EHR API call; independent penetration test scheduled pre-launch; code review gate for EHR integration | Low |
| DPR-04 | Excessive data retention — medical history held beyond statutory period without deletion | Med | Med | Automated retention-policy engine applies deletion schedule; annual data audit by DPO; retention periods aligned to statutory minimum | Low |
| DPR-05 | Cross-border transfer to Processor A (US) found non-compliant if SCCs invalidated by regulatory change | Low | High | SCC signed and current; legal team monitors adequacy and SCC status quarterly; transfer impact assessment (TIA) completed 2025-11-14 | Med |
| DPR-06 | Special-category health data (diagnoses, medications) inadvertently included in appointment-reminder payload sent to Processor A | Med | High | Reminder payload restricted by design to name, email, appointment date/time only — no clinical data; data-mapping review confirmed; tested in staging | Low |
| DPR-07 | Lack of meaningful consent mechanism for displaying medical history — patients unaware of scope of data shown | Med | Med | Consent captured at registration with granular toggle; plain-language privacy notice linked at point of consent; withdrawal mechanism in account settings | Low |

_No rows carry a Residual risk = `High`. DPR-01, DPR-02, and DPR-05 carry `Med` residual and are noted below._

## 5. Items Requiring Legal / DPO Sign-Off
| Item | Type | Description | Assigned to | Target date |
|---|---|---|---|---|
| DPR-02, DPR-05 | Cross-border transfer | Confirm SCCs for Processor A remain valid under current regulatory position; review TIA for adequacy changes post 2025 Schrems II guidance updates | N. Abade (DPO) + Legal | 2026-07-04 |
| Section 3 — Medical history display | Special-category data (Art. 9) | Confirm dual lawful basis (Art. 9(2)(a) explicit consent + Art. 9(2)(h) healthcare provision) is appropriate; confirm no supervisory-authority consultation required under Art. 36 | N. Abade (DPO) | 2026-07-04 |
| Section 3 — Appointment reminders | Lawful basis | Legitimate-interests balancing test (Art. 6(1)(f)) for appointment reminders to be documented and reviewed by legal before go-live | N. Abade (DPO) + Legal | 2026-07-04 |
| DPR-01 | High likelihood × severity pre-mitigation | Confirm MFA implementation meets DPO expectation for special-category processing; document in RoPA | N. Abade (DPO) | 2026-07-11 |

## 6. Audit-Evidence Tags
| Evidence item | Source artifact / reference | A14 tag |
|---|---|---|
| SCC — Processor A (appointment-reminder SaaS) | Processor A DPA + SCC Module 2, signed 2025-11-14 | A14-EVD-001 |
| Transfer Impact Assessment — Processor A | TIA report, Aster Legal, 2025-11-14 | A14-EVD-002 |
| EHR API data-mapping review (no clinical data in reminder payload) | Staging test report, 2026-06-20 | A14-EVD-003 |
| OWASP ASVS L2 security review | Security review sign-off, 2026-06-18 | A14-EVD-004 |
| Retention-policy engine configuration | Data governance specification v1.2, Section 7 | A14-EVD-005 |
| Consent mechanism design | UX specification v2.0, Section 3 (registration flow) | A14-EVD-006 |
```
