# Prototyping Elicitation — Output Template (customize per project)

Every prototyping elicitation deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Prototyping Elicitation — <Session or Flow>

## 1. Metadata
| Field | Value |
|---|---|
| Session / flow | <name> |
| Elicitation objective | <specific question to answer> |
| Fidelity | <low / medium / high> |
| Binding status | <advisory / decision-forming> |
| Prepared by | <name (role)> |
| Session date(s) | <YYYY-MM-DD> |
| Version | <vN.N> |
| Participants | <name (role), …> |
| Source material | <stories / prior prototype / interviews> |
| Confidentiality | <public / internal / restricted> |

## 2. Screens and Flow Coverage
| ID | Screen | Role in session | Assumptions exposed |
|---|---|---|---|
| SC-01 | <name> | <walkthrough / test / compare> | <what is being probed> |

## 3. Observations and Evidence Quality
| ID | Source | Observation | Evidence type | Link to requirement |
|---|---|---|---|---|
| OB-01 | <participant / session> | <what happened> | <direct / interpretation / preference / uncertainty> | <story or AC ID> |

## 4. Constraints, Dependencies, and Control Concerns
| ID | Area | Concern | Impact | Owner |
|---|---|---|---|---|
| CN-01 | <policy / architecture / operations / stakeholder> | <what is blocking or risky> | <H/M/L> | <name> |

## 5. Diagram
```mermaid
flowchart LR
    SC1["SC-01 <Screen 1>"] --> SC2["SC-02 <Screen 2>"]
    SC2 -->|main| SC3["SC-03 <Screen 3>"]
    SC2 -->|exception| SC2E["SC-02e <Error>"]
    SC3 --> SC4["SC-04 <Confirmation>"]
```

## 6. Findings → Decisions and Actions
| ID | Observation ref | Decision or action | Type | Owner | Due date |
|---|---|---|---|---|---|
| DA-01 | OB-XX | <decision or action> | <requirement delta / backlog update / governance action / follow-up elicitation> | <name> | <YYYY-MM-DD> |

## 7. Open Questions and Unresolved Uncertainty
| ID | Question | Confidence | Owner | Due date |
|---|---|---|---|---|
| Q-01 | <question> | <H/M/L> | <name> | <YYYY-MM-DD> |

## 8. Review and Sign-off
- **Reviewers:** <names and roles>
- **Review deadline:** <YYYY-MM-DD>
- **Sign-off status:** <draft / under review / approved>
- **Channel for corrections:** <email / tool / thread>
````
