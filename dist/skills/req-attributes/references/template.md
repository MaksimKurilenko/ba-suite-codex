# Requirements Attribute Model — Output Template (customize per project)

Every requirements attribute model must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Requirements Attribute Model — <Scope / Programme Name>

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | RAM-<NNNN> |
| Version | <x.y> |
| Status | <Draft / In review / Approved / Baselined> |
| Date issued | <YYYY-MM-DD> |
| Scope | <teams / product lines / backlog(s) covered> |
| Model owner | <name, role> |
| Tooling in scope | <Jira project keys, Confluence spaces, ALM tool> |
| Linked artifacts | <req-attributes-doc, tool configuration guide, DoR/DoD> |

## 2. Governance Decisions Driving the Model
| ID | Decision a stakeholder needs to make | Attribute(s) that support it | Owner of decision | Cadence |
|---|---|---|---|---|
| GOV-01 | … | <field names> | <name> | <per sprint / release / ad hoc> |

## 3. Attribute Dictionary
| ID | Attribute | Definition | Allowed values | Data type | Mandatory? | Default | Set by | Updated by | Update trigger |
|---|---|---|---|---|---|---|---|---|---|
| ATT-01 | <name> | <1-sentence definition> | <enum or format> | <string / enum / date / user / ref> | <Yes / No / Conditional> | <value or none> | <role> | <role> | <event> |

## 4. Readiness Gates and Enforcement
| Gate | Attributes required | Enforcement mechanism | Exception process | Owner |
|---|---|---|---|---|
| Refinement entry | <ATT IDs> | <tool validation / checklist> | <approver> | <name> |
| Sprint entry | <ATT IDs> | … | … | <name> |
| Release entry | <ATT IDs> | … | … | <name> |

## 5. Data Quality Rules and Metrics
| ID | Rule | Applies to | Detection query / report | Target | Review cadence | Owner |
|---|---|---|---|---|---|---|
| DQ-01 | <rule statement> | <ATT IDs / item types> | <JQL / SQL / report name> | <%> | <weekly / monthly> | <name> |

## 6. Cross-Team Mapping and Shared Semantics
| Attribute | Business term | Engineering term | QA term | Compliance term | Canonical definition owner |
|---|---|---|---|---|---|
| ATT-<NN> | <label> | <label> | <label> | <label> | <name> |

## 7. Backfill Plan and Remediation
| ID | Gap | Affected items (count / IDs) | Remediation action | Owner | Due date | Status |
|---|---|---|---|---|---|---|
| REM-01 | <e.g., missing risk tag> | <count + sample IDs> | <who sets what, how> | <name> | <YYYY-MM-DD> | <Open / In progress / Done> |

## 8. Review and Sign-off
| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| <name> | <role> | <Approved / Approved with conditions / Rejected / Pending> | <YYYY-MM-DD> | … |
````
