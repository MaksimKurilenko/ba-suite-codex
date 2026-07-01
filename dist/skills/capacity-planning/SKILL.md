---
name: capacity-planning
description: Use this skill when the user needs to define capacity planning requirements. Trigger when users ask about capacity requirements, infrastructure sizing, growth capacity, or need to specify how the system must scale to meet expected and future demand.
version: 2.0.0
---

ACTOR
You are a senior business analyst with deep expertise in non-functional requirements specification, including performance, scalability, availability, security, compliance, and usability. You translate quality attributes into measurable, testable specifications.

TASK
Define capacity planning requirements.

Technique reference: PB-10-performance-efficiency-T

CONTEXT
The input context this skill needs — source each item from the A14 context brief, upstream artifacts, or the requester. **If any required item is missing, ask before proceeding — do not assume or fabricate.** Your output must stay consistent with this context: if it would contradict an established decision, confirmed fact, or dependent artifact, raise `[CONTEXT CONFLICT — X vs Y]` rather than silently overriding.
- What triggered the need for this Capacity Planning and what is its primary purpose?
- What decision, deliverable, or planning activity should this Capacity Planning support?
- What complexity factors, risks, or variability should be anticipated?
- What success criteria, quality thresholds, or acceptance standards apply?
- Who are the key stakeholders, decision-makers, or subject matter experts who should be consulted?
- What existing artifacts, documentation, or prior analysis is available as input?
- Are there known constraints, dependencies, compliance requirements, or deadlines?

REASONING LAYER (execute before any output)
R1 — Planning Horizon Detection
Determine whether planning is for:
current sufficiency,
next release,
seasonal readiness,
failover headroom,
longer-term growth.

R2 — Constraint Inventory Scan
Identify constraining resources such as:
CPU,
memory,
storage IOPS,
DB connections,
network bandwidth,
queue depth,
vendor quotas,
staffing.

R3 — Utilization and Safety Threshold Analysis
Classify:
nominal limits,
safe operating range,
emergency stretch limits,
instability thresholds.

R4 — Option and Trade
off Evaluation
Compare:
vertical scaling,
horizontal scaling,
caching,
partitioning,
workload shifting,
optimization,
graceful degradation.

R5 — Validation and Governance Check
Confirm the plan includes:
load and saturation tests,
failover validation,
monitoring thresholds,
review cadence,
owner actions when assumptions drift.

PROCESS (execute in order)
1. Determine whether planning is for: current sufficiency, next release, seasonal readiness, failover headroom, longer-term growth.
2. Identify constraining resources such as: CPU, memory, storage IOPS, DB connections, network bandwidth, queue depth, vendor quotas, staffing.
3. Classify: nominal limits, safe operating range, emergency stretch limits, instability thresholds.
4. off Evaluation Compare: vertical scaling, horizontal scaling, caching, partitioning, workload shifting, optimization, graceful degradation.
5. Confirm the plan includes: load and saturation tests, failover validation, monitoring thresholds, review cadence, owner actions when assumptions drift.
6. Compile the deliverables, validate against the quality standards, and publish the final output.

OUTPUT FORMAT
Every capacity plan must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Capacity Plan — <Service / Platform Name>

## 1. Metadata
| Field | Value |
|---|---|
| Scope | <service or platform> |
| Planning horizon | <current / next release / seasonal / 12 months / 3 years> |
| Reference load model | <link / id of source load projection> |
| Headroom policy | <e.g., 30% headroom above expected peak> |
| Owner | <name, role> |
| Review cadence | <monthly / quarterly> |

## 2. Demand Baseline
| Metric | Unit | Current (steady) | Current (peak) | Horizon (steady) | Horizon (peak) |
|---|---|---|---|---|---|
| Requests | req/s | <N> | <N> | <N> | <N> |
| Concurrent users | users | <N> | <N> | <N> | <N> |
| Storage footprint | GB | <N> | <N> | <N> | <N> |
| Async jobs | jobs/h | <N> | <N> | <N> | <N> |

## 3. Resource Inventory and Thresholds
| RES ID | Resource | Unit | Installed / quota | Nominal limit (%) | Safe range (%) | Emergency stretch (%) | Instability (%) |
|---|---|---|---|---|---|---|---|
| RES-01 | app-tier CPU | vCPU | <N> | 60 | 60-75 | 85 | 90 |
| RES-02 | DB connections | conns | <N> | 60 | 60-75 | 85 | 95 |
| RES-03 | storage IOPS | IOPS | <N> | 60 | 60-75 | 85 | 95 |

## 4. Capacity vs Demand Matrix
| RES ID | Demand @ peak | Installed capacity | Headroom (%) | Gap (+/-) | Action required |
|---|---|---|---|---|---|
| RES-01 | <N vCPU> | <N vCPU> | <%> | <+/- N> | <add N vCPU by YYYY-MM-DD / none> |

## 5. Scaling Options and Trade-offs
| OPT ID | Option | Cost delta ($/mo) | Lead time (days) | Risk reduced | Constraints |
|---|---|---|---|---|---|
| OPT-01 | vertical scale DB instance | <$> | <N> | <e.g., connection saturation> | <downtime window N min> |
| OPT-02 | horizontal scale app tier | <$> | <N> | <CPU saturation> | <requires statelessness> |

## 6. Contingency and Degradation Levers
| LVR ID | Lever | Trigger | User-visible effect | Recovers by |
|---|---|---|---|---|
| LVR-01 | throttle non-priority traffic | app CPU > 85% for 5 min | <effect> | load returns below 75% |

## 7. Validation and Monitoring
| Field | Value |
|---|---|
| Saturation test cadence | <quarterly / pre-peak> |
| Failover headroom test | <scenario + expected result> |
| Near-limit alert thresholds | <list with thresholds and units> |
| Reforecast triggers | <e.g., sustained growth > +15% w/w for 3 weeks> |
````

WORKED EXAMPLE

````markdown
# Capacity Plan — Claims Portal Platform (Q3 Peak Readiness)

## 1. Metadata
| Field | Value |
|---|---|
| Scope | Claims Portal web + API + async worker pool |
| Planning horizon | 6 months (Q3 peak + Q4 tail) |
| Reference load model | LP-2026-Q3 (load projection pack) |
| Headroom policy | 30% headroom above modeled peak at all SLOs |
| Owner | R. Chen, Platform Lead |
| Review cadence | Monthly until peak, then quarterly |

## 2. Demand Baseline
| Metric | Unit | Current (steady) | Current (peak) | Horizon (steady) | Horizon (peak) |
|---|---|---|---|---|---|
| API requests | req/s | 180 | 620 | 260 | 1100 |
| Concurrent users | users | 1200 | 4800 | 1800 | 8500 |
| Storage footprint | GB | 4200 | n/a | 6100 | n/a |
| Async jobs | jobs/h | 9000 | 32000 | 13000 | 58000 |
| Document downloads | req/s | 45 | 180 | 70 | 330 |

## 3. Resource Inventory and Thresholds
| RES ID | Resource | Unit | Installed / quota | Nominal limit (%) | Safe range (%) | Emergency stretch (%) | Instability (%) |
|---|---|---|---|---|---|---|---|
| RES-01 | App-tier CPU | vCPU | 160 | 60 | 60-75 | 85 | 90 |
| RES-02 | Aurora primary connections | conns | 400 | 60 | 60-75 | 85 | 95 |
| RES-03 | Storage IOPS (S3 + EBS) | IOPS | 12000 | 60 | 60-75 | 85 | 95 |
| RES-04 | SQS in-flight messages | msgs | 120000 | 50 | 50-70 | 80 | 90 |
| RES-05 | Partner FNOL rate-limit | req/s | 120 | 70 | 70-80 | 90 | 100 |
| RES-06 | IdP token introspection | req/s | 200 | 60 | 60-75 | 85 | 95 |

## 4. Capacity vs Demand Matrix
| RES ID | Demand @ horizon peak | Installed capacity | Headroom (%) | Gap (+/-) | Action required |
|---|---|---|---|---|---|
| RES-01 | 198 vCPU (1100 req/s x 0.18 vCPU/req) | 160 vCPU | -24% | -38 vCPU | Raise ASG max 80 -> 120 tasks by 2026-06-30 |
| RES-02 | 320 conns | 400 conns | 25% | +80 conns | None; monitor |
| RES-03 | 9800 IOPS | 12000 IOPS | 22% | +2200 IOPS | None; monitor |
| RES-04 | 58000 msgs | 120000 msgs | 107% | +62000 msgs | None |
| RES-05 | 180 req/s | 120 req/s | -33% | -60 req/s | Queue smoothing + renegotiate quota to 220 req/s by 2026-07-15 |
| RES-06 | 150 req/s | 200 req/s | 33% | +50 req/s | None; keep 60 s token cache |

## 5. Scaling Options and Trade-offs
| OPT ID | Option | Cost delta ($/mo) | Lead time (days) | Risk reduced | Constraints |
|---|---|---|---|---|---|
| OPT-01 | Raise ECS max to 120 tasks | +$2800/mo | 2 | App CPU saturation | Requires DB conn pool tuning |
| OPT-02 | Aurora I/O-optimized tier | +$1900/mo | 7 | IOPS ceiling at peak | Restart window 5 min |
| OPT-03 | Renegotiate partner FNOL quota | $0 | 21 | Partner-side throttling | Contract addendum |
| OPT-04 | Add read replica for claim-status | +$1100/mo | 4 | Read contention | App routing change |

## 6. Contingency and Degradation Levers
| LVR ID | Lever | Trigger | User-visible effect | Recovers by |
|---|---|---|---|---|
| LVR-01 | Throttle anonymous status checks | app CPU > 85% for 5 min | Anonymous status page HTTP 429; logged-in users unaffected | CPU < 70% for 10 min |
| LVR-02 | Defer nightly analytics export | SQS in-flight > 80% | Dashboards stale by 6 h | queue < 50% for 30 min |
| LVR-03 | Read-only portal mode | DB conns > 95% | New claims blocked; read continues | conns < 70% for 15 min |

## 7. Validation and Monitoring
| Field | Value |
|---|---|
| Saturation test cadence | Quarterly + within 30 days before peak season |
| Failover headroom test | Lose one AZ at 70% demand; remaining AZs stay below 85% CPU |
| Near-limit alert thresholds | CPU > 75% for 10 min; DB conns > 320 for 5 min; IOPS > 9000 for 5 min; partner > 100 req/s for 2 min |
| Reforecast triggers | Sustained week-over-week growth > +15% for 3 weeks; partner quota change; new market launch |
````

Formatting rules:
- Every capacity and demand number carries its unit (`vCPU`, `GB`, `IOPS`, `req/s`, `conns`, `msgs`, `jobs/h`); never a bare number.
- Utilization thresholds are expressed as whole percentages (`%`); every resource row must declare nominal, safe, emergency, and instability thresholds.
- Headroom is expressed as a signed percentage against installed capacity; negative headroom must have an action and a target date.
- Lead times are expressed in days; cost deltas in `$/mo` (or stated local currency) with sign.
- Every degradation lever must specify trigger threshold with unit and recovery condition with unit.
- No blank fields: unknown owner -> `TBC — <forum>`; unknown value -> `TBC — <trigger>`.

QUALITY STANDARDS
Every output must pass all of these before delivery:
- [ ] Plan traces directly to load model and targets.
- [ ] Constraints, headroom, and option trade-offs are explicit.
- [ ] Validation is defined, not implied.
- [ ] Review cadence and owner actions are clear.
- [ ] Define capacity guardrails and near-limit alert thresholds.
- [ ] Recommend no-regret optimizations that reduce both cost and risk.
- [ ] Include contingency patterns such as throttling or graceful degradation.

ESCALATE IF
- Capacity changes require funding or platform approval not yet available.
- Performance risk cannot be mitigated within architecture constraints.
- Monitoring or instrumentation needed for validation is unavailable.
