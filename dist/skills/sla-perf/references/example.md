# Performance SLA — Worked Example (reference only)

````markdown
# Performance SLA — Claims Portal Core API

## 1. Metadata
| Field | Value |
|---|---|
| Service / journey in scope | Claims Portal Core API: POST /claims, GET /claims/{id}, POST /auth/token |
| Measurement point | API Gateway (origin side), excluding public-internet RTT |
| Measurement period | rolling 30 days |
| Success population | HTTP 2xx, authenticated users, EU regions, non-synthetic |
| Source of truth | Datadog APM `claims-core`; dashboard id `dash-slo-perf-v4` |
| Owner | R. Chen, Service Owner |
| Reviewed on | 2026-04-22 |

## 2. Latency SLOs (Percentile Targets)
| SLO ID | Scope / endpoint | p50 (ms) | p95 (ms) | p99 (ms) | Target compliance (%) | Window |
|---|---|---|---|---|---|---|
| SLO-01 | POST /claims | 150 | 500 | 900 | 99% of eligible requests within p95 target | rolling 30 days |
| SLO-02 | GET /claims/{id} | 60 | 200 | 400 | 99.5% within p95 | rolling 30 days |
| SLO-03 | POST /auth/token | 80 | 250 | 500 | 99.5% within p95 | rolling 30 days |
| SLO-04 | GET /claims/{id}/docs | 100 | 350 | 700 | 99% within p95 | rolling 30 days |

## 3. Throughput and Capacity SLOs
| SLO ID | Scope | Sustained throughput (req/s) | Burst ceiling (req/s over 60 s) | Error budget while meeting target |
|---|---|---|---|---|
| SLO-05 | Core API aggregate | 600 | 1,000 | <= 0.10% 5xx |
| SLO-06 | POST /claims | 180 | 300 | <= 0.10% 5xx |
| SLO-07 | Document download | 120 | 260 | <= 0.20% 5xx |

## 4. Stage Latency Budget (p95 for POST /claims)
| Stage | p95 budget (ms) | Owner | Notes |
|---|---|---|---|
| Client send (to ALB) | 20 | Client team | EU network p95 |
| Gateway (ALB + WAF) | 15 | Platform | |
| App processing | 200 | Service | Includes rule engine + serialization |
| DB (Aurora, reads+writes) | 120 | DBA | Composite index REC-01 assumed live |
| Downstream calls (IdP + scoring) | 100 | Service + partner | 60 s token cache applied |
| Buffer (jitter + GC) | 45 | Service | |
| End-to-end budget | 500 | Service Owner | Sums to 500 ms p95 |

## 5. Conditional and Degraded-Mode Targets
| COND ID | Condition | Target adjustment | Duration cap (min) |
|---|---|---|---|
| COND-01 | Peak window Mon 08:00-10:00 CET | p95 500 -> 600 ms; p99 900 -> 1100 ms | 120 min / day |
| COND-02 | Scoring service degraded (partner-confirmed) | p95 500 -> 800 ms; fallback score applied | 30 min / incident; max 120 min / month |
| COND-03 | Cold cache window after deploy | p95 500 -> 650 ms | 5 min / deploy |
| COND-04 | Cross-region DR active | p95 500 -> 800 ms | incident duration; notified |

## 6. Exclusions and Waivers
| EXC ID | Excluded condition | Rationale | Evidence required | Cap / period |
|---|---|---|---|---|
| EXC-01 | Cold cache after deploy | Warm-up is expected | Deploy timestamp + warm-up window | 5 min / deploy |
| EXC-02 | Rate-limited clients (429) | Not part of success population | WAF/ratelimit log | Uncapped |
| EXC-03 | Client-network failures | Not server-side | Dual-region probe disagreement | Uncapped (tracked separately) |
| EXC-04 | Scheduled maintenance (announced >= 7 days) | Contractual | Change record | 120 min / 30 days |

## 7. Monitoring, Alerts, and Error Budget
| ID | Check / alert | Threshold | Window | Action |
|---|---|---|---|---|
| ALT-01 | Fast-burn latency alert (SLO-01) | 2% of monthly error budget burned | 60 min | Page SRE on-call |
| ALT-02 | Slow-burn latency alert (SLO-01) | 10% of monthly error budget burned | 6 h | Slack #claims-sre + ticket |
| ALT-03 | Throughput saturation alert (SLO-05) | >= 900 req/s sustained | 5 min | Warn SRE; verify auto-scaling |
| ALT-04 | p99 tail alert | p99 > 1200 ms | 10 min | Investigate tail (GC, retries) |
| CHK-01 | Synthetic journey probe (login + submit) | probe p95 <= 700 ms | continuous | Early drift signal |
| CHK-02 | Monthly SLA report | actual vs target per SLO | 1 / month | Service Owner sign-off |
| CHK-03 | Quarterly error-budget review | burn trend, release velocity | 1 / quarter | Platform leadership |
````
