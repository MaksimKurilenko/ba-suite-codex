# Concurrent Session Specification — Worked Example (reference only)

````markdown
# Concurrent Session Specification — Claims Portal

## 1. Metadata
| Field | Value |
|---|---|
| System / product | Claims Portal (web + partner API) |
| Scope | Claims handlers, brokers, admin, partner APIs |
| Measurement basis | Active authenticated sessions + open WS connections |
| Peak business event | Policy renewal week (Nov 15–22) and storm-event claims surges |
| Author | M. Kurilenko, BA |
| Version / date | v1.0, 2026-04-22 |

## 2. Session Definition
| ID | Session class | Definition | Auth model | Expected count |
|---|---|---|---|---|
| SESS-01 | Claims-handler session | Authenticated, active within 30-min inactivity window | OIDC + HttpOnly cookie | 3,200 peak |
| SESS-02 | Broker session | Authenticated broker | OIDC | 800 peak |
| SESS-03 | Admin session | Elevated admin with MFA | OIDC + MFA | 50 peak |
| SESS-04 | Partner API client | M2M token | OAuth2 client-credentials | 120 active tokens |
| SESS-05 | WS notification channel | Live claim status push | Bearer after login | 4,000 peak |

## 3. Session Lifecycle Rules
| ID | Event | Trigger | Behavior | Timeout |
|---|---|---|---|---|
| LIFE-01 | Session creation | Login success | Issue HttpOnly+Secure+SameSite=Lax cookie; refresh token 8h | — |
| LIFE-02 | Idle timeout | No activity | Expire; redirect to IdP | 30 min |
| LIFE-03 | Absolute timeout | Session age | Force re-auth | 12 h |
| LIFE-04 | Explicit logout | Logout button | Revoke session + cookies; propagate to IdP single-logout | Immediate |
| LIFE-05 | Forced logout (admin) | Security event | Revoke all user sessions globally | Immediate, < 60s propagation |
| LIFE-06 | Tab duplication | User opens new tab | Same session cookie; counted as 1 session, N tabs | — |
| LIFE-07 | WS reconnect | Network blip | Reuse session if < 30s; else re-auth | 30 s |

## 4. Concurrency Model
```text
Assumptions:
- Named claims handlers: 8,000
- Daily active: 55% = 4,400
- Peak active login window: 09:00–11:00 CET
- Dwell time p50 = 18 min, p95 = 55 min
- Tabs per user p95 = 4
- Login burst multiplier on storm day = 3.0×
- Concurrent active sessions at peak = 4,400 × (55 / 120) × 1.6 accommodation factor ≈ 3,200
```

| ID | Parameter | Value | Source |
|---|---|---|---|
| PAR-01 | Named claims handlers | 8,000 | HR system |
| PAR-02 | Daily active % | 55% | 12-month baseline |
| PAR-03 | Login burst multiplier (storm day) | 3.0× | 2024 Helene storm event |
| PAR-04 | Dwell time p95 | 55 min | Analytics 2025 |
| PAR-05 | Tabs per user p95 | 4 | Analytics 2025 |
| PAR-06 | Concurrent active sessions target (peak) | 3,200 | Derived |
| PAR-07 | Concurrent WS connections target | 4,000 | 3,200 × 1.25 (admin + brokers) |

## 5. Capacity and Resource Mapping
| ID | Resource | Per-session cost | Total at peak | Scaling control |
|---|---|---|---|---|
| CAP-01 | App memory | 8 MB | ~26 GB | Fargate autoscale on RSS + CPU |
| CAP-02 | RDS connections | 1 per 40 sessions | 80 | PgBouncer pool 100 |
| CAP-03 | Redis session store | 4 KB | 13 MB | Cluster 3-node + LRU |
| CAP-04 | WS connections | 1 | 4,000 | ALB + sticky; 2 AZs |
| CAP-05 | Downstream claims-service RPS | 0.3 rps per session | ~960 rps | HPA + response cache |

## 6. Test Profile
| ID | Scenario | Load shape | Duration | Pass criteria |
|---|---|---|---|---|
| TEST-01 | Steady peak | Ramp to 3,200 sessions | 60 min | p95 < 600 ms, error rate < 0.5% |
| TEST-02 | Login burst (storm) | 3× login rate for 5 min | 30 min | No 5xx > 0.5%; IdP queue drains < 60s |
| TEST-03 | WS reconnect storm | Drop 50% of 4,000 WS, reconnect in 30s | 30 min | Recovery < 60s; zero missed notifications |
| TEST-04 | Tenant skew | 70% of load on one tenant | 60 min | No node CPU > 85% |
| TEST-05 | Soak | 80% of peak | 8 h | RSS drift < 5%; no handle leaks |

## 7. Observability and Rebaseline Triggers
| ID | Metric | Baseline | Alert threshold | Rebaseline trigger |
|---|---|---|---|---|
| OBS-01 | Concurrent active sessions | 3,200 peak | > 3,800 for 10 min | Monthly if avg > 2,500 |
| OBS-02 | WS concurrent connections | 4,000 peak | > 4,800 for 10 min | Monthly |
| OBS-03 | RDS pool utilization | < 60% | > 85% for 10 min | Quarterly |
| OBS-04 | Dwell time p95 | 55 min | > 75 min | Quarterly |
| OBS-05 | Tabs per user p95 | 4 | > 6 | Quarterly |
| OBS-06 | Login burst multiplier | 3.0× | > 3.5× observed | After each storm event |

## 8. Sign-off
| Role | Name | Date | Status |
|---|---|---|---|
| Product owner | S. Weber | 2026-04-22 | Approved |
| SRE / platform | T. Novak | 2026-04-22 | Approved |
| Architect | R. Chen | 2026-04-22 | Provisional — pending sticky-WS design review |
````
