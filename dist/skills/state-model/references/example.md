# State Model — Worked Example (reference only)

````markdown
# State Model — Purchase Order

## 1. Metadata
| Field | Value |
|---|---|
| Entity modelled | Purchase Order (PO) |
| Scope / version | Full PO lifecycle from creation to closure or cancellation — v1.0 |
| Author | M. Kurilenko, Senior BA |
| Date | 2026-06-26 |
| Requirements / use cases supported | UC-12 Create PO, UC-13 Approve PO, UC-14 Fulfil PO, FR-041–FR-055 (Procurement module FRS v2.3) |
| Review date | 2026-07-04 — Procurement BA review |

## 2. States
| ST-ID | State Name | Meaning | Start? | Terminal? |
|---|---|---|---|---|
| ST-01 | Draft | PO has been initiated by the requestor but not yet submitted for approval. Content may be incomplete. | Yes | — |
| ST-02 | Submitted | PO has been submitted for approval. No further edits permitted by the requestor. | — | — |
| ST-03 | Approved | PO has been approved by an authorised approver. Ready for fulfilment. | — | — |
| ST-04 | Rejected | PO was reviewed and rejected by the approver. Requestor may revise and resubmit. | — | — |
| ST-05 | Fulfilled | All line items on the PO have been received and goods/services confirmed. | — | — |
| ST-06 | Closed | PO has been financially closed (invoice matched and payment processed). No further actions permitted. | — | Yes |
| ST-07 | Cancelled | PO was cancelled before fulfilment. No further actions permitted. | — | Yes |

_ST-01 (Draft) is the single start state. ST-06 (Closed) and ST-07 (Cancelled) are terminal states._

## 3. Transitions
| # | From | Event | Guard Condition | To |
|---|---|---|---|---|
| T-01 | ST-01: Draft | Requestor submits PO | PO has at least one line item; total value is within requestor's delegation limit, OR requestor acknowledges that approval is required | ST-02: Submitted |
| T-02 | ST-02: Submitted | Approver approves PO | Approver holds an active delegation authority that covers the PO value; no conflict-of-interest flag is raised | ST-03: Approved |
| T-03 | ST-02: Submitted | Approver rejects PO | Approver provides a mandatory rejection reason | ST-04: Rejected |
| T-04 | ST-04: Rejected | Requestor revises and resubmits | PO content has been modified since the rejection (system must detect a change) | ST-02: Submitted |
| T-05 | ST-03: Approved | All line items received and confirmed | Goods receipt recorded for all line items by the warehouse; quantity received ≥ quantity ordered | ST-05: Fulfilled |
| T-06 | ST-05: Fulfilled | Finance closes PO | Invoice matched to PO and payment instruction issued; no disputed items remain open | ST-06: Closed |
| T-07 | ST-01: Draft | Requestor cancels PO | PO has not yet been submitted | ST-07: Cancelled |
| T-08 | ST-02: Submitted | Requestor or approver cancels PO | Cancellation is approved by the same authority level as the approval delegation | ST-07: Cancelled |
| T-09 | ST-03: Approved | Requestor or procurement team cancels PO | Cancellation request is approved by a manager or above; no goods have been received | ST-07: Cancelled |
| T-10 | ST-04: Rejected | Requestor cancels PO | PO has not been resubmitted | ST-07: Cancelled |

_All guard conditions are sourced from Procurement Policy v4.1 (2026-05-01) and confirmed by L. Ortiz (Procurement Manager) on 2026-06-24. No `[NEEDS INPUT]` items remain._

## 4. Illegal / Blocked Transitions
| From | To | Rule that prohibits it |
|---|---|---|
| ST-03: Approved | ST-02: Submitted | Once approved, a PO cannot revert to Submitted — a new PO version must be raised (Procurement Policy §3.2) |
| ST-05: Fulfilled | ST-03: Approved | Goods receipt cannot be undone by reverting to Approved; a credit note or return PO must be raised instead (Finance Policy §7.1) |
| ST-06: Closed | Any | Closed is a terminal state; no transitions out are permitted by policy or system design |
| ST-07: Cancelled | Any | Cancelled is a terminal state; no transitions out are permitted — a new PO must be raised if needed |

## 5. Assumptions & Unknowns
| Ref | Item | Impact if wrong | Owner to confirm |
|---|---|---|---|
| T-05 | Partial fulfilment (receiving some but not all line items) is not a separate state — the PO remains in Approved until all items are received. | If partial fulfilment needs its own state (e.g., Partially Fulfilled), two new transitions must be added and the fulfilment AC will need revision. | L. Ortiz (Procurement Manager) — confirmed in scope for v2; not modelled in v1.0 |
| T-08 / T-09 | Cancellation of a Submitted or Approved PO requires managerial authorisation — exact delegation level is assumed to match the original approval authority. | If cancellation requires a higher authority level, T-08 and T-09 guard conditions must be updated. | L. Ortiz (Procurement Manager) — to confirm before FR-053 is finalised |

## 6. Handoff to A7 — Requirements & Acceptance Criteria
- **Functional requirements to raise:**
  - System must enforce guard conditions on all transitions — unauthorised transitions must be blocked with an informative error message (covers T-01 through T-10).
  - System must record a rejection reason (mandatory field) when T-03 fires.
  - System must detect whether PO content has changed before permitting T-04 (resubmission after rejection).
  - System must enforce terminal-state lock: no actions available on ST-06 or ST-07 records except read.
- **Acceptance criteria hints:**
  - Given a PO in Draft (ST-01), when the requestor submits it with at least one line item, then the PO transitions to Submitted (ST-02) and is locked for editing by the requestor.
  - Given a PO in Submitted (ST-02), when an approver with valid delegation approves it, then the PO transitions to Approved (ST-03) and a confirmation notification is sent to the requestor.
  - Given a PO in Approved (ST-03), when an attempt is made to transition directly back to Submitted, then the system rejects the action with message "Approved POs cannot revert to Submitted — raise a new PO version."
  - Given a PO in Fulfilled (ST-05), when Finance matches the invoice and issues the payment instruction with no disputed items, then the PO transitions to Closed (ST-06) and becomes read-only.
- **Open items before AC authoring:**
  - Confirm partial-fulfilment handling with L. Ortiz before drafting ACs for T-05 (see Assumptions row T-05).
  - Confirm cancellation delegation level for T-08/T-09 before finalising FR-053.
````
