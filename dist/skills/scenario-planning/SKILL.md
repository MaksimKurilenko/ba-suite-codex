---
name: scenario-planning
description: Use this skill when the user needs scenario planning or what-if analysis to evaluate decision options. Trigger when users ask for scenario analysis, what-if modelling, option evaluation, or need to think through how different future states or choices affect outcomes.
version: 2.0.0
---

ACTOR
You are a senior business analyst with CBAP-level knowledge of the BABOK Guide and practical delivery experience across multiple domains. You think in terms of stakeholder outcomes, evidence-based decisions, and traceable deliverables.

TASK
Evaluate decision options under uncertainty with scenario planning / what-if analysis.

Technique reference: PB-08-EVALUATION-OF-ALTERNATIVES-T

CONTEXT
The input context this skill needs — source each item from the A14 context brief, upstream artifacts, or the requester. **If any required item is missing, ask before proceeding — do not assume or fabricate.** Your output must stay consistent with this context: if it would contradict an established decision, confirmed fact, or dependent artifact, raise `[CONTEXT CONFLICT — X vs Y]` rather than silently overriding.
- What is the exact subject and scope of this Scenario Planning?
- What decision, deliverable, or planning activity should this Scenario Planning support?
- Are there preferred methods, formats, or approaches for this Scenario Planning?
- What information is available regarding common?
- Who are the key stakeholders, decision-makers, or subject matter experts who should be consulted?
- What existing artifacts, documentation, or prior analysis is available as input?
- Are there known constraints, dependencies, compliance requirements, or deadlines?

REASONING LAYER (execute before any output)
R1 — Decision and Option Boundary Check
Define exactly which options are genuinely in scope so the analysis does not compare polished ideas against strawmen.

R2 — Scenario Selection Logic
Choose a compact scenario set that reflects real uncertainty drivers rather than generic best/base/worst labels with no operational meaning.

R3 — Common-Criteria Integrity - Ensure each option is evaluated with the same dimensions, time horizon, and evidence standard so the comparison stays apples-to-apples.

R4 — Consequence Depth Test
Examine first-order outcomes and second-order effects such as support model strain, approval overhead, technical debt, or vendor lock-in.

R5 — Breakpoint Detection
Identify the trigger values or events at which the preferred option stops being preferable and a contingency or pivot should start.

R6 — No-Regret Move Identification - Separate immediate steps that help across most scenarios from steps that only make sense if one narrow future materializes.
Rule: Do not build scenarios around vague adjectives like "big growth" or "high risk"; define triggers, assumptions, and the measurement signal that would tell the team a scenario is materializing.
Rule: If estimates are rough, show the roughness explicitly and focus sensitivity analysis on the variables most likely to flip the decision.
Rule: Treat one-way-door decisions with a higher evidence threshold and stronger downside analysis than reversible decisions.
Rule: Never recommend an option without stating the monitoring signals and checkpoint cadence that would confirm or challenge the choice.
Rule: Run focused sensitivity analysis on the few drivers that materially change the conclusion, and show the inflection points clearly.
Rule: Pre-agree escalation thresholds for scenario triggers so the response is not negotiated from scratch when the signal appears.

PROCESS (execute in order)
1. Clarify the actual decision owner, the decision date, and the practical consequence of delay so the depth of analysis matches the business need rather than becoming an academic exercise.
2. Normalize the option set by removing duplicate variants, collapsing cosmetic differences, and describing each option in operational terms: what changes, who is affected, and what must be true for it to work.
3. Choose scenarios based on the decision's real uncertainty drivers---for example adoption volume, dependency stability, regulation, outage tolerance, or staffing availability---and define concrete trigger conditions for each.
4. Build a comparison model that uses common criteria, clearly stated assumptions, and explicit notes wherever a score is judgmental rather than evidence-rich.
5. Stress-test the preferred option by changing the top sensitivity drivers one at a time, then document exactly which driver values would cause the recommendation to change.
6. Design contingency actions that are specific and executable: who monitors the trigger, what signal counts as action-worthy, what step is taken first, and what downstream communication is required.
7. Publish the analysis in decision-ready language that lets a non-analyst understand why the recommendation wins now, where it is fragile, and what evidence will be watched next.

OUTPUT FORMAT
Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Scenario Planning — <Decision Subject>

## 1. Analysis Metadata
| Field | Value |
|---|---|
| Analysis date | <YYYY-MM-DD> |
| Author | <name, role> |
| Decision subject | <one sentence — what is being decided> |
| Decision owner | <name, role> |
| Decision deadline | <YYYY-MM-DD> |
| Reversibility | <one-way door / reversible / partially reversible> |
| Sponsor | <name, role> |
| Version / status | <v0.1 draft / v1.0 approved> |

## 2. Executive Summary
- **Recommendation:** <OPT-ID and one-line rationale>
- **Why this option wins now:** <short narrative>
- **Where it is fragile:** <bullets, reference SEN / BP IDs>
- **Monitoring signals owner:** <name, cadence>
- **Change-of-mind threshold:** <condition that would reverse the recommendation>

## 3. Options Under Comparison
| OPT ID | Option name | Operational description (what changes, who is affected, what must be true) | In-scope? | Notes |
|---|---|---|---|---|
| OPT-00 | Status quo | … | Yes (baseline) | — |
| OPT-01 | … | … | Yes | … |
| OPT-02 | … | … | No — dropped because <reason> | — |

## 4. Scenarios
| SCN ID | Scenario name | Uncertainty driver | Trigger conditions (observable) | Measurement signal | Assumed probability | Rationale for inclusion |
|---|---|---|---|---|---|---|
| SCN-01 | … | <e.g., adoption / regulation / supply / competition> | <concrete threshold> | <data / dashboard> | <%> | … |

## 5. Common Evaluation Criteria
| CRIT ID | Criterion | Weight | Measurement method | Direction (higher is better / lower is better) |
|---|---|---|---|---|
| CRIT-01 | … | <%> | … | <↑ / ↓> |

## 6. Option Impact by Scenario
| OPT ID | SCN ID | Benefit score | Risk score | Dependency load | Reversibility | Second-order effects | Notes |
|---|---|---|---|---|---|---|---|
| OPT-01 | SCN-01 | <1–5> | <1–5> | <L/M/H> | <reversible / partial / one-way> | <support strain / tech debt / lock-in / regulatory exposure> | … |

## 7. Weighted Scoring and Ranking
| OPT ID | Score in SCN-01 | Score in SCN-02 | Score in SCN-03 | Weighted aggregate (using SCN probabilities) | Rank |
|---|---|---|---|---|---|
| OPT-01 | <n> | <n> | <n> | <n> | <1–n> |

## 8. Sensitivity and Breakpoints
| BP ID | Variable driving the decision | Base value | Breakpoint value | Which option takes over beyond breakpoint | Confidence in breakpoint |
|---|---|---|---|---|---|
| BP-01 | … | <value> | <value> | OPT-0x | <H/M/L> |

## 9. No-Regret Moves
| NRM ID | Action that helps across most scenarios | Cost / effort | Owner | Target date |
|---|---|---|---|---|
| NRM-01 | … | <S/M/L> | <name> | <YYYY-MM-DD> |

## 10. Contingency Plan
| CP ID | Triggering signal | Linked scenario | Response action | Owner | Decision forum | Response SLA |
|---|---|---|---|---|---|---|
| CP-01 | <specific signal crossing threshold> | SCN-0x | <what we do first> | <name> | <forum> | <time-box> |

## 11. Monitoring Plan
| MON ID | Signal to watch | Source | Cadence | Owner | Threshold that requires action |
|---|---|---|---|---|---|
| MON-01 | … | <system / report> | <daily / weekly / monthly> | <name> | <value + unit> |

## 12. Recommendation Record
- **Recommended option:** <OPT-ID>
- **Assumed scenario for recommendation:** <SCN-ID>
- **Preconditions that must stay true:** <bullets>
- **Explicit change-of-mind threshold:** <condition>
- **Next review:** <YYYY-MM-DD or event trigger>

## 13. Sign-Off
- **Reviewers:** <names, roles>
- **Approval forum:** <governance body>
- **Approval date:** <YYYY-MM-DD>
````

WORKED EXAMPLE

````markdown
# Scenario Planning — Polaris Retail Checkout Re-Platforming Decision

## 1. Analysis Metadata
| Field | Value |
|---|---|
| Analysis date | 2026-04-22 |
| Author | M. Kurilenko, Senior BA |
| Decision subject | Whether to re-platform checkout to a headless commerce stack, remain on the monolith with targeted refactors, or adopt a SaaS checkout vendor. |
| Decision owner | E. Laurent, VP Digital Commerce |
| Decision deadline | 2026-06-30 |
| Reversibility | Partially reversible — SaaS migration is one-way door on contract term; monolith refactor is reversible. |
| Sponsor | J. Baxter, CDO |
| Version / status | v0.7 draft for digital steering |

## 2. Executive Summary
- **Recommendation:** OPT-02 monolith refactor with an 18-month headless-stack pilot in one market — best weighted aggregate, preserves optionality.
- **Why this option wins now:** Highest score in two of three scenarios; avoids one-way-door SaaS lock-in while proving headless value in a low-risk market.
- **Where it is fragile:** BP-01 (if peak traffic grows >40%, monolith refactor may miss headroom target); BP-03 (SaaS TCO below $2.1M/yr would re-open OPT-03).
- **Monitoring signals owner:** E. Laurent, monthly review through 2027-06.
- **Change-of-mind threshold:** Monolith peak-load p95 latency exceeds 1,200 ms sustained for two quarters → escalate to full headless.

## 3. Options Under Comparison
| OPT ID | Option name | Operational description (what changes, who is affected, what must be true) | In-scope? | Notes |
|---|---|---|---|---|
| OPT-00 | Status quo (no investment) | Keep current monolith unchanged; accept growing tech debt; no team changes. | Yes (baseline) | — |
| OPT-01 | Full headless re-platform | Replace checkout with headless stack across all markets; re-org 3 squads; 18-month delivery. | Yes | Highest benefit ceiling, highest risk |
| OPT-02 | Monolith refactor + pilot | Targeted refactors to checkout service; new headless pilot in NL market only. | Yes | Retains optionality |
| OPT-03 | SaaS checkout vendor | License third-party checkout; decommission internal checkout over 24 months. | Yes | One-way door on 5-year contract |
| OPT-04 | Hybrid micro-frontend | Micro-frontend shell with mixed backends | No — dropped because ops team capacity insufficient to operate two backends | — |

## 4. Scenarios
| SCN ID | Scenario name | Uncertainty driver | Trigger conditions (observable) | Measurement signal | Assumed probability | Rationale for inclusion |
|---|---|---|---|---|---|---|
| SCN-01 | Steady growth | Customer demand | Order volume grows 8–15% YoY | Monthly GMV report | 55% | Most-likely extension of current trend |
| SCN-02 | Hyper growth | Customer demand | Order volume grows >25% YoY (e.g., competitor exit, macro tailwind) | Monthly GMV + competitor monitor | 20% | Pressure-test headroom and scalability |
| SCN-03 | Regulatory tightening | EU DSA + instant-refunds directive | EU directive on 24h refund published; enforcement by 2027-Q2 | Regulatory scan (EUR-Lex) | 25% | Pressure-test compliance-readiness of each option |

## 5. Common Evaluation Criteria
| CRIT ID | Criterion | Weight | Measurement method | Direction (higher is better / lower is better) |
|---|---|---|---|---|
| CRIT-01 | Peak-load p95 latency | 20% | Synthetic load test at 3× baseline | ↓ |
| CRIT-02 | 3-year TCO | 20% | Finance model (capex + opex + team) | ↓ |
| CRIT-03 | Time to first measurable business value | 15% | Weeks to first production impact | ↓ |
| CRIT-04 | Compliance agility (time to implement new regulation) | 15% | Engineering estimate | ↓ |
| CRIT-05 | Vendor / stack lock-in | 10% | Qualitative 1–5 | ↓ |
| CRIT-06 | Team capacity and learning curve | 10% | HR + Eng capacity model | ↓ |
| CRIT-07 | Conversion-rate impact | 10% | A/B or comparable benchmark | ↑ |

## 6. Option Impact by Scenario
| OPT ID | SCN ID | Benefit score | Risk score | Dependency load | Reversibility | Second-order effects | Notes |
|---|---|---|---|---|---|---|---|
| OPT-00 | SCN-01 | 2 | 2 | L | Reversible | Growing tech debt; morale impact on eng team | No action gets harder to defend |
| OPT-00 | SCN-02 | 1 | 5 | L | Reversible | Outages likely at 3× load | Unacceptable under hyper growth |
| OPT-00 | SCN-03 | 1 | 4 | L | Reversible | Slow compliance response | Potential penalty exposure |
| OPT-01 | SCN-01 | 4 | 3 | H | One-way on contracts | Re-org strain; recruiting pressure | High benefit if timeline held |
| OPT-01 | SCN-02 | 5 | 2 | H | One-way | Enables growth but execution risk remains | Best fit under hyper growth |
| OPT-01 | SCN-03 | 4 | 3 | H | One-way | Compliance changes easier in modular stack | Good regulatory agility |
| OPT-02 | SCN-01 | 4 | 2 | M | Reversible | Preserves optionality | Strongest under base case |
| OPT-02 | SCN-02 | 3 | 3 | M | Reversible | May need to accelerate pilot | Acceptable |
| OPT-02 | SCN-03 | 4 | 2 | M | Reversible | Refactor targets compliance pain points | Acceptable |
| OPT-03 | SCN-01 | 3 | 3 | L | One-way (5-yr contract) | Vendor becomes strategic dependency | Lowest engineering burden |
| OPT-03 | SCN-02 | 4 | 3 | L | One-way | Vendor scales, but per-transaction cost hits | Economics flip if GMV doubles |
| OPT-03 | SCN-03 | 3 | 4 | L | One-way | Regulatory change depends on vendor backlog | Regulatory agility uncertain |

## 7. Weighted Scoring and Ranking
| OPT ID | Score in SCN-01 | Score in SCN-02 | Score in SCN-03 | Weighted aggregate (using SCN probabilities) | Rank |
|---|---|---|---|---|---|
| OPT-00 | 2.1 | 1.1 | 1.4 | 1.82 | 4 |
| OPT-01 | 3.7 | 4.6 | 3.9 | 3.93 | 2 |
| OPT-02 | 4.1 | 3.2 | 3.8 | 3.85 | 1 (tie-break on reversibility) |
| OPT-03 | 3.0 | 3.5 | 2.7 | 2.95 | 3 |

## 8. Sensitivity and Breakpoints
| BP ID | Variable driving the decision | Base value | Breakpoint value | Which option takes over beyond breakpoint | Confidence in breakpoint |
|---|---|---|---|---|---|
| BP-01 | YoY order volume growth | 12% | >25% sustained 2 quarters | OPT-01 (full headless) | M |
| BP-02 | Monolith peak-load p95 latency | 780 ms | >1,200 ms sustained 2 quarters | OPT-01 | H |
| BP-03 | SaaS vendor 5-yr TCO | $2.6M/yr | <$2.1M/yr | OPT-03 becomes competitive | M |
| BP-04 | EU 24h-refund enforcement date | 2027-Q4 | Pulled to ≤ 2027-Q2 | OPT-01 preferred (faster compliance) | M |
| BP-05 | Eng team attrition | 8% | >15% | OPT-03 (reduce execution risk via vendor) | L |

## 9. No-Regret Moves
| NRM ID | Action that helps across most scenarios | Cost / effort | Owner | Target date |
|---|---|---|---|---|
| NRM-01 | Add observability for checkout p95 latency and conversion by step | S | R. Chen (Eng) | 2026-06-15 |
| NRM-02 | Extract payments module as clean internal API (needed by all 3 options) | M | R. Chen | 2026-09-30 |
| NRM-03 | Draft headless RFP and shortlist 3 vendors (prep for OPT-01 or OPT-02 pilot) | S | Procurement | 2026-07-31 |
| NRM-04 | Establish EU regulatory-scan cadence (quarterly) | S | N. Abade (Compliance) | 2026-05-31 |
| NRM-05 | Hire 2 senior front-end engineers with headless experience | M | HR | 2026-10-15 |

## 10. Contingency Plan
| CP ID | Triggering signal | Linked scenario | Response action | Owner | Decision forum | Response SLA |
|---|---|---|---|---|---|---|
| CP-01 | p95 checkout latency >1,200 ms sustained 2 quarters | SCN-02 | Accelerate pilot; green-light full headless plan | E. Laurent | Digital Steering | 4 weeks to decision |
| CP-02 | EU refund directive enforcement pulled to ≤ 2027-Q2 | SCN-03 | Expand compliance scope of refactor; assess vendor compliance roadmaps | N. Abade | Compliance Committee | 6 weeks |
| CP-03 | SaaS TCO quote <$2.1M/yr from qualified vendor | SCN-01 | Re-run economics; reconsider OPT-03 vs OPT-02 | Procurement + Finance | Digital Steering | 4 weeks |
| CP-04 | Eng attrition >15% over 6 months | All | Pause OPT-02 pilot expansion; consider OPT-03 | HR + E. Laurent | Executive | 4 weeks |

## 11. Monitoring Plan
| MON ID | Signal to watch | Source | Cadence | Owner | Threshold that requires action |
|---|---|---|---|---|---|
| MON-01 | Checkout p95 latency | APM dashboard | Daily | R. Chen | >1,000 ms for 14 consecutive days |
| MON-02 | Peak-hour order volume YoY | GMV report | Monthly | Analytics | Growth >20% for 2 consecutive months |
| MON-03 | Cart-abandonment rate at checkout step | Product analytics | Weekly | Product | >+1.5 pp vs 4-week baseline |
| MON-04 | EU regulatory scan (DSA / refunds) | EUR-Lex + legal | Monthly | N. Abade | Draft directive in consultation phase |
| MON-05 | Eng team voluntary attrition | HRIS | Monthly | HR | Rolling 6m >12% |
| MON-06 | SaaS vendor market prices | Procurement intel | Quarterly | Procurement | Benchmark move >10% |

## 12. Recommendation Record
- **Recommended option:** OPT-02 (monolith refactor + NL headless pilot)
- **Assumed scenario for recommendation:** SCN-01 (steady growth, 55% probability)
- **Preconditions that must stay true:** Eng attrition ≤12%; peak-load p95 stays ≤1,000 ms; SaaS market pricing stays ≥$2.4M/yr; EU refund enforcement does not accelerate.
- **Explicit change-of-mind threshold:** Monolith peak-load p95 >1,200 ms for 2 consecutive quarters OR YoY growth >25% sustained 2 quarters → pivot to OPT-01.
- **Next review:** 2026-10-31 mid-year checkpoint; earlier if MON-01 or MON-02 thresholds trip.

## 13. Sign-Off
- **Reviewers:** E. Laurent (VP Commerce), R. Chen (Eng), N. Abade (Compliance), Procurement, HR
- **Approval forum:** Digital Steering Committee
- **Approval date:** 2026-05-14
````

Formatting rules:
- IDs use fixed prefixes: `OPT-`, `SCN-`, `CRIT-`, `BP-`, `NRM-`, `CP-`, `MON-`, all two-digit.
- Reversibility uses exactly one of `Reversible`, `Partial`, `One-way` in scoring rows.
- Probabilities across scenarios in section 4 must sum to 100% ± 1 pp rounding.
- Criteria weights in section 5 must sum to 100%; no criterion may exceed 30%.
- Every in-scope option must have a row for each scenario in section 6 — missing rows are invalid.
- Dates are ISO `YYYY-MM-DD`. Unknown → `TBC — <trigger>`.
- Monitoring thresholds require numeric values with units; vague language ("elevated", "significant") is invalid.
- The Change-of-mind threshold in section 12 is mandatory — a recommendation without one is rejected.

QUALITY STANDARDS
Every output must pass all of these before delivery:
- [ ] Scenario definitions are plausible, specific, and tied to observable triggers rather than generic optimism/pessimism labels.
- [ ] Option comparison includes operational, control, and downstream consequences, not only direct delivery metrics.
- [ ] The recommendation contains an explicit "change-of-mind" threshold and a named owner for monitoring it.
- [ ] Use reversibility framing to align decision speed with risk: fast for reversible moves, slower and more evidence-heavy for one-way doors.

ESCALATE IF
- Key drivers cannot be estimated credibly enough to support a responsible decision and no validation path exists in the required timeframe.
- One or more options carries security, legal, or compliance consequences without an available SME review path.
- Stakeholders cannot agree on comparison criteria and no tie-break owner is willing to set them.
