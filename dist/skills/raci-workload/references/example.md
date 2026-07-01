# RACI + Workload Analysis — Worked Example (reference only)

````markdown
# RACI + Workload Analysis — Claims Program BA Team

## 1. Metadata
| Field | Value |
|---|---|
| Team / scope | Claims Program BA Team — 6 BAs + BA Lead |
| Analysis version | 1.0.0 |
| As-of date | 2026-04-22 |
| Time horizon | Sprints 24.4–24.7 (8 weeks) |
| Effort unit | Hours per week |
| Owner | M. Kurilenko (Lead BA) |
| Data sources | Jira WIP; self-report in 1:1s; retros 2026-03, 2026-04 |
| Confidentiality | Restricted |

## 2. Activity Inventory (Concrete Work Units)
| ID | Activity / artefact | Category | Typical effort | Frequency | Risk tier |
|---|---|---|---|---|---|
| ACT-01 | Backlog triage + refinement prep | Execution | 6 hrs/week | Weekly | M |
| ACT-02 | BRD authoring (per BRD) | Execution | 18 hrs/BRD | 2 BRDs/sprint | M |
| ACT-03 | Stakeholder interviews | Stakeholder facing | 4 hrs/interview (prep + record + follow-up) | 3/week | M |
| ACT-04 | FNOL SME validation (regulated flow) | Governance | 5 hrs/week | Weekly | H |
| ACT-05 | Weekly status digests (3 streams) | Execution | 4 hrs/week | Weekly | L |
| ACT-06 | Workshop facilitation | Stakeholder facing | 12 hrs/workshop | 2/month | M |
| ACT-07 | ADR / decision support | Decision-support | 8 hrs/ADR | 2/month | H |
| ACT-08 | Audit evidence pack | Governance | 40 hrs/quarter | Quarterly | H |
| ACT-09 | Mentoring / onboarding | Coaching | 3 hrs/week | Weekly | L |

## 3. RACI for Activities
| Activity ID | BA Lead (RACI-00) | BA-02 | BA-03 | BA-04 | BA-05 | BA-06 | BA-07 | Decision right note |
|---|---|---|---|---|---|---|---|---|
| ACT-01 | A | R | I | I | I | I | I | PO approves scope inclusions |
| ACT-02 | A | R (FNOL) | R (Settlement) | R (Broker) | I | I | I | PO signs BRD |
| ACT-03 | A | R | R | R | R | R | R | BA owns question path |
| ACT-04 | A | R | C | C | C | I | I | Compliance SME advises |
| ACT-05 | A | R | R | R | I | I | I | Delivery PM co-produces |
| ACT-06 | R+A | C | C | R (lead) | C | C | I | Facilitator owns outcome |
| ACT-07 | A | C | I | R | I | I | I | ARB decides |
| ACT-08 | R+A | I | R (primary) | I | I | I | I | Compliance signs |
| ACT-09 | R+A | C | C | R (mentor) | I | I | I (mentee) | BA Lead sets plan |

## 4. Workload View
| Person | Committed effort (hrs/wk) | Capacity (hrs/wk) | Utilization % | WIP count | Context-switch load | Critical-path exposure | Backup coverage |
|---|---|---|---|---|---|---|---|
| BA Lead (M. Kurilenko) | 44 | 36 | 122% | 7 | High | Yes — 3 CP items | BA-04 partial |
| BA-02 | 40 | 36 | 111% | 3 | Medium | Yes — FNOL BRD | None — SPOF on FNOL |
| BA-03 | 38 | 36 | 106% | 3 | Medium | Yes — audit pack (critical date) | None |
| BA-04 | 42 | 36 | 117% | 4 | High (3 streams) | Yes — 2 CP items | Partial — BA-02 |
| BA-05 | 28 | 36 | 78% | 2 | Low | No | BA-02 backup for FNOL (in training) |
| BA-06 | 30 | 36 | 83% | 2 | Low | No | None |
| BA-07 (new) | 20 | 24 (ramp-up) | 83% | 1 | Low (intentional) | No | Mentored by BA-04 |

## 5. Fragility and Single-Point-of-Failure Register
| ID | Risk | Affected activity / role | Evidence | Impact if unavailable | Mitigation |
|---|---|---|---|---|---|
| SPOF-01 | Single BA on FNOL regulated flow | ACT-02 / BA-02 | Only BA-02 trained | Blocks MVP validation | Cross-train BA-05 by 2026-06-30 |
| SPOF-02 | Single BA on audit evidence | ACT-08 / BA-03 | Only BA-03 has audit history | Quarterly audit delay | Pair BA-03 + BA-06 on Q3 audit |
| SPOF-03 | BA Lead on 3 critical-path items | ACT-04, ACT-06, ACT-07 | Workload concentration | Program-level risk | Delegate ACT-06 ownership rotation; buffer BA Lead |

## 6. Rebalancing Options
| ID | Option | Movement | Trade-off | Impact on roadmap / SLA | Recommended? |
|---|---|---|---|---|---|
| RB-01 | Consolidate 3 weekly digests into 1 | Reduce ACT-05 from 3×4 hrs/wk to 1×2 hrs/wk | Delivery PM takes co-authoring | Frees 10 hrs/wk across 3 BAs | Yes |
| RB-02 | Shift Settlement stream ownership from BA-04 to BA-05 | 8 hrs/wk + 1 WIP | BA-05 learning curve (2 weeks) | Minimal — BA-05 has capacity | Yes |
| RB-03 | Cap WIP at 2 per BA; 3 for BA Lead | Intake control | Intake SLA 5 BD → 8 BD | PO must re-plan intake | Yes |
| RB-04 | Defer Q3 reporting epic | Remove ACT-07 (reporting ADR) this cycle | 6 weeks delay on reporting scope | Reporting moves to Phase-3 | Yes (already agreed) |
| RB-05 | Add 0.5 FTE contractor to Broker stream | +20 hrs/wk | Ramp time + cost | 1 month ramp; budget +$12k/mo | Defer — revisit if RB-01–03 insufficient |

## 7. Decision and Roadmap Reconciliation
| Decision ID | Rebalancing action approved | Roadmap / SLA change announced? | Owner | Effective date |
|---|---|---|---|---|
| D-01 | RB-01 + RB-02 + RB-03 | Yes — intake SLA revised 5 BD → 8 BD; announced to PO + Program PM | BA Lead | 2026-05-01 |
| D-02 | RB-04 (reporting epic deferred to Phase-3) | Yes — roadmap updated | S. Weber | 2026-05-06 |
| D-03 | RB-05 contractor deferred | No change announced | BA Lead | Review 2026-06-15 |

## 8. Follow-Up Review and Sustainability Check
| ID | Review checkpoint | Date | Signals to watch | Data source | Owner |
|---|---|---|---|---|---|
| CP-01 | 30-day review | 2026-05-22 | Utilization %, WIP, rework rate, context-switch frequency | Jira board + 1:1s | M. Kurilenko |
| CP-02 | 60-day review | 2026-06-22 | SPOF status (cross-training progress), backup coverage | Onboarding tracker + 1:1s | M. Kurilenko |
| CP-03 | Quarterly sustainability | 2026-08-01 | Chronic overload trend; ladder progression of BA-05/BA-07 | Workload audit | M. Kurilenko → Program Manager |
````
