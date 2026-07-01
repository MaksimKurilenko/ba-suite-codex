# Feature Toggle Specification — Worked Example (reference only)

````markdown
# Feature Toggle Specification — Claims Portal: New FNOL Form

## 1. Metadata
| Field | Value |
|---|---|
| Feature / release | First-Notice-Of-Loss redesigned form |
| Toggle platform | LaunchDarkly |
| Environments | dev, qa, staging, prod |
| Audience | Product, Eng, Ops |
| Author | M. Kurilenko, BA |
| Version / date | v1.0, 2026-04-22 |

## 2. Toggle Register
| ID | Toggle key | Purpose | Type | Default | Owner | Created | Expected retirement |
|---|---|---|---|---|---|---|---|
| TOG-01 | claims_fnol_v2_enabled | Gate new FNOL form | release | off | Claims Product | 2026-04-22 | 2026-07-22 |
| TOG-02 | claims_fnol_v2_kill_switch | Emergency disable | ops kill-switch | on | Ops | 2026-04-22 | With TOG-01 |
| TOG-03 | claims_fnol_v2_ab_variant | A/B of summary screen | experiment | off | Claims Product | 2026-05-01 | 2026-06-15 |

## 3. Toggle Configuration
```json
{
  "key": "claims_fnol_v2_enabled",
  "type": "release",
  "default": false,
  "owner": "claims-product",
  "created": "2026-04-22",
  "expires": "2026-07-22",
  "targeting": {
    "environment_overrides": { "dev": true, "qa": true, "staging": true, "prod": false },
    "rollout": [
      { "segment": "employees", "variation": true },
      { "segment": "tenant:acme-pilot", "variation": true },
      { "segment": "default", "variation": false, "percent": 0 }
    ]
  },
  "kill_switch": true
}
```

## 4. Rollout Plan
| ID | Stage | Audience | % traffic | Entry criteria | Exit criteria | Owner |
|---|---|---|---|---|---|---|
| ROL-01 | Internal dogfood | Claims employees | 100% of employees | Staging green, UAT sign-off | 48h error rate < 0.1%, 50 submitted claims | Eng |
| ROL-02 | Canary — Acme pilot | 1 tenant | 100% of acme-pilot | ROL-01 exit | 7 days error rate < 0.5%, NPS ≥ baseline | Claims Product |
| ROL-03 | Ring 1 | 10% of tenants | 10% | ROL-02 exit | 7 days stable, no P1 | Claims Product |
| ROL-04 | Ring 2 | 50% of tenants | 50% | ROL-03 exit | 7 days stable | Claims Product |
| ROL-05 | GA | 100% | 100% | ROL-04 exit | — | Claims Product |

## 5. Rollback / Kill-Switch
| ID | Trigger | Action | Time-to-effect | Owner | Notification |
|---|---|---|---|---|---|
| KIL-01 | Submit error rate > 2% for 5 min | Flip TOG-02 off globally | < 60s (LD cache TTL) | SRE on-call | PagerDuty + #claims-ops |
| KIL-02 | p95 submit latency > 3s for 10 min | Flip TOG-01 off for affected tenants | < 60s | SRE on-call | #claims-ops |
| KIL-03 | Duplicate claim IDs detected | Flip TOG-02 off + reconcile job RB-308 | < 60s toggle + job async | Platform | PagerDuty |
| KIL-04 | Compliance alert (PII leak) | Flip TOG-02 off + incident response | < 60s | Compliance on-call | Exec page |

## 6. Monitoring and Evidence
| ID | Signal | Threshold | Dashboard | Owner |
|---|---|---|---|---|
| MON-01 | Submit error rate | < 0.5% | Grafana/claims-fnol-v2 | SRE |
| MON-02 | p95 submit latency | < 2000 ms | Grafana/claims-fnol-v2 | SRE |
| MON-03 | Flag evaluation count | Baseline ± 10% | LaunchDarkly dash | Eng |
| MON-04 | Adoption % by tenant | Per rollout stage | Looker/fnol-adoption | Product |
| MON-05 | Duplicate claim-ID rate | 0 | Datadog | Platform |

## 7. Retirement Plan
| ID | Condition | Cleanup step | Owner | Due date |
|---|---|---|---|---|
| RET-01 | ROL-05 stable for 14 days | Remove if-flag branches from code; delete old FNOL form module | Eng | 2026-07-15 |
| RET-02 | TOG-01 removed from code | Delete flag in LaunchDarkly | Ops | 2026-07-22 |
| RET-03 | TOG-01 removed | Update RTM; close tech-debt ticket TD-812 | BA | 2026-07-22 |
| RET-04 | Expiry 2026-07-22 reached | Auto-alert to claims-product and SRE | Platform | 2026-07-22 |
| RET-05 | TOG-03 experiment concluded | Archive result; retire flag | Claims Product | 2026-06-15 |

## 8. Sign-off
| Role | Name | Date | Status |
|---|---|---|---|
| Product owner | S. Weber | 2026-04-22 | Approved |
| Engineering lead | R. Chen | 2026-04-22 | Approved |
| Ops / SRE | T. Novak | 2026-04-22 | Provisional — pending runbook RB-308 finalisation |
````
