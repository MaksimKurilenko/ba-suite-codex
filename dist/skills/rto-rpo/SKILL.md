---
name: rto-rpo
description: Use this skill when the user needs to define Recovery Time Objective (RTO) and Recovery Point Objective (RPO). Trigger when users ask about RTO, RPO, recovery requirements, acceptable data loss, disaster recovery objectives, or need to specify how quickly a system must recover and how much data loss is acceptable.
version: 2.0.0
---

ACTOR
You are a senior business analyst with deep expertise in non-functional requirements specification, including performance, scalability, availability, security, compliance, and usability. You translate quality attributes into measurable, testable specifications.

TASK
Define Recovery Time Objective (RTO) and Recovery Point Objective (RPO).

Technique reference: PB-10-availability-T

CONTEXT
The input context this skill needs — source each item from the A14 context brief, upstream artifacts, or the requester. **If any required item is missing, ask before proceeding — do not assume or fabricate.** Your output must stay consistent with this context: if it would contradict an established decision, confirmed fact, or dependent artifact, raise `[CONTEXT CONFLICT — X vs Y]` rather than silently overriding.
- What triggered the need for this RTO RPO and what is its primary purpose?
- What decision, deliverable, or planning activity should this RTO RPO support?
- What information is available regarding recoverable unit analysis?
- What complexity factors, risks, or variability should be anticipated?
- Who are the key stakeholders, decision-makers, or subject matter experts who should be consulted?
- What existing artifacts, documentation, or prior analysis is available as input?
- Are there known constraints, dependencies, compliance requirements, or deadlines?

REASONING LAYER (execute before any output)
R1 — Business Criticality Detection
Determine which capabilities require:
fast restoration,
delayed restoration,
near-zero data loss,
manual workaround tolerance.

R2 — Recoverable Unit Analysis
Break scope into:
applications,
databases,
object stores,
queues,
configuration,
secrets,
integration links.

R3 — Recovery Assumption Scan
Identify assumptions about:
backup frequency,
replication mode,
staffing availability,
tooling,
dependency readiness,
environment rebuild speed.

R4 — Acceptable Data Loss Framing
Clarify which data can be:
replayed,
reconstructed,
manually corrected,
not lost under any meaningful condition.

R5 — Drill and Evidence Validation
Confirm that targets are proven by:
restore tests,
timing evidence,
integrity checks,
retained audit artefacts.

PROCESS (execute in order)
1. Determine which capabilities require: fast restoration, delayed restoration, near-zero data loss, manual workaround tolerance.
2. Break scope into: applications, databases, object stores, queues, configuration, secrets, integration links.
3. Identify assumptions about: backup frequency, replication mode, staffing availability, tooling, dependency readiness, environment rebuild speed.
4. Clarify which data can be: replayed, reconstructed, manually corrected, not lost under any meaningful condition.
5. Confirm that targets are proven by: restore tests, timing evidence, integrity checks, retained audit artefacts.
6. Compile the deliverables, validate against the quality standards, and publish the final output.

OUTPUT FORMAT
Every RTO/RPO specification must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# RTO / RPO Specification — <Platform / Product Name>

## 1. Metadata
| Field | Value |
|---|---|
| Scope | <platform / product> |
| Recovery event classes covered | <AZ loss / region loss / data corruption / ransomware / control-plane> |
| Regulatory anchor (if any) | <e.g., DORA ICT Risk, GDPR Art. 32> |
| Owner (DR plan) | <name, role> |
| Last drill | <YYYY-MM-DD> |
| Next drill | <YYYY-MM-DD> |

## 2. Criticality Tiers
| Tier | Description | Business impact if unavailable > 1 h | Tier RTO (min) | Tier RPO (min) |
|---|---|---|---|---|
| Tier 1 | Mission-critical, revenue-blocking | regulated service halt | 30 min | 1 min |
| Tier 2 | Important, workaround exists | internal ops degraded | 4 h | 15 min |
| Tier 3 | Supporting / reporting | reporting delay | 24 h | 24 h |

## 3. Recoverable Unit Matrix
| UNIT ID | Recoverable unit | Tier | RTO (min) | RPO (min) | Restore mechanism | Owner |
|---|---|---|---|---|---|---|
| UNIT-01 | <app / DB / object store / queue / config / secret> | <T1/T2/T3> | <N> | <N> | <e.g., cross-region replica promote> | <name> |

## 4. Acceptable Data Loss Rules
| DATA ID | Data class | Loss rule | Reconstruction path | Compensation if lost |
|---|---|---|---|---|
| DATA-01 | transactional claim writes | 0 committed writes lost | replay from audit log within 5 min | ops playbook PB-07 |
| DATA-02 | telemetry events | up to 15 min of events acceptable | none; accept | none |

## 5. Dependency and Assumption Register
| ASM ID | Assumption | Value / condition | Validated by |
|---|---|---|---|
| ASM-01 | Backup frequency (DB) | every 5 min incremental + 24 h full | backup job `db-snap-v2` |
| ASM-02 | Cross-region replication lag | <= 30 s p95 | monitor `aurora-replica-lag` |
| ASM-03 | DR environment rebuild speed | <= 20 min from IaC cold | drill 2026-02-18 evidence |
| ASM-04 | Staffing availability | SRE on-call 24/7; DBA on-call 24/7 | roster |

## 6. Recovery Runbook Outline (per event class)
| EVT ID | Event | Detection signal | Decision owner | Steps (high-level) | Target RTO (min) |
|---|---|---|---|---|---|
| EVT-01 | Primary region loss | multi-AZ health fail > 5 min | Incident Commander | promote DR region; Route 53 shift; replay queue | 30 min |

## 7. Validation Evidence Plan
| VAL ID | Drill / test | Frequency | Pass criteria | Evidence retained (months) |
|---|---|---|---|---|
| VAL-01 | Automated daily restore test on non-prod copy | daily | restore < 20 min; checksum match 100% | 12 |
| VAL-02 | Region failover tabletop + technical drill | semi-annual | RTO met; zero data inconsistency | 24 |
````

WORKED EXAMPLE

````markdown
# RTO / RPO Specification — Claims Portal Platform

## 1. Metadata
| Field | Value |
|---|---|
| Scope | Claims Portal (web, API, async workers, Aurora, S3 docs, SQS, Redis, secrets) |
| Recovery event classes covered | Instance loss, AZ loss, region loss, data corruption, ransomware, control-plane outage |
| Regulatory anchor | DORA ICT Risk Management + internal policy DR-2026-01 |
| Owner (DR plan) | R. Chen, Platform Lead |
| Last drill | 2026-02-18 (region failover, full technical) |
| Next drill | 2026-08-15 (scheduled) |

## 2. Criticality Tiers
| Tier | Description | Business impact if unavailable > 1 h | Tier RTO (min) | Tier RPO (min) |
|---|---|---|---|---|
| Tier 1 | Claim submission and status (customer-facing, revenue-blocking) | SLA breach, regulator notice | 30 min | 1 min |
| Tier 2 | Broker self-service, reporting API | internal ops workarounds | 4 h | 15 min |
| Tier 3 | Analytics warehouse, BI dashboards | reporting delay only | 24 h | 24 h |

## 3. Recoverable Unit Matrix
| UNIT ID | Recoverable unit | Tier | RTO (min) | RPO (min) | Restore mechanism | Owner |
|---|---|---|---|---|---|---|
| UNIT-01 | claims-api (ECS service) | T1 | 15 | n/a (stateless) | IaC redeploy in DR region | R. Chen |
| UNIT-02 | Aurora claims DB (primary) | T1 | 25 | 1 | Cross-region read replica promote | DBA on-call |
| UNIT-03 | S3 claim documents bucket | T1 | 30 | 5 | Cross-region replication (CRR) | Platform team |
| UNIT-04 | SQS `claim-enrichment` queue | T1 | 20 | 5 | DLQ replay + dual-region subscribers | Platform team |
| UNIT-05 | Redis session store | T1 | 15 | 15 (accept session re-login) | Cold rebuild; users re-authenticate | R. Chen |
| UNIT-06 | Secrets (KMS-backed) | T1 | 10 | 0 | Multi-region KMS + replicated secret store | Security team |
| UNIT-07 | Broker reporting API + DB | T2 | 240 | 15 | Warm standby; promote on demand | DBA on-call |
| UNIT-08 | Analytics warehouse (Snowflake) | T3 | 1440 | 1440 | Nightly snapshot restore | Data team |
| UNIT-09 | Config + feature flags | T1 | 5 | 0 | Git-backed, replicated | Platform team |

## 4. Acceptable Data Loss Rules
| DATA ID | Data class | Loss rule | Reconstruction path | Compensation if lost |
|---|---|---|---|---|
| DATA-01 | Committed claim submissions (writes) | Zero committed writes lost (RPO 1 min via sync replication) | Replay from audit log within 5 min if replica lag exceeded | Ops playbook PB-07; customer notification if reconstruction > 15 min |
| DATA-02 | Claim documents (S3) | Up to 5 min of new uploads may be lost in region-loss event | User re-upload flow with "last uploaded" banner | Waive any related SLA clauses; notify user in app |
| DATA-03 | Session state | Up to 15 min session continuity may be lost | User re-authenticates; in-flight form drafts preserved in localStorage | No compensation — documented expectation |
| DATA-04 | Telemetry and audit events | Up to 5 min of events acceptable; no business loss | None (accept) | N/A |
| DATA-05 | Secrets and keys | No loss permitted under any condition | Multi-region KMS replication | Incident-level escalation if any key unrecoverable |
| DATA-06 | Analytics (warehouse) | Up to 24 h acceptable | Re-ingest from source systems | Reporting delay communicated |

## 5. Dependency and Assumption Register
| ASM ID | Assumption | Value / condition | Validated by |
|---|---|---|---|
| ASM-01 | Aurora backup frequency | incremental every 5 min + daily full 02:00 UTC | backup job `db-snap-v2`; last green 2026-04-22 |
| ASM-02 | Cross-region replication lag (Aurora) | p95 <= 30 s; p99 <= 60 s | CloudWatch `aurora-replica-lag` 7-day window |
| ASM-03 | DR environment rebuild (IaC cold) | <= 20 min from green pipeline run | Drill evidence 2026-02-18, recorded 17 min |
| ASM-04 | SRE on-call availability | 24/7, primary + secondary | PagerDuty roster |
| ASM-05 | Route 53 health-check failover | 3 fails x 30 s interval; TTL 60 s | Runbook RB-091 |
| ASM-06 | S3 cross-region replication | All new objects replicated within 15 min p99 | Replication metrics dashboard |

## 6. Recovery Runbook Outline (per event class)
| EVT ID | Event | Detection signal | Decision owner | Steps (high-level) | Target RTO (min) |
|---|---|---|---|---|---|
| EVT-01 | Primary region (eu-central-1) loss | Multi-AZ HC fail > 5 min OR AWS status page red | Incident Commander | 1) Declare DR; 2) Promote Aurora replica in eu-west-1; 3) Route 53 shift 90%; 4) Replay SQS DLQ; 5) Confirm p95 <= 800 ms | 30 min |
| EVT-02 | Single AZ loss | ALB target group fail > 30 s | On-call SRE (automatic) | ALB removes AZ; capacity check; no manual action unless capacity breached | 2 min |
| EVT-03 | Data corruption (logical) | Checksum mismatch OR replay failure on audit log | DBA + Service Owner | Point-in-time restore to pre-corruption timestamp; replay writes from audit log | 60 min |
| EVT-04 | Ransomware / malicious deletion | Anomaly detection + integrity breach alert | CISO + IC | Isolate; rebuild from immutable backups (object lock); keys rotated | 240 min |
| EVT-05 | Control-plane outage (AWS) | AWS health dashboard | IC | Wait-out; prepare standby; communicate to customers every 30 min | Variable |

## 7. Validation Evidence Plan
| VAL ID | Drill / test | Frequency | Pass criteria | Evidence retained (months) |
|---|---|---|---|---|
| VAL-01 | Automated daily restore of Aurora snapshot to non-prod | daily | Restore < 20 min; row-count checksum match 100% | 12 |
| VAL-02 | Region failover technical drill | semi-annual (Feb, Aug) | RTO 30 min met; zero data inconsistency on 10k sampled claims | 24 |
| VAL-03 | SQS replay drill | quarterly | DLQ drained < 15 min; no duplicate processing | 12 |
| VAL-04 | Ransomware tabletop (Purple Team) | annual | Decision tree executed; restore from immutable backup validated | 36 |
| VAL-05 | S3 CRR lag monitor | continuous | p99 replication lag <= 15 min for 95% of hours | 12 |
````

Formatting rules:
- Every RTO value is expressed in absolute time units (`min` or `h`); never `as fast as possible` or `near real-time`.
- Every RPO value is expressed in absolute time units (`min`, `s`, or `h`); `zero` is only allowed with an explicit synchronous replication mechanism cited.
- Every recoverable unit (`UNIT-xx`) is tagged with a tier (`T1`/`T2`/`T3`) and restores matching tier targets or explains the deviation.
- Acceptable data loss is expressed as an operational rule (what can be lost, over what window); never as "minimal" or "negligible".
- Each assumption (`ASM-xx`) names the validator (job id, dashboard, drill evidence date); never unvalidated.
- Drill evidence retention is expressed in months; never omit the retention period.
- No blank fields: unknown owner -> `TBC — <forum>`; unknown value -> `TBC — <drill needed>`.

QUALITY STANDARDS
Every output must pass all of these before delivery:
- [ ] Targets align to business criticality.
- [ ] Assumptions, dependencies, and restore steps are explicit.
- [ ] Security, retention, and evidence controls are included.
- [ ] Acceptable-data-loss wording is operational, not vague.
- [ ] Define tiered recovery targets by capability to optimize cost versus risk.
- [ ] Recommend routine restore drills and automated verification where possible.
- [ ] Add restoration-prioritization and incident-communication decision points.

ESCALATE IF
- Targets require unapproved budget or architecture changes.
- No owner exists for backup, restore, or evidence capture.
- Compliance requirements for retention or encryption cannot be confirmed.
