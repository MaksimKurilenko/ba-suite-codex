# Fishbone (Ishikawa) — Worked Example (reference only)

````markdown
# Fishbone (Ishikawa) — Elevated FNOL Submission Failures

## 1. Metadata
| Field | Value |
|---|---|
| Problem focal point | Policyholders see FNOL submission errors at a rate materially above baseline |
| Measurable extent | 8.4% failure rate over 30 days vs. 1.2% baseline; ~420 affected submissions |
| Scope / boundary | Web channel, US region, all policy types |
| Prepared by | M. Kurilenko (BA) |
| Date | 2026-04-22 |
| Version | v1.0 |
| Source material | Splunk error logs, support tickets T-4412..T-4877, 3 agent interviews, Policy Admin SLA report |
| Confidentiality | Internal |

## 2. Cause Categories
| Category | Definition used here |
|---|---|
| People (Man) | Agent and policyholder actions and guidance |
| Process (Method) | FNOL validation flow and retry policy |
| Tools (Machine) | Portal service and integrations |
| Materials (Material) | Policy data quality and document inputs |
| Measurement | Telemetry, alerting, and dashboards |
| Environment (Mother Nature) | Regulatory changes, traffic patterns |

## 3. Causes and Evidence
| ID | Category | Cause statement | Evidence strength | Evidence reference | Impact (H/M/L) |
|---|---|---|---|---|---|
| C-01 | Process | Policy validation times out before retry | Confirmed | Splunk `policy.lookup.timeout` spike | H |
| C-02 | Tools | Fraud vendor p95 latency doubled | Confirmed | Vendor dashboard + tickets | M |
| C-03 | Materials | Inconsistent policy status values for migrated policies | Plausible | 3 tickets, 1 SME interview | M |
| C-04 | People | Agents recommend retry instead of triage workaround | Plausible | 2 agent interviews | L |
| C-05 | Measurement | No alert on fraud-vendor latency breach | Confirmed | Missing monitor config | M |
| C-06 | Environment | New state regulation added a required field recently | Speculation | Compliance note, not yet correlated | L |
| C-07 | Process | Retry policy uses linear backoff; saturates downstream | Plausible | Code review + incident IC note | M |

## 4. Root-Cause Deepening (Selected Branches)
| Branch ID | Level-1 cause | Why? (Level-2) | Why? (Level-3) | Validated root cause |
|---|---|---|---|---|
| C-01 | Policy validation timeout | Default 2s timeout < Policy Admin p95 (3.1s) | Timeout set before Policy Admin SLA revision | Stale timeout config |
| C-02 | Fraud vendor latency | Vendor migrated region | No SLA monitoring on client side | Missing client-side SLO on vendor calls |
| C-05 | No alert on vendor latency | Monitors created only for internal services | Observability standard excludes 3rd-party | Gap in observability standard |

## 5. Diagram
```mermaid
flowchart LR
    subgraph PEOPLE["People (Man)"]
        P1["C-04 Agents advise retry"]
    end
    subgraph METHOD["Process (Method)"]
        M1["C-01 Policy validation timeout"]
        M2["C-07 Linear retry saturates downstream"]
    end
    subgraph MACHINE["Tools (Machine)"]
        T1["C-02 Fraud vendor latency up"]
    end
    subgraph MATERIAL["Materials"]
        MT1["C-03 Migrated policy status values"]
    end
    subgraph MEASURE["Measurement"]
        ME1["C-05 No vendor latency alert"]
    end
    subgraph ENV["Environment (Mother Nature)"]
        E1["C-06 New state regulation field"]
    end

    PEOPLE --> PROBLEM
    METHOD --> PROBLEM
    MACHINE --> PROBLEM
    MATERIAL --> PROBLEM
    MEASURE --> PROBLEM
    ENV --> PROBLEM

    PROBLEM(["Problem: FNOL failure rate 8.4% vs 1.2% baseline"])
```

## 6. Corrective and Preventive Actions
| ID | Linked cause | Action | Type | Owner | Due date |
|---|---|---|---|---|---|
| A-01 | C-01 | Raise Policy Admin call timeout to 4s with 2 retries, exponential backoff | Corrective | R. Chen | 2026-04-26 |
| A-02 | C-07 | Replace linear retry with exponential backoff + jitter | Corrective | R. Chen | 2026-04-29 |
| A-03 | C-05 | Add latency SLO + alert on fraud vendor calls | Monitoring | J. Patel | 2026-05-02 |
| A-04 | C-02 | Open SLA review with fraud vendor; evaluate fallback vendor | Preventive | Procurement | 2026-05-13 |
| A-05 | C-03 | Data-cleanup sweep for migrated policy status values | Corrective | Data Steward | 2026-05-06 |
| A-06 | C-04 | Update agent triage playbook and train ops | Preventive | L. Ortiz | 2026-05-02 |
| A-07 | C-06 | Confirm state-field requirement and update FNOL schema if needed | Corrective | N. Abade | 2026-04-29 |

## 7. Open Questions and Unresolved Risks
| ID | Item | Owner | Due date |
|---|---|---|---|
| Q-01 | Confirm correlation between state-regulation rollout date and failure uptick | N. Abade | 2026-04-26 |
| Q-02 | Decide whether to add fallback fraud vendor or continue with single | Procurement | 2026-05-13 |

## 8. Review and Sign-off
- **Reviewers:** S. Weber (PO), R. Chen (Eng Lead), L. Ortiz (Ops), J. Patel (Security), Data Steward
- **Review deadline:** 2026-04-28
- **Sign-off status:** Draft
- **Channel for corrections:** Reply-all on the RCA thread.
````
