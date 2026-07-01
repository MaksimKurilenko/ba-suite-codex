# Feature Toggle Specification — Output Template (customize per project)

Every feature-toggle specification must be rendered in the exact structure below, in this order, using these headings. Tables and fenced code blocks are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Feature Toggle Specification — <Feature or Release>

## 1. Metadata
| Field | Value |
|---|---|
| Feature / release | <name> |
| Toggle platform | <LaunchDarkly / Unleash / ConfigCat / internal> |
| Environments | <dev / qa / staging / prod> |
| Audience | <Product / Dev / Ops / Compliance> |
| Author | <name, role> |
| Version / date | <vX.Y, YYYY-MM-DD> |

## 2. Toggle Register
| ID | Toggle key | Purpose | Type | Default | Owner | Created | Expected retirement |
|---|---|---|---|---|---|---|---|
| TOG-01 | <snake_case_key> | <1 line> | <release / experiment / permission / ops kill-switch / rollout> | <off / on> | <name> | <YYYY-MM-DD> | <YYYY-MM-DD> |

## 3. Toggle Configuration
```json
{
  "key": "<snake_case_key>",
  "type": "release",
  "default": false,
  "owner": "<team>",
  "created": "2026-04-22",
  "expires": "2026-07-22",
  "targeting": {
    "environment_overrides": { "dev": true, "qa": true, "prod": false },
    "rollout": [
      { "segment": "internal_users", "variation": true },
      { "segment": "tenant:acme", "variation": true },
      { "segment": "default", "variation": false, "percent": 0 }
    ]
  },
  "kill_switch": true
}
```

## 4. Rollout Plan
| ID | Stage | Audience | % traffic | Entry criteria | Exit criteria | Owner |
|---|---|---|---|---|---|---|
| ROL-01 | Internal | Employees | 100% of segment | Feature flag on in staging | 48h error rate < 0.1% | Eng |
| ROL-02 | Canary | 1 tenant | 100% of tenant | ROL-01 exit | 7 days error rate < 0.5% | Product |
| ROL-03 | Ring 1 | 10% of tenants | 10% | ROL-02 exit | 7 days stable | Product |
| ROL-04 | Ring 2 | 50% of tenants | 50% | ROL-03 exit | 7 days stable | Product |
| ROL-05 | GA | 100% | 100% | ROL-04 exit | — | Product |

## 5. Rollback / Kill-Switch
| ID | Trigger | Action | Time-to-effect | Owner | Notification |
|---|---|---|---|---|---|
| KIL-01 | Error rate > 2% for 5 min | Toggle off globally | < 60s (cache TTL) | Ops | Slack + PagerDuty |
| KIL-02 | p95 latency > 1.5× baseline for 10 min | Toggle off for affected tenants | < 60s | Ops | Slack |
| KIL-03 | Data-integrity alert | Toggle off + data reconciliation job | < 60s toggle + async | Platform | PagerDuty |

## 6. Monitoring and Evidence
| ID | Signal | Threshold | Dashboard | Owner |
|---|---|---|---|---|
| MON-01 | Error rate | < 0.5% | <link> | Ops |
| MON-02 | p95 latency | < <ms> | <link> | Ops |
| MON-03 | Toggle evaluation count | Baseline ± 10% | <link> | Eng |
| MON-04 | Adoption % | Per rollout stage | <link> | Product |

## 7. Retirement Plan
| ID | Condition | Cleanup step | Owner | Due date |
|---|---|---|---|---|
| RET-01 | ROL-05 stable for 14 days | Remove toggle from code | Eng | <YYYY-MM-DD> |
| RET-02 | Toggle removed | Delete flag in platform | Ops | <YYYY-MM-DD> |
| RET-03 | Toggle removed | Update docs + RTM | BA | <YYYY-MM-DD> |
| RET-04 | Expiry reached without retirement | Auto-alert to owner | Platform | Continuous |

## 8. Sign-off
| Role | Name | Date | Status |
|---|---|---|---|
| Product owner | <name> | <YYYY-MM-DD> | <approved / provisional> |
| Engineering lead | <name> | <YYYY-MM-DD> | <approved / provisional> |
| Ops / SRE | <name> | <YYYY-MM-DD> | <approved / provisional> |
````
