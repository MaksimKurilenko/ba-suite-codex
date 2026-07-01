# Strategy Map — Worked Example (reference only)

````markdown
# Strategy Map — Digital Claims Transformation FY26-FY27

## 1. Metadata
| Field | Value |
|---|---|
| Strategy / initiative | Digital Claims Transformation |
| Horizon | FY26-FY27 |
| Audience | Executive steering committee |
| Prepared by | M. Kurilenko (BA) |
| Date | 2026-04-22 |
| Version | v1.0 |
| Source material | Strategy charter v2, FY26 OKRs, Claims Ops maturity audit |
| Confidentiality | Internal |

## 2. Objectives by Perspective
| ID | Perspective | Objective | Measure / proxy | Target | Owner |
|---|---|---|---|---|---|
| F-01 | Financial | Reduce claims operating cost per claim | Cost per closed claim | -18% vs FY25 | CFO |
| F-02 | Financial | Reduce leakage (over-indemnification) | Leakage rate | -4 pp | Claims CFO |
| C-01 | Customer | Improve claim experience | NPS (claim moment of truth) | +15 pts | L. Ortiz |
| C-02 | Customer | Reduce time to first decision | Median time-to-decision | < 48 hrs | L. Ortiz |
| P-01 | Internal Process | Digitize FNOL end-to-end | % of FNOL submitted digitally | ≥ 70% | S. Weber |
| P-02 | Internal Process | Automate triage via fraud scoring | % auto-triaged | ≥ 50% | S. Weber |
| P-03 | Internal Process | Straight-through payment for low-risk | % STP | ≥ 30% | R. Chen |
| L-01 | Learning & Growth | Up-skill ops for digital triage | Trained ops count | 100% of triage ops | L. Ortiz |
| L-02 | Learning & Growth | Data platform readiness for analytics | Data quality index | ≥ 0.9 | Data Steward |

## 3. Causal Links
| ID | From | To | Evidence strength | Rationale |
|---|---|---|---|---|
| K-01 | L-01 | P-02 | Evidenced | Trained ops can operate risk-based triage |
| K-02 | L-02 | P-02 | Hypothesis | Clean data required for reliable fraud scoring |
| K-03 | P-01 | C-02 | Evidenced | Digital channel reduces intake delays |
| K-04 | P-02 | C-02 | Evidenced | Auto-triage cuts queue time |
| K-05 | P-02 | F-02 | Hypothesis | Better triage reduces leakage via earlier review |
| K-06 | P-03 | F-01 | Evidenced | STP reduces per-claim labor |
| K-07 | C-02 | C-01 | Evidenced | Faster decisions drive NPS gain |
| K-08 | C-01 | F-01 | Thin-ice | NPS-to-retention-to-cost link not yet quantified for this book |
| K-09 | P-03 | C-02 | Evidenced | STP removes a handoff step |

## 4. Initiative Attachment
| ID | Initiative | Drives objective(s) | Status | Owner |
|---|---|---|---|---|
| IN-01 | Claims Portal MVP | P-01, C-02 | Active | S. Weber |
| IN-02 | Fraud vendor integration | P-02, F-02 | Active | R. Chen |
| IN-03 | Payments STP pilot | P-03, F-01 | Planned | R. Chen |
| IN-04 | Ops digital triage up-skilling | L-01 | Active | L. Ortiz |
| IN-05 | Data quality uplift program | L-02 | Planned | Data Steward |

## 5. Diagram
```mermaid
flowchart TB
    subgraph FIN["Financial"]
        F1["F-01 Reduce cost/claim (-18%)"]
        F2["F-02 Reduce leakage (-4pp)"]
    end
    subgraph CUS["Customer"]
        C1["C-01 Improve NPS (+15)"]
        C2["C-02 Time-to-decision < 48h"]
    end
    subgraph PRO["Internal Process"]
        P1["P-01 Digital FNOL ≥70%"]
        P2["P-02 Auto-triage ≥50%"]
        P3["P-03 STP ≥30%"]
    end
    subgraph LNG["Learning & Growth"]
        L1["L-01 Ops trained 100%"]
        L2["L-02 Data quality ≥0.9"]
    end

    L1 --> P2
    L2 --> P2
    P1 --> C2
    P2 --> C2
    P2 --> F2
    P3 --> F1
    P3 --> C2
    C2 --> C1
    C1 --> F1
```

## 6. Sequencing and Dependencies
| ID | Prerequisite | Enables | Rationale |
|---|---|---|---|
| SQ-01 | L-02 | P-02 | Auto-triage unreliable without data quality uplift |
| SQ-02 | L-01 | P-02 | Ops readiness needed before auto-triage rollout |
| SQ-03 | IN-01 | IN-03 | Claims Portal must exist before STP pilot |
| SQ-04 | IN-02 | P-02 | Fraud integration precedes auto-triage KPI |

## 7. Thin-Ice Links and Validation Plan
| ID | Link (K-ID) | Risk | Validation experiment | Owner | Due date |
|---|---|---|---|---|---|
| V-01 | K-08 | NPS→retention→cost not quantified for this book | Cohort analysis on NPS vs retention over 12 months | CFO Analytics | 2026-09-30 |
| V-02 | K-05 | Auto-triage may not reduce leakage if it accepts borderline claims | Controlled A/B on triage threshold | L. Ortiz | 2026-07-31 |
| V-03 | K-02 | Data quality may not be sufficient gate for scoring | Data-quality spike + scoring re-calibration | Data Steward | 2026-06-30 |

## 8. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | Confirm FY25 baseline for cost-per-claim | CFO Analytics | 2026-05-06 |
| Q-02 | Agree NPS survey instrument and cadence | L. Ortiz | 2026-05-02 |

## 9. Review and Sign-off
- **Reviewers:** Exec steering committee, CFO, Claims Ops Director, Eng Director
- **Review deadline:** 2026-05-13
- **Sign-off status:** Draft — for steering review
- **Channel for corrections:** Strategy office mailbox.
````
