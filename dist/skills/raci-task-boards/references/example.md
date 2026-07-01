# BA Delegation Model & Task Board Design — Worked Example (reference only)

````markdown
# BA Delegation Model & Task Board Design — Claims Program BA Team

## 1. Metadata
| Field | Value |
|---|---|
| Team / program | Claims Program BA Team (6 BAs + BA Lead) |
| Version | 1.0.0 |
| Effective date | 2026-05-01 |
| Next review | 2026-08-01 |
| Owner | M. Kurilenko (Lead BA) |
| Task board tool | Jira — board `CLAIMS-BA-OPS` |
| Review cadence | Weekly Mon 09:30 + sprint review |

## 2. BA Work Inventory
| ID | Work category | Description | Typical volume / cadence | Risk tier |
|---|---|---|---|---|
| WI-01 | Execution | BRD authoring, AC drafting, story refinement | 2 BRDs + 10 stories/sprint | M |
| WI-02 | Decision support | Option papers, ADR drafts, trade-off matrices | 2/month | H |
| WI-03 | Stakeholder facing | Interviews, workshops, validation sessions | 3 sessions/week | M |
| WI-04 | Governance | Compliance evidence, audit prep, RTM maintenance | Quarterly + on-trigger | H |
| WI-05 | Coaching | Mentoring junior BAs, onboarding support | Monthly (structured) + weekly ad-hoc | L |

## 3. Delegation Plan (Delegate-Ready Units)
| ID | Deliverable unit | Owner | Accountable | Output format | Definition of Done | Risk tier | Checkpoints |
|---|---|---|---|---|---|---|---|
| DU-01 | FNOL BRD v1.4 | BA-02 | M. Kurilenko | Confluence page in template | AC signed; RTM linked; reviewer sign-off; compliance C consulted | M | Pre-PO review (Sprint 24.4 mid); pre-merge |
| DU-02 | SSO trade-off ADR | BA-04 | M. Kurilenko | ADR in Architecture Decision Log | ARB review complete; decision row logged | H | Pre-ARB draft; post-ARB ratification note |
| DU-03 | Broker prioritization workshop | BA-04 | M. Kurilenko | Workshop pack + outcomes note | Pack reviewed by BA Lead; outcomes circulated + correction window closed | M | Pack review; session dry-run |
| DU-04 | Q2 audit evidence pack | BA-03 | M. Kurilenko | SharePoint library | Compliance sign-off; RTM cross-referenced | H | Mid-review; final review |
| DU-05 | Broker user interview set (5 sessions) | BA-06 | M. Kurilenko | Interview records in template | All 5 recorded; evidence log updated; contradictions routed | M | Post-session 2 (calibration) |

## 4. RACI for BA Activities and Artefacts
| Activity / artefact | Delegate BA | BA Lead | PO | Stakeholder SME | Program PM |
|---|---|---|---|---|---|
| BRD authoring | R | A | C | C | I |
| Interview record | R | A | I | C | I |
| Workshop facilitation | R | A | C | C | C |
| Decision log entry | R | A | C | I | I |
| RTM maintenance | R | A | I | I | I |
| Audit evidence pack | C | R+A | I | C | I |
| Backlog refinement prep | R | I | A | I | C |

## 5. Empowerment Rules
| ID | Decision category | Delegate may decide? | Requires checkpoint? | Must escalate if |
|---|---|---|---|---|
| EM-01 | Wording / micro-UX | Yes | No | Regulated disclosure or privacy notice implicated |
| EM-02 | Scope shift within signed BRD | No | Yes — BA Lead + PO | Always — trigger CR process |
| EM-03 | AC detail (within signed scope) | Yes | Yes — PO sign-off pre-merge | Priority or value changes |
| EM-04 | Workshop agenda | Yes | No | Session involves steering-level decision |
| EM-05 | Interview question list | Yes | No | Regulated or sensitive topic area |
| EM-06 | ADR recommendation | Yes | Yes — BA Lead pre-ARB | None (delegate presents at ARB) |

## 6. Task Board Design
| Column / state | Meaning | Entry criteria | Exit criteria | WIP limit |
|---|---|---|---|---|
| Intake | New work not yet triaged | Request submitted via intake form; risk tier TBD | Triaged + risk tier + owner assigned | 5 |
| Ready | Triaged, awaiting start | DoD visible on card; owner confirmed | Owner pulls card | 6 |
| In Progress | Actively worked | Owner + DoD visible | DoD met; ready for review | 2 per BA |
| In Review | Checkpoint or stakeholder review | Draft complete; reviewer named | Reviewer sign-off | 3 |
| Blocked | Cannot progress | Named blocker + unblock owner | Blocker resolved or escalated | N/A — flagged |
| Done | Complete | DoD signed | Archived after 30 days | N/A |

Board conventions:
- Card fields: owner, accountable, risk tier (color: H=red / M=amber / L=green), due date, checkpoint list, blocker tag if applicable, link to destination artefact.
- Stale-in-Review > 3 business days surfaced at Monday sync.
- Governance-risk (H-tier) items require BA Lead review checkpoint before `In Review → Done`.

## 7. Handoff Protocol
| ID | Handoff type | Producer | Consumer | Context transferred | Evidence attached | Acceptance check |
|---|---|---|---|---|---|---|
| HO-01 | BA → PO for AC sign-off | Delegate BA | PO | Business goal; stakeholders; open risks; dependencies; sample acceptable AC | Draft story + evidence log link + test case stubs | PO confirms within 2 business days |
| HO-02 | BA → Eng for build | Delegate BA | Tech Lead | BRD; AC; NFRs; decision links; assumptions; dependencies | BRD v signed + RTM | Tech Lead checklist signed |
| HO-03 | BA → Compliance for audit | BA-03 | N. Abade | Scope of audit; regulatory references; evidence trail | Evidence pack + index | Compliance sign-off |
| HO-04 | Outgoing BA → Incoming BA (handover) | Departing BA | Receiving BA | Stream context; stakeholder map; open items; commitments; artefact pointers | Handover doc + 1 shadowing week | Receiving BA confirms + first solo artefact accepted |

## 8. Delegation Health Metrics and Review
| ID | Metric | Definition | Target | Data source | Review forum |
|---|---|---|---|---|---|
| DM-01 | Rework rate | % artefacts requiring rework after review | <= 10% | Jira board | BA sync weekly |
| DM-02 | Missed checkpoints | Count per sprint | 0 | Jira board | BA sync weekly |
| DM-03 | Stale-in-Review rate | Cards > 3 business days in Review | <= 2 per sprint | Jira query | BA sync |
| DM-04 | Empowerment override rate | Cases where delegate escalated despite authority | Trend down quarter over quarter | Retro notes | Monthly retro |
| DM-05 | Handover acceptance | First solo artefact accepted within 20 days | >= 80% | Onboarding tracker | Monthly with BA Lead |
````
