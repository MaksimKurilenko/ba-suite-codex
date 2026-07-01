# OKR Cascade and Alignment — Worked Example (reference only)

````markdown
# OKR Cascade and Alignment — Lattice Media Group Enterprise OKRs FY27

## 1. Cascade Metadata
| Field | Value |
|---|---|
| Cascade date | 2026-04-22 |
| Author | M. Kurilenko, Senior BA |
| Cascade level | Enterprise → Portfolio → Business Unit |
| Period | FY27 (2026-07-01 to 2027-06-30) with quarterly check-ins |
| Governance audience | Executive Committee + Portfolio Board |
| Sponsor | C. Delacroix, CEO |
| Version / status | v0.8 draft for executive committee |

## 2. Executive Summary
- **Strategic themes:** THM-01 subscriber growth, THM-02 ad-revenue resilience, THM-03 compliance and trust, THM-04 operating efficiency.
- **Enterprise objectives:** OBJ-01 grow paying subscribers; OBJ-02 stabilise ad CPM; OBJ-03 achieve DSA compliance; OBJ-04 reduce cost-to-serve.
- **Initiatives fully aligned:** 9 (out of 14).
- **Initiatives misaligned or unowned:** 3 — INIT-11 (metaverse experiment), INIT-12 (legacy TV re-platform), INIT-14 (internal design system v3).
- **Duplicates / conflicts surfaced:** CFL-01 (two initiatives targeting subscriber onboarding); CFL-02 (ad-resilience and trust themes compete for same platform team capacity).
- **Decisions requested from sponsor:** Approve RAT-01 (merge INIT-03 + INIT-07); approve RAT-04 (stop INIT-11); resolve CFL-02 capacity allocation.

## 3. Strategic Themes
| THM ID | Theme | Business rationale | Owner | Time horizon |
|---|---|---|---|---|
| THM-01 | Subscriber growth | Ad-only revenue no longer sufficient post cookie deprecation | T. Okonkwo, CRO | FY27 (multi-year) |
| THM-02 | Ad-revenue resilience | Cookie deprecation + IAB contract renegotiation require first-party strategy | M. Ito, Chief Ad Officer | FY27 |
| THM-03 | Compliance and trust | EU Digital Services Act enforcement ramping; regulator scrutiny | N. Abade, CCO | FY27 |
| THM-04 | Operating efficiency | Margin compression; cloud spend runaway | F. Vella, CFO | FY27 |

## 4. Enterprise Objectives and Key Results
| OBJ ID | Linked theme | Objective (outcome language) | Owner | Key Result ID | Key Result | Baseline | Target | Target date |
|---|---|---|---|---|---|---|---|---|
| OBJ-01 | THM-01 | Grow paying subscriber base profitably | T. Okonkwo | KR-01 | Net paid subscribers added | 1.82M (2026-06-30) | ≥2.35M | 2027-06-30 |
| OBJ-01 | THM-01 | | | KR-02 | 6-month retention of new cohort | 58% | ≥68% | 2027-06-30 |
| OBJ-01 | THM-01 | | | KR-03 | Blended CAC | €38 | ≤€30 | 2027-06-30 |
| OBJ-02 | THM-02 | Stabilise ad revenue through first-party data and direct deals | M. Ito | KR-04 | First-party-matched inventory share | 28% | ≥55% | 2027-06-30 |
| OBJ-02 | THM-02 | | | KR-05 | Direct-sold share of total ad revenue | 41% | ≥52% | 2027-06-30 |
| OBJ-02 | THM-02 | | | KR-06 | CPM index vs FY26 baseline | 100 | ≥97 | 2027-06-30 |
| OBJ-03 | THM-03 | Achieve full DSA compliance without regulator action | N. Abade | KR-07 | Platform risk assessments completed & published | 2 of 6 | 6 of 6 | 2027-02-17 |
| OBJ-03 | THM-03 | | | KR-08 | Transparency-report data quality score (internal audit) | 72% | ≥95% | 2027-06-30 |
| OBJ-03 | THM-03 | | | KR-09 | Regulator information-request response SLA met | 81% | ≥98% | 2027-06-30 |
| OBJ-04 | THM-04 | Reduce cost-to-serve per subscriber | F. Vella | KR-10 | Cloud cost per MAU | €0.62 | ≤€0.48 | 2027-06-30 |
| OBJ-04 | THM-04 | | | KR-11 | CDN cost per stream hour | €0.019 | ≤€0.015 | 2027-06-30 |
| OBJ-04 | THM-04 | | | KR-12 | L1/L2 support cost per subscriber | €1.85 | ≤€1.50 | 2027-06-30 |

## 5. Cascaded Objectives (Portfolio / BU level)
| Level | C-OBJ ID | Parent OBJ / KR | Cascaded objective | Owner | Target |
|---|---|---|---|---|---|
| Portfolio | C-OBJ-01 | OBJ-01 / KR-01 | Growth portfolio delivers ≥70% of KR-01 net adds | H. Lindqvist (Growth PM) | ≥370k net paid adds FY27 |
| Portfolio | C-OBJ-02 | OBJ-01 / KR-02 | New-cohort onboarding lifts 6m retention to ≥68% | H. Ibrahim (Onboarding Lead) | +10 pp by 2027-06-30 |
| Portfolio | C-OBJ-03 | OBJ-02 / KR-04 | Ad platform portfolio raises first-party-matched inventory | M. Ito | 55% matched inventory |
| Portfolio | C-OBJ-04 | OBJ-03 / KR-07, KR-08 | Compliance portfolio delivers all DSA assessments + publish pipeline | N. Abade | 6 of 6 assessments by 2027-02-17 |
| BU | C-OBJ-05 | OBJ-04 / KR-10 | Streaming platform BU reduces cloud cost per MAU | R. Chen (VP Platform) | ≤€0.48 / MAU |
| BU | C-OBJ-06 | OBJ-04 / KR-12 | Support BU reduces cost per subscriber with deflection | J. Park (VP Support) | ≤€1.50 / subscriber |
| BU | C-OBJ-07 | OBJ-01 / KR-03 | Marketing BU reduces blended CAC | M. Ito (cross-BU) | ≤€30 CAC |

## 6. Initiative-to-Objective Alignment Matrix
| INIT ID | Initiative | Linked OBJ / KR | Contribution logic (one sentence) | Contribution magnitude | Confidence | Verdict |
|---|---|---|---|---|---|---|
| INIT-01 | Paywall redesign + dunning flow | OBJ-01 / KR-01, KR-02 | Reduces dunning-related churn and lifts upgrade conversion | Primary | H | Aligned |
| INIT-02 | Personalized content recommendations | OBJ-01 / KR-02 | Lifts session depth and retention | Primary | M | Aligned |
| INIT-03 | Onboarding welcome flow v3 | OBJ-01 / KR-02 | Reduces drop-off in first 48h | Primary | M | Aligned (but duplicates INIT-07) |
| INIT-04 | First-party data clean room | OBJ-02 / KR-04, KR-05 | Enables matched inventory at scale | Primary | M | Aligned |
| INIT-05 | Direct-sold ad ops expansion | OBJ-02 / KR-05 | Increases direct-deal throughput | Primary | H | Aligned |
| INIT-06 | DSA transparency database build | OBJ-03 / KR-07, KR-08 | Delivers data for assessments and reports | Primary | H | Aligned |
| INIT-07 | Signup-flow optimization | OBJ-01 / KR-03 | Reduces paid-signup friction | Secondary | M | Aligned (duplicates INIT-03 in scope) |
| INIT-08 | Platform cost-optimization sprint | OBJ-04 / KR-10, KR-11 | Right-sizes cloud + renegotiates CDN | Primary | H | Aligned |
| INIT-09 | Chatbot deflection program | OBJ-04 / KR-12 | Automates L1 queries | Primary | M | Aligned |
| INIT-10 | Creator marketplace expansion | OBJ-02 / KR-05 | Marginal — few direct creators monetise | Incidental | L | Weakly aligned — review |
| INIT-11 | Metaverse experience experiment | — | No direct contribution to any OBJ | Incidental | L | Misaligned — candidate to stop |
| INIT-12 | Legacy TV middleware re-platform | — | Enabler only; no OBJ linkage but platform debt risk | — | — | Unowned alignment — needs link |
| INIT-13 | Regulator-request workflow automation | OBJ-03 / KR-09 | Directly improves KR-09 SLA | Primary | H | Aligned |
| INIT-14 | Internal design system v3 | — | Productivity enabler; no OBJ linkage declared | — | — | Unowned alignment — needs link |

## 7. Duplicates, Conflicts, and Capacity Pressure
| CFL ID | Type | Description | Linked initiatives | Root cause | Rationalization option |
|---|---|---|---|---|---|
| CFL-01 | Duplicate | INIT-03 and INIT-07 target overlapping funnel steps | INIT-03, INIT-07 | Two product areas each claimed funnel ownership | Merge into one onboarding programme |
| CFL-02 | Capacity overload | Ad-platform team shared between INIT-04 (OBJ-02) and INIT-06 (OBJ-03) | INIT-04, INIT-06 | Only 1 platform team | Sequence — INIT-06 Q1–Q2, INIT-04 Q2–Q4 with overlap month |
| CFL-03 | Sequencing clash | INIT-08 cost optimization may degrade performance during INIT-02 rollout | INIT-02, INIT-08 | Shared platform | Add performance gating criteria to INIT-08 |
| CFL-04 | Misalignment | INIT-11 metaverse experiment has no OBJ linkage | INIT-11 | Exploratory but unfunded OKR-wise | Stop or re-scope to monitor-only |
| CFL-05 | Unowned alignment | INIT-12 and INIT-14 have no OKR linkage | INIT-12, INIT-14 | Treated as enablers without articulation | Require explicit enabler linkage or stop |

## 8. Rationalization Recommendations
| RAT ID | Recommendation | Type | Linked INIT / CFL | Rationale | Owner | Decision forum | Decision date |
|---|---|---|---|---|---|---|---|
| RAT-01 | Merge INIT-03 into INIT-07 as one "Onboarding & Signup" programme | Merge | INIT-03, INIT-07, CFL-01 | Single funnel ownership; removes duplication | H. Ibrahim | Portfolio Board | 2026-05-14 |
| RAT-02 | Sequence INIT-06 Q1–Q2 FY27, INIT-04 starts Q2 with overlap month | Sequence | INIT-04, INIT-06, CFL-02 | Protects DSA deadline KR-07; staggers platform team load | R. Chen | Portfolio Board | 2026-05-14 |
| RAT-03 | Add performance guardrails to INIT-08 cost-opt sprint | Re-scope | INIT-08, CFL-03 | Protects INIT-02 customer experience | R. Chen | Portfolio Board | 2026-05-14 |
| RAT-04 | Stop INIT-11 metaverse experiment | Stop | INIT-11, CFL-04 | No OBJ linkage; capacity better used elsewhere | T. Okonkwo | Executive Committee | 2026-05-21 |
| RAT-05 | Require INIT-12 and INIT-14 to declare enabler linkage or re-scope | Continue with condition | INIT-12, INIT-14, CFL-05 | Protect focus and transparency | C. Delacroix | Executive Committee | 2026-05-21 |
| RAT-06 | Re-scope INIT-10 creator marketplace to a Q1 test only | Re-scope | INIT-10 | Low contribution; avoid sunk cost | M. Ito | Portfolio Board | 2026-05-14 |

## 9. Leading Indicators for Cascade Health
| LI ID | Indicator | Source | Cadence | Owner | Threshold requiring action |
|---|---|---|---|---|---|
| LI-01 | % of initiatives with stated contribution logic | Portfolio tracker | Monthly | PMO | <95% triggers re-alignment sprint |
| LI-02 | # unowned / misaligned initiatives | Portfolio tracker | Monthly | PMO | >2 triggers executive review |
| LI-03 | KR check-in confidence distribution | Quarterly check-in | Quarterly | PMO | ≥25% red KRs triggers re-planning |
| LI-04 | Cross-portfolio conflict count | Portfolio tracker | Monthly | PMO | >3 open triggers escalation |
| LI-05 | Capacity utilization vs plan (platform team) | Capacity model | Monthly | R. Chen | Utilization >100% triggers rationalisation |
| LI-06 | Stop-list adherence | Governance log | Quarterly | PMO | <80% triggers governance audit |

## 10. Stop List
| STP ID | Item to stop | Reason | Linked INIT / OBJ | Effective date | Approver |
|---|---|---|---|---|---|
| STP-01 | INIT-11 metaverse experiment | No OBJ linkage | INIT-11 | 2026-07-01 | C. Delacroix (pending) |
| STP-02 | Duplicate onboarding workstream in INIT-03 | Merged into INIT-07 | INIT-03 | 2026-07-01 | T. Okonkwo |
| STP-03 | INIT-10 creator marketplace beyond Q1 test | Low contribution | INIT-10 | 2026-10-01 | M. Ito |
| STP-04 | Non-priority feature requests tagged "innovation tax" | Protect FY27 focus | — | 2026-07-01 | PMO |

## 11. Governance Model
| Element | Value |
|---|---|
| Cascade review cadence | Quarterly (full); monthly (portfolio council delta check) |
| OKR check-in cadence | Monthly (owner confidence update); quarterly formal scoring |
| Update / change rule | OBJ/KR changes mid-period require Executive Committee approval; KR targets may be re-baselined only at quarter end with rationale |
| Escalation path for cross-portfolio conflicts | PMO → Portfolio Board → Executive Committee |
| Confidence reporting format | H (on track) / M (at risk) / L (off track) per KR |
| End-of-period scoring rule | 0.0–0.3 miss, 0.4–0.6 partial, 0.7–1.0 hit (committed OKRs target 0.7; aspirational target 1.0) |

## 12. Sign-Off
- **Reviewers:** C. Delacroix (CEO), T. Okonkwo (CRO), M. Ito (CAO), N. Abade (CCO), F. Vella (CFO), PMO
- **Approval forum:** Executive Committee
- **Approval date:** 2026-05-21
- **Next review:** 2026-09-30 (Q1 FY27 check-in)
````
