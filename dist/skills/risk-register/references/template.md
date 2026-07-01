# Risk Register — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Risk Register — <Subject>

## 1. Register Metadata
| Field | Value |
|---|---|
| Register date | <YYYY-MM-DD> |
| Author | <name, role> |
| Subject / scope | <initiative / programme / product / operating unit> |
| Planning horizon | <e.g., 6 months / to go-live> |
| Governance audience | <steering / portfolio / risk committee> |
| Risk tolerance statement | <one sentence stating acceptable exposure> |
| Sponsor | <name, role> |
| Version / status | <v0.1 draft / v1.0 approved> |
| Review cadence | <frequency> |

## 2. Executive Summary
- **Top risks by severity:** <bullets, reference RSK-IDs>
- **Risks at or above tolerance:** <count + IDs>
- **Unfunded top mitigations:** <bullets, reference RSK-IDs>
- **Systemic root causes detected:** <bullets, reference SYS-IDs>
- **Decisions requested from sponsor this cycle:** <bullets>

## 3. Scoring Model
| Element | Value |
|---|---|
| Probability scale | <e.g., 1 Very low / 2 Low / 3 Med / 4 High / 5 Very high, with definitions> |
| Impact scale | <definitions per level including financial / delivery / compliance anchors> |
| Severity formula | <e.g., Probability × Impact, or matrix lookup> |
| Severity thresholds | Low: <range>, Medium: <range>, High: <range>, Critical: <range> |
| Escalation rule | <which severity auto-escalates to which forum> |

## 4. Risk Register
| RSK ID | Risk statement (cause → event → impact) | Category | Probability (1–5) | Impact (1–5) | Severity | Owner | Detectability trigger | Status |
|---|---|---|---|---|---|---|---|---|
| RSK-01 | Because <cause>, <event> may occur, leading to <impact> | <delivery / technical / operational / commercial / compliance / data / dependency> | <n> | <n> | <Low/Med/High/Critical> | <name> | <observable leading signal> | <open / mitigating / closed / accepted> |

## 5. Mitigations and Contingencies
| RSK ID | Mitigation actions (reduce probability) | Contingency actions (reduce impact after event) | Mitigation owner | Funding status | Effectiveness evidence |
|---|---|---|---|---|---|
| RSK-01 | … | … | <name> | <funded / partially funded / unfunded> | <what proves mitigation works> |

## 6. Residual Risk
| RSK ID | Residual severity after mitigations | Accepted by | Acceptance forum | Acceptance date | Re-assessment trigger |
|---|---|---|---|---|---|
| RSK-01 | <Low/Med/High/Critical> | <name, role> | <forum> | <YYYY-MM-DD> | <event or date> |

## 7. Risk-to-Plan Impact
| ID | Plan element affected | Linked RSK | Change required | Owner | Target date |
|---|---|---|---|---|---|
| PLN-01 | <scope / sequencing / schedule buffer / governance rule / resourcing> | RSK-0x | <what the plan must change> | <name> | <YYYY-MM-DD> |

## 8. Quantified Exposure
| RSK ID | Quantification basis | Estimated impact (value + unit) | Confidence |
|---|---|---|---|
| RSK-01 | <delay cost / revenue at risk / churn / penalty / run-rate> | <amount + currency or days> | <H/M/L> |

## 9. Systemic Root Causes
| SYS ID | Pattern | Contributing RSK IDs | Proposed governance or process fix | Owner | Decision forum |
|---|---|---|---|---|---|
| SYS-01 | <common root cause across multiple risks> | RSK-0x, RSK-0y | … | <name> | <forum> |

## 10. Escalation Items (this cycle)
| ID | RSK | Escalation reason | Requested decision | Escalation forum | Escalation date |
|---|---|---|---|---|---|
| ESC-01 | RSK-0x | <why it needs sponsor attention> | <specific ask> | <forum> | <YYYY-MM-DD> |

## 11. Closed or Retired Risks
| RSK ID | Outcome | Closure date | Reason / evidence |
|---|---|---|---|
| RSK-0x | <realized / materialized and managed / obsolete / merged into RSK-0y> | <YYYY-MM-DD> | … |

## 12. Review and Sign-Off
- **Reviewers:** <names, roles>
- **Approval forum:** <governance body>
- **Approval date:** <YYYY-MM-DD>
- **Next review:** <YYYY-MM-DD>
````
