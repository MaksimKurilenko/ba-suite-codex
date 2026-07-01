# Competency Matrix — Worked Example (reference only)

````markdown
# Competency Matrix — BA Guild, Insurance Delivery Unit

## 1. Metadata
| Field | Value |
|---|---|
| Scope | Insurance Delivery BA Guild (6 BAs across 3 product squads) |
| Matrix owner | M. Kurilenko (BA Chapter Lead) |
| Roles covered | BA II, Senior BA, Lead BA |
| Assessment window | 2026-01-15 to 2026-04-15 |
| Level scale | L1 Novice / L2 Advanced Beginner / L3 Competent / L4 Proficient / L5 Expert |
| Calibration method | Pair calibration (two raters per BA) + artefact review session |
| Confidentiality | Individual ratings visible to BA + chapter lead only; aggregate view shared with Delivery Director |
| Reassessment cadence | Semi-annual + ad-hoc on role change |

## 2. Competencies in Scope
| ID | Competency | Domain | Observable indicator | Evidence sources |
|---|---|---|---|---|
| COMP-01 | Requirement decomposition | Analysis | Stories pass INVEST + ACs cover exception flows without rework in > 80% of sprints | Backlog artefacts, AC rework rate |
| COMP-02 | Stakeholder facilitation | Facilitation | Workshop outcomes are decision-ready; dissent surfaced without escalation | Workshop recordings, outcome docs, stakeholder feedback |
| COMP-03 | Domain reasoning (insurance) | Discovery | Independently challenges product/legal on regulatory implications with specifics | Decision logs, compliance review notes |
| COMP-04 | Control-aware analysis | Governance | Identifies audit, privacy, and data-lineage impacts in analysis, not only after review | Design reviews, compliance findings |
| COMP-05 | Data and API modelling | Technical | Produces unambiguous data/API specs that reduce dev clarifications in build | Spec docs, dev question counts |
| COMP-06 | Outcome measurement design | Delivery | Defines leading indicators tied to business outcomes per epic | OKR sheets, post-launch dashboards |
| COMP-07 | Coaching and artefact review | Delivery | Raises quality across peers via review cycles; junior BAs progress measurably | Peer review logs, junior progression |

## 3. Role Expectations (Target Levels)
| ID | Role | Competency ID | Target level | Rationale |
|---|---|---|---|---|
| ROLE-01 | BA II | COMP-01 | L3 | Must own backlog slicing independently |
| ROLE-02 | BA II | COMP-02 | L3 | Facilitates standard workshops solo |
| ROLE-03 | BA II | COMP-05 | L2 | Supports spec work with senior review |
| ROLE-04 | Senior BA | COMP-01..06 | L4 | Full ownership of squad analysis scope |
| ROLE-05 | Senior BA | COMP-07 | L3 | Peer reviewer |
| ROLE-06 | Lead BA | COMP-01..07 | L4 or L5 | Chapter-wide quality bar; COMP-03 and COMP-07 at L5 |

## 4. Individual Assessment
| Person ID | Role | COMP-01 | COMP-02 | COMP-03 | COMP-04 | COMP-05 | COMP-06 | COMP-07 | Evidence references |
|---|---|---|---|---|---|---|---|---|---|
| P-01 | Lead BA | L5 | L4 | L5 | L4 | L3 | L4 | L5 | EV-001, EV-007, EV-012 |
| P-02 | Senior BA | L4 | L4 | L3 | L4 | L4 | L3 | L3 | EV-003, EV-009 |
| P-03 | Senior BA | L4 | L3 | L4 | L3 | L4 | L3 | L2 | EV-005, EV-011 |
| P-04 | BA II | L3 | L3 | L2 | L2 | L2 | L2 | L1 | EV-014, EV-018 |
| P-05 | BA II | L3 | L2 | L2 | L2 | L2 | L2 | L1 | EV-016 |
| P-06 | BA II | L2 | L2 | L2 | L1 | L2 | L1 | L1 | EV-019 |

## 5. Evidence Log
| ID | Person ID | Competency ID | Evidence artefact | Date | Rating impact | Rater |
|---|---|---|---|---|---|---|
| EV-001 | P-01 | COMP-03 | Led FNOL regulatory analysis; challenged Legal on EIOPA data retention nuance | 2026-02-08 | Supports L5 | M. Kurilenko + N. Abade |
| EV-003 | P-02 | COMP-05 | Claims-API v2 spec; zero rework tickets after dev handover | 2026-03-11 | Supports L4 | R. Chen |
| EV-005 | P-03 | COMP-07 | Declined peer-review requests; one review returned with missed gaps | 2026-02-20 | Supports L2 (gap) | M. Kurilenko |
| EV-009 | P-02 | COMP-06 | Post-launch dashboard for Claim Status; leading indicators defined but missed adoption metric | 2026-03-28 | Supports L3 | S. Weber |
| EV-014 | P-04 | COMP-01 | Sliced Notifications epic into 9 INVEST-compliant stories, minimal refinement in sprint | 2026-03-03 | Supports L3 | M. Kurilenko |
| EV-016 | P-05 | COMP-02 | Facilitated discovery workshop but required chapter-lead rescue when dissent emerged | 2026-02-14 | Supports L2 | M. Kurilenko |
| EV-019 | P-06 | COMP-04 | Missed data-lineage requirement in Broker Portal; caught by security review | 2026-03-19 | Supports L1 (gap) | N. Abade |

## 6. Gap Analysis
| ID | Person ID | Competency ID | Current | Target | Gap severity | Delivery impact | Time-to-close |
|---|---|---|---|---|---|---|---|
| GAP-01 | P-03 | COMP-07 | L2 | L3 | High | Peer review capacity bottleneck sits on P-01 and P-02 only | ~3 months |
| GAP-02 | P-04 | COMP-07 | L1 | — | Low | Not expected at role; development opportunity | n/a |
| GAP-03 | P-05 | COMP-02 | L2 | L3 | High | Workshops over-rely on chapter lead | ~4 months |
| GAP-04 | P-06 | COMP-04 | L1 | L2 | Critical | Compliance gaps slipping past initial analysis; single recurrence blocks release | ~2 months |
| GAP-05 | P-01 | COMP-05 | L3 | L4 | Medium | Limits lead BA's ability to unblock technical spec reviews | ~6 months |
| GAP-06 | Guild | COMP-05 | Avg L2.5 | Avg L3 | High | API/data specs are consistent bottleneck; dev clarification rate elevated | ~6 months |

## 7. Development Plan
| ID | Gap ID | Development action | Mode | Support / coach | Practice assignment | Review checkpoint | Success signal |
|---|---|---|---|---|---|---|---|
| DEV-01 | GAP-01 | Take lead on peer-review cycle for 2 squads | Pairing | P-01 coaches | Review all P-04/P-05 output for 3 sprints | 2026-07-15 | Reviews raise quality flags with <10% false positives; P-04 progression visible |
| DEV-02 | GAP-03 | Facilitation coaching + shadowed workshops | Coaching + shadowing | External facilitator coach (8 hrs) | Solo-facilitate 2 discovery and 2 decision workshops | 2026-08-15 | No chapter-lead rescue needed; feedback score >= 4.0/5 |
| DEV-03 | GAP-04 | Compliance pairing on every analysis artefact | Pairing + checklist | N. Abade (Compliance) + P-02 | Use control-aware checklist on all next-sprint stories | 2026-06-15 | Zero compliance findings post-submission for 2 consecutive sprints |
| DEV-04 | GAP-05 | API-modelling workshop + real spec ownership | Training + assignment | R. Chen (Eng Lead) | Own Broker API v1 spec end-to-end | 2026-10-15 | Spec passes dev review with < 3 clarifications |
| DEV-05 | GAP-06 | Guild-level upskilling on data/API modelling | Training (guild) + practice | R. Chen + external vendor | Each BA produces one spec reviewed by eng lead | 2026-10-15 | Avg dev clarifications per spec drops 40% |

## 8. Risk and Governance
| ID | Risk description | Competency / role affected | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| RISK-01 | Single point of failure: only P-01 at L5 on COMP-03 (domain reasoning) | Lead BA succession | H — blocks regulatory discussions if P-01 absent | Rotate P-02 into regulatory forums; document decision patterns | M. Kurilenko |
| RISK-02 | Compliance gap risk from P-06 until GAP-04 closed | COMP-04 | H — release-blocking if recurs | DEV-03 + reallocate P-06 off regulated scope for 8 weeks | M. Kurilenko |
| RISK-03 | Peer-review bottleneck on P-01/P-02 | COMP-07 guild-wide | M — slows quality uplift | DEV-01 redistribution + quarterly review calibration | M. Kurilenko |
| RISK-04 | Hiring dependency: no L5 candidate for COMP-05 internally | Future Senior BA placement | M — cover by R. Chen longer than ideal | Initiate external hire or partner support by Q3 | Delivery Director |
````
