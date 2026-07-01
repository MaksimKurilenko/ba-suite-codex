# BA Operating Model — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# BA Operating Model — <Organisation / Practice Name>

## 1. Metadata
| Field | Value |
|---|---|
| Practice owner | <BA Practice Lead name> |
| Sponsor | <name, role> |
| Organisational scope | <business unit / enterprise-wide> |
| Model intent | <standardization / quality / scale / onboarding / governance / transformation> |
| Version | <v1.0> |
| Effective from | <YYYY-MM-DD> |
| Next mandatory review | <YYYY-MM-DD> |
| Supersedes | <prior version or None> |

## 2. Roles and Decision Rights
| ID | Role | Accountable for | Decisions owned | Consulted on | Reports to |
|---|---|---|---|---|---|
| ROL-01 | <e.g., Lead BA> | <outcomes> | <decision types> | <topics> | <role> |

## 3. Lifecycle Stages and Gates
| ID | Stage | Entry criteria | Exit criteria | Mandatory controls | Gate approver |
|---|---|---|---|---|---|
| STG-01 | <e.g., Discovery> | <criteria> | <criteria> | <control list> | <role> |

## 4. Artefact and Template Library
| ID | Artefact | Lifecycle stage | Mandatory / Optional | Owner | Quality criteria | Template location |
|---|---|---|---|---|---|---|
| ART-01 | <e.g., BRD> | STG-02 | Mandatory for waterfall / Optional for agile | <role> | <specific checks> | <URL> |

## 5. Governance and Control Mechanisms
| ID | Control | Trigger | Forum | Cadence | Owner | Evidence |
|---|---|---|---|---|---|---|
| GOV-01 | <e.g., artefact peer review> | <trigger> | <forum> | <cadence> | <role> | <artefact updated> |

## 6. Non-Negotiable vs Flexible Rules
| ID | Rule | Classification | Rationale | Tailoring allowance |
|---|---|---|---|---|
| RUL-01 | <e.g., Baseline sign-off required pre-build> | Non-negotiable | <regulatory / quality reason> | None |
| RUL-02 | <e.g., Use of UML activity diagrams> | Flexible | <context reason> | Allowed substitutes: BPMN, plain text flow |

## 7. Adoption Roadmap
| ID | Milestone | Activities | Target date | Owner | Success measure |
|---|---|---|---|---|---|
| ADP-01 | <e.g., Pilot in Programme X> | <activities> | <YYYY-MM-DD> | <name> | <KPI threshold> |

## 8. Measurement and Continuous Improvement
| ID | KPI | Definition | Source | Baseline | Target | Review cadence | Owner |
|---|---|---|---|---|---|---|---|
| KPI-01 | <e.g., Peer-review defect density> | <formula> | <tool> | <value> | <value> | <quarterly> | <role> |

## 9. Approval, Versioning, and Distribution
- **Model approver:** <name, role>
- **Approval date:** <YYYY-MM-DD>
- **Version history:** <v0.9 draft → v1.0 approved>
- **Change-control forum:** <forum that authorises future versions>
- **Distribution channel:** <intranet URL / community of practice>
- **Exception process:** <how to request tailoring outside Flexible rules>
````
