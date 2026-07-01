# Observability & Monitoring Requirements — <System / Module>

## 1. Document header
| Field | Value |
|---|---|
| System / module | <name> |
| SLA anchors | <links to sla-perf / sla-availability artifacts + versions> |
| Incident-response structure | <on-call rotation / escalation tiers reference> |
| Regulatory context | <none / Overlay 6 regime(s)> |
| Version / status | <vX.Y, draft/reviewed/approved> |

## 2. Critical user journeys (ranked)
| # | Journey | Blast radius | SLA exposure | SLO defined below |
|---|---|---|---|---|
| 1 | <e.g., checkout payment> | <users affected on failure> | <SLA clause> | SLO-1 |

## 3. SLOs & error budgets
| SLO ID | Journey | Metric | Target | Window | Baseline | Error budget | Exhaustion consequence |
|---|---|---|---|---|---|---|---|
| SLO-1 | | latency p95 / availability / error rate / freshness | | 28d rolling | <measured value or [ASSUMED — no baseline]> | <allowed bad minutes/requests> | <release freeze / reliability sprint> |

## 4. Alerting
| Alert ID | Trigger condition (burn rate / threshold) | Severity | Responder role | Expected action | Routing channel |
|---|---|---|---|---|---|
| AL-1 | <e.g., 2% budget burn in 1h> | P1/P2/P3 | <on-call SRE / product owner> | <specific action> | <pager / chat / ticket> |

## 5. Dashboards
| Dashboard | Audience role | Metrics shown | Aggregation / refresh | Decision it supports |
|---|---|---|---|---|
| <ops health> | <SRE> | | | <page or not / rollback or not> |

## 6. Synthetic monitoring
| Path | Check | Frequency | Failure threshold | Alert link |
|---|---|---|---|---|
| <critical path with low organic traffic> | | | | AL-x |

## 7. Audit-relevant monitoring evidence (Overlay 6 only)
| Evidence | Regime / clause | Retention | [AUDIT] tag |
|---|---|---|---|

*(Write "Not applicable — no regulated regime active" if empty.)*

## 8. Verification approach (for A10)
| Requirement | How verified | Evidence expected |
|---|---|---|
| SLO-1 | <load test / chaos drill / log review> | |

## 9. Constraints & assumptions
- <tooling landscape constraints — informational, not requirements>
- <assumptions with [ASSUMED] labels>

## 10. Open items
| Item | Owner | Due |
|---|---|---|
