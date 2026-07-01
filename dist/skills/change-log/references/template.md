# Change Log — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Change Log — <Scope / Baseline Name>

## 1. Metadata
| Field | Value |
|---|---|
| Governed baseline | <baseline name + version> |
| Log owner | <BA name> |
| Log version | <v3.2> |
| Coverage window | <YYYY-MM-DD to YYYY-MM-DD> |
| Historical backfill boundary | <YYYY-MM-DD — earliest reliable entry> |
| Review forum | <e.g., Change Control Board> |
| Update cadence | <e.g., within 1 business day of decision> |
| Storage location | <URL> |

## 2. Change Index
| ID | Title | Type | Status | Raised | Decided | Effective version |
|---|---|---|---|---|---|---|
| CR-01 | <short title> | <Scope / Requirement / Rule / NFR / Governance> | <Approved / Deferred / Rejected / Withdrawn / Pending> | <YYYY-MM-DD> | <YYYY-MM-DD or Pending> | <baseline tag or None> |

## 3. Change Records
| ID | Requester | Rationale | Alternatives considered | Decision owner | Decision date | Status |
|---|---|---|---|---|---|---|
| CR-01 | <name, role> | <reason> | <options> | <name, role> | <YYYY-MM-DD> | <status> |

## 4. Impacted Artefacts and Traceability
| CR ID | Impacted artefact | Type | Action | Version before | Version after |
|---|---|---|---|---|---|
| CR-01 | <REQ-042 / US-118 / RTM row 88 / §4.3> | <requirement / story / RTM / spec / policy> | <add / modify / remove / reclassify> | <v1.2> | <v1.3> |

## 5. Severity and Volatility Classification
| CR ID | Change type | Origin function | Release phase | Volatility severity | Effort impact |
|---|---|---|---|---|---|
| CR-01 | <scope / rule / clarification / defect / NFR> | <business / tech / compliance / vendor> | <discovery / baseline / build / UAT / post-release> | <High / Medium / Low> | <story points or effort delta> |

## 6. Summary View (Since Last Review)
| Period | Approved | Deferred | Rejected | Pending | Net scope delta |
|---|---|---|---|---|---|
| <YYYY-MM-DD to YYYY-MM-DD> | <n> | <n> | <n> | <n> | <+/- story points or %> |

## 7. Volatility Trends and Signals
| ID | Signal | Evidence | Threshold breached | Response action | Owner |
|---|---|---|---|---|---|
| TRD-01 | <e.g., Repeated clarifications in feature X> | <CR IDs> | <Yes / No> | <elicitation rework, DoR update> | <name> |

## 8. Historical Coverage and Gaps
| Period | Coverage status | Notes |
|---|---|---|
| <date range> | <Complete / Partial / Reconstructed / Not covered> | <source, reconciliation notes> |

## 9. Approval, Distribution, and Next Review
- **Log approver:** <name, role>
- **Approval date:** <YYYY-MM-DD>
- **Distribution list:** <recipients>
- **Executive summary view audience:** <audience>
- **Next review:** <YYYY-MM-DD>
````
