# Decision Log — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Decision Log — <Initiative / Workstream>

## 1. Metadata
| Field | Value |
|---|---|
| Log owner | <BA name> |
| Scope | <initiative / programme / workstream> |
| Governance context | <board / forum that owns the log> |
| Log version | <v1.3> |
| Period covered | <YYYY-MM-DD to YYYY-MM-DD> |
| Generated on | <YYYY-MM-DD> |
| Source evidence | <meetings, docs, emails referenced> |
| Storage location | <URL> |

## 2. Decision Index
| ID | Title | Date decided | Status | Owner | Revisit date |
|---|---|---|---|---|---|
| DEC-01 | <short title> | <YYYY-MM-DD> | <Final / Provisional / Reversed / Superseded> | <name> | <YYYY-MM-DD or None> |

## 3. Decision Records
| ID | Decision statement | Options considered | Rationale | Evidence cited | Dissent | Authority status |
|---|---|---|---|---|---|---|
| DEC-01 | <one-sentence decision> | <option A / B / C + why rejected> | <reason> | <source> | <name or None> | <Confirmed / Provisional — ratifying forum> |

## 4. Impact and Traceability
| Decision ID | Impacted artefact | Type | Change required | Owner | Update status |
|---|---|---|---|---|---|
| DEC-01 | <e.g., User Story US-112> | <requirement / design / test / backlog / policy> | <what changes> | <name> | <done / pending / blocked> |

## 5. Assumptions and Open Questions
| ID | Linked decision | Description | Confidence | Owner | Due date |
|---|---|---|---|---|---|
| ASM-01 | DEC-01 | <assumption or open question> | <H/M/L> | <name> | <YYYY-MM-DD> |

## 6. Reversals and Supersessions
| New ID | Supersedes | Reason | Date | Evidence of change | Owner |
|---|---|---|---|---|---|
| DEC-07 | DEC-03 | <why earlier decision changed> | <YYYY-MM-DD> | <source> | <name> |

## 7. Next-Step Actions
| ID | Action | Linked decision | Owner | Due date | Completion signal |
|---|---|---|---|---|---|
| ACT-01 | <action> | DEC-01 | <name> | <YYYY-MM-DD> | <observable signal> |

## 8. Escalations and Risks
| ID | Description | Trigger | Route / forum | Owner | Status |
|---|---|---|---|---|---|
| ESC-01 | <decision lacks authority> | <condition> | <forum> | <name> | <open / closed> |

## 9. Review, Distribution, and Revisit Plan
- **Reviewer:** <name, role>
- **Review date:** <YYYY-MM-DD>
- **Distribution list:** <recipients>
- **Revisit cadence:** <how often provisional entries are re-examined>
- **Next review:** <YYYY-MM-DD>
````
