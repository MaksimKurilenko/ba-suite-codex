# Balanced Scorecard — Worked Example (reference only)

````markdown
# Balanced Scorecard — Meridian Health Tele-triage Service FY27

## 1. Scorecard Metadata
| Field | Value |
|---|---|
| Scorecard date | 2026-04-22 |
| Author | M. Kurilenko, Senior BA |
| Subject scope | Tele-triage service (nurse-led clinical triage via chat + video), national scale |
| Purpose | Steering and benefits realization tracking for FY27 operating plan |
| Sponsor | Dr. P. Sundaram, Chief Clinical Officer |
| Review audience | Executive steering committee (monthly); clinical ops (weekly slice) |
| Version / status | v1.0 approved |
| Next refresh cadence | Monthly (exec); weekly (clinical ops cut) |

## 2. Strategic Story
- **Performance narrative:** The scorecard must show whether tele-triage is deflecting avoidable in-person visits safely, at sustainable cost per encounter, and without eroding clinician retention or clinical safety signals.
- **Perspectives selected:**
  - Patient outcome (safety and experience — core license to operate)
  - Clinical process (triage accuracy and throughput)
  - Financial (cost per encounter and deflection value)
  - Workforce (clinician retention and burnout)
  - Risk and compliance (incident and audit readiness)
- **Perspectives intentionally omitted:** Learning & growth folded into Workforce to avoid two weak perspectives.
- **Top outcomes tracked:** OBJ-01 (safe triage), OBJ-02 (deflection rate), OBJ-04 (unit economics), OBJ-06 (clinician retention).
- **Known measurement gaps:** DG-01 (no structured outcome linkage beyond 72h), DG-02 (burnout index not yet instrumented).

## 3. Perspectives and Objectives
| Perspective ID | Perspective | Objective ID | Objective | Rationale for inclusion | Owner |
|---|---|---|---|---|---|
| P-01 | Patient outcome | OBJ-01 | No increase in 72-hour adverse events post-triage | Clinical safety is license-to-operate | Dr. P. Sundaram |
| P-01 | Patient outcome | OBJ-02 | Improve patient-reported experience score | Retention and NPS driver | H. Ibrahim (Patient Experience) |
| P-02 | Clinical process | OBJ-03 | Increase appropriate deflection of non-urgent cases | Core service purpose | Dr. L. Navarro |
| P-03 | Financial | OBJ-04 | Achieve target cost per triage encounter | Sustainability of program | F. Okafor (CFO office) |
| P-04 | Workforce | OBJ-05 | Sustain clinician engagement and retention | Capacity risk | J. Park (People Ops) |
| P-05 | Risk and compliance | OBJ-06 | Maintain audit-ready documentation rate | Regulatory exposure | N. Abade (Compliance) |

## 4. KPI Catalogue
| KPI ID | Perspective | Objective | KPI name | Leading / lagging | Current baseline | Target | Threshold R/A/G | Owner |
|---|---|---|---|---|---|---|---|---|
| KPI-01 | P-01 | OBJ-01 | 72h adverse event rate post-triage | Lagging | 0.42% (Q4 FY26) | ≤0.40% by 2027-03-31 | R: >0.55% / A: 0.45–0.55% / G: ≤0.45% | Dr. Sundaram |
| KPI-02 | P-01 | OBJ-02 | Patient experience score (post-encounter survey) | Lagging | 4.31/5 | ≥4.45/5 by 2027-03-31 | R: <4.20 / A: 4.20–4.40 / G: ≥4.40 | H. Ibrahim |
| KPI-03 | P-02 | OBJ-03 | Appropriate deflection rate (non-urgent resolved without referral) | Leading | 58% | ≥68% by 2027-03-31 | R: <55% / A: 55–64% / G: ≥64% | Dr. Navarro |
| KPI-04 | P-02 | OBJ-03 | Triage time to first clinician response (p90) | Leading | 8.1 min | ≤5.0 min | R: >9 / A: 6–9 / G: ≤6 | Dr. Navarro |
| KPI-05 | P-03 | OBJ-04 | Cost per triage encounter | Lagging | £28.40 | ≤£24.00 | R: >£29 / A: £25–£29 / G: ≤£25 | F. Okafor |
| KPI-06 | P-03 | OBJ-04 | Net deflection savings vs in-person baseline | Lagging | £3.1M annualised | ≥£5.0M annualised | R: <£3.5M / A: £3.5–4.5M / G: ≥£4.5M | F. Okafor |
| KPI-07 | P-04 | OBJ-05 | Rolling 12m clinician voluntary attrition | Lagging | 14.2% | ≤11.0% | R: >15% / A: 12–15% / G: ≤12% | J. Park |
| KPI-08 | P-04 | OBJ-05 | Clinician shift-end burnout pulse (0–10) | Leading | 6.1 (DG-02 pending) | ≤4.5 | R: >6 / A: 5–6 / G: ≤5 | J. Park |
| KPI-09 | P-05 | OBJ-06 | Audit-ready documentation rate (sampled) | Lagging | 92% | ≥98% | R: <94% / A: 94–97% / G: ≥97% | N. Abade |
| KPI-10 | P-05 | OBJ-06 | Controlled-drug prescribing anomaly count | Leading | 3 / month | 0 | R: >2 / A: 1–2 / G: 0 | N. Abade |

## 5. KPI Dictionary
| KPI ID | Definition | Formula | Data source | Refresh frequency | Calculation owner | Interpretation notes | Gaming risk and guardrail |
|---|---|---|---|---|---|---|---|
| KPI-01 | % of triaged patients with a recorded adverse event within 72h of encounter | adverse_events_72h / triaged_encounters × 100 | Clinical EHR event store + incident register | Weekly | Clinical analytics | Lags 7–14 days; interpret alongside KPI-03 to catch under-triage | Paired with KPI-03; under-deflection would artificially improve safety numbers |
| KPI-02 | Mean patient-reported score (1–5) across post-encounter survey items | sum(scores) / count(surveys) | Post-encounter survey tool | Weekly | Patient experience team | Response rate must be >35% to publish | Paired with KPI-07 — clinicians may rush to boost survey at burnout cost |
| KPI-03 | % of non-urgent cases closed without referral to in-person care, measured at encounter end | deflected_cases / non_urgent_cases × 100 | Triage workflow DB | Daily | Clinical ops analytics | Non-urgent determined at triage start, not retroactively | Must be read with KPI-01 to catch unsafe deflection |
| KPI-04 | Time from queue entry to first clinician message/video, 90th percentile | p90(queue_time) over 7-day rolling window | Triage workflow DB | Daily | Clinical ops analytics | Driven by staffing levels and queue design | — |
| KPI-05 | Fully-loaded cost divided by completed encounters | total_cost_monthly / encounters_monthly | Finance ledger + triage volume | Monthly | Finance | Includes clinician cost, platform cost, overhead | Paired with KPI-01 — cost cuts must not erode safety |
| KPI-06 | Modelled avoided in-person cost minus tele-triage cost | (deflected × avg_inperson_cost) − total_tele_cost | Finance model v3 | Monthly | Finance | Attribution assumption reviewed quarterly | Model reviewed each quarter; re-baseline when assumptions shift |
| KPI-07 | Voluntary leavers over rolling 12 months / average headcount | leavers_12m / avg_headcount_12m × 100 | HRIS | Monthly | People analytics | Exclude fixed-term contract expiry | — |
| KPI-08 | Mean of shift-end single-question burnout score (0–10) | sum(scores) / count(pulses) | Pulse survey app (instrumentation pending — DG-02) | Weekly | People analytics | Interpretation requires ≥60% response rate | Leading indicator for KPI-07 |
| KPI-09 | % of sampled encounters meeting documentation policy checklist | compliant_records / sampled_records × 100 | Compliance sampling tool | Monthly | Compliance | Sample size ≥200 per month | — |
| KPI-10 | Count of prescribing events flagged by anomaly rule-set | sum(anomaly_flags) | Prescribing audit module | Weekly | Compliance | Must be reviewed within 5 business days of flag | — |

## 6. Leading vs Lagging Balance Check
| Perspective | Count leading | Count lagging | Balance assessment | Action |
|---|---|---|---|---|
| P-01 Patient outcome | 0 | 2 | Lagging-light on leading signals | Add leading clinical-risk indicator in v1.1 |
| P-02 Clinical process | 2 | 0 | Leading-heavy, acceptable given real-time nature | None |
| P-03 Financial | 0 | 2 | Lagging-heavy | Add leading utilization metric in v1.1 |
| P-04 Workforce | 1 | 1 | Balanced | None |
| P-05 Risk and compliance | 1 | 1 | Balanced | None |

## 7. Data Gaps and Instrumentation Plan
| ID | Gap | Linked KPI(s) | Remediation action | Owner | Target date | Funding status |
|---|---|---|---|---|---|---|
| DG-01 | No structured linkage between triage outcome and ED visits beyond 72h | KPI-01 | Integrate regional ED data feed via NHS ODS | Dr. Sundaram | 2026-09-30 | Funded |
| DG-02 | Shift-end burnout pulse app not deployed | KPI-08 | Build in-app pulse survey + consent flow | J. Park | 2026-07-15 | Funded |
| DG-03 | Deflection-savings model assumptions stale (2024 base) | KPI-06 | Re-baseline avg in-person cost by specialty | F. Okafor | 2026-06-30 | Funded |

## 8. Thresholds and Management Actions
| KPI ID | Red trigger | Amber trigger | Expected management action | Escalation forum | Decision timebox |
|---|---|---|---|---|---|
| KPI-01 | 2 consecutive weeks >0.55% | Any single week in 0.45–0.55% | Pause deflection-rate target; CMO-led clinical review | Clinical Safety Committee | 48 hours |
| KPI-03 | Single month <55% | Two consecutive months 55–64% | Staffing or protocol review | Clinical ops weekly | 5 business days |
| KPI-05 | Quarter >£29 | Quarter £25–£29 | Cost-to-serve deep dive; staffing model review | Finance steering | 2 weeks |
| KPI-07 | Rolling 12m >15% | Rolling 12m 12–15% | Retention program + shift-pattern review | People committee | 4 weeks |
| KPI-09 | Month <94% | Month 94–97% | Documentation training cycle + re-sample | Compliance committee | 3 weeks |
| KPI-10 | >2 in month | 1–2 in month | Individual case review + policy refresh | Compliance committee | 5 business days per flag |

## 9. Governance and Review Operating Model
| Element | Value |
|---|---|
| Review cadence | Monthly executive steering (60 min); weekly clinical ops cut (30 min) |
| Preparer | Clinical analytics team |
| Interpreter / chair | Dr. P. Sundaram (exec); Dr. L. Navarro (ops) |
| Change-control rule for KPI definitions | Any formula/source change requires v-tag bump + annotated footnote; prior-period data restated only on compliance approval |
| Dispute resolution path | Escalate to CCO → CFO for cross-function disputes |
| Correction / restatement policy | Restate prior 3 months only; anything older re-baselined not restated |

## 10. Retired or Rejected Metrics
| ID | Metric considered | Reason not used | Decision date |
|---|---|---|---|
| RET-01 | Average call duration | Vanity; duplicates KPI-04; incentivizes rushed encounters | 2026-03-17 |
| RET-02 | Net Promoter Score | Weak signal at per-encounter level; KPI-02 preferred | 2026-03-17 |
| RET-03 | Number of triage protocols updated | Activity metric, not outcome | 2026-03-17 |

## 11. Sign-Off
- **Reviewers:** Dr. P. Sundaram (CCO), F. Okafor (CFO office), J. Park (CPO), N. Abade (CCO-Compliance)
- **Approval forum:** Executive Steering Committee
- **Approval date:** 2026-04-18
- **Next definition review:** 2026-10-15 (mid-year, before FY28 planning)
````
