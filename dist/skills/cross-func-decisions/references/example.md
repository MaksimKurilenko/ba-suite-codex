# Cross-Functional Working Agreements & Delegation Model — Worked Example (reference only)

````markdown
# Cross-Functional Working Agreements & Delegation Model — Claims Program (Product, Eng, Ops, Compliance)

## 1. Metadata
| Field | Value |
|---|---|
| Version | 1.0.0 |
| Effective date | 2026-05-01 |
| Next review | 2026-08-01 |
| Scope | Claims Program — Product, Engineering, Claims Ops, Compliance |
| Owner | M. Kurilenko (Lead BA) |
| Signatories | S. Weber (Product), R. Chen (Eng), L. Ortiz (Ops), N. Abade (Compliance) |
| Evidence base | Q1 retros (3), 12 escalations, SLA misses in architecture review queue |

## 2. Friction Patterns Addressed
| ID | Observed friction | Root cause category | Evidence (incident / ticket / retro) | Target behavior change |
|---|---|---|---|---|
| FR-01 | Architecture review requests sit unanswered for 5+ business days | Missing SLA | Jira queue data Q1 2026 | Initial response within 2 business days |
| FR-02 | Scope changes applied to backlog without decision-log entry | Artefact ownership | Retro 2026-03-15 | No backlog change without linked decision row |
| FR-03 | Compliance consulted after design frozen, forcing rework | Unclear boundaries | Retro 2026-02-28; 2 rework cases | Compliance consult mandatory before design lock on regulated flows |

## 3. Working Agreements (Operational Rules)
| ID | Rule | Actor | Action | Timing / SLA | Enforcement point | Escalation path |
|---|---|---|---|---|---|---|
| WA-01 | Architecture review initial response SLA | Eng architecture lead | Post triage comment + queue position | Within 2 business days | Architecture review intake form | R. Chen → Program Manager |
| WA-02 | Scope change must link to decision log | Product Owner | Create decision row before backlog update | Before backlog change | PR template on backlog board | S. Weber → Steering Committee |
| WA-03 | Compliance consult on regulated flows | BA | Attach compliance sign-off ticket before design lock | Before design review | Design review checklist | N. Abade → Chief Compliance Officer |

## 4. Delegation Model by Decision Category
| ID | Decision category | Example | Delegation level | Who decides | Who must be consulted | Escalation threshold |
|---|---|---|---|---|---|---|
| DL-01 | UI copy and micro-UX | Button labels, error wording | Delegate | BA + Designer | None | Regulated disclosures → N. Abade |
| DL-02 | API contract changes (internal) | Adding optional field | Consult | Eng lead | Consumer team BA | Breaking change → Architecture Review Board |
| DL-03 | Data retention policy | Broker document retention period | Agree | N. Abade + S. Weber | Legal | Regulatory deviation → CCO |
| DL-04 | Cross-team sequencing | Shifting a dependency date | Consult | Program Manager | Affected team leads | Release-date risk → Steering Committee |

## 5. Shared Decision-Log Pattern
| Field | Expectation |
|---|---|
| Record location | Confluence — Claims Program Decision Log (single source) |
| Recorder | BA supporting the originating workstream |
| Publication SLA | Within 1 business day of decision |
| Acknowledgement rule | Named owner of each affected team confirms read within 3 business days |
| Linked artefacts | Backlog epic, BRD section, RAID row, test plan (where applicable) |
| Retention | 3 years; owner: Program Manager |

## 6. Governance Metrics and Review Cadence
| ID | Metric | Definition | Target | Data source | Review forum | Review cadence |
|---|---|---|---|---|---|---|
| M-01 | Decision latency | Days from raise to logged decision | <= 5 business days | Decision log | Program sync | Monthly |
| M-02 | Handoff defect rate | % handoffs rejected by receiver | <= 10% | Jira board | Delivery forum | Bi-weekly |
| M-03 | SLA misses on WA-01 | Count per sprint | 0 | Arch review queue | Architecture Review Board | Sprint review |

## 7. Stop-the-Line and Exception Rules
| ID | Condition | Applies to | Trigger action | Owner | Notification channel |
|---|---|---|---|---|---|
| SL-01 | Security vulnerability or data exposure risk identified | Any stream | Halt merge + escalate within 1 business hour | R. Chen | #claims-security Slack + email to CISO |
| SL-02 | Regulatory deviation proposed | Compliance-adjacent decisions | Halt + route to CCO within 1 business day | N. Abade | Email to CCO |

## 8. Adoption, Instruments, and Rollout Plan
| Instrument | Change required | Owner | Effective date |
|---|---|---|---|
| Architecture review intake form | Add SLA disclaimer + triage field | R. Chen | 2026-05-01 |
| Backlog PR template | Add required decision-log link field | S. Weber | 2026-05-01 |
| Design review checklist | Add compliance sign-off step on regulated flows | M. Kurilenko | 2026-05-01 |
| BA onboarding guide | Add delegation matrix + decision-log section | M. Kurilenko | 2026-05-08 |
````
