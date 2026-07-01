# OKR / KPI Framework — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# OKR / KPI Framework — <Subject>

## 1. Framework Metadata
| Field | Value |
|---|---|
| Framework date | <YYYY-MM-DD> |
| Author | <name, role> |
| Subject / team / org level | <team / product / BU / enterprise> |
| Period | <quarter / half / FY> |
| Governance audience | <audience> |
| Framework type | <OKR / KPI set / hybrid> |
| Sponsor | <name, role> |
| Version / status | <v0.1 draft / v1.0 approved> |

## 2. Vision and Outcome Dimensions
- **Vision statement (strategic intent):** <one paragraph>
- **Outcome dimensions selected:** <bullets — customer / cycle-time quality / risk / capability / financial>
- **Outcome dimensions intentionally omitted:** <bullets with reason, or None>
- **Top outcomes in focus:** <bullets, reference OUT-IDs>

## 3. Objectives / Outcomes
| OUT ID | Outcome statement (plain language) | Dimension | Beneficiary | Decision purpose | Owner |
|---|---|---|---|---|---|
| OUT-01 | … | <customer / process / risk / capability / financial> | <persona / segment> | <what choice this metric informs> | <name> |

## 4. Key Results / KPIs
| KPI ID | Linked OUT | KPI / KR name | Definition (plain language) | Formula | Unit | Leading / lagging | Owner |
|---|---|---|---|---|---|---|---|
| KPI-01 | OUT-0x | … | <definition two readers could calculate identically> | <exact formula> | <unit> | <leading / lagging> | <name> |

## 5. Baselines, Targets, and Review Cadence
| KPI ID | Baseline (value + date) | Target (value + date) | Tolerance range | Review cadence | Data source system | Data owner |
|---|---|---|---|---|---|---|
| KPI-01 | <value, YYYY-MM-DD> | <value, YYYY-MM-DD> | <amber/red bands> | <weekly / monthly / quarterly> | <system> | <name> |

## 6. Initiative-to-Goal Mapping
| MAP ID | Initiative | Linked KPI / KR | Contribution mechanism | Expected movement | Confidence | Time to signal |
|---|---|---|---|---|---|---|
| MAP-01 | … | KPI-0x | <how it moves the metric> | <+X pp / directional> | <H/M/L> | <weeks / months> |

## 7. Guardrails and Paired Metrics
| GRD ID | Primary KPI | Gaming / local-optimization risk | Guardrail metric | Guardrail threshold |
|---|---|---|---|---|
| GRD-01 | KPI-0x | <what could be gamed> | KPI-0y | <value + unit> |

## 8. Data Feasibility and Instrumentation Plan
| DG ID | Gap | Linked KPI(s) | Remediation action | Instrumentation work | Owner | Target date | Funding status |
|---|---|---|---|---|---|---|---|
| DG-01 | … | KPI-0x | <action> | <event tagging / ETL / report / manual interim> | <name> | <YYYY-MM-DD> | <funded / unfunded> |

## 9. Reporting and Governance Operating Model
| Element | Value |
|---|---|
| Check-in cadence | <frequency> |
| Reporting format | <template, required fields> |
| Confidence reporting | <H/M/L per KPI each cadence> |
| Escalation thresholds | <rule> |
| Stop / continue / pivot rule | <how trends trigger action> |
| Metric-integrity review | <drift, data-quality, attribution cadence> |
| Change control for definitions | <approval rule> |

## 10. Scoring Rules (OKR mode)
| Element | Value |
|---|---|
| Scoring scale | <0.0–1.0 with bands> |
| Committed vs aspirational tag | <definition> |
| End-of-period scoring rule | <what score means committed hit vs miss> |
| Carry-over rule | <how missed KRs are treated next period> |

## 11. Sign-Off
- **Reviewers:** <names, roles>
- **Approval forum:** <governance body>
- **Approval date:** <YYYY-MM-DD>
- **Next framework review:** <YYYY-MM-DD or triggering event>
````
