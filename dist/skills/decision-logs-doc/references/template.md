# Requirements Decision Log — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Requirements Decision Log — <Document / Baseline Name>

## 1. Metadata
| Field | Value |
|---|---|
| Linked requirements document | <doc name + version> |
| Baseline | <baseline label or None> |
| Log owner | <BA name> |
| Log version | <v2.1> |
| Period covered | <YYYY-MM-DD to YYYY-MM-DD> |
| Audience | <delivery team / steering / audit> |
| Storage location | <URL> |

## 2. Decision Classes and Scope
| Class | Includes | Excludes | Typical audience |
|---|---|---|---|
| Scope | <what kinds of choices> | <what is excluded> | <audience> |
| Design | … | … | … |
| Rule | … | … | … |
| Governance | … | … | … |

## 3. Decision Entries
| ID | Class | Decision statement | Context | Alternatives rejected | Rationale | Decided on | Status |
|---|---|---|---|---|---|---|---|
| DEC-01 | <Scope / Design / Rule / Governance> | <decision> | <why raised> | <option + why rejected> | <reason> | <YYYY-MM-DD> | <Final / Provisional / Escalated / Superseded> |

## 4. Authority and Approval
| ID | Decided by | Authority check | Ratifying forum (if provisional) | Ratification date |
|---|---|---|---|---|
| DEC-01 | <name, role> | <Within team authority / Escalated to <forum>> | <forum or None> | <YYYY-MM-DD or None> |

## 5. Artefact Impact Links
| Decision ID | Requirement ID / artefact | Change applied | Affected baseline / version | Link verified |
|---|---|---|---|---|
| DEC-01 | <REQ-042 / Section 3.4> | <edit summary> | <baseline tag> | <Yes / No> |

## 6. Reversals, Supersessions, and Provisional Tracking
| New ID | Supersedes | Provisional until | Trigger for ratification | Owner |
|---|---|---|---|---|
| DEC-07 | DEC-02 | <YYYY-MM-DD> | <event> | <name> |

## 7. Decision Digest (What Changed)
| Period | Key scope changes | Key design changes | Key rule changes | Governance decisions |
|---|---|---|---|---|
| <e.g., Sprint 14> | <IDs + 1-line summary> | <IDs + 1-line summary> | <IDs + 1-line summary> | <IDs + 1-line summary> |

## 8. Open Items and Follow-Ups
| ID | Description | Linked decision | Owner | Due date | Status |
|---|---|---|---|---|---|
| FU-01 | <follow-up> | DEC-03 | <name> | <YYYY-MM-DD> | <open / closed> |

## 9. Log Maintenance and Baseline Sign-Off
- **Maintained by:** <name>
- **Update cadence:** <e.g., within 2 business days of any material decision>
- **Baseline alignment check date:** <YYYY-MM-DD>
- **Approver:** <name, role>
- **Audit retention:** <policy>
````
