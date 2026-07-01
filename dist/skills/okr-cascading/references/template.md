# OKR Cascade and Alignment — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# OKR Cascade and Alignment — <Subject>

## 1. Cascade Metadata
| Field | Value |
|---|---|
| Cascade date | <YYYY-MM-DD> |
| Author | <name, role> |
| Cascade level | <enterprise → portfolio / portfolio → program / enterprise → BU> |
| Period | <FY / half / quarter> |
| Governance audience | <executive / portfolio / business unit> |
| Sponsor | <name, role> |
| Version / status | <v0.1 draft / v1.0 approved> |

## 2. Executive Summary
- **Strategic themes:** <bullets, reference THM-IDs>
- **Enterprise objectives:** <bullets, reference OBJ-IDs>
- **Initiatives fully aligned:** <count and IDs>
- **Initiatives misaligned or unowned:** <count and IDs>
- **Duplicates / conflicts surfaced:** <bullets, reference CFL-IDs>
- **Decisions requested from sponsor:** <bullets>

## 3. Strategic Themes
| THM ID | Theme | Business rationale | Owner | Time horizon |
|---|---|---|---|---|
| THM-01 | … | <why it matters now> | <name, role> | <FY / multi-year> |

## 4. Enterprise Objectives and Key Results
| OBJ ID | Linked theme | Objective (outcome language) | Owner | Key Result ID | Key Result | Baseline | Target | Target date |
|---|---|---|---|---|---|---|---|---|
| OBJ-01 | THM-0x | … | <name> | KR-01 | <measurable KR> | <value + unit> | <value + unit> | <YYYY-MM-DD> |
| OBJ-01 | THM-0x | … | <name> | KR-02 | … | … | … | … |

## 5. Cascaded Objectives (Portfolio / BU level)
| Level | C-OBJ ID | Parent OBJ / KR | Cascaded objective | Owner | Target |
|---|---|---|---|---|---|
| Portfolio | C-OBJ-01 | OBJ-0x / KR-0x | … | <name> | <value + unit by date> |
| BU | C-OBJ-02 | OBJ-0x / KR-0x | … | <name> | <value + unit by date> |

## 6. Initiative-to-Objective Alignment Matrix
| INIT ID | Initiative | Linked OBJ / KR | Contribution logic (one sentence) | Contribution magnitude | Confidence | Verdict |
|---|---|---|---|---|---|---|
| INIT-01 | … | OBJ-0x / KR-0x | … | <Primary / Secondary / Incidental> | <H/M/L> | <Aligned / Weakly aligned / Misaligned / Unowned> |

## 7. Duplicates, Conflicts, and Capacity Pressure
| CFL ID | Type | Description | Linked initiatives | Root cause | Rationalization option |
|---|---|---|---|---|---|
| CFL-01 | <duplicate / conflict / capacity overload / sequencing clash> | … | INIT-0x, INIT-0y | … | <merge / stop / sequence / re-scope> |

## 8. Rationalization Recommendations
| RAT ID | Recommendation | Type | Linked INIT / CFL | Rationale | Owner | Decision forum | Decision date |
|---|---|---|---|---|---|---|---|
| RAT-01 | … | <Merge / Stop / Sequence / Re-scope / Continue> | INIT-0x, CFL-0x | … | <name> | <forum> | <YYYY-MM-DD> |

## 9. Leading Indicators for Cascade Health
| LI ID | Indicator | Source | Cadence | Owner | Threshold requiring action |
|---|---|---|---|---|---|
| LI-01 | … | <dashboard / report> | <weekly / monthly / quarterly> | <name> | <value + unit> |

## 10. Stop List
| STP ID | Item to stop | Reason | Linked INIT / OBJ | Effective date | Approver |
|---|---|---|---|---|---|
| STP-01 | … | <duplicate / low contribution / capacity protection / misaligned> | <ID> | <YYYY-MM-DD> | <name> |

## 11. Governance Model
| Element | Value |
|---|---|
| Cascade review cadence | <frequency> |
| OKR check-in cadence | <frequency> |
| Update / change rule | <how OKRs are revised mid-period> |
| Escalation path for cross-portfolio conflicts | <forum> |
| Confidence reporting format | <H/M/L per KR at each check-in> |
| End-of-period scoring rule | <0.0–1.0 with bands> |

## 12. Sign-Off
- **Reviewers:** <names, roles>
- **Approval forum:** <governance body>
- **Approval date:** <YYYY-MM-DD>
- **Next review:** <YYYY-MM-DD>
````
