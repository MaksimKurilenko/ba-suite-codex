# Prototype Specification — Output Template (customize per project)

Every prototype specification deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Prototype Specification — <Feature or Flow>

## 1. Metadata
| Field | Value |
|---|---|
| Feature / flow | <name> |
| Learning goal | <specific ambiguity this prototype resolves> |
| Fidelity | <low / medium / high> |
| Binding status | <advisory / decision-forming> |
| Prepared by | <name (role)> |
| Date | <YYYY-MM-DD> |
| Version | <vN.N> |
| Source material | <stories / prior prototype / interviews> |
| Confidentiality | <public / internal / restricted> |

## 2. Screens and States
| ID | Screen | State | Purpose | Key elements | Assumption flag |
|---|---|---|---|---|---|
| SC-01 | <name> | <default / empty / error / success> | <what it does> | <fields, CTAs, content blocks> | <fixed / exploratory / undecided> |

## 3. Scenario Coverage
| ID | Scenario | Path (screen IDs) | Coverage type |
|---|---|---|---|
| SN-01 | <scenario name> | <SC-01 → SC-02 → SC-03> | <main / alternative / exception> |

## 4. Annotations (Assumptions and Binding Status)
| ID | Screen / element | Annotation | Status |
|---|---|---|---|
| AN-01 | <SC-ID / element> | <what assumption or decision applies> | <fixed / exploratory / undecided> |

## 5. Diagram
```mermaid
flowchart LR
    SC1["SC-01 <Screen 1>"] --> SC2["SC-02 <Screen 2>"]
    SC2 -->|primary action| SC3["SC-03 <Screen 3>"]
    SC2 -->|alt path| SC4["SC-04 <Alt screen>"]
    SC3 -->|error| SC3E["SC-03e <Error state>"]
    SC3 -->|success| SC5["SC-05 <Confirmation>"]
```

## 6. Feedback and Decision Log
| ID | Source | Category | Observation | Decision |
|---|---|---|---|---|
| FB-01 | <session / reviewer> | <validated / changed / rejected / deferred> | <finding> | <what happens next> |

## 7. Requirement, Story, and AC Updates
| ID | Linked element | Change | Owner |
|---|---|---|---|
| RA-01 | <SC-ID / SN-ID> | <backlog update> | <name> |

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
