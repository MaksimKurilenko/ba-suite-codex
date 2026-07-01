# Business Model Canvas — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Business Model Canvas — <Subject>

## 1. Canvas Metadata
| Field | Value |
|---|---|
| Canvas date | <YYYY-MM-DD> |
| Author | <name, role> |
| Subject scope | <product / proposition / business line> |
| Purpose | <validate concept / compare options / expose operating-model implications> |
| Sponsor | <name, role> |
| Inputs consulted | <research, analytics, prior artefacts> |
| Version / status | <v0.1 draft / v1.0 approved> |
| Confidence overall | <H/M/L> |

## 2. Canvas Summary
- **Target segment(s):** <bullet list>
- **Core value proposition:** <one paragraph>
- **Revenue mechanic:** <how money is made, tier logic>
- **Top validated blocks:** <block names, reference V-IDs>
- **Top hypothesis blocks:** <block names, reference H-IDs>
- **Top capability gaps:** <bullet list, reference CG-IDs>

## 3. Canvas Blocks
| Block ID | Block | Content | Evidence status | Confidence | Linked assumption IDs |
|---|---|---|---|---|---|
| CS | Customer Segments | … | <validated / inferred / hypothesis> | <H/M/L> | <H-0x> |
| VP | Value Propositions | … | … | … | … |
| CH | Channels | … | … | … | … |
| CR | Customer Relationships | … | … | … | … |
| RS | Revenue Streams | … | … | … | … |
| KR | Key Resources | … | … | … | … |
| KA | Key Activities | … | … | … | … |
| KP | Key Partnerships | … | … | … | … |
| CO | Cost Structure | … | … | … | … |

## 4. Block Consistency Checks
| ID | Check | Blocks compared | Finding | Action needed |
|---|---|---|---|---|
| CHK-01 | Can channels reach segment? | CS × CH | <coherent / gap> | <action or None> |
| CHK-02 | Do key activities support value promise? | VP × KA | … | … |
| CHK-03 | Do revenue streams cover cost structure? | RS × CO | … | … |
| CHK-04 | Do partners fill capability gaps? | KP × KR | … | … |

## 5. Unit-Economics Sanity Check
| Item | Value | Source / assumption | Confidence |
|---|---|---|---|
| Average revenue per customer per month | <amount + currency> | … | <H/M/L> |
| Direct cost to serve per customer per month | <amount + currency> | … | … |
| Gross margin per customer | <amount + currency / %> | derived | … |
| Customer acquisition cost (CAC) | <amount + currency> | … | … |
| Payback period | <months> | derived | … |
| Break-even customer count | <number> | derived | … |

## 6. Hypotheses and Validation Plan
| ID | Hypothesis | Linked block | Impact if wrong | Uncertainty | Validation method | Metric / learning signal | Owner | Target date |
|---|---|---|---|---|---|---|---|---|
| H-01 | … | <block ID> | <H/M/L + note> | <H/M/L> | <interview / experiment / data pull> | <observable signal> | <name> | <YYYY-MM-DD> |

## 7. Capability and Operating-Model Gaps
| ID | Capability gap | Linked block(s) | Build / buy / partner | Owner | Target date | Cost order of magnitude |
|---|---|---|---|---|---|---|
| CG-01 | … | <KR / KA / KP> | <build / buy / partner> | <name> | <YYYY-MM-DD> | <S/M/L/XL> |

## 8. Control, Compliance, and Risk Implications
| ID | Domain | Implication | Linked block | Owner | Routing / forum |
|---|---|---|---|---|---|
| RSK-01 | <privacy / security / regulated / fraud / support> | … | <block ID> | <name> | <forum> |

## 9. Strategic Trade-offs — Pursue / Defer / Stop
| ID | Decision | Rationale | Linked block / hypothesis | Owner | Status |
|---|---|---|---|---|---|
| TO-01 | Pursue / Defer / Stop | … | <ID> | <name> | <confirmed / pending> |

## 10. Review and Sign-Off
- **Reviewers:** <names, roles>
- **Approval forum:** <governance body>
- **Approval date:** <YYYY-MM-DD>
- **Next review trigger:** <experiment outcome or date>
````
