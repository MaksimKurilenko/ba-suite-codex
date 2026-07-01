# Concurrent Session Specification — Output Template (customize per project)

Every concurrent-session specification must be rendered in the exact structure below, in this order, using these headings. Tables and fenced code blocks are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Concurrent Session Specification — <System / Product>

## 1. Metadata
| Field | Value |
|---|---|
| System / product | <name> |
| Scope | <user segments / interfaces> |
| Measurement basis | <active sessions / concurrent users / open connections> |
| Peak business event | <e.g., payroll day, policy renewal> |
| Author | <name, role> |
| Version / date | <vX.Y, YYYY-MM-DD> |

## 2. Session Definition
| ID | Session class | Definition | Auth model | Expected count |
|---|---|---|---|---|
| SESS-01 | Authenticated user session | Active login across tabs, pre inactivity timeout | OIDC + cookie | <n> |
| SESS-02 | Anonymous visitor | Browser visitor, pre-login | Cookie | <n> |
| SESS-03 | API client token | Machine-to-machine | OAuth2 client-credentials | <n> |
| SESS-04 | WebSocket connection | Long-lived push channel | Bearer | <n> |
| SESS-05 | Admin session | Elevated privilege session | OIDC + MFA | <n> |

## 3. Session Lifecycle Rules
| ID | Event | Trigger | Behavior | Timeout |
|---|---|---|---|---|
| LIFE-01 | Session creation | Successful login | Issue session cookie + refresh token | — |
| LIFE-02 | Idle timeout | No activity | Expire session, redirect to login | <minutes> |
| LIFE-03 | Absolute timeout | Session age reached | Force re-auth | <hours> |
| LIFE-04 | Explicit logout | User action | Revoke session + cookies | Immediate |
| LIFE-05 | Forced logout | Admin / policy | Revoke all sessions for user | Immediate |
| LIFE-06 | Tab duplication | Copy tab | Same session, no new session | — |
| LIFE-07 | Reconnect (WS) | Network blip | Reuse session if < <s>; else re-auth | <seconds> |

## 4. Concurrency Model
```text
Assumptions (stated, challengeable):
- Peak named users: 25,000
- Daily active: 40% = 10,000
- Active login window: 08:00–10:00 CET
- Dwell time p50 = 12 min, p95 = 45 min
- Tabs per user p95 = 3
- Login burst multiplier at peak = 2.5×
- Concurrent active sessions at peak = Daily active × (dwell p95 / window) × burst
```

| ID | Parameter | Value | Source |
|---|---|---|---|
| PAR-01 | Named users | <n> | HR / tenant contract |
| PAR-02 | Daily active % | <%> | Analytics baseline |
| PAR-03 | Login burst multiplier | <x> | Historical peak |
| PAR-04 | Dwell time p95 | <min> | Analytics |
| PAR-05 | Tabs per user p95 | <n> | Analytics |
| PAR-06 | Concurrent active sessions target (peak) | <n> | Derived |
| PAR-07 | Concurrent WS connections target | <n> | Derived |

## 5. Capacity and Resource Mapping
| ID | Resource | Per-session cost | Total at peak | Scaling control |
|---|---|---|---|---|
| CAP-01 | App memory | <MB> | <GB> | Horizontal autoscale on CPU + RSS |
| CAP-02 | DB connections | <n> per N sessions | <n> | PgBouncer pool |
| CAP-03 | Redis session store | <KB> | <GB> | Cluster + eviction policy |
| CAP-04 | WS connections | 1 | <n> | Edge gateway, sticky routing |
| CAP-05 | Downstream API calls | <rps> per session | <rps> | Rate-limit + cache |

## 6. Test Profile
| ID | Scenario | Load shape | Duration | Pass criteria |
|---|---|---|---|---|
| TEST-01 | Steady-state peak | Ramp to PAR-06, hold | 60 min | p95 latency < <ms>, error rate < <%> |
| TEST-02 | Login burst | 2.5× login rate for 5 min | 30 min | No 5xx > <%> ; queue drains < 60s |
| TEST-03 | Reconnect storm | Drop 50% WS, reconnect in 30s | 30 min | Recovery < 60s ; no data loss |
| TEST-04 | Sticky-session bias | Uneven tenant distribution | 60 min | No hot node CPU > 85% |
| TEST-05 | Soak | 80% of peak | 8 h | No memory leak (RSS flat ± 5%) |

## 7. Observability and Rebaseline Triggers
| ID | Metric | Baseline | Alert threshold | Rebaseline trigger |
|---|---|---|---|---|
| OBS-01 | Concurrent active sessions | <n> | > <n> for 10 min | Monthly review if avg > <n> |
| OBS-02 | WS concurrent connections | <n> | > <n> for 10 min | Monthly |
| OBS-03 | DB pool utilization | < <%> | > <%> for 10 min | Quarterly |
| OBS-04 | Dwell time p95 | <min> | > <min> | Quarterly |
| OBS-05 | Tabs per user p95 | <n> | > <n> | Quarterly |

## 8. Sign-off
| Role | Name | Date | Status |
|---|---|---|---|
| Product owner | <name> | <YYYY-MM-DD> | <approved / provisional> |
| SRE / platform | <name> | <YYYY-MM-DD> | <approved / provisional> |
| Architect | <name> | <YYYY-MM-DD> | <approved / provisional> |
````
