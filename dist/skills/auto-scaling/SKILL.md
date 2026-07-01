---
name: auto-scaling
description: Use this skill when the user needs to define auto-scaling policies as NFRs. Trigger when users ask about auto-scaling requirements, dynamic scaling policies, elastic infrastructure, or need to specify how a system should automatically adjust capacity in response to demand.
version: 2.0.0
---

ACTOR
You are a senior business analyst with deep expertise in non-functional requirements specification, including performance, scalability, availability, security, compliance, and usability. You translate quality attributes into measurable, testable specifications.

TASK
Define auto-scaling policies as NFRs.

Technique reference: PB-10-scalability-T

CONTEXT
The input context this skill needs — source each item from the A14 context brief, upstream artifacts, or the requester. **If any required item is missing, ask before proceeding — do not assume or fabricate.** Your output must stay consistent with this context: if it would contradict an established decision, confirmed fact, or dependent artifact, raise `[CONTEXT CONFLICT — X vs Y]` rather than silently overriding.
- What triggered the need for this Auto Scaling and what is its primary purpose?
- What decision, deliverable, or planning activity should this Auto Scaling support?
- What complexity factors, risks, or variability should be anticipated?
- What constraints, policies, standards, or compliance requirements apply?
- Who are the key stakeholders, decision-makers, or subject matter experts who should be consulted?
- What existing artifacts, documentation, or prior analysis is available as input?

REASONING LAYER (execute before any output)
R1 — Elasticity Objective Detection
Determine what must remain stable during scaling:
latency,
error rate,
queue age,
job completion time,
tenant isolation,
cost ceiling.

R2 — Signal Quality Scan
Identify scaling signals that are:
causally close to user pain,
measurable,
smoothed appropriately,
resilient to telemetry lag and startup noise.

R3 — Policy Mechanics Evaluation
Define:
thresholds,
windows,
step sizes,
cooldowns,
stabilization windows,
min/max counts,
scheduled overrides,
quota interaction.

R4 — Dependency-Aware Safeguard Scan
Check downstream constraints such as:
DB connections,
cache warm-up,
broker pressure,
rate limits,
third-party ceilings.

R5 — Validation and Governance Check
Confirm the policy includes:
scale-up and scale-down tests,
false-positive handling,
manual override,
monitoring and audit evidence.

PROCESS (execute in order)
1. Determine what must remain stable during scaling: latency, error rate, queue age, job completion time, tenant isolation, cost ceiling.
2. Identify scaling signals that are: causally close to user pain, measurable, smoothed appropriately, resilient to telemetry lag and startup noise.
3. Define: thresholds, windows, step sizes, cooldowns, stabilization windows, min/max counts, scheduled overrides, quota interaction.
4. Check downstream constraints such as: DB connections, cache warm-up, broker pressure, rate limits, third-party ceilings.
5. Confirm the policy includes: scale-up and scale-down tests, false-positive handling, manual override, monitoring and audit evidence.
6. Compile the deliverables, validate against the quality standards, and publish the final output.

OUTPUT FORMAT
Every auto-scaling specification must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Auto-Scaling Policy — <Service / Workload Name>

## 1. Metadata
| Field | Value |
|---|---|
| Workload in scope | <service / consumer group / worker pool> |
| Platform | <e.g., AWS ECS / Kubernetes HPA / Lambda provisioned concurrency> |
| Policy type | <target-tracking / step / scheduled / predictive> |
| Stability objective | <latency / error rate / queue age / completion time> |
| Owner | <name, role> |
| Reviewed on | <YYYY-MM-DD> |

## 2. Scaling Signals (SLIs)
| Signal ID | Metric | Unit | Source | Aggregation window (s) | Notes |
|---|---|---|---|---|---|
| SIG-01 | CPU utilization | % | <metrics source> | 60 | smoothed 3-sample moving average |
| SIG-02 | request latency p95 | ms | <APM> | 60 | warm-paths only |
| SIG-03 | queue age | s | <broker metric> | 30 | head-of-line age |

## 3. Scaling Policy Rules
| Rule ID | Direction | Signal(s) | Threshold | Evaluation period (s) | Step size | Cooldown (s) | Stabilization window (s) |
|---|---|---|---|---|---|---|---|
| SCL-01 | scale out | SIG-01 | >= 65% | 120 | +2 instances | 180 | 180 |
| SCL-02 | scale in | SIG-01 AND SIG-02 | CPU <= 35% AND p95 <= 400 ms | 600 | -1 instance | 300 | 600 |

## 4. Capacity Limits and Scheduled Overrides
| Field | Value |
|---|---|
| Min instances | <N> |
| Max instances | <N> |
| Max step out / event (instances) | <N> |
| Max step in / event (instances) | <N> |
| Scheduled override (pre-peak warm-up) | <e.g., min=N from Mon-Fri 08:00-09:00 CET> |
| Instance warm-up time (s) | <seconds before counted as ready> |

## 5. Downstream Dependency Guardrails
| DEP ID | Dependency | Ceiling | Unit | Effect on policy |
|---|---|---|---|---|
| DEP-01 | primary DB connections | 400 | conns | max instances <= 50 (8 conns/instance) |
| DEP-02 | partner API rate limit | 120 | req/s | scale-out throttled above 40 instances |

## 6. Validation Scenarios
| Test ID | Scenario | Injected load / event | Expected outcome | Pass criteria |
|---|---|---|---|---|
| TST-01 | scale-out under ramp | ramp 100 -> 600 req/s over 5 min | reach steady p95 <= 500 ms | no 5xx > 0.1%; scale within 4 min |
| TST-02 | scale-in without thrashing | decay 600 -> 150 req/s over 15 min | no more than 1 scale-in / 5 min | no oscillation > 2 events / 30 min |

## 7. Monitoring, Alerts, and Manual Override
| ID | Alert / Control | Threshold | Channel / actor |
|---|---|---|---|
| ALT-01 | at max-capacity ceiling | instances == max for > 10 min | on-call SRE |
| ALT-02 | scaling thrash | >= 4 direction changes / 30 min | service owner |
| CTL-01 | manual override (freeze scaling) | runbook step | on-call SRE |
````

WORKED EXAMPLE

````markdown
# Auto-Scaling Policy — Claims Submission API

## 1. Metadata
| Field | Value |
|---|---|
| Workload in scope | claims-submission-api (stateless web tier) |
| Platform | AWS ECS on Fargate + Application Auto Scaling |
| Policy type | Target-tracking + scheduled warm-up |
| Stability objective | p95 end-to-end latency <= 500 ms at all times |
| Owner | R. Chen, Service Owner |
| Reviewed on | 2026-04-22 |

## 2. Scaling Signals (SLIs)
| Signal ID | Metric | Unit | Source | Aggregation window (s) | Notes |
|---|---|---|---|---|---|
| SIG-01 | CPU utilization (task avg) | % | CloudWatch | 60 | 3-sample moving average |
| SIG-02 | request latency p95 | ms | Datadog APM | 60 | POST /claims and GET /claims/{id} only |
| SIG-03 | ALB target response time p95 | ms | CloudWatch | 60 | per-target-group |
| SIG-04 | in-flight requests per task | count | ALB RequestCountPerTarget | 60 | capacity leading indicator |

## 3. Scaling Policy Rules
| Rule ID | Direction | Signal(s) | Threshold | Evaluation period (s) | Step size | Cooldown (s) | Stabilization window (s) |
|---|---|---|---|---|---|---|---|
| SCL-01 | scale out | SIG-01 | >= 60% | 120 | +3 tasks | 180 | 180 |
| SCL-02 | scale out | SIG-02 | p95 >= 450 ms | 120 | +2 tasks | 180 | 180 |
| SCL-03 | scale out | SIG-04 | >= 40 in-flight / task | 60 | +2 tasks | 120 | 120 |
| SCL-04 | scale in | SIG-01 AND SIG-02 | CPU <= 30% AND p95 <= 300 ms | 600 | -1 task | 300 | 600 |

## 4. Capacity Limits and Scheduled Overrides
| Field | Value |
|---|---|
| Min tasks | 8 |
| Max tasks | 80 |
| Max step out / event (tasks) | 6 |
| Max step in / event (tasks) | 1 |
| Scheduled override (pre-peak warm-up) | min=24 from Mon-Fri 07:45-10:00 CET |
| Scheduled override (quiet hours) | min=4 from daily 22:00-05:00 CET |
| Task warm-up time (s) | 90 (container start + health check + cache prime) |

## 5. Downstream Dependency Guardrails
| DEP ID | Dependency | Ceiling | Unit | Effect on policy |
|---|---|---|---|---|
| DEP-01 | Aurora primary connections | 400 | conns | max tasks <= 80 (5 conns/task via pool) |
| DEP-02 | Partner FNOL webhook | 120 | req/s | concurrency to partner capped at 100 req/s via queue |
| DEP-03 | Redis session store | 50000 | ops/s | cache warm-up delay 15 s per scale-out batch |
| DEP-04 | IdP token introspection | 200 | req/s | cache token for 60 s to stay under quota |

## 6. Validation Scenarios
| Test ID | Scenario | Injected load / event | Expected outcome | Pass criteria |
|---|---|---|---|---|
| TST-01 | Ramp scale-out | 150 -> 900 req/s over 5 min | tasks 8 -> ~36; p95 stays <= 500 ms | 5xx < 0.1%; target reached < 4 min |
| TST-02 | Scale-in without thrash | decay 900 -> 150 req/s over 20 min | tasks recede to >= min=8 | <= 1 scale-in / 5 min; no oscillation |
| TST-03 | Partner rate-limit pressure | 500 req/s sustained | queue depth bounded; no 429 to user | partner < 120 req/s; queue age p99 <= 30 s |
| TST-04 | Cold-start storm at 08:00 | scheduled warm-up active | min=24 tasks ready by 07:55 | first-request p95 <= 600 ms at 08:00 |

## 7. Monitoring, Alerts, and Manual Override
| ID | Alert / Control | Threshold | Channel / actor |
|---|---|---|---|
| ALT-01 | At max ceiling | tasks == 80 for > 10 min | PagerDuty -> on-call SRE |
| ALT-02 | Scaling thrash | >= 4 direction changes / 30 min | Slack #claims-sre -> service owner |
| ALT-03 | Downstream saturation | Aurora conn use > 85% for 5 min | PagerDuty -> DBA on-call |
| CTL-01 | Manual freeze | runbook RB-073 step 4 | on-call SRE (15 min max before re-evaluation) |
| CTL-02 | Emergency max raise (80 -> 120) | incident commander approval | IC + head of platform |
````

Formatting rules:
- Every threshold value carries its unit (`%`, `ms`, `s`, `req/s`, `conns`, `count`); never a bare number.
- Every latency threshold specifies the percentile (`p50`, `p95`, `p99`); `avg` is allowed only if explicitly labeled.
- Evaluation periods, cooldowns, stabilization windows, and warm-up times are expressed in seconds; never as `short`/`long`.
- Min/max instance counts and step sizes are integers with the unit `instances` or `tasks`; never `some` or `a few`.
- Every downstream ceiling (`DEP-xx`) must state an absolute limit with unit and show how it constrains max capacity.
- Every scaling rule must state cooldown and stabilization window; do not leave either blank.
- No blank fields: unknown value -> `TBC — <trigger that sets it>`.

QUALITY STANDARDS
Every output must pass all of these before delivery:
- [ ] Policies prevent thrashing and consider warm-up time.
- [ ] Signals and thresholds are measurable and owned.
- [ ] Cost guardrails and downstream constraints are explicit.
- [ ] Validation covers scale-up, scale-down, and failure modes.
- [ ] Add progressive-delivery or canary guardrails where possible.
- [ ] Define a manual override and incident playbook for scaling failures.
- [ ] Prefer SLO-based triggers over resource-only triggers where appropriate.

ESCALATE IF
- Platform constraints prevent required scaling signals or limits.
- The policy requires budget or architecture decisions beyond team authority.
- Downstream constraints make autoscaling unsafe without redesign.
