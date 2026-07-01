# Availability and Uptime Specification — Worked Example (reference only)

````markdown
# Availability and Uptime Specification — Claims Portal Core API

## 1. Metadata
| Field | Value |
|---|---|
| Service in scope | Claims Portal Core API (claims submission, claim status) |
| Business criticality | Tier 1 |
| Measurement period | rolling 30 days |
| Source of truth (numerator/denominator) | Datadog SLO id `slo-claims-core-v3` |
| Owner (availability target) | R. Chen, Service Owner |
| Reviewed on | 2026-04-22 |

## 2. Uptime Targets (SLO)
| SLO ID | Scope | Target uptime (%) | Max allowed downtime / 30 days (min) | Measurement window | Counts as down when |
|---|---|---|---|---|---|
| SLO-01 | Core API (POST /claims, GET /claims/{id}) | 99.95% | 21.6 min | rolling 30 days | HTTP 5xx rate > 1% over 60 s OR p95 latency > 3000 ms over 120 s |
| SLO-02 | Authentication endpoint | 99.97% | 13.0 min | rolling 30 days | HTTP 5xx rate > 0.5% over 60 s |

## 3. Reliability SLIs
| SLI ID | Indicator | Unit | Target | Threshold (bad event) | Source |
|---|---|---|---|---|---|
| SLI-01 | request success rate | % eligible 2xx/3xx | >= 99.95% | HTTP 5xx or timeout > 5000 ms | API gateway access logs |
| SLI-02 | timeout rate | % eligible requests | <= 0.05% | upstream timeout > 5000 ms | API gateway access logs |
| SLI-03 | duplicate submission rate | % submissions | <= 0.10% | same `idempotency-key` producing 2+ `claim_id` | claims DB audit table |
| SLI-04 | message age (async queue) | seconds | p99 <= 30 s | enqueue-to-consume > 30 s | broker metrics |

## 4. Excluded Conditions and Maintenance Windows
| EXC ID | Excluded condition | Rationale | Approval | Monthly cap (min) |
|---|---|---|---|---|
| EXC-01 | Planned maintenance, announced >= 7 days in advance, Sun 02:00-04:00 CET | Contractual carve-out with brokers | Change Advisory Board | 120 min |
| EXC-02 | Upstream IdP outage (external) | Documented dependency, handled by fallback | Service Owner | 0 min (tracked separately) |

## 5. Error Budget and Breach Policy
| Field | Value |
|---|---|
| Error budget / 30 days (min) | 21.6 min |
| Budget burn alert (fast) | 2% burn over 60 min window |
| Budget burn alert (slow) | 10% burn over 6 h window |
| Action on 50% burn | Freeze risky deploys; require service owner approval |
| Action on 100% burn | Release freeze for 7 days; MTTR < 30 min proven before unfreeze |
| Breach escalation path | On-call SRE -> R. Chen (service owner) -> Head of Platform |

## 6. Safeguards and Degraded-Mode Behavior
| ID | Safeguard | Applies to | Activation trigger | Expected user impact |
|---|---|---|---|---|
| SFG-01 | Read-only mode on primary DB failover | Core API writes | primary DB write errors > 1% for 60 s | Writes disabled up to 90 s; reads continue at p95 < 800 ms |
| SFG-02 | Idempotent POST /claims with 24 h dedupe window | Submission endpoint | always on | Retries safe; duplicate rate <= 0.10% |
| SFG-03 | Circuit breaker on IdP calls | Authentication | IdP 5xx > 5% over 30 s | Cached token accepted up to 15 min; new logins queued 60 s |

## 7. Monitoring, Synthetic Checks, and Evidence
| ID | Check | Frequency | Alert threshold | Owner |
|---|---|---|---|---|
| CHK-01 | Synthetic login + submit-claim probe from 3 regions | every 60 s | 2 consecutive failures | SRE team |
| CHK-02 | Queue age probe (async processor) | every 30 s | age > 30 s for 2 min | Platform team |
| CHK-03 | Monthly restore-from-backup drill | 1 / month | restore > 60 min | R. Chen |
````
