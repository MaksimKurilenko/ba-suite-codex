# Power-Interest Grid — Output Template (customize per project)

Every power-interest grid deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Power-Interest Grid — <Initiative>

## 1. Metadata
| Field | Value |
|---|---|
| Initiative | <name> |
| Grid version | <semver> |
| As-of date | <YYYY-MM-DD> |
| Next review | <YYYY-MM-DD> |
| Owner | <name, role> |
| Prioritization intent | <communication planning / resistance management / decision strategy / sponsor visibility> |
| Source register | <link to stakeholder register> |
| Confidentiality | <public / internal / restricted> |

## 2. Scoring Criteria
| Dimension | Scale | Definition |
|---|---|---|
| Power (formal + informal) | Low / Med / High | Formal authority + resource control + informal network influence |
| Interest | Low / Med / High | Direct effect of initiative on stakeholder + likelihood of sustained engagement |
| Evidence level | H / M / L | Observed behaviour, sponsor insight, documented role |

## 3. Stakeholder Placement
| ID | Stakeholder (STK-XX) | Power | Interest | Quadrant | Evidence (placement rationale) | Evidence level |
|---|---|---|---|---|---|---|
| PL-01 | STK-01 | High | High | Manage closely | <one-line rationale citing behaviour> | H |

## 4. Quadrant Engagement Tactics
| Quadrant | Tactic label | Cadence | Channel | Messaging focus | Owner |
|---|---|---|---|---|---|
| Manage closely (High P / High I) | <active partnership> | <weekly 1:1> | <direct + decision packs> | <trade-offs + risks> | <name> |
| Keep satisfied (High P / Low I) | <targeted awareness> | <monthly digest + milestone briefing> | <exec summary> | <alignment + escalation signals> | <name> |
| Keep informed (Low P / High I) | <structured info flow> | <bi-weekly update> | <newsletter + Q&A> | <progress + how feedback is used> | <name> |
| Monitor (Low P / Low I) | <light touch> | <quarterly> | <announcement> | <key milestones only> | <name> |

## 5. Champion / Blocker Watch List
| ID | Stakeholder (STK-XX) | Role | Observed signal | Intervention | Owner | Review date |
|---|---|---|---|---|---|---|
| WL-01 | STK-05 | Potential blocker | Questioned timeline twice | Pre-wire with options paper | <name> | <YYYY-MM-DD> |

## 6. Movement Signals and Reclassification Rules
| ID | Stakeholder (STK-XX) | Trigger / signal | Reclassification path | Owner |
|---|---|---|---|---|
| MV-01 | STK-03 | Ops team escalation to exec | Low I → High I (move to Keep informed → Manage closely) | <name> |

## 7. Sponsor Attention Budget
| Sponsor (STK-XX) | Focus areas | Time budget / cycle | Delegation rules |
|---|---|---|---|
| STK-01 | <top 3 stakeholders requiring sponsor engagement> | <X hours per month> | <what BA handles autonomously vs escalates> |

## 8. Distribution and Maintenance
- **Distribution:** <distribution list; restricted given attitude data>
- **Refresh trigger:** <org change, escalation, milestone, sponsor shift, >monthly default>
- **Refresh owner:** <name>
- **Confidentiality note:** Placement rationale may include attitude assessments; route with care.
````
