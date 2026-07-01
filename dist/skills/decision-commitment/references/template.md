# Decision Log Entry & Commitment — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Decision Log Entry & Commitment — <Decision Title>

## 1. Decision Metadata
| Field | Value |
|---|---|
| Decision ID | D-<nnn> |
| Decision title | <short name> |
| Decision level | <Team / Program / Executive> |
| Date decided | <YYYY-MM-DD> |
| Decision forum | <meeting / RFC / 1:1 / async approval> |
| Decision owner (accountable) | <name (role)> |
| Decision executor (who performs next action) | <name (role)> |
| Status | <Active / Superseded / Reversed / Provisional — pending ratification> |
| Authority status | <Confirmed / Provisional — <ratification forum>> |
| Confidentiality | <public / internal / restricted / regulated> |

## 2. Context & Problem Statement
- **Context (≤3 sentences):** <what was happening / what prompted the decision>
- **Problem or question answered:** <one sentence>
- **Trigger:** <event / deadline / blocker that forced the decision now>

## 3. Options Considered
| OPT ID | Option | Pros (≤2) | Cons (≤2) | Chosen? |
|---|---|---|---|---|
| OPT-01 | … | … | … | Y / N |

## 4. Decision Statement
- **Decision (one sentence):** <what was decided — active voice, concrete>
- **Rationale (≤3 sentences):** <why this option over the others, referencing evidence>
- **Evidence anchors:** <bullet list: doc / data / memo references>

## 5. Reversibility & Residual Risk
| Field | Value |
|---|---|
| Reversibility | <High (easy to reverse) / Medium / Low (3+ months or >€100K to reverse)> |
| Cost of reversal | <€ + time estimate> |
| Residual risk after decision | <H/M/L + note> |
| Mitigation / control applied | … |
| Review trigger (what would force reopen) | <signal / date / threshold> |

## 6. Impacted Artefacts & Change Set
| IMP ID | Artefact | Change required because of this decision | Owner | Due date | Status |
|---|---|---|---|---|---|
| IMP-01 | <backlog / AC / requirements doc / process doc / test asset / comms> | … | <name> | <YYYY-MM-DD> | Pending / Done |

## 7. Commitment Statement (executor-signed)
| Field | Value |
|---|---|
| Committed by | <name (role)> |
| Immediate next action | <concrete first step> |
| Support required | <people / resources / approvals needed to honor commitment> |
| Blockers visible today | <bullet list, or "None"> |
| First checkpoint date | <YYYY-MM-DD> |
| Due date | <YYYY-MM-DD> |
| What will be true when this is done | <observable signal> |
| Escalation path if blocked | <forum / person / trigger> |

## 8. Change History, Digest & Distribution
| CH ID | Date | Change type (Created / Amended / Ratified / Superseded / Reversed) | Summary | By whom | Link to prior state |
|---|---|---|---|---|---|
| CH-01 | <YYYY-MM-DD> | Created | Initial entry | <name> | — |

**Digest for dependent teams (≤5 bullets):**
- What changed: <bullet>
- Why it changed: <bullet>
- Who owns next action: <bullet>
- What dependent teams must do now: <bullet>
- Where to raise objections: <channel + correction window>

- **Recipients:** <distribution list>
- **Correction window:** <YYYY-MM-DD, HH:MM TZ>
- **Decision log storage:** <link>
````
