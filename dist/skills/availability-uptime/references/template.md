# Availability and Uptime Specification — Output Template (customize per project)

Every availability and uptime specification must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Availability and Uptime Specification — <Service / Capability Name>

## 1. Metadata
| Field | Value |
|---|---|
| Service in scope | <service name> |
| Business criticality | <tier 1 / tier 2 / tier 3> |
| Measurement period | <rolling 30 days / calendar month / quarter> |
| Source of truth (numerator/denominator) | <monitoring tool + query id> |
| Owner (availability target) | <name, role> |
| Reviewed on | <YYYY-MM-DD> |

## 2. Uptime Targets (SLO)
| SLO ID | Scope | Target uptime (%) | Max allowed downtime / 30 days (min) | Measurement window | Counts as down when |
|---|---|---|---|---|---|
| SLO-01 | <e.g., core transaction API> | 99.95% | 21.6 min | rolling 30 days | <condition on HTTP 5xx rate and p95 latency> |

## 3. Reliability SLIs
| SLI ID | Indicator | Unit | Target | Threshold (bad event) | Source |
|---|---|---|---|---|---|
| SLI-01 | request success rate | % of 2xx/3xx over eligible requests | >= 99.95% | HTTP 5xx or timeout > 5s | <telemetry pipeline> |
| SLI-02 | timeout rate | % of eligible requests | <= 0.05% | upstream timeout > 5s | <telemetry pipeline> |

## 4. Excluded Conditions and Maintenance Windows
| EXC ID | Excluded condition | Rationale | Approval | Monthly cap (min) |
|---|---|---|---|---|
| EXC-01 | Planned maintenance, announced >= 7 days in advance | Contractual carve-out | <approver> | 60 min |

## 5. Error Budget and Breach Policy
| Field | Value |
|---|---|
| Error budget / 30 days (min) | <minutes> |
| Budget burn alert (fast) | <% burn over <time window>> |
| Budget burn alert (slow) | <% burn over <time window>> |
| Action on 50% burn | <freeze risky deploys, raise to owner> |
| Action on 100% burn | <release freeze until MTTR < target for N days> |
| Breach escalation path | <on-call -> service owner -> <exec forum>> |

## 6. Safeguards and Degraded-Mode Behavior
| ID | Safeguard | Applies to | Activation trigger | Expected user impact |
|---|---|---|---|---|
| SFG-01 | read-only mode on primary DB outage | <capability> | primary DB write errors > 1% for 60 s | writes disabled, reads continue at p95 < 800 ms |

## 7. Monitoring, Synthetic Checks, and Evidence
| ID | Check | Frequency | Alert threshold | Owner |
|---|---|---|---|---|
| CHK-01 | synthetic login + core transaction probe | every 60 s | 2 consecutive failures | <SRE team> |
````
