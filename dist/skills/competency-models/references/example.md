# BA Competency Model — Worked Example (reference only)

````markdown
# BA Competency Model — Insurance Delivery Unit BA Chapter

## 1. Metadata
| Field | Value |
|---|---|
| Scope | Insurance Delivery Unit (3 squads, 6 BAs) |
| Model owner | M. Kurilenko (BA Chapter Lead) |
| Intended use | Progression + onboarding + staffing; not used for termination decisions |
| Roles covered | L1 Associate BA, L2 BA, L3 Senior BA, L4 Lead BA, L5 Principal BA |
| Level spine | Scope / Ambiguity / Autonomy / Influence / Coaching contribution |
| Effective date | 2026-04-22 |
| Review cadence | Annual + post-reorg ad-hoc |
| Governance forum | BA Chapter Council (monthly) |

## 2. Level Definitions
| ID | Level | Scope | Ambiguity handled | Autonomy | Influence | Coaching contribution |
|---|---|---|---|---|---|---|
| LVL-01 | L1 Associate BA | Single well-scoped story set | Low; relies on mentor for framing | Works under daily guidance | Own team only | Receives coaching |
| LVL-02 | L2 BA | Feature within a single squad | Medium; clarifies with stakeholders independently | Self-directs within sprint | Own squad | Occasionally pairs with L1 |
| LVL-03 | L3 Senior BA | Whole squad scope, cross-team dependencies | High; converts ambiguous briefs into actionable structure | Owns squad analysis end-to-end | Cross-squad | Regular peer review, mentors L1/L2 |
| LVL-04 | L4 Lead BA | Multi-squad initiative or product area | Strategic; reframes problem when initial scope is wrong | Owns analysis quality across a product | Stakeholder executive level | Runs calibration, shapes standards |
| LVL-05 | L5 Principal BA | Chapter-wide and cross-product | Strategic + political; navigates conflicting org goals | Autonomous on chapter direction | Enterprise / industry | Grows L3/L4s; defines the bar |

## 3. Competency Domains and Levels
| ID | Competency | Domain | L1 behaviour | L2 behaviour | L3 behaviour | L4 behaviour | L5 behaviour | Evidence types |
|---|---|---|---|---|---|---|---|---|
| COMP-01 | Requirement decomposition | Analysis | Decomposes familiar features with review | Slices standard features INVEST-compliant | Slices ambiguous features and reframes when needed | Defines slicing patterns adopted across squads | Creates decomposition playbook used by chapter | Backlog artefacts, AC rework rate |
| COMP-02 | Stakeholder facilitation | Facilitation | Takes notes, follows agenda | Facilitates standard workshops solo | Facilitates conflict and decision workshops | Facilitates executive + multi-stakeholder sessions | Coaches facilitators across chapter | Workshop outcomes, feedback scores |
| COMP-03 | Domain reasoning (insurance) | Discovery | Knows key terms | Explains standard processes | Challenges product/legal with specifics | Anticipates regulatory change implications | Shapes domain strategy with leadership | Decision logs, compliance notes |
| COMP-04 | Control-aware analysis | Governance | Follows compliance checklist | Identifies common audit/privacy impacts | Designs analysis with controls embedded | Integrates controls into roadmap planning | Defines control standard for chapter | Compliance findings, audit trails |
| COMP-05 | Data and API modelling | Technical | Reads specs, flags questions | Drafts simple specs with senior review | Produces unambiguous specs independently | Designs API boundaries across squads | Shapes data/API strategy with architecture | Spec artefacts, dev clarification rate |
| COMP-06 | Outcome measurement design | Delivery | Lists candidate metrics | Defines acceptance metrics per story | Defines leading + lagging indicators per epic | Defines measurement strategy per product area | Defines chapter OKR practice | OKR sheets, dashboards |
| COMP-07 | Coaching and artefact review | Coaching | n/a | Pairs on simple reviews | Peer reviews regularly, mentors L1 | Runs calibration, mentors L3 | Grows L4/L5, defines review standard | Review logs, junior progression |

## 4. Evidence Catalogue
| ID | Competency ID | Evidence artefact | Assessment rubric | Calibration notes |
|---|---|---|---|---|
| EV-01 | COMP-01 | Backlog slice for an epic | Score INVEST compliance per story, count refinement cycles, measure sprint carryover | Do not confuse "small stories" with vertical slicing |
| EV-02 | COMP-02 | Workshop recording + outcome doc | Assess decision-readiness, dissent surfacing, time-boxing | Recording optional but outcome doc mandatory |
| EV-03 | COMP-03 | Regulatory analysis memo | Assess specificity of regulatory references, risk framing | Cross-check with compliance partner |
| EV-04 | COMP-04 | Design review minutes | Count control-related findings raised vs missed | Co-rate with security/compliance lead |
| EV-05 | COMP-05 | API or data spec | Count dev clarifications post-handoff; measure ambiguity defects | Normalize by spec size |
| EV-06 | COMP-06 | Post-launch dashboard | Assess leading-indicator quality + adoption connection | Avoid credit for vanity metrics |
| EV-07 | COMP-07 | Peer review logs + mentee progression | Assess quality of review gaps caught + mentee level changes | Guard against review-as-rubber-stamp |

## 5. Mentorship Program
| Element | Details |
|---|---|
| Matching criteria | Mentor one level above mentee; complementary goal competencies; no direct reporting line |
| Kick-off checklist | Goal template filled, first 3 sessions booked, evidence artefacts identified, escalation contact named |
| Session cadence | 60 min every 2 weeks for 3 months; optional extension in blocks of 3 months |
| Session structure | 5 min check-in / 20 min artefact review / 20 min scenario practice / 10 min action & reflection / 5 min close |
| Observation method | Mentor shadows 1 live work session per month (workshop or artefact review) |
| Artefacts maintained | Pairing log (private), goal tracker, mentor feedback at month 3 and 6 |
| Escalation path | If pairing ineffective after 2 sessions: chapter lead review; re-pair or convert to targeted coaching |

| ID | Pairing | Mentor | Mentee | Goal competencies | Start date | Review date |
|---|---|---|---|---|---|---|
| MENT-01 | P-01 ↔ P-03 | P-01 (Lead BA) | P-03 (Senior BA) | COMP-07 peer review quality | 2026-05-01 | 2026-08-01 |
| MENT-02 | P-02 ↔ P-05 | P-02 (Senior BA) | P-05 (BA) | COMP-02 facilitation | 2026-05-01 | 2026-08-01 |
| MENT-03 | N. Abade ↔ P-06 | N. Abade (Compliance) | P-06 (BA) | COMP-04 control-aware analysis | 2026-04-25 | 2026-06-25 |

## 6. Training Canvases
| ID | Canvas title | Target level | Competencies | Learning outcomes | Practice tasks | Live-delivery assignment | Assessment criteria |
|---|---|---|---|---|---|---|---|
| TRN-01 | Vertical slicing bootcamp | L1 → L2 | COMP-01 | Identify slicing strategies; apply INVEST; write Gherkin ACs | Slice 3 sample epics from archive | Own slicing for one live feature under review | Review score >= 4/5; < 2 refinement cycles |
| TRN-02 | Facilitation practicum | L2 → L3 | COMP-02 | Facilitate decision and conflict workshops | Roleplay 2 conflict scenarios | Solo-facilitate 4 live workshops | Feedback >= 4.0/5; chapter-lead rescue = 0 |
| TRN-03 | Control-aware analysis | L1/L2 | COMP-04 | Apply control checklist; identify privacy and audit hooks | Annotate 3 real analysis docs | Apply to all stories in one sprint | Zero compliance findings in 2 consecutive sprints |
| TRN-04 | API & data spec craft | L2 → L3 | COMP-05 | Write unambiguous specs; anticipate dev questions | Spec a sample endpoint; peer review | Own one live endpoint spec | < 3 dev clarifications post-handoff |
| TRN-05 | Outcome measurement | L3 → L4 | COMP-06 | Design leading + lagging indicators; tie to OKRs | Build a dashboard from a past epic | Own measurement for one live epic | Indicators adopted + tracked 8 weeks |

## 7. Assessment Operating Model
| Element | Details |
|---|---|
| Who assesses | Chapter lead + one peer at same or higher level; mentee not self-only |
| Evidence window | Rolling 6 months of artefacts and feedback |
| Calibration method | Quarterly artefact-review session; two raters per BA, differences > 1 level trigger third rater |
| Disagreement resolution | Chapter lead arbitrates; documented rationale attached to rating |
| Gap-to-development conversion | Every identified gap must produce a TRK- entry with development action + evidence checkpoint within 2 weeks |

## 8. Capability Tracking
| ID | Person | Current level | Target level | Priority competency gaps | Development action | Evidence checkpoint | Progress signal |
|---|---|---|---|---|---|---|---|
| TRK-01 | P-03 | L3 Senior BA | L4 Lead BA | COMP-07 | MENT-01 + TRN-02 refresh | 2026-08-01 | Peer reviews raise quality flags; mentee P-05 progresses to L3 COMP-02 |
| TRK-02 | P-05 | L2 BA | L3 Senior BA | COMP-02 | MENT-02 + TRN-02 | 2026-08-01 | Solo facilitation with feedback >= 4.0/5 |
| TRK-03 | P-06 | L1 Associate BA | L2 BA | COMP-04, COMP-01 | MENT-03 + TRN-03 | 2026-06-25 | Zero compliance findings for 2 sprints; clean slicing on 1 epic |
| TRK-04 | P-04 | L2 BA | L2+ | COMP-07 | Shadow P-02 on reviews | 2026-07-15 | Provides useful review comments on 3 artefacts |
| TRK-05 | P-01 | L4 Lead BA | L5 Principal BA | COMP-05 | TRN-04 + Broker API ownership | 2026-10-15 | Spec passes dev review with < 3 clarifications |
````
