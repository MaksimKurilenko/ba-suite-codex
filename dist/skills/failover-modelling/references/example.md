# Failover Model — Worked Example (reference only)

````markdown
# Failover Model — Claims Portal Platform

## 1. Metadata
| Field | Value |
|---|---|
| Service in scope | Claims Portal (API, web SPA, Aurora, S3 docs, SQS, Redis) |
| Failover pattern | Active-active across AZs; warm-standby cross-region (eu-central-1 -> eu-west-1) |
| Linked RTO / RPO | RTO 30 min, RPO 1 min (Tier 1) |
| Replication mode | Aurora synchronous intra-region; async cross-region p95 lag <= 30 s |
| Owner | R. Chen, Platform Lead |
| Reviewed on | 2026-04-22 |

## 2. Failure Scenario Tiers
| TIER ID | Scenario | Detection signal | Blast radius | Target RTO (min) | Target RPO (min) | Automation level |
|---|---|---|---|---|---|---|
| TIER-01 | Single task loss | ALB HC 3 fails x 5 s (15 s) | 1/24 of pool | 0.25 | 0 | fully automatic |
| TIER-02 | Single AZ loss | target-group fail > 30 s OR AWS HC red | 1/3 of traffic | 2 | 0 | automatic (ALB) |
| TIER-03 | Primary Aurora failure (intra-region) | writer HC 2 fails x 15 s | all writes | 2 | 0 | automatic promote of replica in another AZ |
| TIER-04 | Region loss (eu-central-1) | Multi-AZ HC fail > 5 min + AWS status red | 100% region traffic | 30 | 1 | IC-approved manual |
| TIER-05 | Network partition (split) | quorum loss at Aurora; Route 53 HC mixed | variable | 5 | 0 | automatic fence + IC confirm |
| TIER-06 | Dependency timeout (IdP) | 5xx > 5% over 30 s | authentication | 0.5 | n/a | automatic circuit breaker |

## 3. State Machine (per TIER-04 region loss)
| STATE ID | State | Entry trigger (threshold + unit) | Exit trigger | Expected duration (min) | User impact |
|---|---|---|---|---|---|
| ST-01 | Healthy | nominal | any degraded signal | n/a | none |
| ST-02 | Detected | Multi-AZ HC fails > 5 min | IC decision | <= 2 | 5xx rate 2-5% briefly |
| ST-03 | Isolated (primary region) | IC + head of platform approve | Route 53 weighted shift initiated | <= 3 | writes blocked ~90 s |
| ST-04 | Traffic shifted to eu-west-1 | Route 53 TTL 60 s expired; 90% traffic landed | p95 < 800 ms in DR for 10 min | <= 10 | sessions re-auth; banner shown |
| ST-05 | Stabilized in DR | p95 <= 800 ms for 10 min; 5xx < 0.1% | primary region re-validated | variable | normal but from DR region |
| ST-06 | Failed back to primary | primary green for 60 min; data reconciliation passed | return to ST-01 | <= 30 | brief read-only window 2 min |

## 4. Automation vs Manual Control
| STEP ID | Step | Mode | Decision owner | Quorum / approval rule | Safeguard against split-brain / dup |
|---|---|---|---|---|---|
| STP-01 | ALB evicts unhealthy task | automatic | n/a | 3 HC fails | none needed (stateless) |
| STP-02 | Aurora intra-region failover | automatic | n/a | RDS HC + quorum | only one writer via cluster endpoint |
| STP-03 | Cross-region Aurora promote | manual | Incident Commander | IC + DBA on-call | fence token; old primary demoted to read-only before promote |
| STP-04 | Route 53 weighted shift 90% to DR | manual trigger, automated execution | IC | IC approval | 60 s TTL; monitored rollback available |
| STP-05 | SQS replay from DLQ | manual | Platform lead | confirm replica lag 0 | idempotency-key dedupe 24 h |
| STP-06 | Circuit breaker on IdP | automatic | n/a | 5xx > 5% for 30 s | cached token up to 15 min; re-auth deferred |

## 5. User-Facing Behavior During Cutover (TIER-04)
| Phase | Writes | Reads | Queued work | Session state | User message |
|---|---|---|---|---|---|
| Detected (ST-02) | allowed (5xx rate rising) | served | continues | intact | none yet |
| Isolated (ST-03) | blocked, HTTP 503 `Retry-After: 5` | served from replica (read-only) | paused | intact | banner: "Service temporarily in read-only mode" |
| Shifted (ST-04) | allowed after 60-90 s | served from DR region | resumed; DLQ replay | 15-min re-auth possible | banner: "Switched to backup region — you may be asked to sign in again" |
| Stabilized (ST-05) | normal | normal | normal | normal | banner cleared |
| Failed back (ST-06) | 2 min read-only | served | replayed once | intact | banner: "Routine maintenance — saved drafts preserved" |

## 6. Data Consistency and Replay Safeguards
| ID | Risk | Safeguard | Verification |
|---|---|---|---|
| DCR-01 | Split-brain on Aurora cross-region promote | Fence token; old primary set read-only before promote; Route 53 HC confirms traffic drained | Drill 2026-02-18 evidence; integration test `it-fence-promote` |
| DCR-02 | Duplicate processing from SQS DLQ replay | Idempotency key on POST /claims; 24 h dedupe window; claim_id uniqueness enforced DB-side | Audit count diff on drill; 0 duplicates observed |
| DCR-03 | Session loss during cutover | 15 min session RPO accepted; re-auth flow with pre-filled email; localStorage drafts restored | UX walkthrough + drill evidence |
| DCR-04 | Async enrichment order inversion | Per-claim sequence number; consumer discards out-of-order events | Integration test `it-seq-order` |
| DCR-05 | S3 cross-region replication lag | CRR metric p99 <= 15 min; user message on uploads within lag window | Dashboard + monthly review |

## 7. Validation, Drills, and Alerts
| ID | Drill / alert | Cadence | Pass criteria | Evidence retained (months) |
|---|---|---|---|---|
| DRL-01 | AZ drain drill | quarterly | remaining AZs CPU < 80%; 5xx < 0.5%; p95 <= 500 ms; RTO 2 min met | 12 |
| DRL-02 | Region failover full drill | semi-annual (Feb, Aug) | RTO 30 min met; 0 duplicates on 10k sample; all safeguards green | 24 |
| DRL-03 | SQS DLQ replay drill | quarterly | DLQ drained < 15 min; 0 duplicates | 12 |
| DRL-04 | IdP circuit-breaker drill | quarterly | breaker opens < 30 s; cached token serves 15 min | 12 |
| ALT-01 | Aurora failover event | on detection | IC paged within 60 s | 12 |
| ALT-02 | Cross-region replica lag breach | lag > 60 s p99 for 10 min | page DBA; re-evaluate RPO compliance | 12 |
````
