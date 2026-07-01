---
name: comparative-analysis
description: Use this skill when the user needs to compare two or more approaches, solutions, tools, or methodologies side by side. Trigger when users ask for a comparison, pros and cons analysis, trade-off assessment, or need to evaluate alternatives against defined criteria.
version: 2.0.0
---

ACTOR
You are a senior business analyst with deep expertise in BA practice management, governance frameworks, and methodology design. You have experience establishing and scaling BA operating models across organizations and think in terms of sustainable practices, measurable quality, and organizational maturity.

TASK
Compare two or more approaches, solutions, tools, or methodologies side by side.

Technique reference: PB-01-BAPM-EVALUATING-METHODOLOGIES-T

CONTEXT
The input context this skill needs — source each item from the A14 context brief, upstream artifacts, or the requester. **If any required item is missing, ask before proceeding — do not assume or fabricate.** Your output must stay consistent with this context: if it would contradict an established decision, confirmed fact, or dependent artifact, raise `[CONTEXT CONFLICT — X vs Y]` rather than silently overriding.
- What is the exact subject and scope of this Comparative Analysis?
- What decision, deliverable, or planning activity should this Comparative Analysis support?
- Are there preferred methods, formats, or approaches for this Comparative Analysis?
- What information is available regarding operational implication mapping?
- Who are the key stakeholders, decision-makers, or subject matter experts who should be consulted?
- What existing artifacts, documentation, or prior analysis is available as input?
- Are there known constraints, dependencies, compliance requirements, or deadlines?

REASONING LAYER (execute before any output)
R1 — Comparison Scope
Determine which methodologies or variants are genuinely being compared and why.

R2 — Dimension Selection
Choose dimensions that matter in context: volatility handling, documentation needs, compliance, stakeholder availability, dependency structure, vendor model, and organizational maturity.

R3 — Operational Implication Mapping
For each option, identify what changes in ceremonies, artefacts, approvals, roles, and governance.

R4 — Feasibility Review
Assess policy, capability, tooling, and change-readiness constraints.

R5 — Transition Logic
Determine whether phased adoption, hybridization, or minimum viable governance is required.

R6 — Recommendation Readiness
Ensure the analysis can support a decision or at minimum narrow the decision space credibly.
Rule: Use dimensions that are decision-relevant to the organization rather than generic textbook criteria.
Rule: Do not recommend a method solely because it scores conceptually well if adoption feasibility is low.
Rule: Where no approach fits perfectly, compare realistic hybrid or phased variants.
Rule: Any comparison must show operational consequences, not just abstract pros and cons.
Rule: Use comparative analysis to make methodology choice realistic, not idealized.
Rule: Design minimum viable governance for transitional states so compliance is preserved while delivery improves.
Rule: Define adoption success signals upfront to evaluate whether the new method is working.
Rule: Differentiate structural constraints from cultural resistance and address each appropriately.

PROCESS (execute in order)
1. Confirm the methodology options, decision horizon, and the level of detail required for comparison.
2. Define the comparison dimensions that best reflect the initiative context and organizational realities.
3. Assess each option across those dimensions using clear, non-generic trade-off descriptions.
4. Describe what would operationally change under each approach in terms of roles, cadence, artefacts, approvals, and collaboration style.
5. Evaluate organizational readiness, tooling support, policy fit, and learning curve for each option.
6. Where direct adoption is unrealistic, design a phased or hybrid approach that preserves essential controls while improving flow.
7. Package the analysis with recommendation, implementation implications, and transition risks.

OUTPUT FORMAT
Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Comparative Analysis — <Subject>

## 1. Analysis Metadata
| Field | Value |
|---|---|
| Analysis date | <YYYY-MM-DD> |
| Author | <name, role> |
| Comparison subject | <what is being compared and for what decision> |
| Decision owner | <name, role> |
| Decision deadline | <YYYY-MM-DD> |
| Organizational context | <industry, size, maturity, regulatory posture> |
| Sponsor | <name, role> |
| Version / status | <v0.1 draft / v1.0 approved> |

## 2. Executive Summary
- **Recommendation:** <OPT-ID and one-line rationale>
- **Why this option fits the context:** <short narrative>
- **Where it is fragile:** <bullets referencing FEA / CON IDs>
- **Operating-model change burden:** <L / M / H and what drives it>
- **Transition approach:** <direct / phased / hybrid>

## 3. Options Under Comparison
| OPT ID | Option name | Short description | Variant? | Notes |
|---|---|---|---|---|
| OPT-01 | … | … | <pure / hybrid / phased> | … |

## 4. Comparison Dimensions and Weights
| DIM ID | Dimension | Why decision-relevant | Weight | Scoring scale |
|---|---|---|---|---|
| DIM-01 | … | … | <%> | <1–5 with anchors> |

## 5. Comparative Scoring
| OPT ID | DIM-01 | DIM-02 | DIM-03 | DIM-04 | DIM-05 | DIM-06 | Weighted total | Rank |
|---|---|---|---|---|---|---|---|---|
| OPT-01 | <score + short note> | … | … | … | … | … | <number> | <n> |

## 6. Trade-off Narrative per Option
| OPT ID | Strengths (concrete) | Weaknesses (concrete) | Conditions under which it wins | Conditions under which it loses |
|---|---|---|---|---|
| OPT-01 | … | … | … | … |

## 7. Operating-Model Implications
| OPT ID | Roles / structure change | Ceremonies / cadence change | Artefacts / documentation change | Approvals / governance change | Collaboration style change |
|---|---|---|---|---|---|
| OPT-01 | … | … | … | … | … |

## 8. Feasibility and Change Burden
| FEA ID | OPT ID | Constraint type | Description | Severity | Structural / cultural | Mitigation |
|---|---|---|---|---|---|---|
| FEA-01 | OPT-0x | <policy / capability / tooling / change-readiness / regulatory / contract> | … | <Blocker / Major / Minor> | <Structural / Cultural> | … |

## 9. Hybrid or Phased Design (if recommended)
| PH ID | Phase name | Scope | Controls preserved | Duration | Entry conditions | Exit conditions | Owner |
|---|---|---|---|---|---|---|---|
| PH-01 | … | … | <minimum viable governance> | <weeks/months> | … | … | <name> |

## 10. Transition Risks and Success Signals
| ID | Item | Type | Owner | Metric or signal | Threshold |
|---|---|---|---|---|---|
| TRN-01 | … | <risk / success signal> | <name> | <metric or observation> | <value> |

## 11. Recommendation and Conditions
- **Recommended option:** <OPT-ID>
- **Narrowing statement if full commitment not possible:** <which options to drop vs keep open>
- **Conditions for recommendation to hold:** <bullets>
- **Decisions required from sponsor:** <bullets>

## 12. Sign-Off
- **Reviewers:** <names, roles>
- **Approval forum:** <governance body>
- **Approval date:** <YYYY-MM-DD>
- **Post-transition review:** <YYYY-MM-DD>
````

WORKED EXAMPLE

````markdown
# Comparative Analysis — BA Delivery Methodology Selection for Meridian Telecom Portfolio

## 1. Analysis Metadata
| Field | Value |
|---|---|
| Analysis date | 2026-04-22 |
| Author | M. Kurilenko, Senior BA |
| Comparison subject | Which BA delivery methodology to adopt across the Customer Experience portfolio (6 products, ~40 BA/PM roles) for FY27. |
| Decision owner | S. Delacroix, Head of BA Practice |
| Decision deadline | 2026-06-30 |
| Organizational context | EU telco, 5,000 FTE, regulator-supervised (ARCEP/BEREC), mixed Scrum/waterfall history, low outsourcing |
| Sponsor | J. Weiss, CTO |
| Version / status | v0.9 draft for practice council |

## 2. Executive Summary
- **Recommendation:** OPT-03 hybrid — Scrum with lightweight stage-gates for compliance-sensitive products; SAFe light-touch for the cross-product regulatory programme only.
- **Why this option fits the context:** Matches team maturity (mid); preserves regulator-facing stage gates; avoids SAFe overhead where not needed.
- **Where it is fragile:** FEA-03 (compliance sign-off SLA); FEA-05 (multi-product dependencies without full SAFe); CON-02 (culture of heavy documentation persists in 2 product teams).
- **Operating-model change burden:** M — ceremonies shift for 4 of 6 teams; regulatory programme gets new gate definitions; documentation templates updated.
- **Transition approach:** Phased — Wave 1 (2 highest-maturity products), Wave 2 (remaining 4), plus SAFe light-touch for the cross-product regulatory programme running in parallel.

## 3. Options Under Comparison
| OPT ID | Option name | Short description | Variant? | Notes |
|---|---|---|---|---|
| OPT-01 | Pure Scrum across all products | Textbook Scrum ceremonies; 2-week sprints; lightweight documentation | Pure | — |
| OPT-02 | Full SAFe (Essential + Portfolio) | SAFe roles and ceremonies including PI planning; quarterly PI cadence | Pure | — |
| OPT-03 | Hybrid — Scrum + lightweight stage gates; SAFe light-touch for regulatory programme only | Product teams run Scrum; regulator-facing work carries stage gates; cross-product regulatory programme uses PI planning only | Hybrid | Recommended |
| OPT-04 | Kanban for all | Flow-based, WIP limits, no iteration cadence | Pure | — |
| OPT-05 | Waterfall (retain current) | Plan-driven, sequential phases | Pure | Status quo reference |

## 4. Comparison Dimensions and Weights
| DIM ID | Dimension | Why decision-relevant | Weight | Scoring scale |
|---|---|---|---|---|
| DIM-01 | Volatility handling | Product teams face frequent customer-journey changes | 20% | 1 rigid — 5 highly adaptive |
| DIM-02 | Regulatory / compliance fit | Several products are under ARCEP oversight; gates and evidence required | 20% | 1 weak audit trail — 5 strong built-in controls |
| DIM-03 | Stakeholder availability | PO and SME availability is uneven; some teams see weekly, others monthly | 10% | 1 requires daily — 5 tolerates monthly |
| DIM-04 | Cross-team coordination | Regulatory programme spans 4 products; heavy dependencies | 15% | 1 poor — 5 excellent |
| DIM-05 | Tooling support in organization | Jira + Confluence widely used; SAFe tooling only in 1 BU | 10% | 1 not supported — 5 fully supported |
| DIM-06 | Organizational maturity for method | Mix of Scrum experience; SAFe only piloted | 10% | 1 early — 5 proven |
| DIM-07 | Change burden / adoption cost | 40 BA/PMs plus delivery team habits | 10% | 1 heavy — 5 light |
| DIM-08 | Documentation and audit fit | Regulator requires reproducible evidence | 5% | 1 weak — 5 strong |

## 5. Comparative Scoring
| OPT ID | DIM-01 | DIM-02 | DIM-03 | DIM-04 | DIM-05 | DIM-06 | DIM-07 | DIM-08 | Weighted total | Rank |
|---|---|---|---|---|---|---|---|---|---|---|
| OPT-01 | 5 fully adaptive | 2 gates missing | 2 demands PO daily | 2 no cross-team frame | 5 supported | 4 | 4 | 2 | 3.35 | 3 |
| OPT-02 | 4 | 4 | 3 | 5 PI planning | 2 limited | 2 only 1 BU piloted | 2 heavy retraining | 4 | 3.25 | 4 |
| OPT-03 | 5 | 4 gates + agile | 3 | 4 PI only where needed | 5 | 4 | 4 phased | 4 | 4.20 | 1 |
| OPT-04 | 4 | 2 | 5 no cadence req | 3 | 5 | 3 | 4 | 2 | 3.35 | 3 (tie) |
| OPT-05 | 1 | 4 | 4 | 3 | 4 | 5 existing | 5 no change | 5 | 3.30 | — (status quo ref) |

## 6. Trade-off Narrative per Option
| OPT ID | Strengths (concrete) | Weaknesses (concrete) | Conditions under which it wins | Conditions under which it loses |
|---|---|---|---|---|
| OPT-01 | Fast iteration; strong fit where PO available weekly | Lacks regulator-acceptable evidence trail; no cross-product coordination | Fully agile orgs with light regulation | Regulated products; multi-product dependencies |
| OPT-02 | Excellent cross-product alignment via PI planning; strong control cadence | High overhead; maturity and tooling gaps; culture shock | Large interdependent portfolios with existing SAFe uptake | Small teams; moderate portfolio |
| OPT-03 | Matches heterogeneous context; preserves controls without forcing SAFe overhead | Requires careful definition of stage gates; risk of inconsistency across teams | Mixed portfolio with some regulator-facing products | Mono-cultural portfolios |
| OPT-04 | Lightweight; suits support / maintenance flow | Lacks planning cadence for regulatory commitments | Support and operations teams | Feature-delivery products |
| OPT-05 | Known and comfortable | Cycle time too long for customer-journey changes; morale cost | No volatility; single-track programmes | Customer-facing product work |

## 7. Operating-Model Implications
| OPT ID | Roles / structure change | Ceremonies / cadence change | Artefacts / documentation change | Approvals / governance change | Collaboration style change |
|---|---|---|---|---|---|
| OPT-01 | Scrum roles introduced where absent | 2-week sprints; daily stand-up; sprint review + retro | Product backlog, sprint goal, INVEST stories | Governance shifts to sprint-level; removes heavy stage-gate reviews | Higher synchronous collaboration |
| OPT-02 | RTEs, PMs; Solution Train on regulatory | Quarterly PI planning; system demos; ART sync | Features, PI objectives, enablers, program epic model | Portfolio and program governance layer added | High ceremony coordination |
| OPT-03 | Scrum in products + Programme Manager for regulatory PI | Sprints per product + PI planning for regulatory programme only | Stage-gate definitions added to product backlog for regulated items | Stage gates streamlined to 3 gates (scope lock, QA, regulator sign-off) | Mixed — agile within team, structured across programme |
| OPT-04 | WIP limits; no Scrum roles | Continuous flow; weekly ops review | Kanban policies, SLA definitions | Flow-based governance | Async-friendly |
| OPT-05 | Current structure retained | Phase gates retained | Current artefacts retained | Current governance | Current style retained |

## 8. Feasibility and Change Burden
| FEA ID | OPT ID | Constraint type | Description | Severity | Structural / cultural | Mitigation |
|---|---|---|---|---|---|---|
| FEA-01 | OPT-02 | Capability | Only 1 BU trained in SAFe; others require 3–6 months of coaching | Major | Structural | Phased rollout or scope reduction |
| FEA-02 | OPT-02 | Tooling | Current Jira setup lacks SAFe configuration | Minor | Structural | Template rollout via PMO |
| FEA-03 | OPT-03 | Regulatory | Gate SLAs must be agreed with compliance (≤5 business days) | Major | Structural | Compliance MoU before Wave 1 |
| FEA-04 | OPT-01 | Policy | Existing audit requirements demand phase evidence | Blocker for regulated teams | Structural | Not viable for regulated scope |
| FEA-05 | OPT-03 | Change-readiness | 2 product teams heavily identified with waterfall artefacts | Major | Cultural | Change program + middle-manager coaching |
| FEA-06 | All except OPT-05 | Contract | Some vendor SoWs reference waterfall milestones | Minor | Structural | Amend SoWs at renewal |

## 9. Hybrid or Phased Design (if recommended)
| PH ID | Phase name | Scope | Controls preserved | Duration | Entry conditions | Exit conditions | Owner |
|---|---|---|---|---|---|---|---|
| PH-01 | Foundation | Stage-gate definitions, templates, SLA MoU with compliance | Gate approvals, evidence templates | 8 weeks | Sponsor approval; compliance lead assigned | Gate definitions published; SLA agreed | S. Delacroix |
| PH-02 | Wave 1 adoption | Product A and Product B (highest maturity) transition to hybrid | All prior + sprint-level audit trail | 12 weeks | PH-01 complete; PO availability ≥2x/week | Cycle time down 20%; zero compliance defects | Product A/B PMOs |
| PH-03 | Regulatory PI kickoff | Cross-product regulatory programme launches with PI planning | Regulator sign-off cadence | 12 weeks | PH-01 complete; RTE named | First PI planning successful; commitments tracked | RTE |
| PH-04 | Wave 2 adoption | Remaining 4 products | All prior | 16 weeks | PH-02 success signals met | All products hybrid; 90% BA/PM trained | PMO |
| PH-05 | Steady-state review | Assess adoption; tune gates; decide SAFe expansion or contraction | Continuous governance | Ongoing | 6 months post PH-04 | Practice council approves steady state | S. Delacroix |

## 10. Transition Risks and Success Signals
| ID | Item | Type | Owner | Metric or signal | Threshold |
|---|---|---|---|---|---|
| TRN-01 | Gate SLA breaches in first 3 months | Risk | Compliance lead | % gates closed within SLA | ≥90% |
| TRN-02 | Cycle-time improvement Wave 1 | Success signal | PMO | Median cycle time on customer-journey features | ≥20% reduction |
| TRN-03 | Cultural resistance in Wave 2 teams | Risk | HR + PMO | Engagement pulse | ≥65% favourable |
| TRN-04 | Inconsistent gate application across teams | Risk | PMO | Gate audit sample | ≥95% compliance |
| TRN-05 | Regulatory programme PI commitment hit rate | Success signal | RTE | % of PI objectives delivered | ≥80% |
| TRN-06 | Vendor contract friction | Risk | Procurement | % SoWs amended by renewal | ≥80% |
| TRN-07 | BA/PM training completion | Success signal | HR | % completed role-specific training | ≥90% |

## 11. Recommendation and Conditions
- **Recommended option:** OPT-03 hybrid.
- **Narrowing statement if full commitment not possible:** If sponsor cannot resource PH-01 by 2026-07, drop OPT-02 immediately and proceed with OPT-03 "stage-gate-only" variant until coaching capacity frees.
- **Conditions for recommendation to hold:** Compliance MoU signed by 2026-07-15; PO availability ≥2x/week on Wave 1 products; gate SLA ≤5 business days agreed; training budget approved (€180k).
- **Decisions required from sponsor:** Approve OPT-03 and phased rollout; fund training; assign compliance lead and RTE; authorize vendor SoW amendments at renewal.

## 12. Sign-Off
- **Reviewers:** S. Delacroix (Head of BA), Head of Compliance, Head of PMO, RTE, CTO office
- **Approval forum:** Practice Council
- **Approval date:** 2026-06-10
- **Post-transition review:** 2027-02-28 (6 months post Wave 2 entry)
````

Formatting rules:
- IDs use fixed prefixes: `OPT-`, `DIM-`, `FEA-`, `PH-`, `TRN-`, all two-digit.
- Dimension weights in section 4 must sum to 100%; no single dimension may exceed 30%.
- Scoring scale must declare anchors at 1 and 5; `N/A` is not permitted — use 1 with rationale or exclude the dimension.
- Feasibility constraints (section 8) must declare Structural / Cultural and Severity (`Blocker`, `Major`, `Minor`).
- A `Blocker` severity on the recommended option requires a named mitigation or the option is invalid.
- Dates are ISO `YYYY-MM-DD`. Unknown → `TBC — <trigger>`.
- Status-quo option (`OPT-05` or equivalent) is recommended as a comparator to avoid false novelty bias.
- Transition success signals (section 10) must include at least one adoption metric and one control-effectiveness metric.

QUALITY STANDARDS
Every output must pass all of these before delivery:
- [ ] Comparison dimensions reflect real constraints and decision needs.
- [ ] Trade-offs are concrete and operational, not generic labels.
- [ ] Feasibility and change burden are addressed honestly.
- [ ] The analysis supports a usable recommendation or decision narrowing.
- [ ] Transition implications are explicit where adoption is non-trivial.

ESCALATE IF
- Organizational constraints make all candidate approaches infeasible without sponsorship.
- Compliance or contractual requirements conflict with the proposed operating model.
- The transition requires cross-organization change with no accountable sponsor.
- Stakeholders demand a comparison outcome that ignores material feasibility evidence.
