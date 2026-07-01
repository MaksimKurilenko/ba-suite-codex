# Availability SLA — Worked Example (reference only)

````markdown
# Availability SLA — Claims Portal Core API (Broker Tenant Tier)

## 1. Metadata
| Field | Value |
|---|---|
| Service / boundary in scope | Claims Portal Core API: POST /claims, GET /claims/{id}, POST /auth/token |
| Out of scope | Reporting API, BI dashboards, third-party scoring dependency (excluded when upstream) |
| Measurement period | Rolling 30 days |
| Counterparty | Broker Partners (Tier A contracts) |
| Contract anchor | MSA clause 7.2 — Service Credits; addendum B-117 |
| Owner | R. Chen, Service Owner |
| Reviewed on | 2026-04-22 |

## 2. Availability SLAs
| SLA ID | Scope | Target uptime (%) | Downtime budget / period (min) | Credit / remedy |
|---|---|---|---|---|
| SLA-01 | Core API (contractual) | 99.9% | 43.2 min / 30 days | 5% monthly fee credit per 0.1% below target, max 25% |
| SLA-02 | Authentication endpoint | 99.95% | 21.6 min / 30 days | 10% monthly fee credit if < 99.90%, max 30% |

## 3. Availability SLOs (internal)
| SLO ID | Scope | Target uptime (%) | Measurement window | Source of truth |
|---|---|---|---|---|
| SLO-01 | Core API (internal) | 99.95% | rolling 30 days | Datadog SLO `slo-claims-core-v3` |
| SLO-02 | Authentication endpoint (internal) | 99.97% | rolling 30 days | Datadog SLO `slo-auth-v2` |
| SLO-03 | End-to-end journey (login + submit) | 99.90% | rolling 30 days | Synthetic probe `syn-core-journey` |

## 4. Measurement Semantics
| Field | Value |
|---|---|
| Numerator | good_minutes (minutes where all "down" conditions are false) |
| Denominator | total eligible minutes in measurement window (excludes section 5 exclusions) |
| "Down" definition | HTTP 5xx rate > 1% over 60 s OR p95 latency > 3000 ms over 120 s (per endpoint) |
| Partial impairment | Full "down" if >= 25% of requests affected; otherwise weighted (% affected x minute) |
| Aggregation method | Per-minute rollup; a minute is "down" if any check in that minute meets the down condition |
| Geographic split | Measured per region (eu-central-1, eu-west-1); reported as min across regions |
| Active check (synthetic) | `syn-core-journey` every 60 s from 3 regions (DE, IE, US-East) |
| Passive check (user traffic) | API gateway logs, authenticated traffic only, excludes 4xx and bot UA list |

## 5. Exclusions and Waivers
| EXC ID | Excluded condition | Rationale | Cap / period (min) | Approval |
|---|---|---|---|---|
| EXC-01 | Planned maintenance, announced >= 7 days prior, Sun 02:00-04:00 CET | Contractual carve-out | 120 min / 30 days | Change Advisory Board |
| EXC-02 | Upstream IdP outage (external identity provider) | Documented dependency | uncapped (tracked separately) | Service Owner |
| EXC-03 | AWS regional outage (confirmed on AWS status page) | Force majeure | uncapped | General Counsel |
| EXC-04 | Customer-side network failure (confirmed via dual-region probe) | Out-of-scope | uncapped | Service Owner |
| EXC-05 | DDoS mitigation in progress (WAF ruleset active) | Protective throttling | 60 min / 30 days | Security + Service Owner |

## 6. Error Budget and Breach Policy
| Field | Value |
|---|---|
| Error budget / 30 days (min) | 21.6 min (SLO-01 99.95%) |
| Fast-burn alert | 2% of budget burned over 60 min window |
| Slow-burn alert | 10% of budget burned over 6 h window |
| 50% burn action | Freeze risky deploys; require Service Owner approval; elevate monitoring |
| 100% burn action | Release freeze for 7 days; require MTTR < 30 min for 7 consecutive days before unfreeze |
| Breach notification | Email + Slack to broker within 4 h of confirmed SLA breach; formal report within 5 business days |
| Credits / remedy trigger | Monthly SLA report shows uptime < 99.9%; credits auto-applied on next invoice |

## 7. Monitoring and Evidence
| ID | Check | Frequency | Alert threshold | Owner |
|---|---|---|---|---|
| CHK-01 | Synthetic journey probe (login + submit) | every 60 s from 3 regions | 2 consecutive fails | SRE on-call |
| CHK-02 | Passive 5xx rate monitor | continuous | > 1% for 60 s | SRE on-call |
| CHK-03 | p95 latency monitor | continuous | > 3000 ms for 120 s | SRE on-call |
| CHK-04 | Monthly SLA report generation | 1 / month on day 1 | delta vs target; credit calculation | Service Owner |
| CHK-05 | Quarterly SLA review with broker | 1 / quarter | material trends | Account Manager |
````
