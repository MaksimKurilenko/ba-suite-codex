# Meeting Follow-Up — Output Template (customize per project)

Every follow-up must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Meeting Follow-Up — <Meeting Title>

## 1. Meeting Metadata
| Field | Value |
|---|---|
| Date & time | <YYYY-MM-DD, HH:MM TZ> |
| Duration | <minutes> |
| Meeting type | <discovery / alignment / decision / status / escalation / mixed> |
| Purpose | <one sentence> |
| Facilitator | <name>|
| Attendees | <name (role), …> |
| Source material | <transcript / minutes / recording / chat log> |
| Confidentiality | <public / internal / restricted / regulated> |

## 2. Executive Recap
- **Purpose:** <bullet list of topics>
- **Key decisions:** <bullet list, detailed description 1 paragraph>
- **Top actions:** <bullet list — "<owner> — <action> — due <date>">
- **Critical open questions:** <bullet list>
- **Escalations:** <bullet list, or "None">

## 3. Decisions
| ID | Decision | Rationale | Alternatives considered | Dissent | Owner | Authority status |
|---|---|---|---|---|---|---|
| D-01 | … | … | … | <name / None> | <name> | <confirmed / provisional — ratification forum> |

## 4. Action Items
| ID | Action | Owner | Due date | Completion criteria | Dependencies | Destination artifact |
|---|---|---|---|---|---|---|
| A-01 | … | <name> | <YYYY-MM-DD> | <observable signal> | <IDs or None> | <backlog / RAID / doc name> |

## 5. Open Questions
| ID | Question | Owner | Resolution forum | Due date |
|---|---|---|---|---|
| Q-01 | … | <name> | <forum / mechanism> | <YYYY-MM-DD> |

## 6. Risks and Dependencies
| ID | Description | Type | Owner | Impact | Mitigation route |
|---|---|---|---|---|---|
| R-01 | … | <risk / dependency> | <name> | <H/M/L + note> | <action or escalation path> |

## 7. Parked Items
| ID | Description | Disposition | Owner | Routing |
|---|---|---|---|---|
| P-01 | … | <defer / drop / merge> | <name> | <next forum or artifact> |

## 8. Artifact Updates Required
| Artifact | Change required | Linked item IDs | Owner | Due date |
|---|---|---|---|---|
| <e.g., Decision Log row 42> | <what must change> | D-01, A-03 | <name> | <YYYY-MM-DD> |

## 9. Correction Window
- **Recipients:** <distribution list>
- **Correction deadline:** <YYYY-MM-DD, HH:MM TZ>
- **Default status if no challenges:** Record treated as authoritative after the deadline.
- **Channel for corrections:** <email / tool / thread>
````
