# BA Project Plan — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# BA Project Plan — <Project / Initiative Name>

## 1. Metadata
| Field | Value |
|---|---|
| Project / initiative | <name> |
| BA lead | <name> |
| Delivery model | <agile / waterfall / hybrid / vendor-led> |
| Planning horizon | <full lifecycle / release / rolling wave / near-term> |
| Baseline version | <v1.0> |
| Baseline date | <YYYY-MM-DD> |
| Next baseline review | <YYYY-MM-DD> |
| Sponsor | <name, role> |

## 2. Milestones and Governance Gates
| ID | Milestone / gate | Type | Planned date | Approver | Input artefacts |
|---|---|---|---|---|---|
| MS-01 | <e.g., Discovery gate> | <gate / milestone> | <YYYY-MM-DD> | <role> | <artefact IDs> |

## 3. BA Activities and Schedule
| ID | Activity | Purpose | Start | End | Owner | Dependencies |
|---|---|---|---|---|---|---|
| ACT-01 | <e.g., Stakeholder interviews> | <decision supported> | <YYYY-MM-DD> | <YYYY-MM-DD> | <name> | <IDs or None> |

## 4. Deliverables and Artefacts
| ID | Deliverable | Classification | Linked milestone | Owner | Reviewer | Approver | Due date |
|---|---|---|---|---|---|---|---|
| DEL-01 | <e.g., Stakeholder Map> | <MVP / Mandatory / Optional> | MS-01 | <name> | <name> | <name> | <YYYY-MM-DD> |

## 5. Capacity and Dependency Plan
| ID | Resource / dependency | Type | Availability / SLA | Used by | Risk if unavailable |
|---|---|---|---|---|---|
| CAP-01 | <e.g., BA capacity 0.6 FTE> | <internal / SME / vendor> | <window / hours/week> | ACT-01, ACT-03 | <impact> |

## 6. Review and Approval Routing
| ID | Artefact | Review forum | Review SLA | Approval forum | Approval SLA |
|---|---|---|---|---|---|
| REV-01 | DEL-01 | <forum> | <business days> | <forum> | <business days> |

## 7. Traceability and Change Handling
| Area | Approach | Tool / storage | Owner |
|---|---|---|---|
| Requirement traceability | <RTM scope + cadence> | <tool> | <name> |
| Requirement versioning | <branching / baseline rule> | <tool> | <name> |
| Change control | <CR process summary> | <tool> | <name> |
| Impact assessment | <who performs it, within what window> | <tool> | <name> |

## 8. Risks, Assumptions, and Issues
| ID | Type | Description | Likelihood | Impact | Mitigation / next step | Owner |
|---|---|---|---|---|---|---|
| RAI-01 | <risk / assumption / issue> | <description> | <H/M/L> | <H/M/L> | <action> | <name> |

## 9. Baseline Approval and Replanning Triggers
- **Baseline approver:** <name, role>
- **Approval date:** <YYYY-MM-DD>
- **Storage location:** <URL>
- **Replanning triggers:** <events that force a new baseline>
- **Reporting cadence:** <how plan adherence is reported and where>
````
