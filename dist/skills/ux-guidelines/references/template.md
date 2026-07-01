# UX Guidelines — Output Template (customize per project)

Every UX guideline pack must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# UX Guidelines — <Product / Journey>

## 1. Metadata
| Field | Value |
|---|---|
| Product / journey | <name> |
| Scope | <screens / components / journeys covered> |
| Guideline owner | <name, role> |
| Design system reference | <name and version> |
| Effective date | <YYYY-MM-DD> |
| Review cadence | <quarterly / per release> |
| Related standards | <accessibility, brand, content> |

## 2. Journeys Protected
| ID | Journey | Primary user | Critical moment | Source of guidance |
|---|---|---|---|---|
| JRN-01 | <e.g., Checkout> | <persona> | <friction point> | <research / analytics / support> |

## 3. Guidelines
| ID | Category | Rule | Applies to | Rationale | Source evidence |
|---|---|---|---|---|---|
| GUID-01 | <Screen / Component / Wording / Feedback / Error> | <testable rule> | <journey / component> | <why> | <research ticket / analytics> |

## 4. Component-Level Rules
| ID | Component | Rule | Pass criterion | Fail example |
|---|---|---|---|---|
| GUID-C-01 | <component> | <rule> | <observable pass> | <what to avoid> |

## 5. Wording and Feedback Timing
| ID | Situation | Required message style | Timing constraint | Tone |
|---|---|---|---|---|
| GUID-W-01 | <error / success / loading> | <rule> | <latency / placement> | <brand voice notes> |

## 6. Usability Acceptance Checklist
| ID | Check | Journey / component | Method | Pass threshold | Review stage |
|---|---|---|---|---|---|
| CHK-01 | <check> | <target> | <design review / usability test / analytics> | <threshold> | <design / dev / release> |

## 7. Exceptions
| ID | Guideline ID | Surface | Reason | Mitigation | Approver | Expiry |
|---|---|---|---|---|---|---|
| EXC-01 | <GUID-ID> | <component> | <why deviation> | <alt path> | <name> | <YYYY-MM-DD> |

## 8. Measurement and Review
| Indicator | Target | Source | Owner | Cadence |
|---|---|---|---|---|
| <task success rate> | <threshold> | <analytics> | <name> | <weekly / monthly> |
````
