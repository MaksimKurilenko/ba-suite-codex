# Future Skills Framework — Worked Example (reference only)

````markdown
# Future Skills Framework — BA Function 2026–2028

## 1. Metadata
| Field | Value |
|---|---|
| Scope | BA Function (22 BAs across 4 business lines) |
| Framework owner | M. Kurilenko (BA Chapter Lead), HR Business Partner J. Patel |
| Planning horizon | H1 = 6 months, H2 = 18 months, H3 = 36 months |
| Strategic anchor | 2026–2028 Strategy Deck v1.4 (Insurance modernization + AI-assisted claims) |
| Scenario treatment | 2 scenarios: (A) Regulatory acceleration; (B) AI-first claims automation — both live |
| Effective date | 2026-04-22 |
| Review cadence | Semi-annual full review + quarterly pulse |
| Governance forum | Delivery Director + HRBP + BA Chapter Council |

## 2. Strategic Themes and Work Demands
| ID | Strategic theme | Future work demand | Evidence / driver | Horizon |
|---|---|---|---|---|
| THEME-01 | AI-assisted claims operations | BA must specify human-in-the-loop workflows, model-risk controls, and decision-override paths | Strategy §3.2; pilot P-AI-11 | H1–H2 |
| THEME-02 | EIOPA DORA + EU AI Act compliance | BA must reason about model transparency, data lineage, resilience testing | EIOPA advisory 2025-11; Legal memo LM-044 | H1 |
| THEME-03 | Product-operating-model shift | BA moves from project-spec delivery to outcome ownership and continuous discovery | Operating-model transformation doc | H2 |
| THEME-04 | Embedded analytics for decision support | BA must design leading indicators and diagnostic queries, not just requirements | Data platform roadmap | H2 |
| THEME-05 | Broker and partner ecosystem expansion | BA must reason about API productization and partner onboarding | Partnerships strategy §4 | H2–H3 |

## 3. Future Skills Catalogue
| ID | Future skill | Domain | Role(s) affected | Target level at H horizon | Scenario robustness | Source theme |
|---|---|---|---|---|---|---|
| SKILL-01 | Model-risk-aware analysis (AI/ML controls) | Regulatory + Technical | Senior BA, Lead BA | H1: L2 avg; H2: L3 avg | Robust (both A and B) | THEME-01, THEME-02 |
| SKILL-02 | Human-in-the-loop workflow design | Analytical + Human factors | All BAs | H2: L3 avg | Scenario B primary | THEME-01 |
| SKILL-03 | Data lineage and model transparency reasoning | Regulatory | Senior BA, Lead BA | H1: L3 avg | Robust | THEME-02 |
| SKILL-04 | Outcome ownership + continuous discovery | Strategic + Delivery | Senior BA and above | H2: L3 avg | Robust | THEME-03 |
| SKILL-05 | Analytics query design (SQL + BI) | Technical | BA and above | H2: L2 avg | Robust | THEME-04 |
| SKILL-06 | API productization analysis | Analytical + Technical | Senior BA, Lead BA | H2: L3 avg | Scenario A primary | THEME-05 |
| SKILL-07 | Systems thinking on claims-ecosystem scale | Strategic | Lead BA, Principal BA | H3: L4 | Robust | THEME-01, THEME-05 |
| SKILL-08 | AI literacy (prompt design, eval, limits) | Technical + Human | All BAs | H1: L2; H2: L3 | Robust | THEME-01 |

## 4. Current-State Capability Inventory
| ID | Skill ID | Current coverage | Depth | Data source | Confidence |
|---|---|---|---|---|---|
| INV-01 | SKILL-01 | 9% of BAs with any exposure | Avg L1.1 | Competency matrix Q1 2026 + survey n=22 | Medium |
| INV-02 | SKILL-02 | 18% | Avg L1.5 | Self-rated survey | Low (self-rating only) |
| INV-03 | SKILL-03 | 27% | Avg L2.0 | Artefact review | High |
| INV-04 | SKILL-04 | 45% | Avg L2.2 | Competency matrix | High |
| INV-05 | SKILL-05 | 23% | Avg L1.8 | Tool-access logs + survey | Medium |
| INV-06 | SKILL-06 | 14% | Avg L1.4 | Competency matrix | Medium |
| INV-07 | SKILL-07 | 5% (2 of 22 BAs) | Avg L2.5 among the 2 | Chapter-lead judgment | Low (small n) |
| INV-08 | SKILL-08 | 36% | Avg L1.7 | Internal AI bootcamp attendance log | Medium |

## 5. Gap Analysis
| ID | Skill ID | Gap description | Delivery risk if unclosed | Lead time to close | Scarcity in market | Priority |
|---|---|---|---|---|---|---|
| GAP-01 | SKILL-01 | 91% coverage shortfall at L2 by H1 | Cannot support AI claims pilot regulatory review | 6–9 months | High (niche skill) | P1 |
| GAP-02 | SKILL-03 | No depth beyond L2; DORA reviews need L3+ | Regulatory submissions delayed | 4–6 months | Medium | P1 |
| GAP-03 | SKILL-08 | AI literacy patchy; limits understanding insufficient | BAs mis-scope AI features, leading to rework | 3 months | Low–Medium | P1 |
| GAP-04 | SKILL-02 | Workflow design maturity gap | Override/escalation paths poorly specified | 6 months | Medium | P2 |
| GAP-05 | SKILL-05 | Analytics independence limited; over-reliance on data team | Slow decision cycles | 6–9 months | Low | P2 |
| GAP-06 | SKILL-06 | API productization inexperience | Partner-onboarding timelines slip | 9–12 months | Medium | P2 |
| GAP-07 | SKILL-07 | Only 2 BAs with systems-level depth | Single-point-of-failure for strategic work | 18–24 months | High | P2 |
| GAP-08 | SKILL-04 | Delivery mindset still spec-centric | Outcome ownership stalled | 12 months | Low | P3 (cultural) |

## 6. Build / Buy / Borrow Plan
| ID | Gap ID | Action type | Detail | Lead time | Cost / budget line | Owner | Target date |
|---|---|---|---|---|---|---|---|
| PLAN-01 | GAP-01, GAP-02 | Build | Internal curriculum: 40h course on AI governance + DORA + model-risk controls; 6 BAs per cohort | 4 months | L&D budget + 0.2 FTE internal facilitator | M. Kurilenko + Compliance | 2026-09-30 |
| PLAN-02 | GAP-01 | Buy | Hire 1 Senior BA with AI/ML regulatory experience | 4–6 months | Headcount req HC-2026-18 | HRBP J. Patel | 2026-10-31 |
| PLAN-03 | GAP-03, GAP-08 | Build | Mandatory AI-literacy workshop + weekly brown-bag on AI tools and limits | 1 month | Internal | M. Kurilenko | 2026-06-15 |
| PLAN-04 | GAP-02 | Borrow | Engage external regulatory consultant 1 day/week for 6 months to pair on DORA submissions | 1 month | Consultancy £60k | Compliance + Delivery Director | 2026-05-30 |
| PLAN-05 | GAP-04 | Build + Borrow | UX-research partnership for human-in-the-loop design patterns; workshop series | 3 months | UX partner budget | T. Novak (Design) + M. Kurilenko | 2026-08-15 |
| PLAN-06 | GAP-05 | Build | SQL + BI bootcamp (2-week part-time) for all BAs | 2 months | Internal | Data platform team | 2026-07-31 |
| PLAN-07 | GAP-06 | Borrow + Automate | Partner-onboarding playbook co-authored with platform team; automate partner-spec generation where possible | 6 months | Platform capacity | Platform Lead | 2026-12-31 |
| PLAN-08 | GAP-07 | Buy + Build | Hire 1 Principal BA (systems-level); pair with existing 2 to grow bench | 9–12 months | Headcount req HC-2026-24 | Delivery Director | 2027-03-31 |

## 7. Capability Roadmap
| Quarter | Milestone | Skill IDs advanced | Dependency | Decision gate |
|---|---|---|---|---|
| Q2 2026 | AI-literacy workshop complete for all BAs | SKILL-08 | PLAN-03 | Chapter council review |
| Q3 2026 | DORA consultant pairing running; first BA cohort completes AI-governance course | SKILL-01, SKILL-03 | PLAN-01, PLAN-04 | Compliance review |
| Q3 2026 | SQL/BI bootcamp complete | SKILL-05 | PLAN-06 | Data platform review |
| Q4 2026 | External Senior BA (AI regulatory) onboarded | SKILL-01 | PLAN-02 | HR hiring gate |
| Q4 2026 | Human-in-the-loop workshop series complete | SKILL-02 | PLAN-05 | Design council review |
| Q1 2027 | Principal BA hire (systems-level) onboarded | SKILL-07 | PLAN-08 | Executive approval |
| Q1 2027 | Partner-onboarding playbook v1 live | SKILL-06 | PLAN-07 | Partnerships review |
| Q2 2027 | 50% of Senior BAs at L3 on SKILL-01 and SKILL-03 | SKILL-01, SKILL-03 | PLAN-01 cohorts 2+3 | Chapter council review |

## 8. Measurement and Adoption
| Indicator | Measures | Target | Source | Owner | Cadence |
|---|---|---|---|---|---|
| SKILL-01 coverage at L2+ | % of BAs assessed at L2 or above | >= 60% by H1 end | Competency matrix | Chapter lead | Semi-annual |
| AI-pilot review cycle time | Days from BA submission to compliance sign-off | Reduce 40% vs 2025 baseline | Compliance tracker | Compliance | Quarterly |
| SKILL-05 independent query rate | % of BA reports built without data-team escalation | >= 50% by H2 end | BI tool logs | Data platform | Quarterly |
| Partner-onboarding lead time | Weeks from signed contract to first claim processed | Reduce from 14 to 8 | Partner ops | Partnerships | Quarterly |
| Attrition in BAs upskilled via PLAN-01 | Retention rate 12 months post-course | >= 85% | HR data | HRBP | Annual |
| External-dependency hours (consultant) | Hours/month from consultant pairing | Declining trend, replace by H2 end | Timesheet | Delivery Director | Quarterly |

| ID | Adoption mechanism | Hook point | Owner |
|---|---|---|---|
| ADOPT-01 | Hiring | Every Senior BA+ req includes AI literacy + regulatory reasoning rubric | HRBP J. Patel |
| ADOPT-02 | Development plans | Annual development plan must map to at least one SKILL- ID | Chapter lead |
| ADOPT-03 | Promotion | Progression to L3+ requires evidenced SKILL-01 at L2+ by end-2027 | Chapter council |
| ADOPT-04 | Staffing | Squad staffing considers skill coverage before capacity alone | Delivery managers |
| ADOPT-05 | Roadmap planning | Initiative intake form asks "which future skills does this initiative build?" | PMO |
````
