# Requirements Specification Template Pack — Output Template (customize per project)

Every template-pack deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Requirements Specification Template Pack — <Delivery Context>

## 1. Metadata
| Field | Value |
|---|---|
| Pack ID | TP-<NNNN> |
| Version | <x.y> |
| Status | <Draft / In review / Approved / Baselined> |
| Date issued | <YYYY-MM-DD> |
| Delivery context | <regulated / product / platform / vendor-facing> |
| Pack owner | <name, role> |
| Authoring audience | <BA / PO / tech writer / vendor> |
| Reviewing audience | <Eng Lead / QA / Compliance / Security> |
| Linked artifacts | <style guide, RAM attribute model, DoR/DoD, tool templates> |

## 2. Templates Included in the Pack
| ID | Template | Deliverable it produces | Authoring role | Reviewer roles | Mandatory in context? |
|---|---|---|---|---|---|
| TMP-01 | <e.g., BRD template> | Business Requirements Document | BA | Sponsor, Compliance | <Yes / No / Conditional> |
| TMP-02 | <FRS template> | Functional Requirements Specification | BA + PO | Eng, QA | Yes |
| TMP-03 | <User story template> | Backlog story | PO | BA, Eng | Yes |

## 3. Template Structure Specification (per template)
| Template ID | Section # | Section name | Purpose | Mandatory? | Author guidance / example | Common defects the field prevents |
|---|---|---|---|---|---|---|
| TMP-01 | 1 | <name> | … | <Yes / No / Conditional> | <1 sentence + short example> | <defect class> |

## 4. Mandatory Field Matrix
| Field | TMP-01 | TMP-02 | TMP-03 | Rationale |
|---|---|---|---|---|
| Owner | M | M | M | Accountability routing |
| Priority (MoSCoW) | M | M | M | Ordering |
| Acceptance evidence | — | M | M | Testability |
| Compliance tag | C | C | C | Review routing |
| <add rows> | … | … | … | … |

Legend: M = Mandatory, C = Conditional, — = Not applicable.

## 5. Quality Checklist (per template)
| Template | Checklist item | Gate (DoR / DoD / Review) | Owner |
|---|---|---|---|
| TMP-01 | <e.g., Problem stated in business language (no solution)> | DoR | BA |
| TMP-02 | <e.g., Every FR has trigger, inputs, outputs, exception, AC> | DoR | BA + QA |

## 6. Tool Mapping and Automation
| Template | Tool | Location / path | Field mapping notes | Automation (lint / macro) | Owner |
|---|---|---|---|---|---|
| TMP-01 | <Confluence / Word> | <space / path> | <Confluence property set> | <page-properties macro> | <name> |
| TMP-03 | <Jira> | <project key> | <custom fields mapping> | <automation rule / validator> | <name> |

## 7. Rollout Plan and Governance
| ID | Action | Owner | Due date | Status |
|---|---|---|---|---|
| RO-01 | Publish pack + walk-through session | <name> | <YYYY-MM-DD> | <Open / Done> |
| RO-02 | Migrate in-flight artifacts to new templates | <name> | <YYYY-MM-DD> | … |
| RO-03 | Quality-score sampling cadence | <name> | <YYYY-MM-DD> | … |

## 8. Review and Sign-off
| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| <name> | <role> | <Approved / Approved with conditions / Rejected / Pending> | <YYYY-MM-DD> | … |
````
