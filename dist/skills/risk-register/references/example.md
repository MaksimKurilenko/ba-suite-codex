# Risk Register — Worked Example (reference only)

````markdown
# Risk Register — Aster Health EHR Migration Programme

## 1. Register Metadata
| Field | Value |
|---|---|
| Register date | 2026-04-22 |
| Author | M. Kurilenko, Senior BA |
| Subject / scope | Migration of 14 hospital sites from legacy EHR (Meditech Magic) to new platform (Epic Community Connect) |
| Planning horizon | 14 months to go-live (2027-06-30) |
| Governance audience | Programme steering + Patient Safety Committee |
| Risk tolerance statement | No High/Critical residual clinical-safety risks; delivery risk tolerance is 2 months slip against go-live. |
| Sponsor | Dr. K. Whitfield, CMIO |
| Version / status | v0.4 draft for steering |
| Review cadence | Bi-weekly programme; monthly steering |

## 2. Executive Summary
- **Top risks by severity:** RSK-02 (Critical — patient safety), RSK-05 (High — data migration accuracy), RSK-01 (High — clinician adoption), RSK-07 (High — integration with lab systems).
- **Risks at or above tolerance:** 4 (RSK-01, RSK-02, RSK-05, RSK-07).
- **Unfunded top mitigations:** RSK-02 (enhanced clinical-safety dry-run not budgeted), RSK-05 (third-party data-reconciliation tooling unfunded).
- **Systemic root causes detected:** SYS-01 (under-staffed clinical informatics team), SYS-02 (legacy data quality unknowns).
- **Decisions requested from sponsor this cycle:** Fund RSK-02 and RSK-05 mitigations; approve pilot site sequencing change to de-risk RSK-01.

## 3. Scoring Model
| Element | Value |
|---|---|
| Probability scale | 1 Very low (<10%), 2 Low (10–30%), 3 Medium (30–60%), 4 High (60–80%), 5 Very high (>80%) over planning horizon |
| Impact scale | 1 Minor (no clinical/financial effect), 2 Moderate (<$100k or 1-week delay), 3 Major ($100k–$1M or 1-month delay; limited patient impact), 4 Severe ($1M–$5M or 2-month delay; patient-safety event), 5 Critical (>$5M or regulator-reportable; multi-patient safety event) |
| Severity formula | Matrix lookup: severity = max(P, I) weighted by clinical-safety flag |
| Severity thresholds | Low 1–4, Medium 5–9, High 10–15, Critical 16–25 (clinical-safety events start at High regardless of score) |
| Escalation rule | Critical → Patient Safety Committee within 48h; High → next steering; Medium logged and reviewed bi-weekly |

## 4. Risk Register
| RSK ID | Risk statement (cause → event → impact) | Category | Probability (1–5) | Impact (1–5) | Severity | Owner | Detectability trigger | Status |
|---|---|---|---|---|---|---|---|---|
| RSK-01 | Because clinician training bandwidth is constrained by pandemic backlog, go-live adoption may be incomplete, leading to documentation gaps and handoff errors. | Operational / adoption | 4 | 4 | High | J. Park (HR) | Training completion rate <80% at T−6w | Mitigating |
| RSK-02 | Because medication-dose decision support is re-implemented on the new platform, dosing alert rules may miss rare edge cases, leading to a patient-safety event. | Technical / clinical safety | 3 | 5 | Critical | Dr. S. Nakamura (CMIO office) | Dry-run alert discrepancy rate >2% | Open |
| RSK-03 | Because vendor contract SLA for integration support is capped at 2 engineers, a concurrency spike in defects may stall delivery. | Commercial / vendor | 3 | 3 | Medium | Procurement | Open defect ageing >14 days | Mitigating |
| RSK-04 | Because our network segmentation project runs in parallel, a configuration conflict may prevent device connectivity at go-live. | Technical / dependency | 3 | 4 | High | R. Chen (Eng) | Network test failure rate >5% in UAT | Mitigating |
| RSK-05 | Because historical allergy and problem-list data is inconsistently coded across 14 sites, migration may introduce data-fidelity errors visible to clinicians. | Data | 4 | 4 | High | L. Ortiz (Clinical Informatics) | Reconciliation mismatch >0.5% on sample | Open |
| RSK-06 | Because lab-interface upgrades depend on a single vendor, a schedule slip by that vendor may delay go-live. | Dependency / vendor | 2 | 4 | Medium | P. Haas (Integration) | Vendor milestone slip >2 weeks | Mitigating |
| RSK-07 | Because LIS integration protocol differs from Epic defaults, failure modes in HL7 messaging may cause missing results at point of care. | Technical / integration | 3 | 4 | High | P. Haas | Integration fault rate >1% in UAT | Mitigating |
| RSK-08 | Because change-management communications are not yet translated for 3 non-English-speaking staff groups, adoption may be uneven and unsafe. | Operational | 3 | 3 | Medium | H. Ibrahim (Comms) | Survey comprehension score <70% | Open |
| RSK-09 | Because the cut-over plan assumes 8-hour downtime, a longer outage would trigger manual-charting risk for >2 sites simultaneously. | Delivery / operational | 2 | 4 | Medium | Programme Ops | Dress-rehearsal downtime >10h | Mitigating |
| RSK-10 | Because PHI export/import involves a sub-processor not yet reviewed, a control gap may create HIPAA exposure. | Compliance | 2 | 5 | High | N. Abade (Compliance) | No signed BAA by T−12w | Open |

## 5. Mitigations and Contingencies
| RSK ID | Mitigation actions (reduce probability) | Contingency actions (reduce impact after event) | Mitigation owner | Funding status | Effectiveness evidence |
|---|---|---|---|---|---|
| RSK-01 | Stagger training waves; add 4 super-user FTEs per site; e-learning released T−12w | Shadow-go-live period; extended floor support 6 weeks post-cutover | J. Park | Funded | Pilot-site completion ≥90%; comprehension pass ≥85% |
| RSK-02 | Full clinical dry-run on medication rules with 500 real-anonymised cases; peer review of rule set by 3 pharmacists | Enable default safer-fallback rule set; 24×7 safety hotline for 30 days post-cutover | Dr. Nakamura | Unfunded ($180k) — escalation open | Discrepancy ≤0.5%; pharmacist sign-off |
| RSK-03 | Contract amendment to flex engineers to 4 during UAT; defect SLA clauses | Hire independent integrator on short contract if SLA breached | Procurement | Funded | Defect ageing p90 ≤10 days in UAT |
| RSK-04 | Joint war-room with network team; integration test bed from T−14w | Roll back network change; manual device IP allocation | R. Chen | Funded | Zero network faults in dress rehearsal |
| RSK-05 | Data-quality remediation sprint at each site T−16w to T−8w; third-party reconciliation tool | Clinician-visible "verify-me" workflow for first 30 days post-cutover | L. Ortiz | Partially funded — tool unfunded ($240k) | Reconciliation mismatch ≤0.1% per site |
| RSK-06 | Weekly vendor checkpoint; contractual milestone fees | Activate backup interface in read-only mode; extended paper fallback | P. Haas | Funded | Vendor milestones delivered within ±1 week |
| RSK-07 | End-to-end HL7 fuzz testing; expanded UAT scenarios | Auto-retry + failover to legacy LIS feed for first 14 days | P. Haas | Funded | <0.1% fault rate in UAT |
| RSK-08 | Translate and localize comms for 3 staff groups; in-language super-users | Multilingual floor support; printed bedside cards | H. Ibrahim | Funded | Survey ≥80%; zero language-related incident in dress rehearsal |
| RSK-09 | Two dress rehearsals with go/no-go gates; hot-standby environment | Manual-charting kits; extended 24h downtime plan | Programme Ops | Funded | Dress rehearsal downtime ≤8h |
| RSK-10 | BAA signed; sub-processor review; data minimisation in export pipeline | Suspend non-essential data export; regulator self-report protocol | N. Abade | Funded | Signed BAA; control attestation on file |

## 6. Residual Risk
| RSK ID | Residual severity after mitigations | Accepted by | Acceptance forum | Acceptance date | Re-assessment trigger |
|---|---|---|---|---|---|
| RSK-01 | Medium | Dr. Whitfield | Steering | 2026-05-06 | Training completion T−6w |
| RSK-02 | Medium (only if mitigation funded) | Dr. Whitfield + Patient Safety Committee | PSC | TBC — 2026-05-14 | Dry-run result |
| RSK-03 | Low | Sponsor | Steering | 2026-05-06 | UAT week 4 |
| RSK-04 | Low | R. Chen | Steering | 2026-05-06 | Dress rehearsal |
| RSK-05 | Medium (Low if tool funded) | L. Ortiz | Steering | TBC — 2026-05-14 | Site-1 go-live result |
| RSK-06 | Low | Procurement | Steering | 2026-05-06 | Vendor milestone T−10w |
| RSK-07 | Low | P. Haas | Steering | 2026-05-06 | UAT week 6 |
| RSK-08 | Low | H. Ibrahim | Steering | 2026-05-06 | Survey T−6w |
| RSK-09 | Low | Programme Ops | Steering | 2026-05-06 | Dress rehearsal |
| RSK-10 | Low | N. Abade | Compliance Committee | TBC — upon BAA signature | BAA not signed by T−12w |

## 7. Risk-to-Plan Impact
| ID | Plan element affected | Linked RSK | Change required | Owner | Target date |
|---|---|---|---|---|---|
| PLN-01 | Site sequencing | RSK-01 | Move large academic site from wave 1 to wave 3; start with two low-acuity sites | J. Park + Programme Ops | 2026-05-13 |
| PLN-02 | Schedule buffer | RSK-04, RSK-06 | Add 3-week integrated-test buffer between UAT and dress rehearsal | Programme Ops | 2026-05-13 |
| PLN-03 | Governance | RSK-02 | Patient Safety Committee adds bi-weekly clinical risk review for 6 weeks pre-cutover | Dr. Whitfield | 2026-06-01 |
| PLN-04 | Resourcing | SYS-01 | Contract 2 additional clinical informatics SMEs for 9 months | HR | 2026-06-15 |
| PLN-05 | Scope | RSK-05 | Defer "chart-abstraction analytics" module from go-live to 90 days post | Dr. Nakamura | 2026-05-20 |

## 8. Quantified Exposure
| RSK ID | Quantification basis | Estimated impact (value + unit) | Confidence |
|---|---|---|---|
| RSK-01 | Productivity loss at go-live × 2,100 FTE | $1.8M–$3.4M | M |
| RSK-02 | Regulatory + reputational + remediation | >$8M plus reputational (non-monetised) | M |
| RSK-05 | Rework + clinical verification hours | $600k–$1.2M | H |
| RSK-06 | Go-live delay days at programme run-rate | $220k/week | H |
| RSK-07 | Patient rework + incident response | $300k–$800k | M |
| RSK-10 | Regulatory penalty + remediation | $500k–$2M | L |

## 9. Systemic Root Causes
| SYS ID | Pattern | Contributing RSK IDs | Proposed governance or process fix | Owner | Decision forum |
|---|---|---|---|---|---|
| SYS-01 | Clinical informatics team under-staffed — same scarce SMEs appear in multiple risks | RSK-02, RSK-05, RSK-07 | Contract 2 additional SMEs; protect their time from non-programme work | Dr. Whitfield | Steering |
| SYS-02 | Legacy data quality unknowns driving multiple downstream risks | RSK-05, RSK-02 | Per-site data-quality baseline and gating before migration window | L. Ortiz | Steering |
| SYS-03 | Single-vendor dependencies on interfaces | RSK-06, RSK-07 | Establish secondary integrator relationship for future programmes | Procurement | Portfolio board |

## 10. Escalation Items (this cycle)
| ID | RSK | Escalation reason | Requested decision | Escalation forum | Escalation date |
|---|---|---|---|---|---|
| ESC-01 | RSK-02 | Critical clinical-safety risk with unfunded mitigation ($180k) | Fund mitigation from programme contingency | Steering + PSC | 2026-05-06 |
| ESC-02 | RSK-05 | High data-quality risk with unfunded tooling ($240k) | Fund reconciliation tool or accept higher residual | Steering | 2026-05-06 |
| ESC-03 | SYS-01 | Systemic staffing gap across three top risks | Approve 2-SME contractor backfill | Steering | 2026-05-06 |

## 11. Closed or Retired Risks
| RSK ID | Outcome | Closure date | Reason / evidence |
|---|---|---|---|
| RSK-00 | Obsolete | 2026-03-14 | Replaced by RSK-04 after network project scope confirmed |
| RSK-99 | Merged into RSK-05 | 2026-04-02 | Duplicate root cause — consolidation |

## 12. Review and Sign-Off
- **Reviewers:** Dr. K. Whitfield (CMIO), L. Ortiz (Clinical Informatics), R. Chen (Eng), N. Abade (Compliance), Programme Ops
- **Approval forum:** Programme Steering Committee
- **Approval date:** 2026-05-06
- **Next review:** 2026-05-20 (bi-weekly)
````
