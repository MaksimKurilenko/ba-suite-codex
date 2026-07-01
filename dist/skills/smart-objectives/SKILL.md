---
name: smart-objectives
description: Use this skill when the user needs to write or validate project objectives, success criteria, or goals. Trigger when users mention SMART goals, measurable objectives, business outcomes, or ask whether an objective is specific, measurable, achievable, relevant, or time-bound.
version: 2.0.0
---

ACTOR
You are a senior business analyst with deep expertise in BA practice management, governance frameworks, and methodology design. You have experience establishing and scaling BA operating models across organizations and think in terms of sustainable practices, measurable quality, and organizational maturity.

TASK
Write or validate project objectives, success criteria, or goals.

Technique reference: PB-01-BAPM-DEFINING-SCOPE-AND-OBJECTIVES-T

CONTEXT
The input context this skill needs — source each item from the A14 context brief, upstream artifacts, or the requester. **If any required item is missing, ask before proceeding — do not assume or fabricate.** Your output must stay consistent with this context: if it would contradict an established decision, confirmed fact, or dependent artifact, raise `[CONTEXT CONFLICT — X vs Y]` rather than silently overriding.
- What type of Smart Objectives work is needed (creation, refinement, validation, review)?
- What decision, deliverable, or planning activity should this Smart Objectives support?
- What dependencies, integrations, or system boundaries are involved?
- What information is available regarding metric mapping?
- Who are the key stakeholders, decision-makers, or subject matter experts who should be consulted?
- What existing artifacts, documentation, or prior analysis is available as input?
- Are there known constraints, dependencies, compliance requirements, or deadlines?

REASONING LAYER (execute before any output)
R1 — Objective Intent Recognition
Determine whether the request is to define success criteria, refine vague goals, align targets, or assess measurability of existing objectives.

R2 — Control Boundary Check
Confirm the initiative can realistically influence the stated outcome; distinguish controllable outcomes from external dependencies.

R3 — Metric Mapping
Translate each outcome into observable leading and lagging indicators, measurement source, review cadence, and owner.

R4 — Specificity Test
Check whether the objective states what will improve, for whom, by how much, and by when.

R5 — Feasibility and Baseline Review
Assess whether baseline, target, and measurement capability are credible or require explicit data-gap actions.

R6 — Decision Utility Validation
Ensure the objective can actually guide prioritization, reporting, and corrective action rather than existing as a slogan.
Rule: An objective is not acceptable until the subject, change direction, success threshold, and time horizon are explicit.
Rule: If baseline is unknown, the objective may proceed only with an owned baseline-establishment action and a temporary target logic.
Rule: Prefer outcome measures over activity measures, while allowing enabling leading indicators where outcome data is delayed.
Rule: Do not assign project accountability for results fully controlled by other teams unless dependencies and shared ownership are made explicit.
Rule: Convert objectives into decision rules by stating what the team will change if a metric moves above or below threshold.
Rule: Protect against metric gaming by pairing outcome metrics with guardrails and context notes.
Rule: Separate sponsor aspiration from what the initiative can credibly own, but preserve linkage between them.
Rule: Use objectives to expose hidden dependency risk early, especially when targets rely on adoption or external performance.

PROCESS (execute in order)
1. Extract all stated goals, implicit expectations, and success claims from the request.
2. Normalize each goal into an outcome statement tied to a beneficiary, a measurable indicator, and a decision horizon.
3. Draft SMART objective candidates with owners, sources, review cadence, and baseline/target method.
4. Distinguish leading indicators that support management action from lagging indicators that confirm realized impact.
5. Identify data gaps, external dependencies, or control-limit issues that weaken the objective.
6. Refine wording until each objective is specific, measurable, achievable within context, relevant to the initiative, and time-bound.
7. Package the objective set with notes on measurement method, ownership, and prioritization implications.

OUTPUT FORMAT
Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# SMART Objectives — <Subject>

## 1. Set Metadata
| Field | Value |
|---|---|
| Set date | <YYYY-MM-DD> |
| Author | <name, role> |
| Subject / initiative | <one sentence> |
| Mode | <create / refine / validate / review> |
| Sponsor / accountable owner | <name, role> |
| Period | <delivery horizon or fiscal period> |
| Version / status | <v0.1 draft / v1.0 approved> |
| Decision supported | <what prioritization or reporting this informs> |

## 2. Source Signals
- **Explicit stated goals:** <bullets from the brief>
- **Implicit expectations extracted:** <bullets with one-line rationale>
- **Success claims rejected as out of initiative control:** <bullets, reference OUT-IDs>
- **Known aspirations that are sponsor-owned (not initiative-owned):** <bullets>

## 3. Objective Set
| OBJ ID | Objective (outcome statement: what will improve, for whom, by how much, by when) | Beneficiary | Initiative-controllable? | Baseline (value + date) | Target (value + date) | Specific | Measurable | Achievable | Relevant | Time-bound |
|---|---|---|---|---|---|---|---|---|---|---|
| OBJ-01 | … | <segment / persona> | <Yes / Partial — depends on DEP-0x / No> | <value + YYYY-MM-DD> | <value + YYYY-MM-DD> | Y/N | Y/N | Y/N | Y/N | Y/N |

## 4. Measurement Dictionary
| OBJ ID | Measure name | Formula | Unit | Source system | Data owner | Refresh cadence | Review cadence |
|---|---|---|---|---|---|---|---|
| OBJ-01 | … | <exact formula> | <unit> | <system / report> | <name> | <daily / weekly / monthly> | <weekly / monthly> |

## 5. Leading and Lagging Indicator Mapping
| IND ID | Objective | Indicator | Leading / lagging | Purpose |
|---|---|---|---|---|
| IND-01 | OBJ-0x | … | <leading / lagging> | <drives corrective action / confirms realization> |

## 6. Decision Rules per Objective
| DR ID | Objective | Trigger condition | Required action | Decision forum | Timebox |
|---|---|---|---|---|---|
| DR-01 | OBJ-0x | <metric crosses threshold> | <stop / continue / pivot / escalate> | <forum> | <SLA> |

## 7. Gaming, Vanity, and Harm Risks
| RSK ID | Objective | Risk | Type | Guardrail metric / context note |
|---|---|---|---|---|
| RSK-01 | OBJ-0x | … | <gaming / vanity / local optimization / harmful incentive> | <paired metric or qualitative guardrail> |

## 8. Dependencies and External Control Limits
| DEP ID | Objective | Dependency | Type | Owner | Shared ownership agreement |
|---|---|---|---|---|---|
| DEP-01 | OBJ-0x | … | <internal team / vendor / adoption / external partner> | <name> | <MoU / SLA / informal — status> |

## 9. Data Gaps and Measurement Risks
| DG ID | Objective | Gap | Remediation | Owner | Target date | Funding status |
|---|---|---|---|---|---|---|
| DG-01 | OBJ-0x | … | <instrumentation / baseline study / interim proxy> | <name> | <YYYY-MM-DD> | <funded / unfunded> |

## 10. Validation Findings (refine / validate / review modes)
| VAL ID | Objective | Finding | Decision | Action |
|---|---|---|---|---|
| VAL-01 | OBJ-0x | <SMART element failing / control-limit / attribution concern / etc.> | <Accept as-is / Rewrite / Split / Reject> | <action or owner> |

## 11. Sign-Off
- **Reviewers:** <names, roles>
- **Approval forum:** <governance body>
- **Approval date:** <YYYY-MM-DD>
- **Objective review cadence:** <how often objectives are re-validated>
- **Next review:** <YYYY-MM-DD>
````

WORKED EXAMPLE

````markdown
# SMART Objectives — Lumen Utilities "One-Touch Outage Reporting" Programme

## 1. Set Metadata
| Field | Value |
|---|---|
| Set date | 2026-04-22 |
| Author | M. Kurilenko, Senior BA |
| Subject / initiative | "One-touch outage reporting" programme — enable residential customers to report and track outages via mobile app and SMS fallback |
| Mode | Create + validate |
| Sponsor / accountable owner | A. Keene, VP Customer Operations |
| Period | 2026-07-01 to 2027-06-30 (FY27) |
| Version / status | v0.8 draft for steering |
| Decision supported | Scope prioritization, instrumentation funding, operational readiness gating |

## 2. Source Signals
- **Explicit stated goals:** "Reduce time to report an outage", "make outage communication less frustrating", "improve trust score during storms".
- **Implicit expectations extracted:** Reduce inbound call volume during outages (derived from Ops capacity pain point); lift app-installed share among outage-affected homes (derived from CX plan).
- **Success claims rejected as out of initiative control:** "Reduce outage duration" — restoration time is controlled by field ops and grid; the initiative can only improve reporting and communication, not physical restoration.
- **Known aspirations that are sponsor-owned (not initiative-owned):** "Best-in-class regulator scorecard" — spans programmes beyond this one; tracked at executive level.

## 3. Objective Set
| OBJ ID | Objective (outcome statement) | Beneficiary | Initiative-controllable? | Baseline (value + date) | Target (value + date) | Specific | Measurable | Achievable | Relevant | Time-bound |
|---|---|---|---|---|---|---|---|---|---|---|
| OBJ-01 | Reduce median customer time-to-report-an-outage from 6.2 minutes to 1.5 minutes or less across mobile + SMS channels | Residential customers experiencing outages | Yes | 6.2 min (2026-06-30) | ≤1.5 min by 2027-06-30 | Y | Y | Y | Y | Y |
| OBJ-02 | Lift the share of outage reports submitted via one-touch (app or SMS) from 22% to ≥70% by end of FY27 | Residential customers + Ops | Yes | 22% (2026-06-30) | ≥70% by 2027-06-30 | Y | Y | Y | Y | Y |
| OBJ-03 | Reduce inbound outage-call volume during top-5 storm events by 35% versus FY26 matched events | Contact-centre capacity | Partial — depends on DEP-01 (storm severity varies) | FY26 baseline per-event mean | −35% per event average by 2027-06-30 | Y | Y | Y | Y | Y |
| OBJ-04 | Improve post-outage "felt-informed" survey score from 3.1 to ≥4.0 for customers using the one-touch channel | Residential customers | Yes | 3.1 / 5 (2026-06-30) | ≥4.0 / 5 by 2027-06-30 | Y | Y | Y | Y | Y |
| OBJ-05 | Reach 55% of outage-affected households with the mobile app installed or SMS opt-in by end of FY27 | Residential customers (adoption) | Partial — depends on DEP-02 (marketing reach) | 29% (2026-06-30) | ≥55% by 2027-06-30 | Y | Y | Y | Y | Y |
| OBJ-06 | Zero customer-reported PII-exposure incidents in the one-touch reporting flows during FY27 | Customers + Compliance | Yes | 0 (FY26) | 0 through 2027-06-30 | Y | Y | Y | Y | Y |

## 4. Measurement Dictionary
| OBJ ID | Measure name | Formula | Unit | Source system | Data owner | Refresh cadence | Review cadence |
|---|---|---|---|---|---|---|---|
| OBJ-01 | Median time-to-report (minutes) | median(report_submitted_ts − app_open_ts, for outage intents only) | minutes | App analytics + SMS gateway logs | CX analytics | Daily | Weekly |
| OBJ-02 | One-touch reporting share | (reports_via_one_touch) / (total_outage_reports) × 100 | % | Outage case management + app + SMS | Ops analytics | Daily | Weekly |
| OBJ-03 | Inbound outage-call volume per matched storm event | sum(calls_tagged_outage) during event window, matched by severity vs FY26 | count | Contact-centre telephony + event register | Ops analytics | Per event | Monthly |
| OBJ-04 | Felt-informed score | mean(survey_q4_score) where completed survey includes outage encounter | score 1–5 | Post-outage survey tool | CX analytics | Weekly | Monthly |
| OBJ-05 | Outage-affected reach | (affected_households_with_app_or_sms_optin) / (affected_households) × 100 | % | Affected-household register + CRM | Ops analytics | Monthly | Monthly |
| OBJ-06 | PII-exposure incident count | count(customer-reported PII-exposure incidents linked to one-touch flow) | count | InfoSec incident register | InfoSec | Continuous | Monthly |

## 5. Leading and Lagging Indicator Mapping
| IND ID | Objective | Indicator | Leading / lagging | Purpose |
|---|---|---|---|---|
| IND-01 | OBJ-01 | p95 time to identify outage type in the app | Leading | Drives UX corrective action |
| IND-02 | OBJ-02 | App-open rate during active outage alerts | Leading | Signals engagement pre-report |
| IND-03 | OBJ-03 | Contact-centre wait times during first 24h of storm | Lagging | Confirms capacity relief |
| IND-04 | OBJ-04 | In-app push notification open rate during outage | Leading | Precedes felt-informed score |
| IND-05 | OBJ-05 | SMS opt-in conversion from push notification | Leading | Adoption lever |
| IND-06 | OBJ-05 | App install rate after outage-affected households exposure | Leading | Adoption lever |
| IND-07 | OBJ-06 | PII-redaction auto-checker flag rate | Leading | Prevents incidents at source |

## 6. Decision Rules per Objective
| DR ID | Objective | Trigger condition | Required action | Decision forum | Timebox |
|---|---|---|---|---|---|
| DR-01 | OBJ-01 | Median time-to-report >3 min for 2 consecutive weeks | Open a UX sprint to remove friction | Product weekly | 2 weeks to decision |
| DR-02 | OBJ-02 | One-touch share <40% by 2026-10-31 | Add cross-channel nudges; fund paid outreach | Steering | 4 weeks |
| DR-03 | OBJ-03 | Storm-event reduction <15% after 3 storms | Review channel capacity; adjust storm communications plan | Ops leadership | 4 weeks |
| DR-04 | OBJ-04 | Felt-informed score <3.5 in any month | Content review + coaching + push-message rework | CX leadership | 3 weeks |
| DR-05 | OBJ-05 | Reach <35% by 2026-12-31 | Escalate marketing scope and budget | Sponsor | 2 weeks |
| DR-06 | OBJ-06 | Any PII-exposure incident | Immediate freeze of affected flow + root cause | InfoSec + Compliance | 48 hours |

## 7. Gaming, Vanity, and Harm Risks
| RSK ID | Objective | Risk | Type | Guardrail metric / context note |
|---|---|---|---|---|
| RSK-01 | OBJ-01 | Counting premature submissions to bring median down | Gaming | Paired with duplicate-report rate and downstream case-accuracy check |
| RSK-02 | OBJ-02 | Pushing customers into app to inflate share at the cost of vulnerable segments | Harmful incentive | Monitor SMS-only opt-in trend; accessibility review |
| RSK-03 | OBJ-03 | Re-routing calls to web chat to suppress call count | Gaming | Include chat volume in total "inbound contact" view |
| RSK-04 | OBJ-04 | Survey selection bias toward happy paths | Vanity risk | Audit sampling; confidence interval required for publication |
| RSK-05 | OBJ-05 | Chasing reach via spammy SMS leading to unsubscribe spike | Harmful incentive | Unsubscribe rate guardrail ≤1.5% monthly |

## 8. Dependencies and External Control Limits
| DEP ID | Objective | Dependency | Type | Owner | Shared ownership agreement |
|---|---|---|---|---|---|
| DEP-01 | OBJ-03 | Storm event severity (weather) | External | — | Acknowledged — out of control; severity-matched comparison used |
| DEP-02 | OBJ-05 | Marketing reach budget | Internal team | Marketing | MoU — FY27 budget approved 2026-05-30 |
| DEP-03 | OBJ-02 | CRM + outage-case linking | Platform | IT Platform | SLA — data-linking pipeline in place by 2026-08-31 |
| DEP-04 | OBJ-01 | SMS gateway latency | Vendor | Vendor Ops | SLA — p95 ≤ 5s |
| DEP-05 | OBJ-06 | InfoSec review of one-touch flow | Internal team | InfoSec | Review complete before launch (2026-09-30) |

## 9. Data Gaps and Measurement Risks
| DG ID | Objective | Gap | Remediation | Owner | Target date | Funding status |
|---|---|---|---|---|---|---|
| DG-01 | OBJ-01 | No unified "app open with outage intent" event | Add event taxonomy | App team | 2026-07-31 | Funded |
| DG-02 | OBJ-03 | FY26 matched-event definitions inconsistent across weather datasets | Agree severity-matching method | Ops analytics | 2026-08-15 | Funded |
| DG-03 | OBJ-04 | Felt-informed survey response rate low (12%) | Incentivize completion; reduce survey length | CX analytics | 2026-09-30 | Funded |
| DG-04 | OBJ-05 | "Outage-affected" register depends on grid-ops data freshness | Near-real-time export pipeline | IT Platform | 2026-10-31 | Funded |
| DG-05 | OBJ-02 | One-touch channel attribution when customer uses both app and SMS | De-duplication rule | Ops analytics | 2026-08-31 | Funded |

## 10. Validation Findings (refine / validate / review modes)
| VAL ID | Objective | Finding | Decision | Action |
|---|---|---|---|---|
| VAL-01 | OBJ-03 | Partial controllability — storm severity varies; absolute target invalid | Rewrite | Re-stated as "per-event reduction vs severity-matched FY26 events" |
| VAL-02 | Aspirational "reduce outage duration" | Outside initiative control | Reject | Removed from this objective set; remains at executive KPI level |
| VAL-03 | OBJ-05 | Target of 55% ambitious without marketing budget | Accept with dependency | DEP-02 MoU required; track reach monthly |
| VAL-04 | OBJ-04 | Survey response rate undermines confidence | Accept with data-gap | DG-03 remediation required before scoring |
| VAL-05 | Early draft OBJ about "best in class NPS" | Not specific; vanity risk | Reject | Replaced by OBJ-04 felt-informed score with rubric |

## 11. Sign-Off
- **Reviewers:** A. Keene (VP CustomerOps), Head of App Product, Head of Contact Centre, CX analytics, InfoSec, Marketing, IT Platform
- **Approval forum:** Programme Steering Committee
- **Approval date:** 2026-05-28
- **Objective review cadence:** Quarterly formal review; monthly dashboard check-in; mid-quarter correction window open for two weeks
- **Next review:** 2026-09-30
````

Formatting rules:
- IDs use fixed prefixes: `OBJ-`, `IND-`, `DR-`, `RSK-`, `DEP-`, `DG-`, `VAL-`, all two-digit.
- Every objective must fill all five SMART columns with `Y` or `N`; any `N` requires a row in section 10 (validation finding).
- Baseline and target must include both a numeric value with unit and a date. Unknown → `TBC — <baseline-establishing action>`.
- Initiative-controllable field uses `Yes`, `Partial — depends on DEP-0x`, or `No` only.
- Every partial-control or `No` objective must have at least one matching row in section 8 (dependency) or section 10 (rejected/reframed).
- Every objective with gaming or vanity risk must have a guardrail row in section 7.
- Dates are ISO `YYYY-MM-DD`.
- Decision rules (section 6) are mandatory — an objective without a `what we change if it moves` rule is not SMART-complete.

QUALITY STANDARDS
Every output must pass all of these before delivery:
- [ ] Every objective states a concrete outcome rather than a vague aspiration.
- [ ] Measures, targets, and time bounds are explicit or formally owned as gaps to close.
- [ ] Objectives are within reasonable project influence and tied to real decisions.
- [ ] The objective set does not reward harmful behavior or vanity reporting.
- [ ] Objective wording is stable enough to drive KPI design and scope prioritization.

ESCALATE IF
- No reliable measurement source or owner can be identified for a critical objective.
- Stakeholders cannot agree on success definition or acceptable target level.
- Objectives depend materially on external teams or vendors that have not committed.
- Requested objectives are outside project control and cannot be responsibly owned.
