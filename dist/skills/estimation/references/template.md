# Estimation Worksheet — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Estimation Worksheet — <What Is Being Estimated>

## 1. Estimation Metadata
| Field | Value |
|---|---|
| Estimate date | <YYYY-MM-DD> |
| Author / facilitator | <name, role> |
| What is estimated | <feature / phase / initiative / change request / full project> |
| Decision supported | <budget approval / sprint planning / contract / feasibility gate> |
| Estimation method | <analogous / three-point PERT / parametric / expert judgment / combination> |
| Method rationale | <one sentence: why this method was chosen given available information> |
| Estimator(s) / source(s) | <names, roles, or reference data sources who supplied the numbers> |
| Confidence level target | <order-of-magnitude ±50% / budgetary ±20% / definitive ±10%> |
| Version / status | <v0.1 draft / v1.0 approved> |
| Review date | <YYYY-MM-DD or TBC — <forum/date>> |

## 2. Executive Summary
- **Total estimated effort (range):** <low–high, unit>
- **PERT weighted average (if applicable):** <value, unit>
- **Contingency (total):** <value, unit>
- **Estimate including contingency:** <value, unit>
- **Overall confidence:** <High / Medium / Low>
- **Open [NEEDS INPUT] items:** <count — see Section 5>
- **Key assumptions:** <bullets referencing EST-IDs>
- **Decisions requested:** <bullets — what must be confirmed before estimate can be finalised>

## 3. Work Breakdown and Estimates
| EST ID | Work unit | Basis | Optimistic | Likely | Pessimistic | PERT Avg | Unit | Confidence | Source |
|---|---|---|---|---|---|---|---|---|---|
| EST-01 | <unit description> | <analogous project X / expert judgment / parametric model Y> | <n> | <n> | <n> | <(O+4L+P)/6> | <days / story points / hours> | <High/Med/Low/[NEEDS INPUT]> | <name, role, or reference> |

_Note: Any row with Source = `[NEEDS INPUT]` means no credible number has been supplied — the agent has not guessed. See Section 5 for follow-up actions._

## 4. Assumptions
| EST ID | Assumption | Impact if wrong | Owner to confirm |
|---|---|---|---|
| EST-01 | <what this estimate assumes about team, tooling, scope, availability, etc.> | <what changes if assumption is violated> | <name or role> |

## 5. Open [NEEDS INPUT] Items
| EST ID | What is missing | Who can provide it | Priority | Target date |
|---|---|---|---|---|
| EST-01 | <what information or number is needed> | <name or role> | <High/Med/Low> | <YYYY-MM-DD or TBC> |

_If no open items: None recorded._

## 6. Contingency and Rationale
| Contingency item | Covers | Basis | Value | Unit |
|---|---|---|---|---|
| <item description> | <risk or unknown it covers — not "general contingency"> | <risk probability × impact / expert judgment on unknowns> | <n> | <days / story points / hours> |

## 7. Totals
| Element | Value | Unit |
|---|---|---|
| Base estimate (sum of likely) | <n> | <unit> |
| PERT weighted total (if applicable) | <n> | <unit> |
| Contingency total | <n> | <unit> |
| **Estimate including contingency** | **<n>** | **<unit>** |
| Optimistic total (without contingency) | <n> | <unit> |
| Pessimistic total (without contingency) | <n> | <unit> |

## 8. Review and Sign-Off
- **Reviewers:** <names, roles>
- **Approval forum:** <governance body / sponsor meeting / sprint planning>
- **Approval date:** <YYYY-MM-DD>
- **Next review trigger:** <event or date that would trigger re-estimation>
````
