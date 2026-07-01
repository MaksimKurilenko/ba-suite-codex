# Failover Model — Output Template (customize per project)

Every failover model must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Failover Model — <Service / Platform Name>

## 1. Metadata
| Field | Value |
|---|---|
| Service in scope | <service or platform> |
| Failover pattern | <active-active / active-passive / warm-standby / cold-DR> |
| Linked RTO / RPO | <RTO min / RPO min> |
| Replication mode | <synchronous / async lag <= N s> |
| Owner | <name, role> |
| Reviewed on | <YYYY-MM-DD> |

## 2. Failure Scenario Tiers
| TIER ID | Scenario | Detection signal | Blast radius | Target RTO (min) | Target RPO (min) | Automation level |
|---|---|---|---|---|---|---|
| TIER-01 | Instance loss | LB HC 3 fails x 5 s | one task | 0.25 (15 s) | 0 | fully automatic |
| TIER-02 | Zone loss | ALB target-group fail > 30 s | one AZ | 2 | 0 | automatic |
| TIER-03 | Region loss | Multi-AZ HC fail > 5 min | entire region | 30 | 1 | IC-approved |

## 3. State Machine (per scenario)
| STATE ID | State | Entry trigger (threshold + unit) | Exit trigger | Expected duration (min) | User impact |
|---|---|---|---|---|---|
| ST-01 | Healthy | nominal | any degraded signal | n/a | none |
| ST-02 | Detected | <HC threshold> | decision to isolate | <= 1 | transient 5xx spike < 0.5% |
| ST-03 | Isolated | decision + quorum approval | traffic shift complete | <= 3 | reads may degrade |
| ST-04 | Shifted | DNS / LB update applied | stable p95 recovered | <= 10 | writes resume; sessions may re-auth |
| ST-05 | Stabilized | p95 <= SLO for 10 min | fail-back decision | variable | normal |
| ST-06 | Failed back | primary re-validated | back to healthy | <= 30 | brief read-only window |

## 4. Automation vs Manual Control
| STEP ID | Step | Mode | Decision owner | Quorum / approval rule | Safeguard against split-brain / dup |
|---|---|---|---|---|---|
| STP-01 | Mark primary DB unhealthy | automatic | n/a | 2/3 HC votes | fence token on failover |
| STP-02 | Promote replica | manual | Incident Commander | IC + DBA on-call | only one writer via STONITH |

## 5. User-Facing Behavior During Cutover
| Phase | Writes | Reads | Queued work | Session state | User message |
|---|---|---|---|---|---|
| Detected | allowed (some 5xx) | served | continues | intact | <message copy> |
| Shifted | blocked (HTTP 503 `retry after 5s`) | served from replica | paused | may re-auth | "Temporary maintenance — retry in a few seconds" |
| Stabilized | allowed | served | replay | fresh | banner dismissed |

## 6. Data Consistency and Replay Safeguards
| ID | Risk | Safeguard | Verification |
|---|---|---|---|
| DCR-01 | Split-brain on promote | fence token + STONITH; single-writer lock | integration test + drill evidence |
| DCR-02 | Duplicate processing from queue replay | idempotency keys, 24 h dedupe window | audit count on drill |
| DCR-03 | Session loss | 15 min RPO accepted; re-auth flow; localStorage draft preserved | UX walkthrough |

## 7. Validation, Drills, and Alerts
| ID | Drill / alert | Cadence | Pass criteria | Evidence retained (months) |
|---|---|---|---|---|
| DRL-01 | AZ loss drill | quarterly | remaining AZs < 80% CPU; 5xx < 0.5%; RTO met | 12 |
| DRL-02 | Region failover full drill | semi-annual | RTO met; zero data inconsistency | 24 |
| ALT-01 | Primary DB fencing event | on detection | IC paged within 60 s | 12 |
````
