# Balanced Scorecard — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Balanced Scorecard — <Subject>

## 1. Scorecard Metadata
| Field | Value |
|---|---|
| Scorecard date | <YYYY-MM-DD> |
| Author | <name, role> |
| Subject scope | <initiative / product / BA practice / transformation> |
| Purpose | <governance / steering / benefits realization / maturity tracking> |
| Sponsor | <name, role> |
| Review audience | <executive / steering / portfolio / team> |
| Version / status | <v0.1 draft / v1.0 approved> |
| Next refresh cadence | <monthly / quarterly / per milestone> |

## 2. Strategic Story
- **Performance narrative:** <one paragraph — what the scorecard must tell leadership>
- **Perspectives selected:** <bullet list — only those used, with justification per item>
- **Perspectives intentionally omitted:** <bullet list with reason, or None>
- **Top outcomes tracked:** <bullet list, reference OBJ-IDs>
- **Known measurement gaps:** <bullet list, reference DG-IDs>

## 3. Perspectives and Objectives
| Perspective ID | Perspective | Objective ID | Objective | Rationale for inclusion | Owner |
|---|---|---|---|---|---|
| P-01 | <Customer / Process / Financial / Capability / Risk / Delivery> | OBJ-01 | … | <why this objective matters in this context> | <name> |

## 4. KPI Catalogue
| KPI ID | Perspective | Objective | KPI name | Leading / lagging | Current baseline | Target | Threshold R/A/G | Owner |
|---|---|---|---|---|---|---|---|---|
| KPI-01 | P-01 | OBJ-01 | … | <leading / lagging> | <value + unit> | <value + unit by date> | R: … / A: … / G: … | <name> |

## 5. KPI Dictionary
| KPI ID | Definition | Formula | Data source | Refresh frequency | Calculation owner | Interpretation notes | Gaming risk and guardrail |
|---|---|---|---|---|---|---|---|
| KPI-01 | <plain-language definition> | <exact formula> | <system / report> | <daily / weekly / monthly / quarterly> | <name> | <what a movement means / caveats> | <risk + paired metric KPI-0x> |

## 6. Leading vs Lagging Balance Check
| Perspective | Count leading | Count lagging | Balance assessment | Action |
|---|---|---|---|---|
| P-01 | <n> | <n> | <balanced / leading-light / lagging-light> | <add / remove / retire> |

## 7. Data Gaps and Instrumentation Plan
| ID | Gap | Linked KPI(s) | Remediation action | Owner | Target date | Funding status |
|---|---|---|---|---|---|---|
| DG-01 | … | KPI-0x | <event tagging / report build / manual interim> | <name> | <YYYY-MM-DD> | <funded / unfunded> |

## 8. Thresholds and Management Actions
| KPI ID | Red trigger | Amber trigger | Expected management action | Escalation forum | Decision timebox |
|---|---|---|---|---|---|
| KPI-01 | <condition> | <condition> | <what happens when triggered> | <forum> | <SLA e.g., 5 business days> |

## 9. Governance and Review Operating Model
| Element | Value |
|---|---|
| Review cadence | <frequency + duration> |
| Preparer | <role> |
| Interpreter / chair | <role> |
| Change-control rule for KPI definitions | <summary> |
| Dispute resolution path | <forum> |
| Correction / restatement policy | <how historical data is corrected> |

## 10. Retired or Rejected Metrics
| ID | Metric considered | Reason not used | Decision date |
|---|---|---|---|
| RET-01 | … | <vanity / unmeasurable / gaming / duplicates KPI-0x> | <YYYY-MM-DD> |

## 11. Sign-Off
- **Reviewers:** <names, roles>
- **Approval forum:** <governance body>
- **Approval date:** <YYYY-MM-DD>
- **Next definition review:** <YYYY-MM-DD — before trend integrity is risked>
````
