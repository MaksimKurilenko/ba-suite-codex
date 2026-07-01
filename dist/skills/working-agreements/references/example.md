# BA Team Working Agreement — Worked Example (reference only)

````markdown
# BA Team Working Agreement — Claims Program BA Team

## 1. Metadata
| Field | Value |
|---|---|
| Version | 1.0.0 |
| Effective date | 2026-05-01 |
| Next review | 2026-11-01 |
| Team / program | Claims Program — 6 BAs across FNOL, Settlement, Broker streams |
| Owner | M. Kurilenko (Lead BA) |
| Signatories | 6 BAs, PO, Delivery PM |
| Evidence base | Q1 retros (3), onboarding feedback from 2 new BAs, 4 duplicate-artefact incidents |

## 2. Coordination Failures Addressed
| ID | Observed failure | Category | Evidence | Target outcome |
|---|---|---|---|---|
| CF-01 | BRD exists in both Confluence and Notion with divergent content | Tool drift | Audit 2026-04 — 3 BRDs affected | Single source; Notion sunset |
| CF-02 | Stakeholder review requests sit 5+ days without BA response | Response-time | Ticket log Q1 | Response within 2 business days |
| CF-03 | New BA unclear which templates are mandatory | Standards inconsistency | Onboarding survey 2026-03 | Onboarding doc + templates catalog |
| CF-04 | FNOL and Settlement streams duplicate stakeholder interviews | Coverage ambiguity | 2 incidents Q1 | Stream ownership + cross-stream dependency review |

## 3. Working Agreements (Behavioural Rules)
| ID | Rule | Actor | Trigger / situation | Expected behaviour | Response SLA | Enforcement point |
|---|---|---|---|---|---|---|
| WA-01 | Single source of truth | All BAs | Creating requirements doc | Create in Confluence; never in Notion | N/A | BRD template |
| WA-02 | Stakeholder response SLA | All BAs | Stakeholder review request | Acknowledge + provide path | Within 2 business days | BA sync check |
| WA-03 | Mandatory template use | All BAs | Starting a BRD / interview record | Use canonical template from catalog | N/A | PR review on merge |
| WA-04 | Cross-stream dependency flag | All BAs | Work touches another stream | Raise dependency row in cross-stream board | Same day | Weekly dependency review |
| WA-05 | Decision log entry | BA supporting decision | Decision made in workshop | Log within 1 business day | <= 1 business day | Decision log audit |

## 4. Coordination Cadence
| ID | Ceremony | Purpose | Participants | Inputs | Outputs | Frequency |
|---|---|---|---|---|---|---|
| C-01 | BA team sync | Alignment + blockers | 6 BAs + Lead | Sprint board + dependency list | Actions + updated blockers | Weekly Mon 09:30 |
| C-02 | Cross-stream dependency review | Surface/resolve dependencies | Stream BAs + PM | Dependency board | Resolved items + escalations | Weekly Thu 14:00 |
| C-03 | Standards calibration | Template + quality review | All BAs | Recent artefacts | Template updates + re-work items | Monthly |
| C-04 | BA office hours | Ad-hoc support, onboarding Qs | BA Lead + attendees | Open Qs | Answered Qs + follow-up | Weekly Wed 16:00 |

## 5. Artefact Governance Model
| Artefact class | Source of truth | Linking rule | Freshness SLA | Reviewer | Owner |
|---|---|---|---|---|---|
| BRDs | Confluence — Claims BA space | Link only; no copies | Reviewed quarterly | BA Lead | Author BA |
| Decision log | Confluence — Decision Log page | Linked from backlog + BRDs | Entries within 1 day of decision | Program PM | BA on stream |
| Interview records | Confluence — Evidence space | Linked from requirement candidates | N/A (immutable post-sign-off) | BA Lead | Interviewer |
| Templates | Confluence — Templates catalog | Canonical only | Reviewed per standards calibration | BA Lead | BA Lead |

## 6. Handoff and Acceptance Practices
| ID | Handoff type | Producer | Consumer | Acceptance criteria | Rejection path |
|---|---|---|---|---|---|
| H-01 | BRD → Dev | BA | Tech Lead | Checklist signed: scope clear, AC present, NFR tagged, decision links | Return with comments; BA re-submits within 3 business days |
| H-02 | Story → Sprint | BA | Delivery team | DoR met: AC, deps, assumptions, estimates | Defer to refinement; re-queue in ≤ 1 sprint |
| H-03 | Workshop → Follow-up | Facilitator | All attendees + artefact owners | Outcomes note circulated + correction window open | Correction window extended; facilitator reconciles |

## 7. Health Metrics and Review
| ID | Metric | Definition | Target | Data source | Review forum |
|---|---|---|---|---|---|
| M-01 | Duplicate artefact rate | % BRDs with mirror in Notion/SharePoint | <= 5% | Quarterly audit | Standards calibration |
| M-02 | Stakeholder response time | Median days from request to BA response | <= 2 business days | Ticket log | BA sync |
| M-03 | Decision log latency | Median days from decision to log entry | <= 1 business day | Decision log | BA sync |
| M-04 | Onboarding ramp | Days for new BA to deliver first accepted artefact | <= 20 | Onboarding tracker | Monthly with BA Lead |

## 8. Onboarding and Support
| Item | Description | Owner | Delivery format | Completion check |
|---|---|---|---|---|
| Orientation doc | Navigation of tools, agreements, templates catalog | BA Lead | Confluence page + 60-min buddy session day 1 | Signed by new BA within 5 working days |
| Templates walkthrough | Live demo of canonical templates | Senior BA (rotating) | 45-min session week 1 | Attended + questions captured |
| Shadow pairing | Pair with senior BA on active stream | BA Lead | 2 weeks pairing | First solo artefact reviewed + accepted |
````
