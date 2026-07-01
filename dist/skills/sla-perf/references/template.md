# Performance SLA — Output Template (customize per project)

Every performance SLA must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Performance SLA — <Service / Journey Name>

## 1. Metadata
| Field | Value |
|---|---|
| Service / journey in scope | <journey / endpoint / stage> |
| Measurement point | <client / gateway / origin / stage boundary> |
| Measurement period | <rolling 30 days / calendar month> |
| Success population | <e.g., 2xx, EU region, authenticated users> |
| Source of truth | <APM/tool + query id> |
| Owner | <name, role> |
| Reviewed on | <YYYY-MM-DD> |

## 2. Latency SLOs (Percentile Targets)
| SLO ID | Scope / endpoint | p50 (ms) | p95 (ms) | p99 (ms) | Target compliance (%) | Window |
|---|---|---|---|---|---|---|
| SLO-01 | POST /claims | 150 | 500 | 900 | 99% of eligible requests meet p95 | rolling 30 days |

## 3. Throughput and Capacity SLOs
| SLO ID | Scope | Sustained throughput (req/s) | Burst ceiling (req/s over 60 s) | Error budget while meeting target |
|---|---|---|---|---|
| SLO-02 | Core API | 600 | 1,000 | <= 0.1% 5xx |

## 4. Stage Latency Budget
| Stage | p95 budget (ms) | Owner | Notes |
|---|---|---|---|
| Client send | 20 | client team | Network p95 EU |
| Gateway (ALB + WAF) | 15 | platform | |
| App processing | 200 | service | |
| DB | 120 | DBA | |
| Downstream calls | 100 | service + partner | |
| Buffer | 45 | service | |
| End-to-end | 500 | service owner | |

## 5. Conditional and Degraded-Mode Targets
| COND ID | Condition | Target adjustment | Duration cap (min) |
|---|---|---|---|
| COND-01 | Peak (Mon 08:00-10:00 CET) | p95 budget 500 -> 600 ms | 120 min / day |
| COND-02 | Downstream scoring degraded | p95 budget 500 -> 800 ms; fallback path active | 30 min / incident |

## 6. Exclusions and Waivers
| EXC ID | Excluded condition | Rationale | Evidence required | Cap / period |
|---|---|---|---|---|
| EXC-01 | Cold cache after deploy | warm-up | deploy timestamp window first 5 min | 5 min / deploy |

## 7. Monitoring, Alerts, and Error Budget
| ID | Check / alert | Threshold | Window | Action |
|---|---|---|---|---|
| ALT-01 | Fast burn on latency SLO | 2% of monthly error budget | 60 min | page SRE |
| ALT-02 | Slow burn on latency SLO | 10% of monthly error budget | 6 h | Slack + ticket |
| CHK-01 | Synthetic journey probe | probe p95 <= <N ms> | continuous | early drift signal |
````
