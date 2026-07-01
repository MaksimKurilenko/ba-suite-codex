# Portfolio Value Review — Worked Example (reference only)

````markdown
# Portfolio Value Review — Insurance Delivery Portfolio Q2 2026

## 1. Metadata
| Field | Value |
|---|---|
| Portfolio | Insurance Delivery Portfolio (8 initiatives, 4 product squads) |
| Review cycle | Quarterly (Q2 2026) |
| Owner | M. Kurilenko (BA) co-facilitated with Delivery Director |
| Decision type | Reprioritization + Capacity redistribution |
| Review window | 2026-01-01 to 2026-03-31 (outcome data through 2026-04-15) |
| Governance forum | Portfolio Council (CFO, CPO, CTO, COO, Delivery Director) |
| Strategic anchor | 2026–2028 Strategy Deck v1.4 |
| Confidentiality | Internal; exec summary shared, detailed diagnosis restricted to Portfolio Council |

## 2. Initiatives in Scope
| ID | Initiative / stream / product | Sponsor | Stage | Funded team size | Outcome owners |
|---|---|---|---|---|---|
| INIT-01 | Claims Portal (customer-facing) | S. Weber (CPO) | Scale | 18 FTE | S. Weber + L. Ortiz |
| INIT-02 | AI-assisted triage pilot | CPO (P-AI-11) | Incubate | 6 FTE | Product + Data Science |
| INIT-03 | Broker Ecosystem API | CPO (partnerships) | Build | 9 FTE | Partnerships lead |
| INIT-04 | Back-office automation | COO | Sustain | 4 FTE | Ops lead |
| INIT-05 | Compliance platform (DORA) | CCO | Build | 7 FTE | Compliance |
| INIT-06 | Mobile app v2 | CPO | Build | 8 FTE | Product |
| INIT-07 | Legacy de-commission (adjuster tool) | COO | Sunset | 2 FTE | Ops + Eng |
| INIT-08 | Data platform modernization | CTO | Scale | 12 FTE | Data platform |

## 3. Standardized Business Outcomes
| ID | Outcome | Definition | Unit | Owner | Data source | Confidence |
|---|---|---|---|---|---|---|
| BEN-01 | Claim submission completion rate | Submitted claims / initiated claims, rolling 30d | % | L. Ortiz | Mixpanel funnel | High |
| BEN-02 | Cost-to-serve per claim | Total claims-ops cost / claims volume, monthly | EUR | COO | Finance system | High |
| BEN-03 | First-notice-to-decision cycle time | Hours from FNOL submission to triage decision | hours | L. Ortiz | Claims system | High |
| BEN-04 | Broker-originated claim share | Claims originated via broker API / total, monthly | % | Partnerships | Platform data | Medium |
| BEN-05 | Mobile NPS | NPS for mobile users | score | BA (Kurilenko) | NPS program | Medium |
| BEN-06 | DORA regulatory-readiness score | % of DORA controls implemented + evidenced | % | CCO | Compliance tracker | High |
| BEN-07 | Incident MTTR (prod) | Mean time to recovery, platform incidents | minutes | SRE | PagerDuty | High |
| BEN-08 | Data-platform query p95 | 95th percentile query latency | ms | Data platform | Observability | High |

## 4. Initiative Outcome Performance
| ID | Initiative ID | Outcome ID | Baseline | Target | Current | Trend | Observation window | Data gap / caveat |
|---|---|---|---|---|---|---|---|---|
| PERF-01 | INIT-01 | BEN-01 | 62% | 80% | 77% | Up | 12 weeks | Reliable |
| PERF-02 | INIT-01 | BEN-02 | €48 | €38 | €42 | Up (improving) | 12 weeks | Partial automation credit shared with INIT-04 |
| PERF-03 | INIT-01 | BEN-03 | 42h | 24h | 29h | Up | 12 weeks | Reliable |
| PERF-04 | INIT-02 | BEN-03 | 29h (post-INIT-01) | 18h | 27h | Flat | 6 weeks | Too early; pilot in 2 of 5 claim types |
| PERF-05 | INIT-03 | BEN-04 | 4% | 18% | 6% | Flat | 12 weeks | Partner onboarding slower than plan |
| PERF-06 | INIT-04 | BEN-02 | Shared with PERF-02 | €38 | €42 | Up | 12 weeks | Attribution contested with INIT-01 |
| PERF-07 | INIT-05 | BEN-06 | 22% | 100% by 2027-01 | 58% | Up | 12 weeks | On track |
| PERF-08 | INIT-06 | BEN-05 | n/a (not launched) | ≥ +20 | — | — | — | Launch slipped to Q3 |
| PERF-09 | INIT-07 | BEN-07 | 34 min | 20 min | 22 min | Up | 12 weeks | De-commission removing flaky service |
| PERF-10 | INIT-08 | BEN-08 | 1,240 ms | 400 ms | 720 ms | Up | 12 weeks | Phase 2 migrations pending |

## 5. Value-Flow View
| ID | Initiative ID | Flow stage | Waiting / rework / dependency issue | Cycle impact | Root cause | Mitigation |
|---|---|---|---|---|---|---|
| FLOW-01 | INIT-03 | Adopt | Partner legal reviews taking 8–14 weeks | Adoption delayed by ~2 quarters | External legal bandwidth | Pre-approved contract templates; in-house legal owner dedicated |
| FLOW-02 | INIT-02 | Build | Data platform dependency congestion (shared with INIT-08) | 4-week waits for feature datasets | Shared data-eng bottleneck | Reserve 20% data-eng capacity for INIT-02 by sequencing INIT-08 phase 3 later |
| FLOW-03 | INIT-06 | Build | Release train conflicts with INIT-01 | 1 sprint slip per month | Shared mobile build pipeline | Split pipelines; parallelize |
| FLOW-04 | INIT-05 | Refinement | Ambiguous regulatory interpretation | 15% story rework | External advisory required | Weekly advisory sessions already in place |
| FLOW-05 | Multi | Intake | 11 concurrent initiatives vs 8 funded — over-WIP | 18% capacity fragmentation | No WIP limit enforced | Introduce portfolio WIP limit (see §8) |

## 6. Assessment and Diagnosis
| ID | Initiative ID | Value hypothesis | Execution | Dependency | Measurement maturity | Verdict |
|---|---|---|---|---|---|---|
| DIAG-01 | INIT-01 | Strong | Strong | Clear | Mature | Continue (flagship) |
| DIAG-02 | INIT-02 | Unvalidated (early) | Weak (blocked by FLOW-02) | Congested | Immature (pilot) | Protect incubator + unblock dependency |
| DIAG-03 | INIT-03 | Strong (strategic) | Weak (adoption stalled) | External dependency | Mature | Sequence-change: pause scope expansion; focus on FLOW-01 adoption fix |
| DIAG-04 | INIT-04 | Strong | Strong | Clear | Mature | Continue |
| DIAG-05 | INIT-05 | Strong (regulatory) | Strong | Clear | Mature | Continue |
| DIAG-06 | INIT-06 | Weak (value case thin beyond INIT-01 parity) | Weak (FLOW-03) | Congested | Immature | Pause: reframe value hypothesis; re-propose in Q3 |
| DIAG-07 | INIT-07 | Strong (de-risk + cost) | Strong | Clear | Mature | Continue to completion |
| DIAG-08 | INIT-08 | Strong | Strong | Congested with INIT-02 | Mature | Continue with sequencing change |

## 7. Decision Options and Recommendations
| ID | Initiative ID | Option | Trade-off | Opportunity cost | Owner | Recommendation | Rationale |
|---|---|---|---|---|---|---|---|
| OPT-01 | INIT-01 | Continue full investment | — | — | S. Weber | Selected | Outcome performance strong across 3 BENs |
| OPT-02 | INIT-02 | Protect incubator + reserve data-eng capacity | Slows INIT-08 phase 3 by 1 quarter | Modest (phase 3 is optimization, not value-critical) | CPO + CTO | Selected | Highest strategic upside; current blockage is structural |
| OPT-03 | INIT-03 | Sequence-change: freeze scope, focus on FLOW-01 adoption fix 1 quarter | Scope expansion delayed | New partner connectors delayed Q3 → Q4 | Partnerships + Legal | Selected | Current adoption gap is the binding constraint on value |
| OPT-04 | INIT-06 | Pause for 1 quarter; reframe in Q3 review | Mobile parity delayed 3 months | Moderate — INIT-01 still reachable on mobile web | CPO | Selected | Weak value hypothesis; release-train conflict is symptom of thin benefit case |
| OPT-05 | INIT-06 | Alternative: continue with reduced team (-4 FTE) | Half-speed progress | Delivery team demotivation risk | CPO | Rejected | Does not address value-hypothesis weakness |
| OPT-06 | Portfolio | Apply WIP limit of 7 concurrent initiatives | Delays 1 intake initiative | Improves throughput across all others | Delivery Director | Selected | FLOW-05 shows 18% fragmentation; WIP is binding |
| OPT-07 | Freed capacity (INIT-06 pause) | Reallocate 4 FTE to INIT-02 and INIT-03 | Teams reformed | — | Delivery Director | Selected | Addresses FLOW-01, FLOW-02 root causes |

## 8. Governance and Follow-Up
| Indicator | Threshold / target | Source | Review forum | Cadence |
|---|---|---|---|---|
| BEN-01 claim completion | ≥ 80% by Q3 end | Mixpanel | Portfolio council | Monthly |
| BEN-03 cycle time (INIT-02 impact) | ≤ 22h by Q4 end | Claims system | Portfolio council | Monthly |
| BEN-04 broker share | ≥ 12% by Q4 end | Platform | Partnerships review | Monthly |
| Data-eng capacity reserved for INIT-02 | ≥ 20% weekly | Capacity tracker | Eng weekly | Weekly |
| Portfolio WIP | ≤ 7 | PMO tracker | Portfolio council | Monthly |

| ID | Checkpoint | Scope | Date | Evidence required | Decision at checkpoint |
|---|---|---|---|---|---|
| CHK-01 | 30-day | OPT-02 capacity reservation live | 2026-05-22 | Capacity report | Continue / adjust |
| CHK-02 | 60-day | OPT-03 adoption fix progress | 2026-06-22 | Broker-partner onboarding milestones | Continue / re-scope |
| CHK-03 | 90-day | OPT-04 INIT-06 re-proposal | 2026-07-22 | Revised value case + prototypes | Restart / extended pause / stop |

| Element | Details |
|---|---|
| WIP limit applied | 7 concurrent funded initiatives (from 8+3 pending); protects flow |
| Continuation criteria | Each funded initiative must show outcome progress against target in 2 of 3 review cycles; missing triggers deeper diagnosis not automatic renewal |
| Stop list | INIT-07 (Sunset, on plan to complete 2026-Q3) |
| Next full review | 2026-07-22 |
````
