# OKR / KPI Framework — Worked Example (reference only)

````markdown
# OKR / KPI Framework — Kestrel Logistics Customer Support Team FY27 Q1

## 1. Framework Metadata
| Field | Value |
|---|---|
| Framework date | 2026-04-22 |
| Author | M. Kurilenko, Senior BA |
| Subject / team / org level | Customer Support team (Shipper Success) — 48 agents, 3 team leads, 1 manager |
| Period | FY27 Q1 (2026-07-01 to 2026-09-30) |
| Governance audience | Support manager + VP Customer Experience |
| Framework type | OKR with KPI guardrails |
| Sponsor | H. Ibrahim, VP Customer Experience |
| Version / status | v0.7 draft for quarterly kickoff |

## 2. Vision and Outcome Dimensions
- **Vision statement (strategic intent):** Support becomes a measurable retention driver by resolving issues faster, preventing repeat contacts, and preserving shipper trust — without gaming volume through premature closures.
- **Outcome dimensions selected:** Customer (resolution speed and satisfaction), Process (deflection and quality), Risk (compliance and controls), Capability (agent enablement).
- **Outcome dimensions intentionally omitted:** Financial (cost-to-serve is tracked in the platform BSC; not duplicated here).
- **Top outcomes in focus:** OUT-01, OUT-02, OUT-03.

## 3. Objectives / Outcomes
| OUT ID | Outcome statement (plain language) | Dimension | Beneficiary | Decision purpose | Owner |
|---|---|---|---|---|---|
| OUT-01 | Shippers resolve support issues faster and without repeat contact | Customer / process | SMB shippers | Staffing, routing, and training priorities | H. Ibrahim |
| OUT-02 | Shippers feel heard and trust the outcome of support interactions | Customer | SMB + mid-market shippers | Quality investment, coaching priorities | H. Ibrahim |
| OUT-03 | Support controls (PII handling, escalations) operate effectively | Risk | Compliance + customers | Control investment and regulator assurance | N. Abade (Compliance) |
| OUT-04 | Agents are confident and ramp faster to full productivity | Capability | New hires + team leads | Training investment and hiring pipeline | J. Park (People Ops) |

## 4. Key Results / KPIs
| KPI ID | Linked OUT | KPI / KR name | Definition (plain language) | Formula | Unit | Leading / lagging | Owner |
|---|---|---|---|---|---|---|---|
| KPI-01 | OUT-01 | Median first-response time | Time from ticket create to first human response, excluding auto-replies | median(first_human_response_ts − ticket_create_ts) | minutes | Leading | Support manager |
| KPI-02 | OUT-01 | First-contact resolution rate | % of tickets resolved in the first interaction without reopen in 7 days | resolved_first_touch_no_reopen / total_tickets × 100 | % | Leading | Support manager |
| KPI-03 | OUT-01 | Ticket reopen rate (7 days) | % of closed tickets reopened within 7 days | reopened_within_7d / closed × 100 | % | Lagging | Support manager |
| KPI-04 | OUT-02 | Customer satisfaction (post-resolution survey) | Mean 1–5 satisfaction on completed surveys | sum(scores) / count(responses) | score | Lagging | H. Ibrahim |
| KPI-05 | OUT-02 | Qualitative quality score (sampled) | Team-lead QA score on sampled conversations (rubric-based) | mean(QA_scores) | score | Leading | Team leads |
| KPI-06 | OUT-03 | PII redaction compliance rate | % of sampled tickets where PII handling followed policy | compliant / sampled × 100 | % | Lagging | N. Abade |
| KPI-07 | OUT-03 | Escalations routed within SLA | % of escalations reaching the correct queue within 15 min | in_sla / total_escalations × 100 | % | Lagging | Support manager |
| KPI-08 | OUT-04 | New-hire time-to-productive | Days from start to meeting p50 agent productivity threshold | median(days_to_productive) | days | Lagging | J. Park |
| KPI-09 | OUT-04 | Agent confidence pulse | Mean shift-end confidence score (1–10) | mean(pulse_scores) | score | Leading | J. Park |

## 5. Baselines, Targets, and Review Cadence
| KPI ID | Baseline (value + date) | Target (value + date) | Tolerance range | Review cadence | Data source system | Data owner |
|---|---|---|---|---|---|---|
| KPI-01 | 14 min (2026-06-30) | ≤8 min by 2026-09-30 | Amber 8–12 min / Red >12 | Daily (team lead) + weekly (manager) | Zendesk | Support analytics |
| KPI-02 | 48% | ≥58% | Amber 52–57 / Red <52 | Weekly | Zendesk | Support analytics |
| KPI-03 | 11.2% | ≤8% | Amber 8–10 / Red >10 | Weekly | Zendesk | Support analytics |
| KPI-04 | 4.12 / 5 | ≥4.35 / 5 | Amber 4.20–4.34 / Red <4.20 | Weekly | Post-resolution survey tool | CX analytics |
| KPI-05 | 3.71 / 5 | ≥4.10 / 5 | Amber 3.90–4.09 / Red <3.90 | Weekly (sample ≥40/wk) | QA platform | Team leads |
| KPI-06 | 94.2% | ≥99% | Amber 95–98 / Red <95 | Monthly (sample ≥300) | Compliance sampling tool | Compliance analyst |
| KPI-07 | 82% | ≥95% | Amber 90–94 / Red <90 | Weekly | Zendesk + routing log | Support analytics |
| KPI-08 | 58 days | ≤42 days | Amber 42–50 / Red >50 | Monthly | HRIS + productivity dashboard | People analytics |
| KPI-09 | 6.2 / 10 | ≥7.5 / 10 | Amber 6.5–7.4 / Red <6.5 | Weekly | Pulse survey app | People analytics |

## 6. Initiative-to-Goal Mapping
| MAP ID | Initiative | Linked KPI / KR | Contribution mechanism | Expected movement | Confidence | Time to signal |
|---|---|---|---|---|---|---|
| MAP-01 | Intent-based ticket routing | KPI-01, KPI-02 | Routes to the right queue first time; shortens first response | −4 min MRT; +6 pp FCR | H | 3 weeks |
| MAP-02 | Revised onboarding curriculum v4 | KPI-08, KPI-09 | Reduces ramp-time with real case simulations | −12 days; +0.8 confidence | M | 8 weeks |
| MAP-03 | Knowledge-base refresh (top 40 articles) | KPI-02, KPI-04 | Improves self-serve deflection and agent answer quality | +3 pp FCR; +0.1 CSAT | M | 6 weeks |
| MAP-04 | PII redaction auto-checker in ticket editor | KPI-06 | Prevents most policy violations at submission | +4 pp compliance | H | 4 weeks |
| MAP-05 | QA rubric v2 + coaching rhythm | KPI-05, KPI-03 | Consistent quality bar + early coaching | +0.3 QA; −2 pp reopen | M | 6 weeks |
| MAP-06 | Escalation routing redesign | KPI-07 | Reduces misrouting of escalations | +10 pp in-SLA | H | 4 weeks |

## 7. Guardrails and Paired Metrics
| GRD ID | Primary KPI | Gaming / local-optimization risk | Guardrail metric | Guardrail threshold |
|---|---|---|---|---|
| GRD-01 | KPI-01 (MRT) | Agents send low-value first replies to beat the clock | KPI-04 (CSAT) and KPI-03 (reopen rate) | CSAT must not drop below 4.20; reopen ≤10% |
| GRD-02 | KPI-02 (FCR) | Premature closure to inflate resolution rate | KPI-03 (reopen 7d) | Reopen ≤10% |
| GRD-03 | KPI-08 (time-to-productive) | Signing agents off as productive before they are ready | KPI-05 (QA score) for new hires | New-hire QA ≥3.80 |
| GRD-04 | KPI-07 (escalation SLA) | Reclassification to avoid SLA breach | KPI-06 (PII compliance) and manual audit | Quarterly audit sample ≥50 |

## 8. Data Feasibility and Instrumentation Plan
| DG ID | Gap | Linked KPI(s) | Remediation action | Instrumentation work | Owner | Target date | Funding status |
|---|---|---|---|---|---|---|---|
| DG-01 | "First human response" excludes auto-replies but current filter unreliable | KPI-01 | Tag auto-replies systematically | Zendesk macro tagging + event filter | Support analytics | 2026-07-10 | Funded |
| DG-02 | Reopen detection window currently uses calendar days not business days | KPI-03 | Business-day calculation | Analytics warehouse field | Support analytics | 2026-07-15 | Funded |
| DG-03 | Agent confidence pulse not yet live | KPI-09 | Build in-app pulse survey | Pulse survey tool rollout | J. Park | 2026-07-31 | Funded |
| DG-04 | QA sample size was inconsistent | KPI-05 | Standardize ≥40 sampled/agent/quarter | Sampling script in QA platform | Team leads | 2026-07-15 | Funded |
| DG-05 | PII-classification training data outdated | KPI-06 | Refresh classifier dataset | ML-ops sprint | Compliance analyst | 2026-08-15 | Funded |

## 9. Reporting and Governance Operating Model
| Element | Value |
|---|---|
| Check-in cadence | Daily team huddle (15 min — KPI-01, KPI-07); weekly team meeting (45 min — all KPIs); monthly manager review with VP |
| Reporting format | Dashboard auto-refresh + weekly 1-pager per team (KPI value, target, confidence H/M/L, next action) |
| Confidence reporting | H/M/L per KR each weekly check-in |
| Escalation thresholds | Any KPI red for 2 consecutive weeks → manager-led mitigation plan; red for 4 weeks → VP review |
| Stop / continue / pivot rule | Mid-quarter review — any KPI with >40% movement gap after 6 weeks triggers a pivot decision on the linked initiative |
| Metric-integrity review | Monthly data-quality check (null rate, drift); quarterly attribution review for KPI-02 and KPI-04 |
| Change control for definitions | Any formula or filter change requires VP sign-off + footnoted version bump; prior-period data not restated without Compliance approval |

## 10. Scoring Rules (OKR mode)
| Element | Value |
|---|---|
| Scoring scale | 0.0–0.3 miss, 0.4–0.6 partial, 0.7–1.0 hit |
| Committed vs aspirational tag | Committed KRs target 0.7; aspirational KRs target 1.0 and are explicitly tagged |
| End-of-period scoring rule | Committed KR missed if <0.7; triggers retrospective and corrective OKR for next period |
| Carry-over rule | Any committed KR missed carries into next quarter with updated target and explicit lesson-learned note |

## 11. Sign-Off
- **Reviewers:** H. Ibrahim (VP CX), support manager, N. Abade (Compliance), J. Park (People Ops), CX analytics
- **Approval forum:** CX Leadership
- **Approval date:** 2026-06-25
- **Next framework review:** 2026-09-30 (quarter end) with mid-quarter check on 2026-08-15.
````
