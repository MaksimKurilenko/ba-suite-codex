# Availability SLA — Output Template (customize per project)

Every availability SLA must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Availability SLA — <Service Name>

## 1. Metadata
| Field | Value |
|---|---|
| Service / boundary in scope | <service + included endpoints / journeys> |
| Out of scope | <excluded endpoints / dependencies> |
| Measurement period | <rolling 30 days / calendar month> |
| Counterparty | <customer / tenant / internal consumer> |
| Contract anchor | <MSA clause / internal SLO doc> |
| Owner | <name, role> |
| Reviewed on | <YYYY-MM-DD> |

## 2. Availability SLAs
| SLA ID | Scope | Target uptime (%) | Downtime budget / period (min) | Credit / remedy |
|---|---|---|---|---|
| SLA-01 | <service tier> | 99.9% | 43.2 min / 30 days | <5% monthly credit per 0.1% below target> |

## 3. Availability SLOs (internal)
| SLO ID | Scope | Target uptime (%) | Measurement window | Source of truth |
|---|---|---|---|---|
| SLO-01 | <internal target, stricter than SLA> | 99.95% | rolling 30 days | <monitoring tool + query> |

## 4. Measurement Semantics
| Field | Value |
|---|---|
| Numerator | <good_minutes> |
| Denominator | <total_eligible_minutes> |
| "Down" definition | <e.g., error rate > 1% for 60 s OR p95 latency > 3000 ms for 120 s> |
| Partial impairment | <how counted — full / weighted / excluded> |
| Aggregation method | <per-minute rollup summed> |
| Geographic split | <e.g., measured per region, reported as min of regions> |
| Active check (synthetic) | <probe frequency + endpoints> |
| Passive check (user traffic) | <log source + inclusion rule> |

## 5. Exclusions and Waivers
| EXC ID | Excluded condition | Rationale | Cap / period (min) | Approval |
|---|---|---|---|---|
| EXC-01 | Planned maintenance announced >= 7 days | Contractual | 120 min / 30 days | Change Board |
| EXC-02 | Force majeure (public cloud regional outage) | Out of reach | uncapped | General Counsel |

## 6. Error Budget and Breach Policy
| Field | Value |
|---|---|
| Error budget / period (min) | <minutes> |
| Fast-burn alert | <% of budget over <window>> |
| Slow-burn alert | <% of budget over <window>> |
| 50% burn action | <freeze non-essential deploys> |
| 100% burn action | <release freeze until MTTR < <target>> |
| Breach notification | <who, how, within N hours> |
| Credits / remedy trigger | <rule> |

## 7. Monitoring and Evidence
| ID | Check | Frequency | Alert threshold | Owner |
|---|---|---|---|---|
| CHK-01 | Synthetic journey probe | every 60 s | 2 consecutive fails | SRE |
| CHK-02 | Passive 5xx rate monitor | continuous | > 1% for 60 s | SRE |
| CHK-03 | Monthly SLA report generation | 1 / month | delta vs target | Service Owner |
````
