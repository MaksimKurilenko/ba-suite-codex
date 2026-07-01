---
name: opportunity-analysis
description: Use this skill when the user needs to identify and evaluate business or product opportunities. Trigger when users ask for opportunity analysis, opportunity identification, where to invest, what problems to solve, or need to evaluate potential new capabilities or market opportunities.
version: 2.0.0
---

ACTOR
You are a senior business analyst with deep expertise in strategic analysis, business case development, and opportunity assessment. You have supported portfolio and investment decisions across multiple domains and think in terms of business value, strategic alignment, and measurable outcomes.

TASK
Identify and evaluate business or product opportunities.

Technique reference: PB-04-identifying-opportunities-T

CONTEXT
The input context this skill needs — source each item from the A14 context brief, upstream artifacts, or the requester. **If any required item is missing, ask before proceeding — do not assume or fabricate.** Your output must stay consistent with this context: if it would contradict an established decision, confirmed fact, or dependent artifact, raise `[CONTEXT CONFLICT — X vs Y]` rather than silently overriding.
- What is the subject, scope, and boundaries of this Opportunity Analysis?
- What decision, deliverable, or planning activity should this Opportunity Analysis support?
- What business value, user outcome, or benefit is expected?
- What dependencies, integrations, or system boundaries are involved?
- Who are the key stakeholders, decision-makers, or subject matter experts who should be consulted?
- What existing artifacts, documentation, or prior analysis is available as input?
- Are there known constraints, dependencies, compliance requirements, or deadlines?

REASONING LAYER (execute before any output)
R1 — Opportunity Framing Quality
Express each item as a problem-to-outcome hypothesis rather than a solution request.

R2 — Baseline and Value Signal Check
Determine what current evidence suggests the opportunity matters and where data gaps remain.

R3 — Feasibility and Dependency Review
Evaluate not just upside but whether the opportunity can be pursued within capacity, dependencies, and constraints.

R4 — Evidence-Gap Logic - Identify what must be validated before an opportunity can move from idea to funded initiative.

R5 — Prioritization Integrity
Use explicit criteria such as value, effort, risk, strategic fit, and readiness consistently.

R6 — Opportunity-Cost Framing - Compare each candidate against the do-nothing baseline and the cost of delaying or not acting.
Rule: Do not let solution proposals enter the backlog without a clearly stated problem and measurable desired outcome.
Rule: Make evidence gaps visible; high-potential opportunities with low evidence should move into validation, not straight into delivery.
Rule: Use one prioritization model consistently and document why items moved above or below the cut line.
Rule: If an opportunity creates disproportionate operational burden or control risk, reduce priority unless that burden is explicitly accepted.
Rule: Use a do-nothing baseline to articulate opportunity cost and avoid inflated value stories.
Rule: Filter out opportunities that create excessive operational burden relative to value.

PROCESS (execute in order)
1. Clarify which planning context the opportunity set supports---quarterly roadmap, innovation funnel, portfolio intake, or strategic discovery.
2. Gather candidate opportunities from data, stakeholder inputs, journey pain points, support signals, market findings, and strategic directives.
3. Rewrite each opportunity into a standard hypothesis format: current problem, target outcome, expected value signal, and how success would be measured.
4. Assess each opportunity for upside, implementation effort, strategic fit, dependency load, risk, and evidence maturity.
5. Apply the chosen prioritization model and be explicit about where the ranking is fragile because of missing evidence or volatile assumptions.
6. Assign next-step validation actions to high-potential but low-confidence opportunities rather than forcing them into build planning.
7. Publish the opportunity backlog with rationale, owners, and review cadence.

OUTPUT FORMAT
Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Opportunity Analysis — <Subject>

## 1. Analysis Metadata
| Field | Value |
|---|---|
| Analysis date | <YYYY-MM-DD> |
| Author | <name, role> |
| Planning context | <quarterly roadmap / innovation funnel / portfolio intake / strategic discovery> |
| Strategic themes | <bullets — enterprise themes that bound the backlog> |
| Delivery capacity context | <e.g., 4 squads, 18 engineers, 6 months> |
| Sponsor | <name, role> |
| Version / status | <v0.1 draft / v1.0 approved> |
| Prioritization model | <RICE / value-effort / WSJF / custom> |

## 2. Executive Summary
- **Opportunities shortlisted:** <count + IDs>
- **Opportunities sent to validation:** <count + IDs>
- **Opportunities deferred:** <count + IDs>
- **Opportunities rejected:** <count + IDs>
- **Top evidence gaps:** <bullets, reference EG-IDs>
- **Decisions requested from sponsor:** <bullets>

## 3. Opportunity Backlog (Hypothesis Form)
| OPP ID | Hypothesis title | Current problem | Target outcome | Expected value signal | Segment / beneficiary | Source | Evidence status |
|---|---|---|---|---|---|---|---|
| OPP-01 | … | <observed pain> | <measurable outcome> | <signal that would tell us it worked> | <segment / persona> | <analytics / interview / support / strategic directive> | <validated / inferred / hypothesis> |

## 4. Scoring Inputs
| OPP ID | Upside value | Effort | Strategic fit | Dependency load | Risk | Evidence maturity | Operational burden |
|---|---|---|---|---|---|---|---|
| OPP-01 | <H/M/L + short rationale> | <S/M/L/XL> | <H/M/L> | <L/M/H> | <L/M/H> | <strong / medium / weak> | <L/M/H> |

## 5. Prioritization Model Output
| OPP ID | Model score | Components (per model) | Rank | Above / below cut line | Ranking fragility note |
|---|---|---|---|---|---|
| OPP-01 | <number> | <e.g., Reach=..., Impact=..., Confidence=..., Effort=...> | <n> | <Above / Below> | <why the rank could move> |

## 6. Do-Nothing Baseline and Opportunity Cost
| OPP ID | Cost of inaction (6–12 months) | Cost of delay (per quarter) | Displacement — what this opportunity replaces or blocks |
|---|---|---|---|
| OPP-01 | <quantified or qualitative> | <value + unit> | <other OPP-ID or initiative> |

## 7. Evidence Gaps and Validation Actions
| EG ID | Linked OPP | Gap description | Validation method | Metric / learning objective | Owner | Target date | Budget |
|---|---|---|---|---|---|---|---|
| EG-01 | OPP-0x | … | <experiment / interview / data pull / prototype> | <observable signal> | <name> | <YYYY-MM-DD> | <S/M/L> |

## 8. Control, Compliance, and Operating-Model Filter
| ID | Opportunity | Concern | Concern type | Owner | Routing |
|---|---|---|---|---|---|
| CF-01 | OPP-0x | … | <security / privacy / regulated / fraud / support burden / SLA> | <name> | <forum / specialist review> |

## 9. Shortlist, Defer, and Reject Decisions
| DEC ID | OPP ID | Decision | Rationale | Owner | Decision forum | Decision date |
|---|---|---|---|---|---|---|
| DEC-01 | OPP-0x | <Shortlist — fund / Shortlist — validate / Defer / Reject> | … | <name> | <forum> | <YYYY-MM-DD> |

## 10. Review Cadence
| Element | Value |
|---|---|
| Backlog review cadence | <frequency> |
| Validation-experiment review | <frequency> |
| Re-ranking trigger | <condition that forces re-scoring> |
| Stop-list maintainer | <role> |

## 11. Sign-Off
- **Reviewers:** <names, roles>
- **Approval forum:** <governance body>
- **Approval date:** <YYYY-MM-DD>
- **Next review:** <YYYY-MM-DD>
````

WORKED EXAMPLE

````markdown
# Opportunity Analysis — Solstice Fitness App Q3–Q4 FY27 Roadmap Intake

## 1. Analysis Metadata
| Field | Value |
|---|---|
| Analysis date | 2026-04-22 |
| Author | M. Kurilenko, Senior BA |
| Planning context | Quarterly roadmap intake for Q3–Q4 FY27 |
| Strategic themes | Retention of 6-month cohort; Premium conversion uplift; Coach marketplace growth |
| Delivery capacity context | 3 product squads (iOS, Android, Backend); ~22 engineer-quarters available for H2 |
| Sponsor | R. Ngo, VP Product |
| Version / status | v0.6 draft for roadmap council |
| Prioritization model | RICE (Reach × Impact × Confidence ÷ Effort) with strategic-fit multiplier |

## 2. Executive Summary
- **Opportunities shortlisted:** 5 (OPP-01, OPP-02, OPP-03, OPP-05, OPP-07)
- **Opportunities sent to validation:** 3 (OPP-04, OPP-06, OPP-08)
- **Opportunities deferred:** 2 (OPP-09, OPP-10)
- **Opportunities rejected:** 1 (OPP-11)
- **Top evidence gaps:** EG-01 (retention impact of personalized programs), EG-03 (willingness to pay for coach marketplace), EG-05 (Apple-Watch haptic retention uplift unproven).
- **Decisions requested from sponsor:** Confirm cut line at RICE ≥12; approve validation budget for OPP-04 and OPP-06; confirm OPP-11 rejection.

## 3. Opportunity Backlog (Hypothesis Form)
| OPP ID | Hypothesis title | Current problem | Target outcome | Expected value signal | Segment / beneficiary | Source | Evidence status |
|---|---|---|---|---|---|---|---|
| OPP-01 | Personalized weekly program recommendations | 31% of users repeat the same plan for >8 weeks; D90 retention drops 18% | Lift D90 retention by 4 pp | Retention cohort uplift visible in 8 weeks | New-to-fitness users (segment S-02) | Analytics + CX interviews | Inferred |
| OPP-02 | Post-workout recovery score with push notifications | Users report "am I overtraining?" anxiety in 27% of support tickets | Reduce overtraining-related churn by 30% | Drop in overtraining tickets + D60 retention uplift | Advanced users (S-04) | Support + Reddit sentiment | Inferred |
| OPP-03 | Streak-freeze feature (premium benefit) | Premium trial-to-paid conversion stuck at 38% | Lift trial-to-paid by 5 pp | Conversion cohort uplift | Trial users | Pricing analyst + competitor teardown (Strava) | Hypothesis |
| OPP-04 | Coach marketplace — "hire a coach" in app | Top-quartile users ask in support for human coach access | Create new revenue stream ≥$200k MRR by Q4 | MRR, coach NPS | Segment S-04 + top 5% LTV | Strategic directive | Hypothesis |
| OPP-05 | Android-parity rewrite of new onboarding flow | Android D1 retention 11 pp below iOS | Close iOS/Android retention gap by 6 pp | Android D1 cohort comparison | Android users | Analytics | Validated |
| OPP-06 | Apple Watch haptic pace-nudges during runs | Apple Watch subgroup retain at +15 pp vs app-only; haptics could reinforce | Lift Apple Watch subgroup D90 +3 pp | Wearable subgroup cohort | Apple Watch users | Internal research | Hypothesis |
| OPP-07 | Reduced subscription price tier for EMEA | EMEA conversion 12 pp below US despite higher reach | Improve EMEA ARPU and paid share | Conversion + paid cohort | EMEA new users | Marketing data | Inferred |
| OPP-08 | In-app social challenges (friends leaderboards) | Social features in competitors correlate with retention | +5 pp D60 retention | Retention + shares generated | General | Competitor benchmark | Hypothesis |
| OPP-09 | Strength-training form-check via video AI | Small power-user request volume | Unknown | New feature signal | Power users | User feedback | Hypothesis |
| OPP-10 | Nutrition integration with MyFitnessPal | Bolt-on integration asked for by 8% of users | Retention uplift unclear | Usage | All users | Feature requests | Hypothesis |
| OPP-11 | NFT-based achievement rewards | — | — | — | — | Strategic directive (withdrawn) | Hypothesis |

## 4. Scoring Inputs
| OPP ID | Upside value | Effort | Strategic fit | Dependency load | Risk | Evidence maturity | Operational burden |
|---|---|---|---|---|---|---|---|
| OPP-01 | H — retention is top theme | M | H | L | M | Medium | L |
| OPP-02 | M | M | M | L | L | Medium | L |
| OPP-03 | H — premium theme | S | H | L | L | Weak | L |
| OPP-04 | H — new revenue | XL | H | H — requires coach onboarding + payments | H | Weak | H — support + trust and safety |
| OPP-05 | H — fixes known platform gap | M | M | L | L | Strong | L |
| OPP-06 | M | M | M | M — Apple SDK | M | Weak | L |
| OPP-07 | M | S | H — EMEA growth theme | L | L | Medium | L |
| OPP-08 | M | M | M | L | M — moderation | Weak | M |
| OPP-09 | L | L | M | L | M | Weak | M |
| OPP-10 | L | S | M | M — MyFitnessPal API | L | Weak | L |
| OPP-11 | L — speculative | M | L | H — wallet infra | H | Weak | H |

## 5. Prioritization Model Output
| OPP ID | Model score | Components (per model) | Rank | Above / below cut line | Ranking fragility note |
|---|---|---|---|---|---|
| OPP-05 | 22.4 | Reach 82%, Impact 3, Confidence 90%, Effort 10pw, fit ×1.1 | 1 | Above | — |
| OPP-01 | 18.0 | Reach 55%, Impact 3, Confidence 70%, Effort 12pw, fit ×1.2 | 2 | Above | Confidence jumps to 90% if EG-01 confirms |
| OPP-03 | 17.2 | Reach 42%, Impact 2, Confidence 70%, Effort 4pw, fit ×1.2 | 3 | Above | Contingent on pricing team support |
| OPP-07 | 15.4 | Reach 38%, Impact 2, Confidence 75%, Effort 5pw, fit ×1.2 | 4 | Above | Margin risk if discount exceeds 25% |
| OPP-02 | 12.3 | Reach 30%, Impact 3, Confidence 70%, Effort 8pw, fit ×1.0 | 5 | Above (at cut) | At proposed cut line of 12 |
| OPP-04 | 10.1 | Reach 12%, Impact 4, Confidence 30%, Effort 16pw, fit ×1.2 | 6 | Below — send to validation | Score rises to ~15 if EG-03 validates |
| OPP-06 | 9.4 | Reach 22%, Impact 2, Confidence 40%, Effort 6pw, fit ×1.0 | 7 | Below — send to validation | Highly dependent on EG-05 |
| OPP-08 | 8.9 | Reach 45%, Impact 2, Confidence 40%, Effort 10pw, fit ×0.9 | 8 | Below — validate | Moderation cost may sink it |
| OPP-09 | 4.1 | Reach 8%, Impact 2, Confidence 30%, Effort 14pw, fit ×0.9 | 9 | Below — defer | — |
| OPP-10 | 3.8 | Reach 20%, Impact 1, Confidence 50%, Effort 4pw, fit ×0.8 | 10 | Below — defer | — |
| OPP-11 | 1.2 | — | 11 | Below — reject | Strategic directive withdrawn |

## 6. Do-Nothing Baseline and Opportunity Cost
| OPP ID | Cost of inaction (6–12 months) | Cost of delay (per quarter) | Displacement — what this opportunity replaces or blocks |
|---|---|---|---|
| OPP-01 | ~2 pp D90 drift if program fatigue continues | ~$140k lost retention value | — |
| OPP-03 | Premium conversion stagnant | ~$95k MRR uplift foregone | — |
| OPP-04 | Competitor (FormFit) launched coach marketplace 2026-Q1 | Hard to quantify — strategic window | Blocks OPP-08 capacity if funded |
| OPP-05 | Android gap widens retention drift | ~$180k LTV foregone | — |
| OPP-07 | EMEA paid share flat | ~$60k MRR | — |

## 7. Evidence Gaps and Validation Actions
| EG ID | Linked OPP | Gap description | Validation method | Metric / learning objective | Owner | Target date | Budget |
|---|---|---|---|---|---|---|---|
| EG-01 | OPP-01 | Retention impact of personalized programs not proven at scale | 4-week A/B with 15k users | D30 retention delta ≥2 pp | Growth team | 2026-07-15 | S |
| EG-02 | OPP-03 | Streak-freeze willingness-to-pay untested | In-app survey + conjoint | Stated premium-value lift | Pricing | 2026-06-30 | S |
| EG-03 | OPP-04 | Willingness to pay for human coach, and coach-supply side | 20 user interviews + 10 coach interviews; landing-page test | ≥8% click intent; coach supply ≥30 qualified applicants | Product ops | 2026-08-31 | M |
| EG-04 | OPP-07 | EMEA price elasticity unknown in 4 markets | Price ladder A/B in DE/FR/IT/ES | Conversion at candidate prices | Pricing | 2026-07-31 | S |
| EG-05 | OPP-06 | Haptic nudges retention effect unknown | 3-week watch subgroup test | D30 retention delta | Growth | 2026-08-15 | S |
| EG-06 | OPP-08 | Social-feature moderation cost not estimated | Ops estimate + moderation tooling scan | Estimated cost / 1k MAU | T&S team | 2026-07-01 | S |

## 8. Control, Compliance, and Operating-Model Filter
| ID | Opportunity | Concern | Concern type | Owner | Routing |
|---|---|---|---|---|---|
| CF-01 | OPP-04 | KYC/KYB for coaches; payments sub-processor review | Regulated / payments | Compliance | Legal + Compliance review |
| CF-02 | OPP-04 | Trust-and-safety moderation for coach–user comms | Support burden / safety | T&S lead | T&S Council |
| CF-03 | OPP-07 | VAT handling across 4 EU markets | Regulated / finance | Finance | Tax review |
| CF-04 | OPP-08 | User-generated content moderation | Safety / support burden | T&S lead | T&S Council |
| CF-05 | OPP-11 | Crypto/NFT regulatory exposure | Regulated | Compliance | Strategic directive withdrawn — no action needed |

## 9. Shortlist, Defer, and Reject Decisions
| DEC ID | OPP ID | Decision | Rationale | Owner | Decision forum | Decision date |
|---|---|---|---|---|---|---|
| DEC-01 | OPP-05 | Shortlist — fund | Strong evidence, highest RICE, fixes known gap | R. Ngo | Roadmap Council | 2026-05-06 |
| DEC-02 | OPP-01 | Shortlist — fund post EG-01 | High fit, pending validation; fund build Q4 contingent on A/B | R. Ngo | Roadmap Council | 2026-05-06 |
| DEC-03 | OPP-03 | Shortlist — fund | Low effort, premium-conversion theme | R. Ngo | Roadmap Council | 2026-05-06 |
| DEC-04 | OPP-07 | Shortlist — fund post EG-04 | EMEA theme critical; gate on elasticity test | R. Ngo | Roadmap Council | 2026-05-06 |
| DEC-05 | OPP-02 | Shortlist — fund | At cut line; monitor competing capacity | R. Ngo | Roadmap Council | 2026-05-06 |
| DEC-06 | OPP-04 | Validate before commit | Score rises if EG-03 validates; too high-risk to fund now | R. Ngo | Roadmap Council | 2026-05-06 |
| DEC-07 | OPP-06 | Validate | Needs haptic retention test | R. Ngo | Roadmap Council | 2026-05-06 |
| DEC-08 | OPP-08 | Validate | Moderation cost unknown | R. Ngo | Roadmap Council | 2026-05-06 |
| DEC-09 | OPP-09 | Defer | Reach too low; revisit FY28 | R. Ngo | Roadmap Council | 2026-05-06 |
| DEC-10 | OPP-10 | Defer | Integration dependency; revisit FY28 | R. Ngo | Roadmap Council | 2026-05-06 |
| DEC-11 | OPP-11 | Reject | Strategic directive withdrawn | R. Ngo | Roadmap Council | 2026-05-06 |

## 10. Review Cadence
| Element | Value |
|---|---|
| Backlog review cadence | Monthly (roadmap council) |
| Validation-experiment review | Bi-weekly (growth + product) |
| Re-ranking trigger | New evidence on any EG; capacity change >2 engineers; strategic theme shift |
| Stop-list maintainer | Product Ops |

## 11. Sign-Off
- **Reviewers:** R. Ngo (VP Product), Growth lead, Pricing lead, T&S lead, Compliance, Finance
- **Approval forum:** Roadmap Council
- **Approval date:** 2026-05-06
- **Next review:** 2026-06-03
````

Formatting rules:
- IDs use fixed prefixes: `OPP-`, `EG-`, `CF-`, `DEC-`, all two-digit.
- Every opportunity must be written as a problem-to-outcome hypothesis with beneficiary and target outcome — no solution-only entries.
- Effort is expressed in engineer-weeks (pw) or S/M/L/XL, chosen once per analysis and applied consistently.
- Evidence maturity uses `Strong`, `Medium`, or `Weak` only; any `Weak` opportunity above the cut line must have a matching validation action in section 7.
- Do-nothing baseline (section 6) is mandatory for every shortlisted opportunity.
- Dates are ISO `YYYY-MM-DD`. Unknown → `TBC — <trigger>`.
- Any opportunity rejected must appear in section 9 with written rationale; no silent drops.
- Prioritization model must be named in metadata and the score components recorded in section 5.

QUALITY STANDARDS
Every output must pass all of these before delivery:
- [ ] Each opportunity has a measurable outcome hypothesis and baseline assumption.
- [ ] Prioritization criteria are documented and applied consistently.
- [ ] Validation gaps are explicit and assigned before low-confidence items advance.
- [ ] Keep the shortlist aligned with strategic themes and realistic delivery capacity.

ESCALATE IF
- No agreement exists on strategic themes or constraints, making ranking incoherent.
- Critical supporting data or analytics are unavailable and no plan exists to close the gap.
- Top-ranked opportunities conflict with security, compliance, or enterprise constraints.
