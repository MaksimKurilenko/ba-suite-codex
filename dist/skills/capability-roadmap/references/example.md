# Capability Roadmap — Worked Example (reference only)

````markdown
# Capability Roadmap — Horizon Agri Precision-Irrigation Platform

## 1. Roadmap Metadata
| Field | Value |
|---|---|
| Roadmap date | 2026-04-22 |
| Author | M. Kurilenko, Senior BA |
| Subject / product line | Precision-irrigation SaaS for mid-size arable farms (200–2,000 ha), EU market |
| Planning horizon | 18 months — FY27 to H1 FY28 |
| Governance audience | Executive + cross-team (Product, Eng, Field Ops, Partnerships) |
| Sponsor | A. Pereira, VP Product |
| Version / status | v0.8 draft for executive roadmap council |
| Confidence posture | Committed for H1 FY27; Directional for H2 FY27; Exploratory for H1 FY28 |

## 2. Vision Board
- **Product vision:** Reduce irrigation water use by 20% on mid-size arable farms while preserving yield, by combining satellite imagery, soil probes, and weather-model inputs into daily irrigation advisories delivered to existing farm-management systems.
- **Target customer segments:** Mid-size arable farms 200–2,000 ha in DE/FR/ES/IT operating on 3-crop rotations; farm cooperatives managing ≥10 member farms.
- **Problems solved:** Over-irrigation driven by calendar scheduling; lack of sensor density; incompatibility with existing FMS tools.
- **Target outcomes (12–18 months):** 350 paying farms; 18% average water-use reduction on enrolled fields; integration with 3 leading FMS (John Deere Operations Center, Climate FieldView, 365FarmNet).
- **What we are not doing:** Building our own FMS; pursuing livestock segment; launching in non-EU regions; selling directly to smallholders <50 ha.

## 3. Capability Map
| CAP ID | Capability | Definition (what it enables) | Current maturity (1–5) | Target maturity | Linked outcome | Owner |
|---|---|---|---|---|---|---|
| CAP-01 | Satellite NDVI ingestion and field masking | Near-real-time NDVI per field polygon | 3 | 5 | Water-use reduction | Data Eng |
| CAP-02 | Soil-probe telemetry (LoRaWAN) | Moisture + temperature streaming at 15-min cadence | 2 | 4 | Water-use reduction | Hardware + IoT |
| CAP-03 | Weather-model integration | 10-day micro-forecast per field | 2 | 4 | Water-use reduction | Data Eng |
| CAP-04 | Irrigation advisory engine (ML) | Daily per-field recommendation with confidence | 1 | 4 | Water-use reduction, yield preservation | ML / Agronomy |
| CAP-05 | FMS integration layer | Push advisories into 3 FMS platforms | 0 | 3 | FMS interoperability | Platform |
| CAP-06 | Farm onboarding self-serve | Import field polygons and crop plans | 2 | 4 | Paying farms count | Product |
| CAP-07 | Cooperative multi-farm admin | Manage ≥10 farms under one admin | 0 | 3 | Cooperatives enrolled | Product |
| CAP-08 | Regulatory reporting (CAP / Nitrates Directive) | Generate audit-ready water-use reports | 1 | 3 | Compliance value proposition | Product + Compliance |

## 4. Release Slices (MVP / MMP / Later)
| REL ID | Slice name | Type (MVP / MMP / Expand / Harden) | Capabilities delivered | Target customer outcome | Readiness evidence required | Target window | Confidence |
|---|---|---|---|---|---|---|---|
| REL-01 | Closed pilot — DE, 20 farms | MVP | CAP-01, CAP-02, CAP-04 (v0.5) | Advisories visible in web app; pilot NPS ≥40 | Onboarded 20 farms; ≥75% advisory adoption; data pipeline uptime ≥95% | 2026-06 to 2026-09 | Committed |
| REL-02 | Open beta — DE+FR, 120 farms | MMP | CAP-01, CAP-02, CAP-03, CAP-04 (v1.0), CAP-06 | 15% water-use reduction demonstrated; self-serve onboarding live | Instrumented cohort comparison; support SLA 8h; payment flow live | 2026-10 to 2027-01 | Committed |
| REL-03 | FMS integration wave 1 (John Deere, Climate) | Expand | CAP-05 (2 integrations) | Advisories flow into FMS for ≥60% active farms | Integration certification from both FMS partners | 2027-02 to 2027-04 | Directional |
| REL-04 | Cooperative admin | Expand | CAP-07 | 5 cooperatives managing ≥10 farms each | 5 cooperatives onboarded; admin CSAT ≥4/5 | 2027-03 to 2027-05 | Directional |
| REL-05 | ES + IT launch | Expand | Localization, regulatory reports | 80 paying farms in ES/IT by end of slice | Nitrates-Directive report approved in ES/IT regions | 2027-05 to 2027-08 | Directional |
| REL-06 | Harden + scale | Harden | Advisory engine v2 | Water-use reduction 18%+; SLA 99.5% | Accuracy benchmark on 3 crop types; SOC 2 Type II | 2027-06 to 2027-09 | Directional |
| REL-07 | 365FarmNet integration + CAP reporting | Expand | CAP-05 (3rd), CAP-08 | 3rd FMS live; regulatory reports generated for 80% of paying farms | Integration certification; CAP report signed off by 3 cooperatives | 2027-09 to 2027-12 | Exploratory |

## 5. Milestones and Outcome Measures
| MLS ID | Milestone | Linked REL | Outcome measure | Baseline | Target | Decision point triggered |
|---|---|---|---|---|---|---|
| MLS-01 | Pilot close | REL-01 | Pilot water-use reduction vs matched control | 0% | ≥12% | Go/no-go for REL-02 |
| MLS-02 | Beta cohort review | REL-02 | Paying farms; water-use reduction | 20 pilot | 120 paying, 15% reduction | Fund REL-03 and REL-04 in parallel |
| MLS-03 | FMS wave 1 complete | REL-03 | % of paying farms active in FMS | 0% | ≥60% | Fund REL-07 3rd FMS |
| MLS-04 | Cooperative milestone | REL-04 | Cooperatives onboarded | 0 | 5 | Expand cooperative capability |
| MLS-05 | ES/IT entry | REL-05 | Farms in new markets | 0 | 80 | Commit to DE+FR+ES+IT as core |
| MLS-06 | Harden checkpoint | REL-06 | Advisory engine accuracy; SLA | — | Accuracy ≥90% 3 crops; SLA 99.5% | Commit to scale and 3rd FMS |

## 6. Dependencies
| DEP ID | Dependency | Type | Linked REL / CAP | Owner | Readiness | Confidence | Needed-by date |
|---|---|---|---|---|---|---|---|
| DEP-01 | LoRaWAN gateway coverage partner in rural DE | Vendor | CAP-02 / REL-01 | Partnerships | In-flight | M | 2026-06-01 |
| DEP-02 | Satellite NDVI data contract (Sentinel Hub) | Vendor / data | CAP-01 | Procurement | Ready | H | 2026-05-15 |
| DEP-03 | John Deere Operations Center partner program approval | Vendor / platform | CAP-05 / REL-03 | Partnerships | In-flight | M | 2026-11-01 |
| DEP-04 | Climate FieldView API access | Vendor / platform | CAP-05 / REL-03 | Partnerships | Not started | L | 2026-12-01 |
| DEP-05 | 365FarmNet partner program | Vendor / platform | CAP-05 / REL-07 | Partnerships | Not started | L | 2027-06-01 |
| DEP-06 | EU GDPR DPIA for soil-location data | Control | CAP-02 / REL-01 | DPO | In-flight | H | 2026-05-30 |
| DEP-07 | SOC 2 Type II | Control | REL-06 | Security | Not started | M | 2027-06-01 |
| DEP-08 | Agronomy SME (2 contractors) for advisory engine tuning | Team | CAP-04 | HR | In-flight | M | 2026-06-30 |
| DEP-09 | Multilingual support (DE/FR/ES/IT) | Ops | REL-02, REL-05 | Support Ops | Not started | M | 2026-10-15 |

## 7. Critical Path and Sequencing Rationale
| SEQ ID | Sequencing choice | Why this order | Alternatives considered | Buffer applied |
|---|---|---|---|---|
| SEQ-01 | REL-01 before REL-02 | Pilot evidence required to justify open-beta scale and advisory accuracy | Skip pilot; start with open beta | 4 weeks |
| SEQ-02 | REL-03 before REL-04 | FMS integration is prerequisite for cooperatives using multi-farm views | Parallel with REL-04 | 3 weeks |
| SEQ-03 | REL-06 harden before REL-07 | New FMS integration requires hardened platform | Parallelize | 4 weeks |
| SEQ-04 | REL-05 after REL-03 | Need FMS integrations live before expanding regulatory reporting to ES/IT | Launch ES/IT first | 2 weeks |

## 8. Assumptions and Risks
| AR ID | Assumption or risk | Type | Linked REL / CAP | Impact if wrong | Mitigation or validation | Owner |
|---|---|---|---|---|---|---|
| AR-01 | Pilot demonstrates ≥12% water-use reduction | Assumption | REL-01 | H — no beta justification | Matched-control study design; independent statistician | A. Pereira |
| AR-02 | LoRaWAN coverage adequate in target DE regions | Assumption | CAP-02 | H — sensor data unusable | Pre-install coverage survey in 3 regions | Partnerships |
| AR-03 | John Deere partner approval by 2026-11 | Assumption | DEP-03 / REL-03 | H — delays FMS wave | Engage backup (Climate) in parallel | Partnerships |
| AR-04 | Agronomy hires onboarded by 2026-06-30 | Assumption | CAP-04 | M — advisory quality | HR pre-recruited pipeline; contractor backup | HR |
| AR-05 | DPO confirms soil-location telemetry is non-PII | Assumption | DEP-06 | H — architecture rework | Early DPIA engagement | DPO |
| AR-06 | SOC 2 achievable on planned timeline | Risk | DEP-07 | M — cooperative rollout delay | Start readiness audit 6 months early | Security |
| AR-07 | Customer willingness to pay confirmed in pilot | Assumption | REL-02 | H — economics collapse | Pricing test included in pilot | Product |

## 9. Operational Readiness and Compliance Milestones
| ORM ID | Readiness item | Type | Linked REL | Prerequisite for? | Owner | Target date |
|---|---|---|---|---|---|---|
| ORM-01 | Analytics instrumentation across advisory acceptance | Instrumentation | REL-01 | Pilot outcome measurement | Analytics | 2026-05-31 |
| ORM-02 | Support L1/L2 runbook + incident-response plan | Support | REL-02 | Open beta | Support Ops | 2026-09-30 |
| ORM-03 | Multilingual support team (DE/FR) | Support | REL-02 | Open beta | Support Ops | 2026-10-15 |
| ORM-04 | GDPR DPIA complete | Compliance | REL-01 | Pilot launch | DPO | 2026-05-30 |
| ORM-05 | Nitrates Directive report template approved | Compliance | REL-05 | ES/IT launch | Product + Compliance | 2027-03-31 |
| ORM-06 | SOC 2 Type II operating effectiveness | Compliance | REL-06 | Scale release | Security | 2027-06-30 |
| ORM-07 | Customer-facing SLA documented and contractual | Ops | REL-02 | Open beta | Legal + Product | 2026-09-30 |

## 10. Governance Pack
| Element | Value |
|---|---|
| Digest cadence | Monthly executive digest (2 pages); bi-weekly roadmap council (45 min) |
| Change-control rule | Any date shift >4 weeks, scope change to MVP/MMP, or new dependency requires roadmap council approval |
| Decision points | MLS-01 (go/no-go for REL-02), MLS-02 (fund REL-03/04), MLS-03 (fund REL-07), MLS-06 (scale commit) |
| Risk-linkage cadence | Roadmap council reviews top 5 risks from risk register each fortnight |
| Stop / defer rule | Any release whose readiness evidence is not on track by mid-slice review is deferred or re-scoped within 2 weeks |

## 11. Stop and Defer Decisions
| ID | Item | Decision | Rationale | Linked REL / CAP | Owner |
|---|---|---|---|---|---|
| STP-01 | Livestock segment extension | Stop (out of roadmap) | Not a target segment; maintains focus | — | A. Pereira |
| STP-02 | Non-EU expansion (UK, Eastern Europe) | Defer to FY28 | Compliance and partner complexity | REL-05 | A. Pereira |
| STP-03 | In-house NDVI processing | Stop | Vendor (Sentinel Hub) is cost-effective at current scale | CAP-01 | Data Eng |
| STP-04 | Bespoke per-crop advisory models beyond 3 crops | Defer to post-REL-06 | Requires agronomy expansion | CAP-04 | ML / Agronomy |
| STP-05 | Smallholder (<50 ha) segment pricing tier | Defer | Unit economics negative under current CAC | — | Product |

## 12. Sign-Off
- **Reviewers:** A. Pereira (VP Product), Head of Engineering, VP Commercial, Head of Compliance, Partnerships lead
- **Approval forum:** Executive Roadmap Council
- **Approval date:** 2026-05-13
- **Next roadmap refresh:** 2026-10-15 (pre-FY28 planning) or on MLS-02 outcome, whichever is earlier
````
