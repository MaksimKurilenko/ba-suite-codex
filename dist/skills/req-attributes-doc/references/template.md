# Requirements Attribute Application — Output Template (customize per project)

Every applied-attribute specification must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Requirements Attribute Application — <Specification / Backlog Name>

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | RAD-<NNNN> |
| Version | <x.y> |
| Status | <Draft / In review / Approved / Baselined> |
| Date issued | <YYYY-MM-DD> |
| Specification scope | <which requirements set is being attributed> |
| Attribute model reference | RAM-<NNNN> v<x.y> |
| Author | <name, role> |
| Reviewers | <name (role), …> |
| Linked artifacts | <FRS / backlog / RTM / test plan> |

## 2. Attribute Dictionary Applied
| ID | Attribute | Allowed values | Mandatory in this spec? | Notes / deviations from RAM |
|---|---|---|---|---|
| ATT-01 | <name> | <enum / format> | <Yes / No / Conditional> | <reason if deviates from RAM> |

## 3. Requirements with Applied Attributes
| REQ ID | Requirement statement (brief) | Priority | Status | Owner | Source | Risk | Compliance tag | Validation method | Acceptance evidence | Dependencies |
|---|---|---|---|---|---|---|---|---|---|---|
| REQ-001 | … | <Must/Should/Could/Won't> | <state> | <name> | <Workshop / Policy / …> | <H/M/L> | <GDPR / None / …> | <Unit / Integration / UAT / Audit> | <TC-NN or evidence URL> | <REQ-IDs or None> |

## 4. Readiness Assessment per Item
| REQ ID | Ready for refinement? | Ready for sprint? | Ready for release? | Missing attributes | Blocker action |
|---|---|---|---|---|---|
| REQ-001 | <Yes / No> | <Yes / No> | <Yes / No> | <ATT IDs> | <action + owner + YYYY-MM-DD> |

## 5. Attribute Defect Log
| ID | REQ ID | Defect type | Description | Severity | Owner | Due date | Status |
|---|---|---|---|---|---|---|---|
| AD-01 | REQ-<NNN> | <missing / contradictory / out-of-range / stale> | … | <H/M/L> | <name> | <YYYY-MM-DD> | <Open / Fixed> |

## 6. Aggregate Coverage View
| Attribute | Coverage % | Populated | Missing | Target | Trend vs last review |
|---|---|---|---|---|---|
| ATT-01 Priority | <%> | <count> | <count> | 100% | <up / flat / down> |

## 7. Sign-off and Next Review
| Reviewer | Role | Decision | Date | Next review date |
|---|---|---|---|---|
| <name> | <role> | <Approved / Approved with conditions / Rejected / Pending> | <YYYY-MM-DD> | <YYYY-MM-DD> |
````
