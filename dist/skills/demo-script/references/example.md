# Demo Script — Sprint 14 — Order Management Module (worked example)

## 1. Demo header
| Field | Value |
|---|---|
| Audience | Product Owner (decision), Sponsor (assurance), 2 ops end users (feedback) |
| Demo goal | Confirm acceptance of order-search and bulk-cancel; elicit ops feedback on the cancel confirmation flow |
| Date / time box | 2026-03-12, 30 minutes |
| Environment | Staging tenant `demo-orders.staging.example.com`, build 14.2.1 |
| Presenter / driver | M. Ivanova (BA, narrates) / D. Petrov (dev, drives) |
| Script version | v1.1, `docs/demos/sprint-14-demo.md` |

## 2. Opening (2 min)
- Shipped: order search with filters (ORD-112), bulk cancellation with confirmation (ORD-118), cancellation audit log (ORD-121).
- NOT in this demo: refund processing (ORD-119, deferred to Sprint 15 — payment gateway sandbox unavailable); export to CSV (ORD-124, in defect triage — encoding issue).

## 3. Demo steps
| # | User goal (narrative) | Scenario context | Preconditions / test data | Action sequence | Expected visible outcome | AC ref | Fallback path |
|---|---|---|---|---|---|---|---|
| 1 | Ops finds all pending orders for a customer | Customer called to cancel all open orders | Account `ACME-TEST-01` with 7 pending orders seeded | Orders → Search → customer "ACME", status "Pending" → Apply | Grid shows exactly 7 rows, filter chips visible | ORD-112-AC2 | Recording `demo-14-step1.mp4` |
| 2 | Ops cancels selected orders in one action | Same customer, 5 of 7 orders to cancel | Step 1 result on screen | Select 5 rows → Bulk actions → Cancel → type reason "customer request" → Confirm | Confirmation modal shows count=5; after confirm, 5 rows show status "Cancelled" | ORD-118-AC1, AC3 | Screenshots seq. `demo-14-step2/` |
| 3 | Auditor traces who cancelled and why | Compliance spot-check scenario | Steps 1–2 completed | Admin → Audit log → filter action "ORDER_CANCEL" | 5 entries with user, timestamp, reason "customer request" | ORD-121-AC1 | Pre-seeded audit entries in backup tenant |

## 4. Exclusions
| Item | Reason not demonstrated | Status |
|---|---|---|
| ORD-119 refund processing | Payment sandbox unavailable | Deferred to Sprint 15 |
| ORD-124 CSV export | UTF-8 encoding defect found in UAT | In defect triage, fix ETA Sprint 15 |

## 5. Closing & feedback capture (5 min)
| Question | Target audience role | Routing if raised |
|---|---|---|
| Does the cancel confirmation give you enough context to avoid mistakes? | Ops end users | UX change → change request → A9 |
| Is the audit detail sufficient for the quarterly compliance check? | Sponsor | Gap → new requirement candidate → A7 |
| Do you accept ORD-112 and ORD-118 as done? | Product Owner | Acceptance → RTM update; objection → defect triage |

## 6. Post-demo actions
| Action | Owner | Due |
|---|---|---|
| Route captured feedback per routing rules | M. Ivanova | 2026-03-13 |
| Update RTM with PO acceptance confirmations | M. Ivanova | 2026-03-13 |
