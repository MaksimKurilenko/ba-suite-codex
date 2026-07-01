# Balanced Scorecard Alignment — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Balanced Scorecard Alignment — <Subject>

## 1. Alignment Metadata
| Field | Value |
|---|---|
| Alignment date | <YYYY-MM-DD> |
| Author | <name, role> |
| Subject scope | <initiative / portfolio / product roadmap> |
| Governance audience | <executive / portfolio / product steering / benefits> |
| Reference BSC | <name, version, date> |
| Sponsor | <name, role> |
| Version / status | <v0.1 draft / v1.0 approved> |

## 2. Alignment Summary
- **Strategic objectives covered:** <bullets, reference OBJ-IDs>
- **Strategic objectives not covered (gap):** <bullets, reference OBJ-IDs>
- **Initiatives fully aligned:** <count and IDs>
- **Initiatives weakly aligned or unmapped:** <count and IDs>
- **Measurement readiness blockers:** <bullets, reference DG-IDs>

## 3. Strategic Objectives
| OBJ ID | Perspective | Objective statement | Owner | Decision purpose |
|---|---|---|---|---|
| OBJ-01 | <Customer / Process / Financial / Capability / Risk> | … | <name> | <what leaders decide with it> |

## 4. KPI Definitions
| KPI ID | Linked OBJ | KPI name | Formula | Source system | Baseline (value + date) | Target (value + date) | Leading / lagging | Owner | Attribution caveats |
|---|---|---|---|---|---|---|---|---|---|
| KPI-01 | OBJ-01 | … | <formula> | <system> | <value, YYYY-MM-DD> | <value, YYYY-MM-DD> | <leading / lagging> | <name> | <lag, attribution risk, exclusions> |

## 5. Initiative-to-KPI Mapping
| MAP ID | Initiative | Linked KPI | Contribution mechanism | Expected movement | Confidence | Time to signal |
|---|---|---|---|---|---|---|
| MAP-01 | <initiative name> | KPI-0x | <how it moves the metric> | <+X% or directional> | <H/M/L> | <weeks / months post go-live> |

## 6. Vanity / Weak-Metric Removal Log
| ID | Metric considered | Removed because | Replaced by |
|---|---|---|---|
| VAN-01 | … | <gameable / activity only / duplicates KPI-0x / attribution unclear> | KPI-0x or None |

## 7. Measurement Readiness and Data Gaps
| DG ID | Gap | Linked KPI(s) | Remediation | Instrumentation work required | Owner | Target date | Funding status |
|---|---|---|---|---|---|---|---|
| DG-01 | … | KPI-0x | <action> | <tagging / ETL / report / manual interim> | <name> | <YYYY-MM-DD> | <funded / unfunded> |

## 8. Governance Operating Model
| Element | Value |
|---|---|
| Review cadence | <frequency> |
| Preparer | <role> |
| Interpreter / chair | <role> |
| Threshold / escalation rule | <summary> |
| Dispute resolution path | <forum> |
| Stop / pivot / continue decision rule | <how trend triggers action> |
| Metric-integrity checks | <drift, quality, attribution tests> |

## 9. Unresolved Disputes and Open Items
| ID | Item | Type | Owner | Resolution forum | Due date |
|---|---|---|---|---|---|
| OPN-01 | … | <metric definition / ownership / target / baseline> | <name> | <forum> | <YYYY-MM-DD> |

## 10. Sign-Off
- **Reviewers:** <names, roles>
- **Approval forum:** <governance body>
- **Approval date:** <YYYY-MM-DD>
- **Next alignment review:** <YYYY-MM-DD or event trigger>
````
