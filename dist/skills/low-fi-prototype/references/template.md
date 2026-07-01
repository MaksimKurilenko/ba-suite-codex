# Low-Fi Prototype — Output Template (customize per project)

Every low-fi prototype deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Low-Fi Prototype — <Flow or Feature>

## 1. Metadata
| Field | Value |
|---|---|
| Flow / feature | <name> |
| Validation target | <what decision this prototype must inform> |
| Fidelity | Low (sketch / wireframe / paper) |
| Binding status | <advisory / decision-forming> |
| Prepared by | <name (role)> |
| Date | <YYYY-MM-DD> |
| Version | <vN.N> |
| Source material | <requirements / prior prototype / interviews> |
| Confidentiality | <public / internal / restricted> |

## 2. Screens
| ID | Screen | Purpose | Core elements | Assumptions / open items |
|---|---|---|---|---|
| SC-01 | <name> | <what it lets the user do> | <fields, CTAs, states> | <what is fixed vs exploratory> |

## 3. Flow and Transitions
| ID | From | To | Trigger | Notes |
|---|---|---|---|---|
| FL-01 | SC-01 | SC-02 | <user action or system event> | <validation, error, branch> |

## 4. Exception and Edge Screens
| ID | Parent screen | Condition | Expected feedback |
|---|---|---|---|
| X-01 | SC-XX | <validation / failure / empty state> | <message, next action> |

## 5. Diagram
```mermaid
flowchart LR
    SC1["SC-01 <Screen 1>"] --> SC2["SC-02 <Screen 2>"]
    SC2 -->|submit| SC3["SC-03 <Confirmation>"]
    SC2 -->|validation fail| SC2E["X-01 <Inline errors>"]
    SC3 --> SC4["SC-04 <Status>"]
```

## 6. Feedback and Decisions
| ID | Source | Category | Observation | Implication | Decision |
|---|---|---|---|---|---|
| FB-01 | <session / participant> | <usability / requirement / scope / open> | <what was observed> | <what it means for the spec> | <binding / advisory / open> |

## 7. Requirement and AC Updates
| ID | Linked screen / flow | Change to requirement or AC | Owner |
|---|---|---|---|
| RA-01 | <SC/FL ID> | <what changes in the backlog> | <name> |

## 8. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | <question> | <name> | <YYYY-MM-DD> |

## 9. Review and Sign-off
- **Reviewers:** <names and roles>
- **Review deadline:** <YYYY-MM-DD>
- **Sign-off status:** <draft / under review / approved>
- **Channel for corrections:** <email / tool / thread>
````
