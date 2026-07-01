# Peak-Hour Load Model — Worked Example (reference only)

````markdown
# Peak-Hour Load Model — Claims Portal Monday 08:00-10:00 CET (Renewal Window)

## 1. Metadata
| Field | Value |
|---|---|
| Scope | Claims Portal API + web SPA (POST /claims, GET /claims, login) |
| Peak type | Weekly business event (Monday renewal push) overlaid with login storm |
| Peak anchor | Mon 08:00-10:00 CET, year-round, intensified in Q3 |
| Unit of demand | HTTP requests per second (req/s) |
| Evidence basis | 12 months access-log analytics `api-2025`; broker contract B-117; campaign calendar Q3-26 |
| Owner | R. Chen, Service Owner |
| Reviewed on | 2026-04-22 |

## 2. Peak Timing Phases
| Phase | Duration (min) | Load shape | Start req/s | Peak req/s | End req/s | Key driver |
|---|---|---|---|---|---|---|
| Ramp-up | 30 (07:30-08:00) | sigmoid | 120 | 480 | 480 | Login storm as workday begins |
| Plateau | 90 (08:00-09:30) | steady | 480 | 620 | 520 | Broker renewals + claim submissions |
| Decay | 60 (09:30-10:30) | linear | 520 | 260 | 260 | Demand dissipates into business hours |
| Backlog recovery | 45 (10:30-11:15) | diminishing | 260 | 260 | 220 | Async enrichment queue drain |

## 3. Concurrency and Contention Overlay
| Contributor | Unit | Steady | Peak | Overlay window (min) | Contention impact |
|---|---|---|---|---|---|
| Interactive sessions | concurrent users | 1,800 | 4,800 | 120 | Doubles DB reads; session cache pressure |
| Nightly batch tail | jobs/min | 0 | 35 | 15 (08:00-08:15) | Competes with API for DB CPU, ~12% CPU uplift |
| Client retry amplification | multiplier | x1.00 | x1.15 | full plateau | +93 req/s at 620 peak |
| Cache miss storm (cold cache at 08:00) | % misses | 28% | 55% | 10 (08:00-08:10) | +180 req/s to origin DB |
| Partner FNOL callbacks | req/s | 8 | 45 | 90 | Competes for partner rate-limit budget |

## 4. Burst Intensity Profile
| Metric | Unit | Steady | Peak | p99 short burst (5 s) | Notes |
|---|---|---|---|---|---|
| Requests | req/s | 260 | 620 | 880 | Login micro-bursts at minute :00 |
| Concurrent users | users | 1,800 | 4,800 | 5,400 | |
| DB QPS | queries/s | 1,050 | 2,400 | 3,300 | Reads 6:1 vs writes at peak |
| Async queue enqueue rate | msgs/s | 45 | 140 | 210 | `claim-enrichment` topic |
| Document downloads | req/s | 45 | 180 | 260 | S3 Transfer Acceleration on |

## 5. Dependency Operating Windows
| Dependency | Limit | Unit | Peak-window conflict | Mitigation |
|---|---|---|---|---|
| Partner FNOL API | 120 | req/s | Yes — overlaps full plateau | Queue-smoothing; cap outbound at 100 req/s |
| IdP token introspection | 200 | req/s | Yes — login storm at T-0 | 60 s token cache; pre-warm login probes |
| Aurora primary (writes) | 400 | conns | No | Pool tuned; monitor |
| Partner scoring webhook | 60 | req/s | Partial (plateau) | Async + retry with jitter (base 500 ms, cap 10 s) |
| Email notification service | 500 | msgs/min | No | Notifications async, no user blocking |

## 6. Derived Peak Test Profile
| Phase | Target RPS | Duration (min) | Mix | Pass criteria |
|---|---|---|---|---|
| Ramp-up | 120 -> 480 sigmoid | 30 | 7:1 read:write | p95 <= 500 ms; 5xx < 0.1%; scale-out < 4 min |
| Plateau | 620 | 90 | 6:1 read:write | p95 <= 500 ms; 5xx < 0.1% sustained |
| Burst (p99, 5 s) | 880 | 5 per minute :00 for 10 min | 5:1 | No 5xx spike > 0.5%; queue age p99 <= 30 s |
| Stress overlay | +15% retry amplification | 30 | 5:1 | No collapse; LVR-01 fires at CPU > 85% |
| Recovery | 260 | 45 | 4:1 | Queue age p99 <= 60 s; no data loss |

## 7. Readiness Signals and Mitigations
| ID | Signal / action | Pre-peak window | Threshold / target |
|---|---|---|---|
| SIG-01 | Scheduled warm-up | T-15 min (07:45) | min=24 tasks ready by 07:55 |
| SIG-02 | Cache pre-warm script | T-30 min | Cache hit >= 70% by 08:00 |
| SIG-03 | Partner FNOL dry-run | T-10 min | Response time p95 <= 300 ms |
| MIT-01 | Throttle anonymous reads | During peak | Engage at app CPU > 85% for 5 min |
| MIT-02 | Read-only mode | During peak | Engage at DB conn > 95% for 2 min |
| MIT-03 | Live-event watchtower | Plateau | SRE on-call + product owner on Slack bridge 07:45-10:30 |
````
