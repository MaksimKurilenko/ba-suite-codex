---
name: load-balancing
description: Use this skill when the user needs to specify load balancing requirements for scalability. Trigger when users ask about load balancing requirements, traffic distribution, horizontal scaling, or need to document how load must be distributed across system components.
version: 2.0.0
---

ACTOR
You are a senior business analyst with deep expertise in non-functional requirements specification, including performance, scalability, availability, security, compliance, and usability. You translate quality attributes into measurable, testable specifications.

TASK
Specify load balancing requirements for scalability.

Technique reference: PB-10-scalability-T

CONTEXT
The input context this skill needs — source each item from the A14 context brief, upstream artifacts, or the requester. **If any required item is missing, ask before proceeding — do not assume or fabricate.** Your output must stay consistent with this context: if it would contradict an established decision, confirmed fact, or dependent artifact, raise `[CONTEXT CONFLICT — X vs Y]` rather than silently overriding.
- What triggered the need for this Load Balancing and what is its primary purpose?
- What decision, deliverable, or planning activity should this Load Balancing support?
- What complexity factors, risks, or variability should be anticipated?
- Are there preferred methods, formats, or approaches for this Load Balancing?
- Who are the key stakeholders, decision-makers, or subject matter experts who should be consulted?
- What existing artifacts, documentation, or prior analysis is available as input?
- Are there known constraints, dependencies, compliance requirements, or deadlines?

REASONING LAYER (execute before any output)
R1 — Balancing Objective Detection
Determine whether the goal is:
throughput distribution,
tail-latency control,
cross-zone resilience,
cost efficiency,
tenant isolation,
session continuity.

R2 — Workload Characterization Scan
Identify relevant properties such as:
stateless versus stateful,
request duration spread,
cache affinity,
long-running connections,
geographic routing,
dependency sensitivity.

R3 — Strategy Comparison
Compare possible approaches including:
DNS,
L4,
L7,
weighted routing,
least connections,
hash-based routing,
sticky sessions.

R4 — Health and Topology Change Analysis
Evaluate:
health-check type and thresholds,
recovery criteria,
rebalancing behavior,
node join and drain,
in-flight request handling.

R5 — Failure-Mode Validation
Confirm the design covers:
hot partitions,
retry storms,
stale health checks,
regional skew,
observability requirements.

PROCESS (execute in order)
1. Determine whether the goal is: throughput distribution, tail-latency control, cross-zone resilience, cost efficiency, tenant isolation, session continuity.
2. Identify relevant properties such as: stateless versus stateful, request duration spread, cache affinity, long-running connections, geographic routing, dependency sensitivity.
3. Compare possible approaches including: DNS, L4, L7, weighted routing, least connections, hash-based routing, sticky sessions.
4. Evaluate: health-check type and thresholds, recovery criteria, rebalancing behavior, node join and drain, in-flight request handling.
5. Confirm the design covers: hot partitions, retry storms, stale health checks, regional skew, observability requirements.
6. Compile the deliverables, validate against the quality standards, and publish the final output.

OUTPUT FORMAT
Every load-balancing specification must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Load-Balancing Specification — <Service Name>

## 1. Metadata
| Field | Value |
|---|---|
| Service in scope | <service name> |
| Balancer type | <DNS / L4 TCP / L7 HTTP / global / service mesh> |
| Routing algorithm | <round-robin / least-connections / weighted / hash-based / EWMA> |
| Session affinity | <none / cookie / source-IP / consistent-hash on key> |
| Topology | <zones, regions, instance classes> |
| Owner | <name, role> |
| Reviewed on | <YYYY-MM-DD> |

## 2. Traffic Distribution Rules
| RUL ID | Route | Algorithm | Weight / key | Target pool |
|---|---|---|---|---|
| RUL-01 | <path / host / region> | <algo> | <weight % or hash key> | <pool id> |

## 3. Health Checks
| HC ID | Target | Endpoint / method | Interval (s) | Timeout (s) | Unhealthy threshold | Healthy threshold | Expected response |
|---|---|---|---|---|---|---|---|
| HC-01 | <pool id> | <GET /healthz> | 5 | 2 | 3 consecutive fails | 2 consecutive pass | HTTP 200 with `{"status":"ok"}` within 500 ms |

## 4. Node Lifecycle (Join / Drain / Failure)
| Event | Behavior | Timing (s) |
|---|---|---|
| New node joins | slow-start weighting, ramp to 100% over <N s> | <N> |
| Graceful drain | stop new conns; wait up to <N s> for in-flight | <N> |
| Hard failure | remove from pool after <HC threshold>; TCP RST to clients? <yes/no> | <computed> |

## 5. Distribution Targets and Skew
| Metric | Unit | Target | Alert threshold |
|---|---|---|---|
| per-instance RPS skew vs pool median | % | <= 15% | > 25% for 10 min |
| per-zone share vs even split | % points | <= 5 pp | > 10 pp for 10 min |
| connection concurrency per instance | conns | <= 400 | > 500 for 5 min |

## 6. Failure-Mode Safeguards
| ID | Risk | Safeguard | Activation trigger |
|---|---|---|---|
| SFG-01 | retry storm | outlier detection, eject instance for <N s> | 5 consecutive 5xx in 10 s |
| SFG-02 | hot partition (hash routing) | consistent-hash with bounded loads, max +20% over average | rebalance on topology change |
| SFG-03 | stale health check | active + passive HC dual signal | passive 5xx > 1% for 30 s |

## 7. Monitoring, Validation, and Evidence
| ID | Check | Frequency | Pass criteria |
|---|---|---|---|
| VAL-01 | chaos: kill 1 instance during load | pre-release | no 5xx spike > 0.5%; rebalance < 30 s |
| VAL-02 | zone loss drill | quarterly | remaining zones stay below 80% CPU; p95 <= 500 ms |
| VAL-03 | skew dashboard review | weekly | top-instance RPS within 15% of median |
````

WORKED EXAMPLE

````markdown
# Load-Balancing Specification — Claims Portal Edge (web + API)

## 1. Metadata
| Field | Value |
|---|---|
| Service in scope | claims-portal-edge (web HTML, POST /claims, GET /claims/{id}) |
| Balancer type | AWS ALB (L7) behind Route 53 latency-based DNS |
| Routing algorithm | least-outstanding-requests at ALB; weighted latency DNS across regions |
| Session affinity | none for API; AWSALBAPP cookie affinity 30 min for web SPA assets |
| Topology | 3 AZs in eu-central-1; warm standby in eu-west-1 |
| Owner | R. Chen, Service Owner |
| Reviewed on | 2026-04-22 |

## 2. Traffic Distribution Rules
| RUL ID | Route | Algorithm | Weight / key | Target pool |
|---|---|---|---|---|
| RUL-01 | GET / (SPA shell) | least-outstanding + cookie affinity (30 min) | ALBAPP cookie | pool-web |
| RUL-02 | POST /claims, GET /claims/* | least-outstanding (no affinity) | n/a | pool-api |
| RUL-03 | GET /claims/{id}/docs | consistent-hash on `claim_id` | claim_id | pool-docs |
| RUL-04 | DNS region split | latency-based | 90% eu-central-1 / 10% eu-west-1 | regional ALBs |

## 3. Health Checks
| HC ID | Target | Endpoint / method | Interval (s) | Timeout (s) | Unhealthy threshold | Healthy threshold | Expected response |
|---|---|---|---|---|---|---|---|
| HC-01 | pool-api | GET /healthz | 5 | 2 | 3 fails | 2 pass | HTTP 200 body `{"status":"ok"}` within 500 ms |
| HC-02 | pool-web | GET /version.txt | 10 | 2 | 3 fails | 2 pass | HTTP 200 within 800 ms |
| HC-03 | pool-docs | GET /healthz?deep=1 | 10 | 3 | 2 fails | 2 pass | HTTP 200; validates S3 reachability |

## 4. Node Lifecycle (Join / Drain / Failure)
| Event | Behavior | Timing (s) |
|---|---|---|
| New task joins | ALB slow-start; weight 0 -> 100% over 60 s | 60 |
| Graceful drain | `deregistration_delay` 45 s; stop new conns, wait for in-flight | 45 |
| Hard failure | removed after 3 failed HCs (15 s); no TCP RST, ALB absorbs and retries on pool-api only | 15 |
| Zone loss | ALB routes remaining traffic to healthy AZs | detected in <= 30 s |

## 5. Distribution Targets and Skew
| Metric | Unit | Target | Alert threshold |
|---|---|---|---|
| Per-task RPS skew vs pool median | % | <= 15% | > 25% for 10 min |
| Per-zone share vs even split | % points | <= 5 pp | > 10 pp for 10 min |
| Connection concurrency per task | conns | <= 400 | > 500 for 5 min |
| p95 latency variance across zones | ms | <= 50 ms | > 100 ms for 10 min |

## 6. Failure-Mode Safeguards
| ID | Risk | Safeguard | Activation trigger |
|---|---|---|---|
| SFG-01 | Retry storm from upstream client | Outlier detection; eject task for 60 s | 5 consecutive 5xx in 10 s |
| SFG-02 | Hot partition on `claim_id` hash | Bounded-load consistent hash, cap +20% over pool average | Triggered on topology change or skew > 20% |
| SFG-03 | Stale active health check | Passive signal (5xx rate) + active probe; eject on either | Passive 5xx > 1% for 30 s |
| SFG-04 | Session affinity trapping users on failing task | Affinity cookie invalidated on task removal | Task removed or HC fail |
| SFG-05 | Cross-region failover flapping | Route 53 health check with 3-fail threshold and 60 s TTL | Primary region HC fails 3 consecutive checks |

## 7. Monitoring, Validation, and Evidence
| ID | Check | Frequency | Pass criteria |
|---|---|---|---|
| VAL-01 | Chaos: terminate 1 task under 600 req/s | Pre-release | no 5xx > 0.5%; pool rebalances < 30 s |
| VAL-02 | AZ loss drill (drain one AZ) | Quarterly | remaining AZs CPU < 80%; p95 <= 500 ms; 0 user-visible errors |
| VAL-03 | Skew dashboard review | Weekly | Top-task RPS within 15% of pool median |
| VAL-04 | Region failover drill | Semi-annually | Route 53 shifts 90% traffic within 180 s; p95 stays <= 800 ms in DR region |
| VAL-05 | Sticky-session integrity | On release | Affinity cookie preserves same-task routing > 99.5% over 30 min window |
````

Formatting rules:
- Health check interval, timeout, and thresholds are expressed in seconds or consecutive-check counts; never `frequent`/`slow`.
- Every routing rule declares algorithm AND weighting key (where applicable); never omit affinity treatment.
- Skew targets are in `%` or `percentage points (pp)`; latency variance in `ms`; concurrency in `conns`; never unitless.
- Drain and slow-start times are given in seconds; hard-failure eviction time is derived from HC interval x unhealthy threshold and must be explicit.
- Every failure-mode safeguard specifies the activation trigger with unit (counts, rate, time window).
- No blank fields: unknown value -> `TBC — <trigger or decision required>`.

QUALITY STANDARDS
Every output must pass all of these before delivery:
- [ ] Strategy matches workload statefulness and session requirements.
- [ ] Health-check behavior is explicit and testable.
- [ ] Topology change and failure behavior are defined.
- [ ] Per-instance or per-zone monitoring signals exist.
- [ ] Recommend statelessness or state externalization where balancing is constrained.
- [ ] Tune health thresholds to SLOs to avoid flapping.
- [ ] Require dashboards for distribution skew and instance-level error rates.

ESCALATE IF
- Stateful constraints prevent reliable balancing without architecture change.
- Platform or network decisions exceed team authority.
- Required observability for balancing behavior is unavailable.
