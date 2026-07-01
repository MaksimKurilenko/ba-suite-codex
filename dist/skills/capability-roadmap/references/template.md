# Capability Roadmap — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Capability Roadmap — <Subject>

## 1. Roadmap Metadata
| Field | Value |
|---|---|
| Roadmap date | <YYYY-MM-DD> |
| Author | <name, role> |
| Subject / product line | <one sentence> |
| Planning horizon | <e.g., 18 months: FY27–H1 FY28> |
| Governance audience | <executive / sponsor / cross-team orchestration> |
| Sponsor | <name, role> |
| Version / status | <v0.1 draft / v1.0 approved> |
| Confidence posture | <committed / directional / exploratory — applied where labelled> |

## 2. Vision Board
- **Product vision:** <one paragraph>
- **Target customer segments:** <bullets>
- **Problems solved:** <bullets>
- **Target outcomes (12–18 months):** <bullets>
- **What we are not doing:** <bullets>

## 3. Capability Map
| CAP ID | Capability | Definition (what it enables) | Current maturity (1–5) | Target maturity | Linked outcome | Owner |
|---|---|---|---|---|---|---|
| CAP-01 | … | … | <n> | <n> | OUT-0x | <name> |

## 4. Release Slices (MVP / MMP / Later)
| REL ID | Slice name | Type (MVP / MMP / Expand / Harden) | Capabilities delivered | Target customer outcome | Readiness evidence required | Target window | Confidence |
|---|---|---|---|---|---|---|---|
| REL-01 | … | MVP | CAP-0x | … | <e.g., pilot cohort CSAT, instrumentation live> | <YYYY-MM to YYYY-MM> | <Committed / Directional / Exploratory> |

## 5. Milestones and Outcome Measures
| MLS ID | Milestone | Linked REL | Outcome measure | Baseline | Target | Decision point triggered |
|---|---|---|---|---|---|---|
| MLS-01 | … | REL-0x | KPI / evidence | <value + date> | <value + date> | <go/no-go / expand / stop> |

## 6. Dependencies
| DEP ID | Dependency | Type | Linked REL / CAP | Owner | Readiness | Confidence | Needed-by date |
|---|---|---|---|---|---|---|---|
| DEP-01 | … | <team / platform / data / vendor / control / environment> | REL-0x / CAP-0x | <name> | <ready / in-flight / not started> | <H/M/L> | <YYYY-MM-DD> |

## 7. Critical Path and Sequencing Rationale
| SEQ ID | Sequencing choice | Why this order | Alternatives considered | Buffer applied |
|---|---|---|---|---|
| SEQ-01 | REL-0x before REL-0y | … | <parallel / reversed> | <weeks> |

## 8. Assumptions and Risks
| AR ID | Assumption or risk | Type | Linked REL / CAP | Impact if wrong | Mitigation or validation | Owner |
|---|---|---|---|---|---|---|
| AR-01 | … | <assumption / risk> | REL-0x | <H/M/L + note> | … | <name> |

## 9. Operational Readiness and Compliance Milestones
| ORM ID | Readiness item | Type | Linked REL | Prerequisite for? | Owner | Target date |
|---|---|---|---|---|---|---|
| ORM-01 | … | <instrumentation / support / compliance / training / environment> | REL-0x | <launch / expansion / scale> | <name> | <YYYY-MM-DD> |

## 10. Governance Pack
| Element | Value |
|---|---|
| Digest cadence | <frequency and format> |
| Change-control rule | <what triggers re-planning; who approves> |
| Decision points | <by milestone / gated release> |
| Risk-linkage cadence | <integration with risk register review> |
| Stop / defer rule | <how decisions to stop or defer are triggered> |

## 11. Stop and Defer Decisions
| ID | Item | Decision | Rationale | Linked REL / CAP | Owner |
|---|---|---|---|---|---|
| STP-01 | … | <Stop / Defer to <period>> | … | <ID> | <name> |

## 12. Sign-Off
- **Reviewers:** <names, roles>
- **Approval forum:** <governance body>
- **Approval date:** <YYYY-MM-DD>
- **Next roadmap refresh:** <YYYY-MM-DD>
````
