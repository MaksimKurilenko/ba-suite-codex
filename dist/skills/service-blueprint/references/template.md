# Service Blueprint — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. The blueprint grid is mandatory; do not substitute prose for the grid. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

```markdown
# Service Blueprint — <Service Name>

## 1. Metadata
| Field | Value |
|---|---|
| Service | <service name and channel> |
| Source journey map | <journey name, version, and reference ID> |
| Blueprint date | <YYYY-MM-DD> |
| Author | <name, role> |
| Scope | <scenario or lifecycle stage covered> |
| Decision supported | <service-improvement initiative or design outcome this informs> |
| Version / status | <v0.1 draft / v1.0 approved> |

## 2. Blueprint Grid

| Layer | <Step 1 name> | <Step 2 name> | <Step 3 name> | <Step 4 name> |
|---|---|---|---|---|
| **Customer Action** | <what the customer does> | <what the customer does> | <what the customer does> | <what the customer does> |
| — Line of Interaction — | | | | |
| **Frontstage** | <staff / UI visible to customer> | <staff / UI visible to customer> | <staff / UI visible to customer> | <staff / UI visible to customer> |
| — Line of Visibility — | | | | |
| **Backstage** | <staff / process invisible to customer> | <staff / process invisible to customer> | <staff / process invisible to customer> | <staff / process invisible to customer> |
| **Support Processes / Systems** | <enabling systems and processes> | <enabling systems and processes> | <enabling systems and processes> | <enabling systems and processes> |

_Use `None` where a layer has no activity at a step. Mark failure risks inline: `[FAIL]` for failure points, `[WAIT]` for customer wait states._

## 3. Failure Points and Waits
| ID | Journey step | Layer | Description | Customer impact | Priority |
|---|---|---|---|---|---|
| FP-01 | <step name> | <Backstage / Support / Frontstage> | <what can go wrong or cause a wait> | <how this breaks the customer experience> | <High / Med / Low> |

## 4. Improvement Opportunities
| ID | Linked failure point(s) | Recommendation | Owner | Effort | Priority |
|---|---|---|---|---|---|
| IMP-01 | FP-<nn> | <actionable improvement recommendation> | <team or role responsible> | <High / Med / Low> | <High / Med / Low> |
```
