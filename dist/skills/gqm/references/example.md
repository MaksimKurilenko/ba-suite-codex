# GQM Model — Worked Example (reference only)

````markdown
# GQM Model — Self-Service Returns Programme

## 1. Metadata
| Field | Value |
|---|---|
| Measurement context | Self-service returns flow on e-commerce platform |
| Model owner | M. Kurilenko (Lead BA) |
| Sponsor | A. Brandt (CPO) |
| Decision forum | Returns Programme steerco (monthly) |
| Model version | v1.0 |
| Effective from | 2026-05-01 |
| Next review | 2026-08-01 |
| Measurement audience | Product Manager, CX Ops, Finance |

## 2. Goals
| ID | Goal statement | Purpose (what decision it supports) | Perspective | Environment | Owner |
|---|---|---|---|---|---|
| G-01 | Reduce cost to serve for returns by enabling self-service | Whether to expand self-service to new categories and markets | Business manager | EU + UK storefronts | A. Brandt |
| G-02 | Preserve customer satisfaction during returns | Whether self-service erodes perceived service quality | Customer | All customer segments | CX Lead |
| G-03 | Prevent fraud in self-service returns | Whether controls are sufficient to scale channel | Risk manager | Returns channel | Fraud Lead |

## 3. Questions
| ID | Linked goal | Question | Decision relevance | Owner |
|---|---|---|---|---|
| Q-01 | G-01 | What share of returns are completed without contact-centre involvement? | Direct indicator of cost-to-serve shift | A. Brandt |
| Q-02 | G-01 | How does cost-per-return compare between self-service and assisted channels? | Quantifies savings | Finance Lead |
| Q-03 | G-02 | Does customer satisfaction with returns hold steady as self-service volume grows? | Safeguard against silent CX erosion | CX Lead |
| Q-04 | G-02 | How often do self-service users escalate to the contact centre after attempting self-service? | Detects friction points | CX Lead |
| Q-05 | G-03 | Are fraud rates on self-service returns comparable to or lower than assisted returns? | Validates scale decision | Fraud Lead |

## 4. Metrics
| ID | Linked question | Metric | Type | Formula / definition | Unit | Target direction |
|---|---|---|---|---|---|---|
| M-01 | Q-01 | Self-service completion rate | Leading | Returns completed via self-service / total returns initiated in period | % | Higher is better |
| M-02 | Q-02 | Cost per return (blended) | Lagging | Total returns cost / total returns in period | EUR | Lower is better |
| M-03 | Q-02 | Cost per return (self-service) | Lagging | Self-service returns cost / self-service returns count | EUR | Lower is better |
| M-04 | Q-03 | Post-return CSAT | Lagging | Mean CSAT score on post-return survey | 1-5 | Higher is better |
| M-05 | Q-04 | Escalation-after-self-service rate | Leading | Contacts referencing a self-service attempt in same period / self-service attempts | % | Lower is better |
| M-06 | Q-05 | Self-service fraud rate | Lagging | Confirmed fraudulent self-service returns / self-service returns | % | Within range (≤ assisted baseline) |
| M-07 | Q-05 | Fraud loss value (self-service) | Lagging | Sum of confirmed fraud loss via self-service | EUR | Lower is better |

## 5. Measurement Plan
| Metric ID | Source | Collection method | Cadence | Owner | Baseline | Target | Tolerance band |
|---|---|---|---|---|---|---|---|
| M-01 | Returns platform event log | Automated | Weekly | Analytics team | 42% (2026-Q1) | 70% by 2026-Q4 | ±5pp |
| M-02 | Finance returns ledger | Automated | Monthly | Finance Lead | EUR 14.20 | EUR 9.50 by 2026-Q4 | ±EUR 0.80 |
| M-03 | Finance returns ledger | Automated | Monthly | Finance Lead | EUR 6.10 | EUR 4.80 by 2026-Q4 | ±EUR 0.50 |
| M-04 | Post-return survey | Automated (survey tool) | Weekly | CX analytics | 4.2 | ≥ 4.1 sustained | -0.2 allowed |
| M-05 | Contact centre tags + self-service log join | Automated | Weekly | CX analytics | 9% | < 6% by 2026-Q3 | +1pp |
| M-06 | Fraud investigations | Manual + system | Monthly | Fraud analytics | TBC — baseline at end of 2026-Q2 | ≤ assisted rate | +0.2pp |
| M-07 | Fraud investigations | Manual + system | Monthly | Fraud analytics | TBC — baseline at end of 2026-Q2 | ≤ EUR 20k/quarter | +EUR 5k |

## 6. Decision Triggers and Thresholds
| ID | Metric | Threshold | Trigger condition | Response action | Owner |
|---|---|---|---|---|---|
| TRG-01 | M-01 | < 55% sustained 4 weeks | Self-service adoption stalling | Usability audit + targeted AB test | A. Brandt |
| TRG-02 | M-04 | < 4.0 in any week | CSAT degradation | Root-cause CX review; pause category expansion | CX Lead |
| TRG-03 | M-05 | > 10% sustained 3 weeks | Friction driving escalations | Review top escalation reasons; prioritize fixes | CX Lead |
| TRG-04 | M-06 | > assisted baseline by 0.3pp | Fraud control gap emerging | Pause category expansion; tighten controls | Fraud Lead |
| TRG-05 | M-02 | > EUR 12.00 for 2 months | Cost reduction off-track | Escalate to steerco; rework programme assumptions | A. Brandt |

## 7. Data Gaps and Phased Instrumentation
| ID | Metric | Gap description | Minimum viable measure | Phase plan | Target readiness date | Owner |
|---|---|---|---|---|---|---|
| GAP-01 | M-05 | Join between contact centre tags and self-service event log missing | Manual monthly sample audit (100 contacts) | Build join in data platform in Q3 | 2026-09-30 | Data Platform Lead |
| GAP-02 | M-06, M-07 | Fraud investigation tagging inconsistent between self-service and assisted | Manual quarterly reconciliation | Roll out unified tagging in Fraud tool | 2026-07-31 | Fraud Lead |
| GAP-03 | M-04 | Survey response rate low (< 8%) | Weighted moving average with wider window | Incentivise response + replace channel | 2026-10-31 | CX analytics |

## 8. Interpretation Notes and Known Limitations
| Metric ID | Known limitation | Risk of misuse | Guardrail |
|---|---|---|---|
| M-01 | Can be gamed by narrowing self-service eligibility | Appears high while actual coverage narrows | Pair with M-02 and track eligibility band weekly |
| M-02 | Sensitive to mix shift between categories | Cost drop may reflect mix, not efficiency | Decompose by category quarterly |
| M-04 | Respondent bias — completers over-represented | CSAT overstated | Include M-05 as counter-metric |
| M-06 | Fraud lag (cases confirmed weeks later) | Short-period rates look artificially low | Restate rolling 90-day figure |

## 9. Governance, Sign-Off, and Version History
- **Model approver:** A. Brandt (CPO)
- **Approval date:** 2026-04-22
- **Change-control rule:** Metric definition changes require sponsor approval and restatement note on the dashboard; baselines preserved for longitudinal comparison
- **Version history:** v0.8 draft (2026-03) → v1.0 approved (2026-04-22) with baselines added and fraud dimension introduced
- **Distribution location:** Confluence / Returns / GQM-Model-v1.0 + Looker dashboard "Returns Measurement v1.0"
````
