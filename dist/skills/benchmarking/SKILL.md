---
name: benchmarking
description: Use this skill when the user needs to benchmark a product, feature, or capability against competitors or industry standards. Trigger when users ask for competitive benchmarking, feature comparison, market comparison, or need to assess how a product stacks up against alternatives.
version: 2.0.0
---

ACTOR
You are a senior business analyst with deep expertise in strategic analysis, business case development, and opportunity assessment. You have supported portfolio and investment decisions across multiple domains and think in terms of business value, strategic alignment, and measurable outcomes.

TASK
Benchmark a product, feature, or capability against competitors or industry standards.

Technique reference: PB-04-market-analysis-T

CONTEXT
The input context this skill needs — source each item from the A14 context brief, upstream artifacts, or the requester. **If any required item is missing, ask before proceeding — do not assume or fabricate.** Your output must stay consistent with this context: if it would contradict an established decision, confirmed fact, or dependent artifact, raise `[CONTEXT CONFLICT — X vs Y]` rather than silently overriding.
- What is the subject, scope, and boundaries of this Benchmarking?
- What decision, deliverable, or planning activity should this Benchmarking support?
- What constraints, policies, standards, or compliance requirements apply?
- What evidence, data sources, or reference materials are available?
- Who are the key stakeholders, decision-makers, or subject matter experts who should be consulted?
- What existing artifacts, documentation, or prior analysis is available as input?

REASONING LAYER (execute before any output)
R1 — Benchmark Frame Design
Define who counts as a relevant peer by customer segment, geography, operating model, and price tier so comparisons are not distorted.

R2 — Rubric Integrity Check
Decide the scoring criteria and weights before evidence collection is interpreted, otherwise the benchmark becomes a post-hoc justification tool.

R3 — Evidence Reliability Control
Separate firsthand product evidence, public marketing claims, third-party commentary, and inferred capability interpretation.

R4 — Parity vs Differentiation Logic
Distinguish capabilities required just to stay credible from those that could create preference or commercial advantage.

R5 — Unknown Management
Mark inaccessible or low-confidence competitor areas as unknown instead of backfilling with guesses that contaminate the conclusion.

R6 — Roadmap Translation Filter
Convert comparison results into strategic moves only after checking segment fit, implementation burden, and operating implications.
Rule: Score only against a rubric defined up front and keep the same scale across all compared players.
Rule: Normalize by region, target customer, and packaging tier before declaring a gap or leadership position.
Rule: If evidence is incomplete, preserve the unknown rather than smoothing the table with subjective values.
Rule: Always include a do-nothing or monitor-only option so the analysis does not imply that every gap must be closed.
Rule: Run sensitivity analysis on weights to show whether the conclusion changes materially under a different strategic posture.
Rule: Call out capability debt created by matching a competitor, including support, onboarding, data, or security implications.
Rule: Actively prevent copycat bias by testing whether the compared capability serves the same customer problem in your context.

PROCESS (execute in order)
1. Clarify what decision the benchmark must support: feature parity, pricing move, experience redesign, enterprise readiness, or strategic differentiation.
2. Choose the comparison set intentionally and document why each peer is included so stakeholders cannot shift the benchmark frame later.
3. Build the rubric with explicit definitions for what a low, medium, or high score means for each criterion.
4. Collect evidence in a reusable matrix with source, date, confidence, packaging context, and notes on whether the capability is default, paid, limited, or inferred.
5. Score each player consistently, preserving unknowns and recording where evidence is insufficient to support a claim.
6. Review the matrix for pattern recognition: table-stakes items, weak areas that block market entry, and areas where copying competitors would not fit the strategy.
7. Produce a recommendation pack that links benchmark findings to candidate epics, sequencing choices, dependency concerns, and a rationale for build, partner, buy, defer, or ignore.

OUTPUT FORMAT
Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Benchmark Analysis — <Subject>

## 1. Benchmark Metadata
| Field | Value |
|---|---|
| Benchmark date | <YYYY-MM-DD> |
| Author | <name, role> |
| Subject / capability | <what is being benchmarked> |
| Decision supported | <feature parity / pricing / redesign / enterprise readiness / differentiation> |
| Target customer segment | <segment + geography + packaging tier> |
| Evidence cutoff date | <YYYY-MM-DD> |
| Sponsor | <name, role> |
| Version / status | <v0.1 draft / v1.0 approved> |

## 2. Executive Summary
- **Table-stakes gaps (must close):** <bullets, reference FND-IDs>
- **Potential differentiators:** <bullets, reference FND-IDs>
- **Strategically irrelevant differences (ignore):** <bullets, reference FND-IDs>
- **Do-nothing / monitor-only option:** <stated explicitly>
- **Top recommendations:** <bullets, reference REC-IDs>

## 3. Peer Selection
| PLY ID | Competitor / peer | Inclusion rationale | Segment match | Geo match | Packaging tier match | Include in scoring? |
|---|---|---|---|---|---|---|
| PLY-00 | This product (self) | Baseline | — | — | — | Yes |
| PLY-01 | … | … | <yes / partial / no — note> | <yes / partial> | <yes / partial> | <Yes / No — reason> |

## 4. Rubric — Criteria, Weights, and Anchors
| CRIT ID | Criterion | Weight | Low (1) anchor | Medium (3) anchor | High (5) anchor |
|---|---|---|---|---|---|
| CRIT-01 | … | <%> | <concrete definition> | <concrete definition> | <concrete definition> |

## 5. Evidence Register
| EV ID | PLY ID | Criterion | Evidence | Source | Date | Evidence type | Confidence |
|---|---|---|---|---|---|---|---|
| EV-01 | PLY-0x | CRIT-0x | <observation> | <URL / screenshot / doc> | <YYYY-MM-DD> | <firsthand product / public marketing / third-party / inferred> | <H/M/L> |

## 6. Scoring Matrix
| PLY ID | CRIT-01 | CRIT-02 | CRIT-03 | CRIT-04 | CRIT-05 | CRIT-06 | Weighted total | Unknown cell count |
|---|---|---|---|---|---|---|---|---|
| PLY-00 | <n or Unknown> | … | … | … | … | … | <n> | <count> |

## 7. Findings Synthesis
| FND ID | Finding | Classification | Affected criteria | Evidence IDs | Strategic implication |
|---|---|---|---|---|---|
| FND-01 | … | <table-stakes gap / differentiator / irrelevant difference / capability debt risk> | CRIT-0x, CRIT-0y | EV-0x, EV-0y | … |

## 8. Weight Sensitivity Analysis
| SEN ID | Weight scenario | What changed | Top-ranked player | Does recommendation change? |
|---|---|---|---|---|
| SEN-01 | Base weights | n/a | <player> | — |
| SEN-02 | Shift weight from CRIT-0x to CRIT-0y | <amount> | <player> | <yes / no> |

## 9. Roadmap / Packaging Recommendations
| REC ID | Recommendation | Linked finding | Build / Buy / Partner / Defer / Ignore | Capability debt risk | Segment-fit check | Dependency notes | Owner |
|---|---|---|---|---|---|---|---|
| REC-01 | … | FND-0x | <B / Buy / P / D / I> | <L/M/H + note> | <fits target segment? note> | <integration / support / data> | <name> |

## 10. Unknowns and Validation Plan
| UNK ID | Unknown / gap in evidence | Affected PLY + CRIT | Validation method | Owner | Target date |
|---|---|---|---|---|---|
| UNK-01 | … | PLY-0x / CRIT-0x | <mystery shop / interview / trial / partner disclosure> | <name> | <YYYY-MM-DD> |

## 11. Sign-Off
- **Reviewers:** <names, roles>
- **Approval forum:** <governance body>
- **Approval date:** <YYYY-MM-DD>
- **Next refresh:** <YYYY-MM-DD or trigger>
````

WORKED EXAMPLE

````markdown
# Benchmark Analysis — TalentOrbit Applicant Tracking System (ATS) vs Mid-Market Peers

## 1. Benchmark Metadata
| Field | Value |
|---|---|
| Benchmark date | 2026-04-22 |
| Author | M. Kurilenko, Senior BA |
| Subject / capability | TalentOrbit ATS vs peers in the mid-market HR-tech segment (500–5,000 FTE customers) |
| Decision supported | Roadmap and packaging for FY27: which capability gaps to close, which to monetise, which to ignore |
| Target customer segment | Mid-market (500–5,000 FTE), US and UK, Professional tier pricing |
| Evidence cutoff date | 2026-04-15 |
| Sponsor | K. Patel, VP Product |
| Version / status | v0.8 draft for product council |

## 2. Executive Summary
- **Table-stakes gaps (must close):** FND-01 (offer-letter e-signature native integration), FND-03 (WCAG 2.2 AA accessibility), FND-06 (SOC 2 Type II report).
- **Potential differentiators:** FND-04 (best-in-class interview-scorecard rubric), FND-07 (candidate-sourcing browser extension).
- **Strategically irrelevant differences (ignore):** FND-08 (gamified candidate dashboards — no SMB adoption signal in mid-market), FND-10 (blockchain credential verification — niche use).
- **Do-nothing / monitor-only option:** Explicitly preserved for video-interview-AI (FND-09) — monitor accuracy claims but do not build in FY27.
- **Top recommendations:** REC-01 build e-sign integration; REC-03 partner for accessibility remediation; REC-04 monetise interview scorecards at Enterprise tier; REC-07 ignore gamification; REC-05 defer video-AI.

## 3. Peer Selection
| PLY ID | Competitor / peer | Inclusion rationale | Segment match | Geo match | Packaging tier match | Include in scoring? |
|---|---|---|---|---|---|---|
| PLY-00 | TalentOrbit (self) | Baseline | — | — | — | Yes |
| PLY-01 | Greenhouse | Dominant mid-market ATS | Yes | Yes | Yes — Growth tier | Yes |
| PLY-02 | Lever | Core competitor on sourcing | Yes | Yes | Yes | Yes |
| PLY-03 | Workable | Mid-market with strong accessibility | Yes | Yes | Yes | Yes |
| PLY-04 | Ashby | Emerging strong interview tools | Yes | Partial — weaker UK | Partial — plan differs | Yes with caveat |
| PLY-05 | Workday Recruiting | Enterprise-focused | Partial — stretches segment | Yes | No — Enterprise tier | No — segment mismatch |
| PLY-06 | SmartRecruiters | Mid-market EU presence | Yes | Yes | Partial | Yes |

## 4. Rubric — Criteria, Weights, and Anchors
| CRIT ID | Criterion | Weight | Low (1) anchor | Medium (3) anchor | High (5) anchor |
|---|---|---|---|---|---|
| CRIT-01 | Candidate experience | 15% | Slow, multi-step, mobile-broken | Mobile-responsive, 10+ min application | Under 5 min, mobile-native, saved-session |
| CRIT-02 | Offer-letter e-signature | 10% | External hand-off required | Partner integration (OAuth redirect) | Native integrated workflow with audit trail |
| CRIT-03 | Interview scorecards / structured interviews | 15% | Freeform notes only | Template support, basic reporting | Rubric-based, calibration, bias flags |
| CRIT-04 | Sourcing / candidate browser extension | 10% | None | Basic import from LinkedIn | Enriched profiles + cross-site enrichment |
| CRIT-05 | Accessibility (WCAG) | 15% | Major gaps (no alt text, keyboard traps) | Partial AA | AA fully conformant + published VPAT |
| CRIT-06 | Enterprise readiness (SSO, SCIM, audit logs) | 15% | SSO optional, limited audit | SSO + audit, SCIM at Enterprise tier | SSO + SCIM + full audit + role granularity standard |
| CRIT-07 | Data security (SOC 2, pen test) | 10% | No public attestation | SOC 2 Type I | SOC 2 Type II + ISO 27001 + recent pen test |
| CRIT-08 | Analytics and DEI insights | 10% | Basic counts | Reports with filters | Real-time dashboards + DEI drill-down with data-quality controls |

## 5. Evidence Register
| EV ID | PLY ID | Criterion | Evidence | Source | Date | Evidence type | Confidence |
|---|---|---|---|---|---|---|---|
| EV-01 | PLY-00 | CRIT-02 | Current flow hands off to HelloSign via web redirect | Internal product audit | 2026-04-10 | Firsthand product | H |
| EV-02 | PLY-01 | CRIT-02 | Native e-sign workflow with audit trail | Vendor demo recording | 2026-03-12 | Firsthand product | H |
| EV-03 | PLY-03 | CRIT-05 | Published VPAT for WCAG 2.2 AA | Workable public site | 2026-04-05 | Public marketing | H |
| EV-04 | PLY-00 | CRIT-05 | Accessibility audit noted 14 AA-blocking issues | Internal audit report v2 | 2026-02-20 | Firsthand | H |
| EV-05 | PLY-02 | CRIT-04 | Chrome extension extracts LinkedIn profile → ATS | Firsthand trial | 2026-03-28 | Firsthand product | H |
| EV-06 | PLY-04 | CRIT-03 | Rubric-based interview kits with calibration | Ashby public docs | 2026-04-01 | Public marketing | M |
| EV-07 | PLY-00 | CRIT-07 | SOC 2 Type I achieved; Type II in progress | Compliance register | 2026-04-10 | Firsthand | H |
| EV-08 | PLY-01 | CRIT-07 | SOC 2 Type II + ISO 27001 | Trust portal | 2026-03-01 | Public marketing | H |
| EV-09 | PLY-06 | CRIT-06 | SCIM limited to Enterprise tier | Vendor pricing page | 2026-04-03 | Public marketing | H |
| EV-10 | PLY-04 | CRIT-06 | Audit logs present but SCIM coverage unclear | Trial + docs | 2026-04-02 | Inferred | L |
| EV-11 | PLY-00 | CRIT-01 | Mobile-responsive, application average 8 min | Analytics + usability lab | 2026-02-15 | Firsthand | H |
| EV-12 | PLY-03 | CRIT-08 | DEI dashboard with data-quality toggles | Firsthand demo | 2026-03-20 | Firsthand product | H |
| EV-13 | PLY-02 | CRIT-08 | Reports but no DEI drill-down | Firsthand trial | 2026-03-28 | Firsthand | M |
| EV-14 | PLY-04 | CRIT-02 | E-sign native — partner-based, unclear audit trail | Docs + trial | 2026-04-02 | Inferred | L |
| EV-15 | PLY-01 | CRIT-03 | Structured interview kits; no bias flags | Firsthand demo | 2026-03-12 | Firsthand | M |

## 6. Scoring Matrix
| PLY ID | CRIT-01 | CRIT-02 | CRIT-03 | CRIT-04 | CRIT-05 | CRIT-06 | CRIT-07 | CRIT-08 | Weighted total | Unknown cell count |
|---|---|---|---|---|---|---|---|---|---|---|
| PLY-00 | 3 | 2 | 3 | 2 | 2 | 3 | 3 | 2 | 2.55 | 0 |
| PLY-01 | 4 | 5 | 3 | 3 | 4 | 5 | 5 | 4 | 4.15 | 0 |
| PLY-02 | 4 | 4 | 2 | 5 | 3 | 4 | 4 | 3 | 3.60 | 0 |
| PLY-03 | 4 | 4 | 3 | 2 | 5 | 4 | 4 | 5 | 3.85 | 0 |
| PLY-04 | 5 | 3 | 5 | 3 | 3 | Unknown | 3 | 4 | 3.55 | 1 |
| PLY-06 | 3 | 3 | 3 | 3 | 3 | 4 | 4 | 3 | 3.20 | 0 |

## 7. Findings Synthesis
| FND ID | Finding | Classification | Affected criteria | Evidence IDs | Strategic implication |
|---|---|---|---|---|---|
| FND-01 | Native e-sign is standard across 3 of 5 peers; our OAuth redirect causes 14% candidate drop-off | Table-stakes gap | CRIT-02 | EV-01, EV-02, EV-14 | Build native integration with audit trail |
| FND-02 | Enterprise readiness (SCIM, audit) behind PLY-01, PLY-03 | Table-stakes gap | CRIT-06 | EV-09 | Required to win mid-market enterprise-adjacent deals |
| FND-03 | Accessibility gaps (14 AA-blocking issues) vs PLY-03 published VPAT | Table-stakes gap | CRIT-05 | EV-03, EV-04 | Regulatory and procurement risk in public-sector buyers |
| FND-04 | Interview rubric + calibration absent here; Ashby and Greenhouse use it as differentiator | Potential differentiator | CRIT-03 | EV-06, EV-15 | Build rubric engine at Professional tier; premium bias flags at Enterprise |
| FND-05 | Sourcing extension gap vs PLY-02 | Potential differentiator | CRIT-04 | EV-05 | Build or partner to close; high SMB recruiter pull |
| FND-06 | SOC 2 Type II lacking here; peers have it | Table-stakes gap | CRIT-07 | EV-07, EV-08 | Must complete before enterprise pursuits |
| FND-07 | Our mobile application flow 8 min average vs 5 min best-in-class | Capability debt risk | CRIT-01 | EV-11 | Incremental; worth addressing via saved-session |
| FND-08 | Gamified candidate dashboards absent here; no adoption signal in mid-market | Irrelevant difference | — | — | Do not pursue |
| FND-09 | Video-interview AI emerging — accuracy unverified | Monitor-only | — | — | Track regulatory landscape (NYC AEDT, EU AI Act) |
| FND-10 | Blockchain credential verification — only PLY-04 teases; no customer signal | Irrelevant difference | — | — | Do not pursue |

## 8. Weight Sensitivity Analysis
| SEN ID | Weight scenario | What changed | Top-ranked player | Does recommendation change? |
|---|---|---|---|---|
| SEN-01 | Base weights | n/a | PLY-01 | — |
| SEN-02 | Emphasize Differentiation (+10pp CRIT-03, +5pp CRIT-04; −5pp CRIT-06, −10pp CRIT-07) | Rebalance toward top-of-funnel | PLY-04 edges PLY-01 | No — still must close table-stakes first |
| SEN-03 | Emphasize Enterprise Readiness (+10pp CRIT-06, +5pp CRIT-07; −15pp spread from others) | Upmarket posture | PLY-01 widens lead | No — reinforces REC-02 priority |
| SEN-04 | Emphasize Accessibility (+10pp CRIT-05) | Public-sector posture | PLY-03 ties PLY-01 | No — reinforces REC-03 |
| SEN-05 | Drop PLY-04 (weakest geo match) | Remove outlier | Rankings unchanged for remainder | No |

## 9. Roadmap / Packaging Recommendations
| REC ID | Recommendation | Linked finding | Build / Buy / Partner / Defer / Ignore | Capability debt risk | Segment-fit check | Dependency notes | Owner |
|---|---|---|---|---|---|---|---|
| REC-01 | Native e-sign with audit trail | FND-01 | Build | M — adds regulated workflow to support/ops scope | Strong — mid-market expects native | Depends on signature vendor contract negotiation | R. Chen |
| REC-02 | SCIM + audit log granularity at Professional tier | FND-02 | Build | L | Fits mid-market enterprise-adjacent | SSO upgrade dependency | Platform |
| REC-03 | WCAG 2.2 AA remediation + VPAT publication | FND-03 | Partner (specialist accessibility firm) + Build | L | Fits segment + public-sector upside | Product + engineering effort | Engineering |
| REC-04 | Rubric-based interview scorecards + calibration (Professional); bias flags (Enterprise) | FND-04 | Build | M — DEI team must validate bias-flag logic | Strong | DEI council sign-off | Product + DEI lead |
| REC-05 | Sourcing browser extension (Chrome+Edge) | FND-05 | Partner pilot, then Build if adoption >20% of recruiters | L | Strong | None | Product |
| REC-06 | Complete SOC 2 Type II | FND-06 | Build (internal) | L | Prereq | Dependency on RSK tracking | Security |
| REC-07 | Do not pursue gamified candidate UX | FND-08 | Ignore | n/a | — | — | Product |
| REC-08 | Do not pursue blockchain credentials | FND-10 | Ignore | n/a | — | — | Product |
| REC-09 | Defer video-interview AI; monitor regulation | FND-09 | Defer | L — defer with revisit | n/a until regulatory clarity | Tracked by Legal | Legal + Product |

## 10. Unknowns and Validation Plan
| UNK ID | Unknown / gap in evidence | Affected PLY + CRIT | Validation method | Owner | Target date |
|---|---|---|---|---|---|
| UNK-01 | PLY-04 SCIM coverage (CRIT-06) | PLY-04 / CRIT-06 | Sales engineer call + public docs sweep | Competitive Intel | 2026-05-15 |
| UNK-02 | PLY-04 e-sign audit trail fidelity (CRIT-02) | PLY-04 / CRIT-02 | Trial workflow end-to-end | Product | 2026-05-20 |
| UNK-03 | PLY-06 DEI dashboard depth beyond basic | PLY-06 / CRIT-08 | Trial + mystery shop | CI | 2026-05-30 |
| UNK-04 | Whether PLY-03 VPAT covers candidate portal or admin only | PLY-03 / CRIT-05 | Direct VPAT read | Accessibility PM | 2026-05-05 |

## 11. Sign-Off
- **Reviewers:** K. Patel (VP Product), Head of Engineering, Head of Design, Head of Security, Head of Legal
- **Approval forum:** Product Council
- **Approval date:** 2026-05-07
- **Next refresh:** 2026-10-31 (pre-FY28 planning) or earlier if a peer publishes a material capability change.
````

Formatting rules:
- IDs use fixed prefixes: `PLY-`, `CRIT-`, `EV-`, `FND-`, `REC-`, `SEN-`, `UNK-`, all two-digit.
- Scoring scale is 1–5 only; `Unknown` is permitted for missing evidence and must be counted in the Unknown column; do not backfill.
- Weights in section 4 must sum to 100%; no criterion above 25% (unless justified in notes).
- Every score in section 6 must tie to at least one evidence ID in section 5 — scores with no evidence ID are invalid.
- Evidence types are one of `Firsthand product`, `Public marketing`, `Third-party`, or `Inferred` — no others.
- Findings in section 7 must be classified as `Table-stakes gap`, `Potential differentiator`, `Irrelevant difference`, `Capability debt risk`, or `Monitor-only`.
- At least one sensitivity scenario in section 8 must test the recommendation's robustness to weight shifts.
- Dates are ISO `YYYY-MM-DD`. Unknown → `TBC — <trigger>`.

QUALITY STANDARDS
Every output must pass all of these before delivery:
- [ ] Criteria and weights are stable across all compared products.
- [ ] Findings clearly separate parity requirements from strategic differentiation.
- [ ] Recommendations are tied to target segment fit and implementation reality, not feature envy.

ESCALATE IF
- Key competitors cannot be researched to a minimally reliable level and the unknowns materially affect the decision.
- Stakeholders refuse to agree the benchmark criteria or weights but still expect a firm recommendation.
- The benchmark reveals compliance, enterprise, or security expectations that exceed current architectural readiness.
