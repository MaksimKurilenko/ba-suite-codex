# Service Blueprint — Worked Example (reference only)

```markdown
# Service Blueprint — Product Return (E-Commerce, Web Channel)

## 1. Metadata
| Field | Value |
|---|---|
| Service | Product return — Aster Retail web channel |
| Source journey map | Customer Journey Map: Product Return, v1.2 (CJM-07, produced A5/C22, 2026-06-20) |
| Blueprint date | 2026-06-25 |
| Author | M. Kurilenko, Senior BA |
| Scope | End-to-end return scenario: customer initiates online return through to refund confirmed |
| Decision supported | Returns-process redesign initiative — identify backstage bottlenecks causing 7-day average refund delay |
| Version / status | v0.1 draft for service design review |

## 2. Blueprint Grid

| Layer | 1. Initiate Return | 2. Ship Item Back | 3. Item Inspected | 4. Refund Issued |
|---|---|---|---|---|
| **Customer Action** | Logs in, navigates to Orders, selects item, submits return request via web form | Prints prepaid label, packages item, drops off at carrier | Waits for inspection outcome notification | Receives refund confirmation email; refund appears in account |
| — Line of Interaction — | | | | |
| **Frontstage** | Returns portal UI — confirms eligibility, displays prepaid label and return instructions | Carrier confirmation page (tracking number shown) | Automated status email: "Item received — under review" | Automated refund confirmation email with amount and timeline |
| — Line of Visibility — | | | | |
| **Backstage** | Returns system validates order and eligibility rules; creates RMA record `[FAIL]` — eligibility rules not in sync with promotions engine, causing valid returns to be incorrectly rejected | Carrier scans package; carrier API posts tracking update to returns system `[WAIT]` — 24–48h carrier scan delay before system registers receipt | Warehouse team physically inspects item; logs condition in WMS; approves or disputes return `[FAIL]` — manual WMS data entry; no SLA enforced; average 3-day inspection backlog | Finance team processes refund in ERP; triggers payment gateway reversal `[FAIL]` — manual finance approval step; batched once daily at 17:00 |
| **Support Processes / Systems** | CRM (customer auth), Order Management System (OMS), Returns Management System (RMS), Promotions Engine | Carrier API integration (FedEx/UPS), RMS tracking module | Warehouse Management System (WMS), RMS (condition codes), Email notification service | ERP (finance module), Payment gateway (Stripe), Email notification service |

_Failure risks marked `[FAIL]`; customer wait states marked `[WAIT]`._

## 3. Failure Points and Waits

| ID | Journey step | Layer | Description | Customer impact | Priority |
|---|---|---|---|---|---|
| FP-01 | 1. Initiate Return | Backstage | Eligibility rules in RMS are not synchronised with the Promotions Engine; items purchased under certain promotional codes are incorrectly rejected as ineligible | Customer cannot complete a valid return online; must call support, increasing effort and frustration | High |
| FP-02 | 2. Ship Item Back | Backstage | Carrier scan data is delayed 24–48 hours before posting to RMS; customer sees no status change and may contact support assuming the return was lost | Customer uncertainty; unnecessary support contacts; perception of poor service | Medium |
| FP-03 | 3. Item Inspected | Backstage | Manual WMS data entry for inspection results; no SLA enforced on warehouse inspection team; average 3-day backlog during peak periods | Customer wait extended by 3+ days beyond stated 1-day SLA; refund delayed | High |
| FP-04 | 4. Refund Issued | Backstage | Finance refund approval is a manual step batched once daily at 17:00; returns approved after 17:00 wait until next business day | Adds up to 24 hours to refund timeline; contributes to 7-day average refund delay | High |

## 4. Improvement Opportunities

| ID | Linked failure point(s) | Recommendation | Owner | Effort | Priority |
|---|---|---|---|---|---|
| IMP-01 | FP-01 | Implement a nightly sync job between the Promotions Engine and RMS eligibility rules, and add a manual override screen for Customer Service agents to resolve edge cases without requiring code changes | IT (integrations), Returns Ops | Medium | High |
| IMP-02 | FP-02 | Subscribe to carrier webhook events (rather than polling) to reduce tracking update latency from 24–48h to under 2h; display real-time carrier tracking status in the customer portal | IT (integrations) | Medium | Medium |
| IMP-03 | FP-03 | Define and enforce a 24-hour SLA for warehouse inspection; implement WMS barcode scanning to replace manual data entry; add an automated alert to the Returns Ops manager when items breach the SLA | Warehouse Ops, IT (WMS) | High | High |
| IMP-04 | FP-04 | Replace batched daily finance approval with an automated refund-release rule: returns marked "approved" in WMS trigger immediate ERP refund processing without manual finance sign-off, with exceptions escalated by exception only | Finance, IT (ERP/gateway) | High | High |
```
