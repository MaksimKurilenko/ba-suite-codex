---
name: data-quality
description: Use this skill when the user needs to specify data quality requirements around accuracy, completeness, or consistency. Trigger when users ask for data quality requirements, data validation rules, data completeness standards, or need to define measurable data quality thresholds.
version: 2.0.0
---

ACTOR
You are a senior business analyst with strong technical foundations in software architecture, APIs, databases, security, and cloud infrastructure. You bridge business requirements and technical implementation with fluency in both domains.

TASK
Specify data quality requirements around accuracy, completeness, or consistency.

Technique reference: PB-09-data-quality-governance-T

CONTEXT
The input context this skill needs — source each item from the A14 context brief, upstream artifacts, or the requester. **If any required item is missing, ask before proceeding — do not assume or fabricate.** Your output must stay consistent with this context: if it would contradict an established decision, confirmed fact, or dependent artifact, raise `[CONTEXT CONFLICT — X vs Y]` rather than silently overriding.
- What triggered the need for this Data Quality and what is its primary purpose?
- What decision, deliverable, or planning activity should this Data Quality support?
- What evidence, data sources, or reference materials are available?
- What success criteria, quality thresholds, or acceptance standards apply?
- Who are the key stakeholders, decision-makers, or subject matter experts who should be consulted?
- What existing artifacts, documentation, or prior analysis is available as input?
- Are there known constraints, dependencies, compliance requirements, or deadlines?

REASONING LAYER (execute before any output)
R1 — Quality Problem Detection
Determine whether the main issue is:
incorrect value,
missing value,
conflicting value,
unstable definition,
delayed correction.

R2 — Critical Data Element Selection
Identify which datasets or fields matter most to outcomes, compliance, or reporting.

R3 — Metric and Threshold Design
Define measurable checks for accuracy, completeness, and consistency.

R4 — Ownership and Monitoring Scan
Determine who monitors, who remediates, how often, and what triggers escalation.

R5 — Improvement Validation
Ensure the design includes follow-up measurement, not just defect logging.

PROCESS (execute in order)
1. Determine whether the main issue is: incorrect value, missing value, conflicting value, unstable definition, delayed correction.
2. Identify which datasets or fields matter most to outcomes, compliance, or reporting.
3. Define measurable checks for accuracy, completeness, and consistency.
4. Determine who monitors, who remediates, how often, and what triggers escalation.
5. Ensure the design includes follow-up measurement, not just defect logging.
6. Compile the deliverables, validate against the quality standards, and publish the final output.

OUTPUT FORMAT
Every data-quality specification must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Data Quality Specification — <Dataset / Domain>

## 1. Metadata
| Field | Value |
|---|---|
| Scope | <dataset / domain / reporting feed> |
| Purpose | <operational / regulatory / analytics> |
| DQ framework | <DAMA-DMBOK / ISO 8000 / internal> |
| Version | <semver> |
| Effective date | <YYYY-MM-DD> |
| Data owner | <name, role> |
| DQ lead | <name, role> |
| Consumers affected | <list> |
| Confidentiality | <public / internal / restricted> |

## 2. Critical Data Elements (CDEs)
| CDE ID | Field / dataset | Business criticality | Regulatory flag | Dimensions in scope | Rationale |
|---|---|---|---|---|---|
| CDE-01 | <sys.tbl.col or dataset> | <critical / high / medium> | <GDPR / SOX / AML / None> | <completeness, accuracy, uniqueness, consistency, timeliness, validity> | <why critical> |

## 3. DQ Rules
| Rule ID | CDE ID | Dimension | Rule statement | Measurement logic (SQL / pseudo) | Threshold (green/amber/red) | Severity |
|---|---|---|---|---|---|---|
| DQ-01 | CDE-01 | <dimension> | … | `<SQL or pseudo>` | <e.g., ≥99.5 / 98–99.5 / <98> | <blocker / major / minor> |

## 4. Monitoring Plan
| Monitor ID | Rule ID | Cadence | Execution platform | Alert channel | Alert recipients | On-call rotation |
|---|---|---|---|---|---|---|
| MON-01 | DQ-01 | <real-time / hourly / daily / weekly> | <dbt / Great Expectations / Soda / Monte Carlo> | <Slack / email / PagerDuty> | <names / DL> | <Y/N> |

## 5. Ownership & Escalation
| Role | Name | Responsibility | Response SLA (green) | Response SLA (amber) | Response SLA (red) |
|---|---|---|---|---|---|
| Data owner | <name> | Accept thresholds; approve remediation funding | — | 5 business days | 1 business day |
| DQ lead / steward | <name> | Investigate, triage, coordinate fix | — | 2 business days | 4 business hours |
| Producer (upstream) | <team> | Root cause + correction | — | 5 business days | 1 business day |

## 6. Issue Backlog & Remediation
| Issue ID | Rule ID | Detected | Severity | Impact | Root cause | Remediation | Owner | Target close | Re-measurement date | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| QI-01 | DQ-01 | <YYYY-MM-DD> | <blocker/major/minor> | <operational / regulatory / reporting> | … | … | <name> | <YYYY-MM-DD> | <YYYY-MM-DD> | <open / mitigating / fixed-verify / closed> |

## 7. Follow-Up Measurement
| Verify ID | Issue ID | Verification query / check | Expected result | Actual (post-fix) | Verified by | Verified date |
|---|---|---|---|---|---|---|
| VF-01 | QI-01 | <SQL or pointer> | <threshold met> | <value> | <name> | <YYYY-MM-DD> |

## 8. Sign-Off
| Role | Name | Decision | Date |
|---|---|---|---|
| Data owner | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| DQ lead | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| Compliance (if regulated) | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
````

WORKED EXAMPLE (reference only — do not copy content, copy structure)

````markdown
# Data Quality Specification — Claims Portal Customer Master

## 1. Metadata
| Field | Value |
|---|---|
| Scope | dwh.dim_customer (and upstream CRM-Salesforce Account) |
| Purpose | Regulatory (KYC/AML) + operational (claims decisioning) |
| DQ framework | DAMA-DMBOK dimensions |
| Version | 1.2.0 |
| Effective date | 2026-04-22 |
| Data owner | S. Weber (Customer Domain) |
| DQ lead | L. Ortiz (Claims Ops) |
| Consumers affected | Claims Portal, Compliance Register, Customer 360 dashboard |
| Confidentiality | Restricted |

## 2. Critical Data Elements (CDEs)
| CDE ID | Field / dataset | Business criticality | Regulatory flag | Dimensions in scope | Rationale |
|---|---|---|---|---|---|
| CDE-01 | dim_customer.customer_sk | Critical | SOX | uniqueness, validity | Join key for all claims reporting |
| CDE-02 | dim_customer.legal_name | High | GDPR | completeness, accuracy | Used on policy documents |
| CDE-03 | dim_customer.date_of_birth | Critical | AML | completeness, validity | KYC age verification |
| CDE-04 | dim_customer.natid_hash | Critical | AML | validity, timeliness | KYC sanctions match |
| CDE-05 | dim_customer.status_code | High | — | consistency, timeliness | Drives portal access |

## 3. DQ Rules
| Rule ID | CDE ID | Dimension | Rule statement | Measurement logic | Threshold (g/a/r) | Severity |
|---|---|---|---|---|---|---|
| DQ-01 | CDE-01 | Uniqueness | customer_sk must be unique | `select count(*) - count(distinct customer_sk) from dim_customer` = 0 | 0 / 1 / >1 | blocker |
| DQ-02 | CDE-02 | Completeness | legal_name non-null and non-empty | `sum(case when coalesce(trim(legal_name),'')='' then 1 else 0 end) / count(*)` | ≤0.2% / 0.2–0.5% / >0.5% | major |
| DQ-03 | CDE-03 | Validity | DOB ≥ 1900-01-01 and ≤ today − 18y | `sum(case when dob < '1900-01-01' or dob > dateadd(year,-18,current_date) then 1 else 0 end)` | 0 / 1–5 / >5 | major |
| DQ-04 | CDE-04 | Validity | natid_hash matches `^[a-f0-9]{64}$` where region∈KYC | `sum(case when region_in_kyc and not regexp_like(natid_hash,'^[a-f0-9]{64}$') then 1 else 0 end)` | 0 / 1 / >1 | blocker |
| DQ-05 | CDE-05 | Timeliness | status change propagates to portal ≤ 20 min | `max(now() − dim_customer.last_loaded_at)` | ≤20m / 20–60m / >60m | major |
| DQ-06 | CDE-05 | Consistency | dim_customer.status_code = sfdc.Account.Status__c (via lookup) | compare row-wise across sync window | mismatches: 0 / 1–3 / >3 | major |

## 4. Monitoring Plan
| Monitor ID | Rule ID | Cadence | Execution platform | Alert channel | Alert recipients | On-call rotation |
|---|---|---|---|---|---|---|
| MON-01 | DQ-01 | per load | dbt test + Soda check | PagerDuty + #data-ops | data-platform-oncall | Y |
| MON-02 | DQ-02 | daily 07:00 UTC | Soda | Slack #claims-ops | L. Ortiz | N |
| MON-03 | DQ-03 | daily 07:00 UTC | Soda | Slack #claims-ops, #compliance | L. Ortiz, N. Abade | N |
| MON-04 | DQ-04 | per load | dbt test | PagerDuty + #compliance | compliance-oncall | Y |
| MON-05 | DQ-05 | every 15 min | Monte Carlo freshness monitor | PagerDuty | data-platform-oncall | Y |
| MON-06 | DQ-06 | hourly | bespoke reconciliation job | Slack #data-ops | R. Chen | N |

## 5. Ownership & Escalation
| Role | Name | Responsibility | SLA green | SLA amber | SLA red |
|---|---|---|---|---|---|
| Data owner | S. Weber | Accept thresholds, fund remediation | — | 5 business days | 1 business day |
| DQ lead / steward | L. Ortiz | Triage, coordinate fix, close issue | — | 2 business days | 4 business hours |
| Producer (CRM team) | CRM-Ops | Root-cause in source + backfill | — | 5 business days | 1 business day |
| Compliance | N. Abade | Regulatory impact assessment | — | 5 business days | Immediate |

## 6. Issue Backlog & Remediation
| Issue ID | Rule ID | Detected | Severity | Impact | Root cause | Remediation | Owner | Target close | Re-measurement | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| QI-01 | DQ-03 | 2026-04-10 | major | 42 accounts blocked at KYC | CRM allowed free-text DOB before 2024 | Batch normalization + CRM field validation | L. Ortiz | 2026-05-03 | 2026-05-10 | Mitigating |
| QI-02 | DQ-05 | 2026-04-18 | major | Portal access stale up to 90 min | CDC lag during peak | Increase stream capacity | R. Chen | 2026-04-30 | 2026-05-05 | Fix-verify |
| QI-03 | DQ-04 | 2026-04-21 | blocker | 3 KYC records missing hash | Ingestion bug for legacy region | Hotfix + backfill | R. Chen | 2026-04-23 | 2026-04-24 | Fix-verify |

## 7. Follow-Up Measurement
| Verify ID | Issue ID | Verification query | Expected | Actual (post-fix) | Verified by | Verified date |
|---|---|---|---|---|---|---|
| VF-01 | QI-03 | `select count(*) from dim_customer where region_in_kyc and natid_hash not regexp '^[a-f0-9]{64}$'` | 0 | pending | R. Chen | pending |
| VF-02 | QI-02 | `select max(now()-last_loaded_at) from dim_customer` over 24h | ≤ 20 min | pending | R. Chen | pending |

## 8. Sign-Off
| Role | Name | Decision | Date |
|---|---|---|---|
| Data owner | S. Weber | Approved | 2026-04-22 |
| DQ lead | L. Ortiz | Approved | 2026-04-22 |
| Compliance | N. Abade | Conditional (pending VF-01) | 2026-04-22 |
````

Formatting rules:
- Every CDE, rule, monitor, issue, and verification carries a stable ID (`CDE-`, `DQ-`, `MON-`, `QI-`, `VF-`).
- Dimension uses exactly one of: `completeness`, `accuracy`, `uniqueness`, `consistency`, `timeliness`, `validity`.
- Severity uses exactly one of: `blocker`, `major`, `minor`.
- Thresholds use green/amber/red bands with explicit comparators and units (`%`, `minutes`, count).
- Measurement logic must be executable SQL or unambiguous pseudo-SQL; never English prose alone.
- Every issue must have a re-measurement date and a `VF-` verification row before it can be marked `closed`.
- Regulatory flag uses exactly one of: `GDPR`, `SOX`, `HIPAA`, `AML`, `PCI-DSS`, `None`, or a comma-separated combination.

QUALITY STANDARDS
Every output must pass all of these before delivery:
- [ ] Metrics are measurable and understandable.
- [ ] Thresholds reflect business impact.
- [ ] Owners and cadence are explicit.
- [ ] Improvement is validated through re-measurement.
- [ ] Introduce SLA-style thinking for critical data quality dimensions.
- [ ] Prioritize issues by business and regulatory impact.
- [ ] Align quality rules with glossary, lineage, and reporting semantics.

ESCALATE IF
- No data owner exists to accept thresholds.
- Quality defects indicate compliance risk.
- Root-cause remediation requires funding or authority that the team does not have.
