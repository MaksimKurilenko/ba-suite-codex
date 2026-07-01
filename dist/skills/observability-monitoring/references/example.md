# Observability & Monitoring Requirements — Online Payments Service (worked example)

## 1. Document header
| Field | Value |
|---|---|
| System / module | Payments service (checkout + refunds) |
| SLA anchors | `sla-availability v1.2` (99.95% monthly), `sla-perf v1.1` (p95 < 800ms) |
| Incident-response structure | 24/7 SRE on-call, 3 tiers (P1 page / P2 chat / P3 ticket) |
| Regulatory context | Overlay 6 — PCI-DSS |
| Version / status | v1.0, draft |

## 2. Critical user journeys (ranked)
| # | Journey | Blast radius | SLA exposure | SLO defined below |
|---|---|---|---|---|
| 1 | Card payment authorization | All purchasing users | 99.95% availability clause | SLO-1, SLO-2 |
| 2 | Refund processing | Support + finance teams | 24h refund commitment | SLO-3 |

## 3. SLOs & error budgets
| SLO ID | Journey | Metric | Target | Window | Baseline | Error budget | Exhaustion consequence |
|---|---|---|---|---|---|---|---|
| SLO-1 | Payment auth | availability | 99.95% | 28d rolling | 99.97% (measured, May) | 21.6 min/28d | Release freeze on payments service until budget recovers |
| SLO-2 | Payment auth | latency p95 | < 800ms | 28d rolling | 620ms (measured, May) | 5% of requests may exceed | Reliability items prioritized over features next sprint |
| SLO-3 | Refund processing | completion within 24h | 99% | 28d rolling | [ASSUMED — no baseline] | 1% of refunds | Manual review process triggered + baseline measurement mandated |

## 4. Alerting
| Alert ID | Trigger condition | Severity | Responder role | Expected action | Routing channel |
|---|---|---|---|---|---|
| AL-1 | SLO-1 burn ≥ 2%/h (fast burn) | P1 | On-call SRE | Engage incident protocol, check gateway + DB failover state | Pager |
| AL-2 | SLO-1 burn ≥ 5%/24h (slow burn) | P2 | On-call SRE | Investigate within 4h, open incident if degradation persists | Chat channel |
| AL-3 | SLO-3 refund queue age > 12h | P2 | Payments product owner | Trigger manual refund review, notify support lead | Chat + ticket |

## 5. Dashboards
| Dashboard | Audience role | Metrics shown | Aggregation / refresh | Decision it supports |
|---|---|---|---|---|
| Payments health | SRE | SLO-1/2 burn rates, gateway error codes, failover state | 1-min, live | Page or not; rollback or not |
| Payments business view | Product owner / sponsor | Auth success rate, refund SLA compliance, volume | Hourly | Feature freeze vs proceed; staffing for refunds |

## 6. Synthetic monitoring
| Path | Check | Frequency | Failure threshold | Alert link |
|---|---|---|---|---|
| Card auth (test card, sandbox amount) | End-to-end auth round-trip | 1 min | 3 consecutive failures | AL-1 |
| Refund API | Synthetic refund on test transaction | 15 min | 2 consecutive failures | AL-3 |

## 7. Audit-relevant monitoring evidence (Overlay 6 — PCI-DSS)
| Evidence | Regime / clause | Retention | [AUDIT] tag |
|---|---|---|---|
| Access logs to cardholder-data systems | PCI-DSS Req 10 | 12 months (3 months immediately available) | [AUDIT] |
| Alert history for payment-auth incidents | PCI-DSS Req 10.6 | 12 months | [AUDIT] |

## 8. Verification approach (for A10)
| Requirement | How verified | Evidence expected |
|---|---|---|
| SLO-1 | Load test at 2x peak + failover drill | Test report with availability measurement |
| AL-1 | Chaos drill: induced gateway failure | Alert fired ≤ 60s, responder paged, action log |
| Synthetic auth | Disable sandbox gateway for 5 min | 3-failure detection + AL-1 trigger recorded |

## 9. Constraints & assumptions
- Existing tooling: Prometheus + Grafana + PagerDuty (constraint — requirements are tool-neutral)
- [ASSUMED] Refund baseline will be measured during first 28-day window post-launch

## 10. Open items
| Item | Owner | Due |
|---|---|---|
| Confirm refund SLA commitment with finance | BA (M. Ivanova) | 2026-04-01 |
| Establish SLO-3 baseline | SRE lead | first 28d post-launch |
