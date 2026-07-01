# BA Delegation Model & Task Board Design — Output Template (customize per project)

Every RACI + task-boards deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# BA Delegation Model & Task Board Design — <BA Team / Program>

## 1. Metadata
| Field | Value |
|---|---|
| Team / program | <scope> |
| Version | <semver> |
| Effective date | <YYYY-MM-DD> |
| Next review | <YYYY-MM-DD> |
| Owner | <BA Lead name> |
| Task board tool | <Jira / Trello / Miro board> |
| Review cadence | <weekly / sprint> |

## 2. BA Work Inventory
| ID | Work category | Description | Typical volume / cadence | Risk tier |
|---|---|---|---|---|
| WI-01 | <Execution> | <e.g., BRD authoring> | <2 BRDs/sprint> | <H/M/L> |
| WI-02 | <Decision support> | <e.g., option papers for steering> | <2/month> | <H> |
| WI-03 | <Stakeholder facing> | <interviews, workshops> | <weekly> | <M> |
| WI-04 | <Governance> | <compliance evidence, audit prep> | <quarterly> | <H> |
| WI-05 | <Coaching> | <mentoring, onboarding> | <monthly> | <L> |

## 3. Delegation Plan (Delegate-Ready Units)
| ID | Deliverable unit | Owner (RACI-01) | Accountable (RACI-02) | Output format | Definition of Done | Risk tier | Checkpoints |
|---|---|---|---|---|---|---|---|
| DU-01 | <e.g., FNOL BRD v1.4> | <BA name> | <BA Lead> | <Confluence page> | <AC signed + reviewer sign-off + RTM linked> | <H/M/L> | <pre-stakeholder review + pre-merge> |

## 4. RACI for BA Activities and Artefacts
| Activity / artefact | BA (delegate) | BA Lead | PO | Stakeholder SME | Program PM |
|---|---|---|---|---|---|
| BRD authoring | R | A | C | C | I |
| Interview record | R | A | I | C | I |
| Workshop facilitation | R | A | C | C | C |
| Decision log entry | R | A | C | I | I |
| Audit evidence pack | C | R + A | I | C | I |

## 5. Empowerment Rules
| ID | Decision category | Delegate may decide? | Requires checkpoint? | Must escalate if |
|---|---|---|---|---|
| EM-01 | <wording / micro-UX> | Yes | No | <regulated disclosure implicated> |
| EM-02 | <scope shift within signed BRD> | No | Yes — BA Lead review | <any scope shift proposed> |
| EM-03 | <AC detail> | Yes | Yes — PO sign-off | <changes priority> |

## 6. Task Board Design
| Column / state | Meaning | Entry criteria | Exit criteria | WIP limit |
|---|---|---|---|---|
| Intake | New work not yet triaged | Request submitted via intake form | Triaged + risk tier assigned | <e.g., 5> |
| In Progress | Actively worked | Owner assigned + DoD visible | DoD met + ready for review | <per BA: 2> |
| In Review | Checkpoint or stakeholder review | Draft complete | Reviewer sign-off | 3 |
| Blocked | Cannot progress | Named blocker + owner | Blocker resolved | N/A — each row flagged |
| Done | Complete | DoD signed | Archive after 30 days | N/A |

Board conventions:
- Each card carries: owner, accountable, risk tier, due date, checkpoint list, blocker tag if applicable.
- Colour or tag by risk tier (H / M / L).
- Stale-in-Review cards (> SLA days) surfaced at weekly review.

## 7. Handoff Protocol
| ID | Handoff type | Producer | Consumer | Context transferred | Evidence attached | Acceptance check |
|---|---|---|---|---|---|---|
| HO-01 | <BA → PO for sign-off> | <BA> | <PO> | <business goal, stakeholders, open risks, dependencies, example of acceptable quality> | <draft + evidence log link> | <PO confirms scope understood within 2 business days> |

## 8. Delegation Health Metrics and Review
| ID | Metric | Definition | Target | Data source | Review forum |
|---|---|---|---|---|---|
| DM-01 | Rework rate | % artefacts requiring rework after review | <= 10% | Board data | BA sync weekly |
| DM-02 | Missed checkpoints | Count per sprint | 0 | Board data | BA sync weekly |
| DM-03 | Stale-in-Review rate | Cards > 3 business days in Review | <= 2 per sprint | Board query | BA sync |
| DM-04 | Empowerment override rate | Cases where delegate had to escalate despite having authority | Trend down | Retro notes | Monthly retro |
````
