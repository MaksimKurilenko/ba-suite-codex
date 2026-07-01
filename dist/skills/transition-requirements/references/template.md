# Transition Requirements — Output Template (customize per project)

Every transition requirements document must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Transition Requirements — <Initiative / System Name>

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | TR-DOC-<NNNN> |
| Version | <x.y> |
| Status | <Draft / In review / Approved / Baselined / Superseded> |
| Date issued | <YYYY-MM-DD> |
| Initiative / system | <name> |
| Upstream BRD / scope doc | <BRD-NNNN v x.y or equivalent> |
| Author | <name, role> |
| Reviewers | <name (role), …> |
| Approvers | <name (role), …> |
| Linked artifacts | <migration plan, training plan, risk register, chain C18 ref> |

## 2. Transition Scope
- **As-is state:** <1-3 sentences describing the current system, process, or capability being left behind>
- **To-be state:** <1-3 sentences describing the target state being adopted>
- **Delta summary:** <bullet list of what changes — data, systems, processes, roles, integrations>
- **In-scope transition areas:** <bullet list using coverage categories>
- **Out-of-scope / deferred transition areas:** <bullet list>
- **Assumptions:** <bullet list — timing, staffing, system availability, data volumes>

## 3. Transition Requirements
| ID | Category | Description | Trigger | Retirement condition | Owner | Dependency | Readiness criterion |
|---|---|---|---|---|---|---|---|
| TR-001 | <Data Migration & Conversion / Training & Enablement / Cutover Sequencing / Parallel Run / Org Change & Adoption / Legacy Decommissioning / Rollback/Contingency / Go-Live Readiness> | <what must be in place> | <event that initiates this requirement> | <observable event or date after which this requirement no longer applies> | <name / team> | <TR-NNN or external dependency> | <measurable pass/fail signal> |

## 4. Cutover Sequence
| Step | Activity | Owner | Predecessor step | Gate / checkpoint | Estimated duration | Rollback trigger |
|---|---|---|---|---|---|---|
| CS-01 | <activity name and description> | <name / team> | — | <observable pass criterion> | <e.g., 2 h> | <condition that triggers rollback from this step> |

## 5. Rollback Plan
- **Rollback trigger conditions:** <list of observable conditions that mandate rollback>
- **Rollback feasibility window:** <the latest point in the cutover sequence after which rollback is no longer feasible>
- **Rollback owner:** <name / role>
- **Rollback procedure:**
  1. <step>
  2. <step>
- **Post-rollback verification:** <how to confirm the as-is state has been restored cleanly>
- **Communication on rollback:** <who is notified, by whom, within what timeframe>

## 6. Go-Live Readiness Checklist
| ID | Transition requirement (TR-NNN) | Readiness criterion | Evidence / measurement method | Accountable owner | Status |
|---|---|---|---|---|---|
| GL-01 | TR-001 | <exact measurable criterion from TR table> | <how it will be measured or evidenced> | <name> | <Pass / Fail / Pending> |

## 7. Regulated-Domain Flags (Overlay 6)
| TR-NNN | Obligation type | Retention period | Audit evidence required | Compliance owner | Notes |
|---|---|---|---|---|---|
| TR-001 | <data retention / audit trail / attestation> | <period or "N/A"> | <yes / no — description> | <name / team> | <any additional notes> |

## 8. Open Questions and Change Log
| Type | ID | Description | Owner | Due date / version introduced |
|---|---|---|---|---|
| Open question | OQ-01 | … | <name> | <YYYY-MM-DD> |
| Change | CH-01 | <what changed in this version> | <author> | v<x.y> |

## 9. Approval and Sign-off
| Approver | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| <name> | <role> | <Approved / Approved with conditions / Rejected / Pending> | <YYYY-MM-DD> | … |
````
