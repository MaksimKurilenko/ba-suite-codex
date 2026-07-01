# Business Writing Package — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Business Writing Package — <Document Title>

## 1. Document Metadata
| Field | Value |
|---|---|
| Document title | <name> |
| Document type | <requirements doc / executive summary / decision memo / option paper / stakeholder update / change request> |
| Author (BA) | <name> |
| Version | <vX.Y, YYYY-MM-DD> |
| Intended reader (primary) | <role + authority: Decide / Advise / Inform> |
| Secondary readers | <role, …> |
| Required response | <approve / endorse / comment / acknowledge / read-only> |
| Response deadline | <YYYY-MM-DD, HH:MM TZ> |
| Confidentiality | <public / internal / restricted / regulated> |

## 2. BLUF & Ask (Bottom Line Up Front)
- **Decision / outcome requested:** <one sentence — "<reader role> to <verb> <what> by <date>."> 
- **Why it matters now:** <one sentence — what changes if we wait>
- **Top-line recommendation:** <one sentence>

## 3. Purpose, Scope & Boundaries
| Field | Value |
|---|---|
| Purpose | <one sentence — what this document exists to do> |
| In scope | <bullet list> |
| Out of scope | <bullet list> |
| Not addressed here (routed elsewhere) | <bullet list with links> |

## 4. Context & Evidence
| EV ID | Claim / statement made | Evidence source | Authority (Primary / Secondary / Hearsay) | Confidence (H/M/L) | Where used in document (§) |
|---|---|---|---|---|---|
| EV-01 | … | <doc / data / interview + ref> | <P/S/H> | <H/M/L> | §5.1 |

## 5. Options & Analysis
| OPT ID | Option | Pros (≤2) | Cons (≤2) | Effort / cost | Risk (H/M/L) | Reversibility | Recommended? |
|---|---|---|---|---|---|---|---|
| OPT-01 | … | … | … | … | <H/M/L> | <High / Medium / Low> | Y / N |

## 6. Assumptions, Risks & Open Questions
| ID | Item | Type (assumption / risk / dependency / open-question) | Owner | Invalidating evidence / trigger | Impact if wrong | Due date |
|---|---|---|---|---|---|---|
| A-01 | … | assumption | <name> | … | <H/M/L + note> | <YYYY-MM-DD> |

## 7. Approval Path & Sign-off
| STEP ID | Approver (name, role) | Authority | Ask | Deadline | Status |
|---|---|---|---|---|---|
| AP-01 | <name (role)> | Decide | Approve / Reject | <YYYY-MM-DD> | Pending / Approved / Rejected / Conditional |
| AP-02 | <name (role)> | Advise | Comment by | <YYYY-MM-DD> | Pending / Received |

**Escalation path if any approver misses deadline:** <forum / person / trigger>

## 8. Distribution & Follow-up
| ACT ID | Action after sign-off | Owner | Due date | Destination artifact |
|---|---|---|---|---|
| ACT-01 | Update <artifact> with approved content | <name> | <YYYY-MM-DD> | <backlog / decision log / RTM / policy library> |

- **Recipients:** <distribution list>
- **Comment / correction channel:** <email / tool / thread>
- **Storage & version control:** <link + folder>
- **Archive / retention policy:** <policy name + date>
````
