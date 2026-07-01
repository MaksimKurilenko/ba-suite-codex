# Peak-Hour Load Model — Output Template (customize per project)

Every peak-hour load model must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Peak-Hour Load Model — <Service / Event Name>

## 1. Metadata
| Field | Value |
|---|---|
| Scope | <service / capability / journey> |
| Peak type | <business event / seasonal / geographic / login storm / batch overlay> |
| Peak anchor | <e.g., Monday 08:00-10:00 CET; quarter-end batch Day+1> |
| Unit of demand | <req/s, tx/s, sessions concurrent> |
| Evidence basis | <historical analytics id + campaign plan + contract constraints> |
| Owner | <name, role> |
| Reviewed on | <YYYY-MM-DD> |

## 2. Peak Timing Phases
| Phase | Duration (min) | Load shape | Start req/s | Peak req/s | End req/s | Key driver |
|---|---|---|---|---|---|---|
| Ramp-up | <N> | linear / sigmoid | <N> | <N> | <N> | <driver> |
| Plateau | <N> | steady | <N> | <N> | <N> | <driver> |
| Decay | <N> | linear / exp | <N> | <N> | <N> | <driver> |
| Backlog recovery | <N> | diminishing | <N> | <N> | <N> | <driver> |

## 3. Concurrency and Contention Overlay
| Contributor | Unit | Steady | Peak | Overlay window (min) | Contention impact |
|---|---|---|---|---|---|
| Interactive sessions | concurrent users | <N> | <N> | <N> | <e.g., doubles DB reads> |
| Scheduled job | jobs/min | <N> | <N> | <N> | <competes for DB CPU> |
| Client retry amplification | multiplier | x1.00 | x1.25 | <N> | <adds <N> req/s> |
| Cache miss storm | % misses | <%> | <%> | <N> | <+<N> req/s to origin> |

## 4. Burst Intensity Profile
| Metric | Unit | Steady | Peak | p99 short burst (5 s) | Notes |
|---|---|---|---|---|---|
| Requests | req/s | <N> | <N> | <N> | <jitter source> |
| Concurrent users | users | <N> | <N> | <N> | |
| DB QPS | queries/s | <N> | <N> | <N> | |
| Async queue enqueue rate | msgs/s | <N> | <N> | <N> | |

## 5. Dependency Operating Windows
| Dependency | Limit | Unit | Peak-window conflict | Mitigation |
|---|---|---|---|---|
| <partner API> | <N> | req/s | <yes/no + overlap description> | <throttle / queue / pre-warm> |

## 6. Derived Peak Test Profile
| Phase | Target RPS | Duration (min) | Mix | Pass criteria |
|---|---|---|---|---|
| Ramp-up | <N> | <N> | <mix> | p95 <= <N ms>; 5xx < 0.1% |
| Plateau | <N> | <N> | <mix> | p95 <= <N ms>; 5xx < 0.1% |
| Burst (p99) | <N> | <5> | <mix> | no 5xx spike > 0.5%; scale within <N s> |
| Recovery | <N> | <N> | <mix> | queue age p99 <= <N s> |

## 7. Readiness Signals and Mitigations
| ID | Signal / action | Pre-peak window | Threshold / target |
|---|---|---|---|
| SIG-01 | Pre-warm cache + warm-start tasks | T-60 min | min=<N> tasks ready, cache hit >= <%> |
| MIT-01 | Throttle lever | During peak | engage at CPU > <%> for <N min> |
````
