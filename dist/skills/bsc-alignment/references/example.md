# Balanced Scorecard Alignment — Worked Example (reference only)

````markdown
# Balanced Scorecard Alignment — Aurelia Bank Digital Onboarding Programme FY27

## 1. Alignment Metadata
| Field | Value |
|---|---|
| Alignment date | 2026-04-22 |
| Author | M. Kurilenko, Senior BA |
| Subject scope | Digital Onboarding Programme (retail + SME onboarding across EU) |
| Governance audience | Portfolio steering + executive committee |
| Reference BSC | Retail Bank Strategy Scorecard v4.2 (approved 2026-02-10) |
| Sponsor | T. Okonkwo, COO Retail |
| Version / status | v0.9 draft for portfolio board |

## 2. Alignment Summary
- **Strategic objectives covered:** OBJ-01, OBJ-02, OBJ-03, OBJ-05.
- **Strategic objectives not covered (gap):** OBJ-04 (cross-sell depth) — no programme initiative touches it directly.
- **Initiatives fully aligned:** 4 (INIT-01, INIT-02, INIT-04, INIT-05).
- **Initiatives weakly aligned or unmapped:** 2 (INIT-03 — deprecated bureau connector; INIT-06 — internal refactor with no OBJ link).
- **Measurement readiness blockers:** DG-01 (attribution tagging for onboarding funnel), DG-02 (AML false-positive baseline), DG-03 (cost-to-onboard allocation model).

## 3. Strategic Objectives
| OBJ ID | Perspective | Objective statement | Owner | Decision purpose |
|---|---|---|---|---|
| OBJ-01 | Customer | Increase first-time digital onboarding completion | H. Lindqvist (Customer Experience) | Prioritise funnel investment |
| OBJ-02 | Process | Reduce onboarding cycle time | R. Banerjee (Operations) | Staffing and automation decisions |
| OBJ-03 | Financial | Reduce cost to onboard per customer | F. Vella (CFO office) | Automation investment case |
| OBJ-04 | Financial | Increase cross-sell depth in year 1 | F. Vella | Out of scope of this programme |
| OBJ-05 | Risk and compliance | Maintain AML / KYC control effectiveness | N. Abade (Financial Crime) | Control investment and regulator assurance |

## 4. KPI Definitions
| KPI ID | Linked OBJ | KPI name | Formula | Source system | Baseline (value + date) | Target (value + date) | Leading / lagging | Owner | Attribution caveats |
|---|---|---|---|---|---|---|---|---|---|
| KPI-01 | OBJ-01 | Digital onboarding completion rate | completed_onboardings / started_onboardings × 100 | Onboarding analytics warehouse | 54.2% (2026-03-31) | ≥72% by 2027-03-31 | Lagging | H. Lindqvist | Excludes abandoned pre-ID-capture; dropout attribution mid-funnel weak |
| KPI-02 | OBJ-01 | Drop-off rate at ID-capture step | drop_offs_step3 / entered_step3 × 100 | Onboarding analytics warehouse | 18.6% (2026-03-31) | ≤8% | Leading | H. Lindqvist | Affected by partner OCR quality |
| KPI-03 | OBJ-02 | End-to-end onboarding cycle time (p90) | p90(complete_ts − start_ts) | Onboarding workflow DB | 47 min (2026-03-31) | ≤15 min | Lagging | R. Banerjee | Excludes cases requiring enhanced due diligence |
| KPI-04 | OBJ-02 | Cases requiring manual review | manual_reviews / total_onboardings × 100 | Case management system | 23% (2026-03-31) | ≤10% | Leading | R. Banerjee | Directly linked to AML rule tuning (KPI-06) |
| KPI-05 | OBJ-03 | Cost to onboard per customer | allocated_cost / completed_onboardings | Finance allocation model v2 | €41.20 (2026-Q1) | ≤€22.00 | Lagging | F. Vella | Allocation model being updated (DG-03) |
| KPI-06 | OBJ-05 | AML alert false-positive rate | false_positive_alerts / total_alerts × 100 | Transaction monitoring platform | Unknown (DG-02) | ≤35% | Lagging | N. Abade | Requires classification backlog to be cleared |
| KPI-07 | OBJ-05 | KYC evidence completeness at close | complete_kyc_records / records_sampled × 100 | Compliance sampling tool | 96.4% (2026-Q1) | ≥99% | Lagging | N. Abade | Sample size ≥300 per quarter |

## 5. Initiative-to-KPI Mapping
| MAP ID | Initiative | Linked KPI | Contribution mechanism | Expected movement | Confidence | Time to signal |
|---|---|---|---|---|---|---|
| MAP-01 | INIT-01 Mobile-first onboarding UI rebuild | KPI-01 | Reduce friction via progressive disclosure; mobile-native camera capture | +10 pp completion rate | M | 8–12 weeks post-launch |
| MAP-02 | INIT-01 Mobile-first onboarding UI rebuild | KPI-02 | Replace legacy upload widget with native SDK | −7 pp drop-off at step 3 | M | 4–8 weeks |
| MAP-03 | INIT-02 ID-verification partner switch | KPI-02, KPI-03 | Faster OCR + document check turnaround | −5 pp drop-off; −15 min cycle | H | 4 weeks |
| MAP-04 | INIT-04 AML rule tuning v3 | KPI-04, KPI-06 | Reduce false positives via ML scoring overlay | −8 pp manual review; −15 pp FPR | M | 12 weeks |
| MAP-05 | INIT-05 Straight-through KYC for low-risk | KPI-03, KPI-05 | Bypass manual touch for green-rated cases | −25 min p90; −€12 cost | H | 8 weeks |
| MAP-06 | INIT-06 Onboarding service refactor | — | No direct KPI link; enabler only | None | — | — |

## 6. Vanity / Weak-Metric Removal Log
| ID | Metric considered | Removed because | Replaced by |
|---|---|---|---|
| VAN-01 | Number of onboarding attempts per day | Activity metric; does not reflect value | KPI-01 |
| VAN-02 | NPS at onboarding | Survey response < 8% — unreliable at this step | KPI-01 and in-funnel drop-off KPI-02 |
| VAN-03 | Average alert count per onboarding | Gameable via rule suppression; misleading | KPI-06 false-positive rate |
| VAN-04 | Number of KYC documents collected | Incentivizes over-collection; conflicts with data minimization | KPI-07 completeness |

## 7. Measurement Readiness and Data Gaps
| DG ID | Gap | Linked KPI(s) | Remediation | Instrumentation work required | Owner | Target date | Funding status |
|---|---|---|---|---|---|---|---|
| DG-01 | Funnel step tagging inconsistent across web and app | KPI-01, KPI-02 | Rebuild event schema with unified step IDs | Analytics event taxonomy + QA sampling | H. Lindqvist | 2026-07-31 | Funded |
| DG-02 | No reliable AML false-positive baseline — historic alert outcomes uncoded | KPI-06 | Backfill 6 months of alert dispositions | Data engineering + FinCrime triage | N. Abade | 2026-09-30 | Unfunded — escalation open |
| DG-03 | Cost allocation model v2 pre-dates current ops model | KPI-05 | Refresh to activity-based costing | Finance model rebuild | F. Vella | 2026-06-30 | Funded |

## 8. Governance Operating Model
| Element | Value |
|---|---|
| Review cadence | Monthly portfolio steering (60 min); quarterly exec deep-dive |
| Preparer | Onboarding analytics team |
| Interpreter / chair | T. Okonkwo (COO Retail) |
| Threshold / escalation rule | Two consecutive red months on any KPI → pivot/stop review at next steering |
| Dispute resolution path | COO Retail → CFO → CEO for cross-function KPI disputes |
| Stop / pivot / continue decision rule | Each initiative re-scored on mapped KPI contribution each quarter; no signal by quarter 2 post-launch → stop or restructure |
| Metric-integrity checks | Monthly data-quality report (null rate, drift); quarterly attribution review |

## 9. Unresolved Disputes and Open Items
| ID | Item | Type | Owner | Resolution forum | Due date |
|---|---|---|---|---|---|
| OPN-01 | OBJ-04 coverage gap — is it acceptable that no onboarding initiative targets cross-sell? | Scope | T. Okonkwo | Executive committee | 2026-05-15 |
| OPN-02 | DG-02 funding for AML backfill | Funding | N. Abade | CFO review | 2026-05-06 |
| OPN-03 | KPI-05 target credibility pending DG-03 refresh | Target | F. Vella | Finance steering | 2026-06-30 |
| OPN-04 | INIT-06 — retain as enabler without KPI linkage, or deprioritize? | Portfolio | T. Okonkwo | Portfolio board | 2026-05-29 |

## 10. Sign-Off
- **Reviewers:** T. Okonkwo (COO Retail), F. Vella (CFO office), N. Abade (FinCrime), H. Lindqvist (CX), R. Banerjee (Ops)
- **Approval forum:** Portfolio Board
- **Approval date:** 2026-05-29
- **Next alignment review:** 2026-10-01 (mid-year, before FY28 portfolio intake)
````
