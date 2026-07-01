# Business Model Canvas — Worked Example (reference only)

````markdown
# Business Model Canvas — VineSense On-Site Soil Monitoring Service

## 1. Canvas Metadata
| Field | Value |
|---|---|
| Canvas date | 2026-04-22 |
| Author | M. Kurilenko, Senior BA |
| Subject scope | Subscription IoT soil-monitoring service for mid-size vineyards (10–80 ha) in southern Europe |
| Purpose | Validate concept ahead of seed-funding decision |
| Sponsor | D. Rossi, CEO |
| Inputs consulted | 12 vineyard-manager interviews, EU CAP grant scheme docs, competitor teardown of Vinny & Prospero sensors |
| Version / status | v0.2 draft for advisory board |
| Confidence overall | M |

## 2. Canvas Summary
- **Target segment(s):** Independent mid-size vineyards (10–80 ha) in Italy, Spain, Portugal producing DOCG/DOP wines.
- **Core value proposition:** Reduce irrigation waste by 25% and yield-loss incidents by cutting soil-moisture response time from days to hours, without a full precision-ag rebuild.
- **Revenue mechanic:** Hardware + installation one-time fee, plus per-hectare monthly SaaS subscription; tiered by number of sensor nodes.
- **Top validated blocks:** CS, VP (confirmed by interviews V-01, V-02).
- **Top hypothesis blocks:** CH, KP, RS (pricing, channel, partner model untested).
- **Top capability gaps:** Field installation network, LoRaWAN gateway partnerships, agronomist support.

## 3. Canvas Blocks
| Block ID | Block | Content | Evidence status | Confidence | Linked assumption IDs |
|---|---|---|---|---|---|
| CS | Customer Segments | Independent mid-size DOCG/DOP vineyards (10–80 ha) in IT/ES/PT; decision-maker is owner-operator or cellar master | Validated | H | H-01 |
| VP | Value Propositions | Hourly soil-moisture + temperature + salinity readings delivered to mobile app; irrigation recommendation engine; CAP-grant-ready reports | Inferred | M | H-02, H-03 |
| CH | Channels | Direct sales via agronomist partners; cooperative trade shows; pilot-to-paid self-serve | Hypothesis | L | H-04 |
| CR | Customer Relationships | Annual contract + dedicated agronomist advisor + quarterly on-site review | Hypothesis | M | H-05 |
| RS | Revenue Streams | One-time: €3,900 hardware+install per 10 ha block; Subscription: €49/ha/month | Hypothesis | L | H-06 |
| KR | Key Resources | LoRaWAN sensor IP, cloud platform, agronomist network, CAP-grant knowledge base | Inferred | M | H-07 |
| KA | Key Activities | Hardware assembly, firmware dev, data science on irrigation models, field installation, customer success | Inferred | M | — |
| KP | Key Partnerships | Agronomist consultancies, LoRaWAN gateway operator, CAP-grant broker, insurance co-marketing | Hypothesis | L | H-08 |
| CO | Cost Structure | BOM per sensor ~€140; installation ~€180/site; agronomist support €95/hr; cloud ~€0.8/ha/month | Inferred | M | H-09 |

## 4. Block Consistency Checks
| ID | Check | Blocks compared | Finding | Action needed |
|---|---|---|---|---|
| CHK-01 | Can channels reach segment? | CS × CH | Partial — direct sales assumes agronomist partner density we have not confirmed in PT | H-04 interviews required in PT |
| CHK-02 | Do key activities support value promise? | VP × KA | Irrigation recommendation engine requires data-science capability not currently staffed | Hire / partner for agronomy ML |
| CHK-03 | Do revenue streams cover cost structure? | RS × CO | Break-even needs ~1,100 paid hectares; unit math thin (see section 5) | Pricing sensitivity test H-06 |
| CHK-04 | Do partners fill capability gaps? | KP × KR | LoRaWAN coverage partner not identified for SW Portugal | Partner scout CG-03 |

## 5. Unit-Economics Sanity Check
| Item | Value | Source / assumption | Confidence |
|---|---|---|---|
| Average revenue per customer per month | €1,470 (30 ha × €49) | Assumed mid-tier customer size 30 ha | M |
| Direct cost to serve per customer per month | €380 (cloud + support allocation) | CO block estimate | M |
| Gross margin per customer | €1,090 / 74% | derived | M |
| Customer acquisition cost (CAC) | €2,800 | Agronomist-led sales assumption H-04 | L |
| Payback period | 2.6 months | derived | M |
| Break-even customer count | ~38 customers (at avg 30 ha) | derived | L |

## 6. Hypotheses and Validation Plan
| ID | Hypothesis | Linked block | Impact if wrong | Uncertainty | Validation method | Metric / learning signal | Owner | Target date |
|---|---|---|---|---|---|---|---|---|
| H-01 | Target segment is owner-operators, not corporate estates | CS | M — different GTM | L | 8 more interviews in ES | Segment confirmation ≥70% | A. Lopez (Research) | 2026-05-20 |
| H-02 | Irrigation waste reduction ≥20% achievable at scale | VP | H — core claim | H | 3-vineyard pilot over 90 days | Measured delta vs control rows | G. Haddad (Agronomy) | 2026-08-31 |
| H-03 | CAP-grant eligibility is a strong purchase trigger | VP | M — marketing angle | M | Grant-office interviews in 3 regions | ≥60% confirm eligibility path | K. Moreno (Partnerships) | 2026-06-15 |
| H-04 | Agronomist partners will sell on commission | CH | H — GTM backbone | H | Term-sheet outreach to 10 firms | ≥3 signed LOIs | K. Moreno | 2026-07-15 |
| H-05 | Customers value quarterly on-site review | CR | M — cost base | M | Conjoint survey | Stated willingness to pay uplift | A. Lopez | 2026-06-30 |
| H-06 | €49/ha/month sits inside WTP band | RS | H — revenue | H | Price ladder test n=40 | Conversion at price points | D. Rossi | 2026-07-01 |
| H-07 | Agronomist network reachable as contractors | KR | M — staffing | M | Recruitment pilot in IT | 6 qualified CVs in 30 days | HR | 2026-06-10 |
| H-08 | Insurance co-marketing unlocks discount | KP | L — growth lever | H | 2 insurer conversations | Concrete co-marketing offer | K. Moreno | 2026-09-01 |
| H-09 | BOM stays ≤€140 at 1k-unit volume | CO | M — margin | M | Quote from 3 EMS suppliers | Written quotes | R. Tanaka (Hardware) | 2026-05-31 |

## 7. Capability and Operating-Model Gaps
| ID | Capability gap | Linked block(s) | Build / buy / partner | Owner | Target date | Cost order of magnitude |
|---|---|---|---|---|---|---|
| CG-01 | Irrigation ML recommendation model | VP, KA | Build (hire 1 data scientist) | G. Haddad | 2026-09-30 | M |
| CG-02 | Field installation network (IT/ES/PT) | KA, KP | Partner (agronomist contractors) | K. Moreno | 2026-08-31 | M |
| CG-03 | LoRaWAN gateway coverage in SW Portugal | KR, KP | Partner (telco / Helium operator) | R. Tanaka | 2026-07-31 | S |
| CG-04 | CAP-grant application support | VP, KA | Partner (grant broker) | K. Moreno | 2026-07-15 | S |

## 8. Control, Compliance, and Risk Implications
| ID | Domain | Implication | Linked block | Owner | Routing / forum |
|---|---|---|---|---|---|
| RSK-01 | Privacy / data | Geolocation data tied to vineyard plots; GDPR data-minimization review | KR, KA | DPO | Privacy Impact Review |
| RSK-02 | Regulated | CAP-grant reporting must meet EU Reg 2021/2115 audit trail | VP | K. Moreno | Compliance Register |
| RSK-03 | Operational | Sensor failure during harvest window = reputational risk | KA | R. Tanaka | Ops Risk Review |
| RSK-04 | Partner | Agronomist exclusivity clauses may constrain growth | KP | D. Rossi | Commercial Council |

## 9. Strategic Trade-offs — Pursue / Defer / Stop
| ID | Decision | Rationale | Linked block / hypothesis | Owner | Status |
|---|---|---|---|---|---|
| TO-01 | Pursue pilot in Italy Q3 | Highest segment density; agronomist partners ready | H-02, H-04 | D. Rossi | Confirmed |
| TO-02 | Defer Portugal launch to FY28 | Gateway coverage gap (CG-03) | CH, KP | D. Rossi | Confirmed |
| TO-03 | Stop development of weather-station add-on | Dilutes core value promise; not in WTP driver list | VP | G. Haddad | Confirmed |
| TO-04 | Defer insurance co-marketing | Growth lever, not MVP | KP | K. Moreno | Confirmed |

## 10. Review and Sign-Off
- **Reviewers:** D. Rossi (CEO), G. Haddad (Head of Agronomy), R. Tanaka (Head of Hardware), K. Moreno (Partnerships)
- **Approval forum:** Advisory Board
- **Approval date:** 2026-05-12
- **Next review trigger:** Outcome of H-02 pilot (2026-08-31) or H-06 price test (2026-07-01), whichever is earlier.
````
