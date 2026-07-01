# Fishbone (Ishikawa) — Output Template (customize per project)

Every fishbone deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Fishbone (Ishikawa) — <Problem Name>

## 1. Metadata
| Field | Value |
|---|---|
| Problem focal point | <one-sentence symptom> |
| Measurable extent | <frequency, size, or impact> |
| Scope / boundary | <where observed> |
| Prepared by | <name (role)> |
| Date | <YYYY-MM-DD> |
| Version | <vN.N> |
| Source material | <logs / tickets / interviews / process docs> |
| Confidentiality | <public / internal / restricted> |

## 2. Cause Categories
| Category | Definition used here |
|---|---|
| People (Man) | <people/skills/behaviours> |
| Process (Method) | <procedures/policies/workflows> |
| Tools (Machine) | <systems/tools/equipment> |
| Materials (Material) | <inputs/data/assets> |
| Measurement | <measurement, monitoring, telemetry> |
| Environment (Mother Nature) | <context/market/regulation> |

## 3. Causes and Evidence
| ID | Category | Cause statement | Evidence strength | Evidence reference | Impact (H/M/L) |
|---|---|---|---|---|---|
| C-01 | People | <cause> | <confirmed / plausible / speculation> | <log / ticket / interview> | <H/M/L> |

## 4. Root-Cause Deepening (Selected Branches)
| Branch ID | Level-1 cause | Why? (Level-2) | Why? (Level-3) | Validated root cause |
|---|---|---|---|---|
| C-01 | <statement> | <because …> | <because …> | <root cause> |

## 5. Diagram
```mermaid
flowchart LR
    subgraph PEOPLE["People (Man)"]
        P1["<cause>"]
        P2["<cause>"]
    end
    subgraph METHOD["Process (Method)"]
        M1["<cause>"]
        M2["<cause>"]
    end
    subgraph MACHINE["Tools (Machine)"]
        T1["<cause>"]
        T2["<cause>"]
    end
    subgraph MATERIAL["Materials"]
        MT1["<cause>"]
    end
    subgraph MEASURE["Measurement"]
        ME1["<cause>"]
    end
    subgraph ENV["Environment (Mother Nature)"]
        E1["<cause>"]
    end

    PEOPLE --> PROBLEM
    METHOD --> PROBLEM
    MACHINE --> PROBLEM
    MATERIAL --> PROBLEM
    MEASURE --> PROBLEM
    ENV --> PROBLEM

    PROBLEM(["Problem: <focal statement>"])
```

## 6. Corrective and Preventive Actions
| ID | Linked cause | Action | Type | Owner | Due date |
|---|---|---|---|---|---|
| A-01 | C-XX | <action> | <corrective / preventive / monitoring> | <name> | <YYYY-MM-DD> |

## 7. Open Questions and Unresolved Risks
| ID | Item | Owner | Due date |
|---|---|---|---|
| Q-01 | <question or risk> | <name> | <YYYY-MM-DD> |

## 8. Review and Sign-off
- **Reviewers:** <names and roles>
- **Review deadline:** <YYYY-MM-DD>
- **Sign-off status:** <draft / under review / approved>
- **Channel for corrections:** <email / tool / thread>
````
