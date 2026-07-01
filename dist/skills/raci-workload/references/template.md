# RACI + Workload Analysis — Output Template (customize per project)

Every RACI + workload deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# RACI + Workload Analysis — <Team / Scope>

## 1. Metadata
| Field | Value |
|---|---|
| Team / scope | <name> |
| Analysis version | <semver> |
| As-of date | <YYYY-MM-DD> |
| Time horizon | <sprint range / weeks> |
| Effort unit | <hours/week OR FTE fraction> |
| Owner | <name, role> |
| Data sources | <timesheets, Jira WIP, self-report, retros> |
| Confidentiality | Restricted (people workload data) |

## 2. Activity Inventory (Concrete Work Units)
| ID | Activity / artefact | Category | Typical effort (unit) | Frequency | Risk tier |
|---|---|---|---|---|---|
| ACT-01 | <Backlog triage> | <execution / decision-support / stakeholder / governance / coaching> | <e.g., 6 hrs/week> | <weekly> | <H/M/L> |

## 3. RACI for Activities
| Activity ID | ROLE-01 | ROLE-02 | ROLE-03 | ROLE-04 | ROLE-05 | Decision right note |
|---|---|---|---|---|---|---|
| ACT-01 | R | A | C | I | I | <PO approves scope inclusions> |

## 4. Workload View
| Person / role ID | Committed effort (unit) | Capacity (unit) | Utilization % | WIP count | Context-switch load | Critical-path exposure | Backup coverage |
|---|---|---|---|---|---|---|---|
| RACI-01 / <name> | <e.g., 42 hrs/week> | <36 hrs/week> | 117% | 4 | High (5+ ctx/day) | Yes — owns 2 CP items | None — SPOF |

## 5. Fragility and Single-Point-of-Failure Register
| ID | Risk | Affected activity / role | Evidence | Impact if unavailable | Mitigation |
|---|---|---|---|---|---|
| SPOF-01 | <single SME for FNOL> | ACT-04 / ROLE-03 | <1 person trained> | <blocks validation> | <cross-train ROLE-05 by date> |

## 6. Rebalancing Options
| ID | Option | Movement | Trade-off | Impact on roadmap / SLA | Recommended? |
|---|---|---|---|---|---|
| RB-01 | <Shift ACT-05 from ROLE-01 to ROLE-04> | <move 6 hrs/week> | <ROLE-04 learning curve> | <1 week onboarding> | Yes |
| RB-02 | <Defer ACT-08 one sprint> | <deprioritize> | <delays reporting epic> | <2 weeks> | No |
| RB-03 | <Cap WIP at 2 per BA> | <intake control> | <queue growth> | <intake SLA lengthens> | Yes |
| RB-04 | <Add temporary contractor> | <+0.5 FTE> | <ramp time, cost> | <1 month ramp> | If budget approved |

## 7. Decision and Roadmap Reconciliation
| Decision ID | Rebalancing action approved | Roadmap / SLA change announced? | Owner | Effective date |
|---|---|---|---|---|
| D-01 | <RB-01, RB-03> | <Yes — intake SLA 5 BD → 8 BD> | <BA Lead> | <YYYY-MM-DD> |

## 8. Follow-Up Review and Sustainability Check
| ID | Review checkpoint | Date | Signals to watch | Data source | Owner |
|---|---|---|---|---|---|
| CP-01 | 30-day review | <YYYY-MM-DD> | Utilization %, WIP, rework rate, burnout markers | Board + 1:1s | BA Lead |
| CP-02 | Quarterly sustainability | <YYYY-MM-DD> | Chronic overload trend; SPOF status | Workload audit | BA Lead → Program Manager |
````
