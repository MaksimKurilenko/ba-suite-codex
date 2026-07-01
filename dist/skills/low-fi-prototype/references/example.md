# Low-Fi Prototype — Worked Example (reference only)

````markdown
# Low-Fi Prototype — Policyholder FNOL Submission

## 1. Metadata
| Field | Value |
|---|---|
| Flow / feature | Claims Portal — FNOL submission (policyholder) |
| Validation target | Validate flow, required fields, and document upload expectations before locking AC |
| Fidelity | Low (wireframe) |
| Binding status | Advisory; ACs become binding after working-group sign-off |
| Prepared by | M. Kurilenko (BA) |
| Date | 2026-04-22 |
| Version | v0.2 |
| Source material | Story map S-03/S-05/S-06/S-08, ops interview, prior FNOL form |
| Confidentiality | Internal |

## 2. Screens
| ID | Screen | Purpose | Core elements | Assumptions / open items |
|---|---|---|---|---|
| SC-01 | Start Claim | Begin a new claim | Policy picker, start CTA | Assume SSO already done |
| SC-02 | Loss Details | Capture loss information | Date, location, description, loss type | Loss type taxonomy: fixed (5 options) |
| SC-03 | Documents | Upload evidence | File uploader, list of uploaded, add-more | Doc types suggested but not enforced at MVP |
| SC-04 | Review | Confirm before submit | Summary panel, edit links, submit CTA | Copy placeholder |
| SC-05 | Confirmation | Show claimId and next steps | ClaimId, expected contact timing | Timing copy pending ops policy |
| SC-06 | Status | Track claim | Status chip, event timeline | Status vocab same as ERD |

## 3. Flow and Transitions
| ID | From | To | Trigger | Notes |
|---|---|---|---|---|
| FL-01 | SC-01 | SC-02 | Policy selected + Start | Inline policy lookup |
| FL-02 | SC-02 | SC-03 | Continue | Validate required fields |
| FL-03 | SC-03 | SC-04 | Continue | Documents optional at MVP |
| FL-04 | SC-04 | SC-05 | Submit | Server returns claimId |
| FL-05 | SC-05 | SC-06 | Auto-redirect or link | Status shows `new` then `triage` |

## 4. Exception and Edge Screens
| ID | Parent screen | Condition | Expected feedback |
|---|---|---|---|
| X-01 | SC-01 | No active policy | Message _"No active policy on this account. Please contact support."_ |
| X-02 | SC-02 | Missing required field | Inline error on field; _Continue_ disabled |
| X-03 | SC-03 | Upload > 20MB | Inline message _"File too large (max 20MB)."_ |
| X-04 | SC-04 | Submit network failure | Toast _"Could not submit. Your draft is saved."_ with retry |
| X-05 | SC-04 | Duplicate submit (idempotency) | Navigate to existing claim's SC-05 |

## 5. Diagram
```mermaid
flowchart LR
    SC1["SC-01 Start Claim"] --> SC2["SC-02 Loss Details"]
    SC2 -->|Continue| SC3["SC-03 Documents"]
    SC2 -->|validation fail| X2["X-02 Inline errors"]
    SC3 -->|Continue| SC4["SC-04 Review"]
    SC4 -->|Submit| SC5["SC-05 Confirmation"]
    SC4 -->|network fail| X4["X-04 Retry toast"]
    SC4 -->|duplicate| X5["X-05 Existing claim"]
    SC5 --> SC6["SC-06 Status"]
    SC1 -->|no policy| X1["X-01 No active policy"]
    SC3 -->|file too large| X3["X-03 Size error"]
```

## 6. Feedback and Decisions
| ID | Source | Category | Observation | Implication | Decision |
|---|---|---|---|---|---|
| FB-01 | Policyholder test P1 | Usability | Users skipped `Documents` step assuming required | Make doc step optionality explicit | Binding |
| FB-02 | Ops SME | Requirement | Loss type list missing "vandalism" | Add to taxonomy | Binding |
| FB-03 | Policyholder test P3 | Scope | Asked for save-and-continue later | Defer to R2 | Advisory |
| FB-04 | Design lead | Usability | Review step feels long on mobile | Collapse sections by default | Advisory |
| FB-05 | Compliance | Requirement | Need explicit consent checkbox for data processing | Add to SC-04 | Binding |

## 7. Requirement and AC Updates
| ID | Linked screen / flow | Change to requirement or AC | Owner |
|---|---|---|---|
| RA-01 | SC-03 | AC: copy clarifies upload is optional at submit, required before approval | S. Weber |
| RA-02 | SC-02 | AC: `loss_type` enum includes `vandalism` | S. Weber |
| RA-03 | SC-04 | AC: consent checkbox required before submit; disables CTA if unchecked | N. Abade |
| RA-04 | FL-04 | AC: submit must be idempotent by client request-id (see X-05) | R. Chen |

## 8. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | Final copy for SC-05 expected contact timing | L. Ortiz | 2026-04-29 |
| Q-02 | Accessibility review on low-fi wireframes before hi-fi | Design Lead | 2026-05-02 |

## 9. Review and Sign-off
- **Reviewers:** S. Weber (PO), L. Ortiz (Ops), Design Lead, N. Abade (Compliance), 3 test participants
- **Review deadline:** 2026-04-26
- **Sign-off status:** Draft
- **Channel for corrections:** Reply-all on prototype review thread.
````
