# Prototype Specification — Worked Example (reference only)

````markdown
# Prototype Specification — Ops Triage Console (Claims Portal)

## 1. Metadata
| Field | Value |
|---|---|
| Feature / flow | Claims Ops triage console — review queue → case view → decision |
| Learning goal | Validate triage workflow and fraud-score surfacing before locking stories S-14..S-17 |
| Fidelity | Medium (interactive wireframe) |
| Binding status | Decision-forming for layout and information structure; visual design remains exploratory |
| Prepared by | M. Kurilenko (BA) |
| Date | 2026-04-22 |
| Version | v0.3 |
| Source material | Ops interviews (L. Ortiz + 2 agents), story map, ERD |
| Confidentiality | Internal |

## 2. Screens and States
| ID | Screen | State | Purpose | Key elements | Assumption flag |
|---|---|---|---|---|---|
| SC-01 | Queue | default | List of claims awaiting triage | Filters (status, score, age), sortable table | Fixed |
| SC-02 | Queue | empty | No claims to review | Empty illustration, refresh CTA | Exploratory |
| SC-03 | Case View | default | Single claim with policy, details, docs, score | Header, tabs (Details, Documents, Events), side panel with fraud score | Fixed |
| SC-04 | Case View | score unavailable | Fraud score missing (timeout) | Inline banner _"Score pending. Triage manually."_ | Fixed |
| SC-05 | Decide | default | Capture approve/reject/pend with rationale | Outcome radio, rationale text, submit | Fixed |
| SC-06 | Decide | submit error | Submission failed | Toast with retry | Fixed |
| SC-07 | Confirmation | default | Show new claim status | Status chip, next claim CTA | Exploratory |

## 3. Scenario Coverage
| ID | Scenario | Path (screen IDs) | Coverage type |
|---|---|---|---|
| SN-01 | Approve with full data | SC-01 → SC-03 → SC-05 → SC-07 | Main |
| SN-02 | Pend pending documents | SC-01 → SC-03 → SC-05 → SC-07 | Alternative |
| SN-03 | Triage without fraud score (timeout) | SC-01 → SC-04 → SC-05 → SC-07 | Alternative |
| SN-04 | Submit error and retry | SC-05 → SC-06 → SC-05 → SC-07 | Exception |
| SN-05 | Empty queue | SC-01 → SC-02 | Exception |

## 4. Annotations (Assumptions and Binding Status)
| ID | Screen / element | Annotation | Status |
|---|---|---|---|
| AN-01 | SC-01 filters | Default filter = `triage` + score ≥ 70 | Fixed |
| AN-02 | SC-03 fraud score panel | Shows score, top 3 reasons; no raw vendor payload | Fixed |
| AN-03 | SC-04 banner copy | Exact wording pending compliance review | Undecided |
| AN-04 | SC-05 outcomes | Exactly three: approve / reject / pend | Fixed |
| AN-05 | SC-07 "next claim" CTA | Auto-advance vs manual — undecided | Exploratory |

## 5. Diagram
```mermaid
flowchart LR
    SC1["SC-01 Queue"] --> SC3["SC-03 Case View"]
    SC1 -->|no claims| SC2["SC-02 Empty queue"]
    SC3 -->|score missing| SC4["SC-04 Score unavailable"]
    SC3 --> SC5["SC-05 Decide"]
    SC4 --> SC5
    SC5 -->|submit ok| SC7["SC-07 Confirmation"]
    SC5 -->|submit error| SC6["SC-06 Submit error"]
    SC6 --> SC5
    SC7 --> SC1
```

## 6. Feedback and Decision Log
| ID | Source | Category | Observation | Decision |
|---|---|---|---|---|
| FB-01 | Ops agent A1 | Validated | Score + top reasons on SC-03 enough to decide for 80% of cases | Keep as-is |
| FB-02 | Ops agent A2 | Changed | Rationale field needs structured tags (not just free text) | Add tag field on SC-05 |
| FB-03 | Compliance (N. Abade) | Changed | SC-05 must require reason when outcome = reject | Enforce server-side |
| FB-04 | L. Ortiz | Deferred | Bulk actions on SC-01 wanted | Defer to R2 |
| FB-05 | Design Lead | Rejected | Card layout alternative for SC-01 | Keep table for density |

## 7. Requirement, Story, and AC Updates
| ID | Linked element | Change | Owner |
|---|---|---|---|
| RA-01 | SC-05 / SN-04 | AC: submit must be idempotent; duplicate submit returns same decisionId | R. Chen |
| RA-02 | SC-05 | AC: when outcome = reject, rationale tags + text required; CTA disabled otherwise | S. Weber |
| RA-03 | SC-04 | AC: when score missing, banner displays; decision still possible | S. Weber |
| RA-04 | SC-01 | AC: default filter = `triage` + score ≥ 70; user can override | S. Weber |

## 8. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | Final structured rationale tag vocabulary | L. Ortiz + N. Abade | 2026-05-02 |
| Q-02 | Auto-advance vs manual on SC-07 — A/B in pilot? | S. Weber | 2026-05-06 |

## 9. Review and Sign-off
- **Reviewers:** S. Weber (PO), L. Ortiz (Ops), N. Abade (Compliance), Design Lead, R. Chen (Eng)
- **Review deadline:** 2026-04-29
- **Sign-off status:** Draft
- **Channel for corrections:** Reply-all on triage-console review thread.
````
