# System Interface Analysis — Output Template (customize per project)

Every system-interface analysis must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# System Interface Analysis — <Scope / Initiative>

## 1. Metadata
| Field | Value |
|---|---|
| Scope | <systems in scope> |
| Purpose | <discover / validate / compare / confirm> |
| Decision driver | <what downstream decision this informs> |
| Analyst | <name> |
| Date | <YYYY-MM-DD> |
| Evidence window | <dates of notes/docs reviewed> |
| Confidentiality | <internal / restricted> |
| Version | <semver> |

## 2. Systems in Scope
| Sys ID | System | Role | Owner (team) | Technical contact | Criticality |
|---|---|---|---|---|---|
| SYS-01 | … | <source / target / broker / consumer> | <team> | <name> | <critical / high / medium / low> |

## 3. Interface Inventory
| IF ID | Source (SYS) | Target (SYS) | Direction | Protocol | Pattern | Data classification | Volume (per day) | Peak TPS | Known issues |
|---|---|---|---|---|---|---|---|---|---|
| IF-01 | SYS-01 | SYS-02 | one-way | <REST/Kafka/SFTP/SOAP> | <sync / async / batch / stream> | <Public/Internal/Restricted/Regulated> | <count> | <n/s> | <short note> |

## 4. Data Contract Findings
| DC ID | IF ID | Evidence type | Evidence | Confidence | Current state | Gap / risk | Implication |
|---|---|---|---|---|---|---|---|
| DC-01 | IF-01 | <direct doc / interview / observation / inferred> | <source ref + date> | <H/M/L> | … | … | <testable requirement candidate> |

## 5. Ownership Findings
| OW ID | IF ID | Provider owner | Consumer owner | Contract owner | Authority to change | Gap |
|---|---|---|---|---|---|---|
| OW-01 | IF-01 | <name / team> | <name / team> | <name / team> | <confirmed / provisional / none> | … |

## 6. Failure Modes
| FM ID | IF ID | Failure class | Detection | Current handling | Residual risk | Required action |
|---|---|---|---|---|---|---|
| FM-01 | IF-01 | <timeout / malformed / auth / replay / poison / dependency outage / data drift> | <signal> | <retry / DLQ / manual> | <H/M/L> | <owner + action> |

## 7. Security Obligations
| SEC ID | IF ID | Obligation | Control in place | Gap | Owner |
|---|---|---|---|---|---|
| SEC-01 | IF-01 | <mTLS / OAuth2 / encryption-at-rest / PII minimization / audit log / residency> | … | … | <name> |

## 8. SLAs & SLOs
| SLA ID | IF ID | Dimension | Target | Measurement source | Current performance | Breach consequence |
|---|---|---|---|---|---|---|
| SLA-01 | IF-01 | availability / latency / throughput / freshness / durability | <value + unit> | <monitor> | <value + date> | <penalty / escalation> |

## 9. Findings Ledger (evidence → implication → decision)
| Finding ID | Summary | Evidence (DC/OW/FM/SEC/SLA IDs) | Implication for requirements/NFRs | Decision needed | Owner | Target date | Status |
|---|---|---|---|---|---|---|---|
| F-01 | … | DC-01, FM-02 | … | <approve / defer / reject> | <name> | <YYYY-MM-DD> | <open / decided / closed> |

## 10. Open Questions & Next Actions
| Ref ID | Type | Description | Owner | Due | Routing |
|---|---|---|---|---|---|
| Q-01 | open question | … | <name> | <YYYY-MM-DD> | <forum / artifact> |
| A-01 | action | … | <name> | <YYYY-MM-DD> | <backlog / RAID / doc> |

## 11. Sign-Off
| Role | Name | Decision | Date |
|---|---|---|---|
| Integration architect | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| Provider owner(s) | <names> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| Consumer owner(s) | <names> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| Security | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
````
