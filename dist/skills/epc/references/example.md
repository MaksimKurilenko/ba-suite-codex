# EPC Model — Worked Example (reference only)

````markdown
# EPC Model — Purchase Requisition to PO Release

## 1. Metadata
| Field | Value |
|---|---|
| Process name | Purchase Requisition to Purchase Order Release |
| Scope | Requisition submitted → PO dispatched to vendor |
| Model variant | As-is |
| Related models | BPMN /procure/pr-to-po-v2.1.bpmn; narrative NAR-PR-03 |
| Process owner | H. Kessler (Procurement Lead) |
| Modeler | M. Kurilenko (BA) |
| Source evidence | 3 buyer shadowing sessions, SAP MM logs 2026-Q1, SOP PR-007 |
| Version | v1.0 |
| Status | Reviewed |

## 2. Events
| ID | Event label | Type | Preceded by | Follows | Business meaning |
|---|---|---|---|---|---|
| EV-01 | Requisition submitted | Start | — | FN-01 | Buyer receives new PR in queue |
| EV-02 | Requisition validated | Intermediate | FN-01 | CN-01 | PR has passed format and coding checks |
| EV-03 | Approval required | Intermediate | CN-01 | FN-02 | Amount triggers manager approval |
| EV-04 | Approval not required | Intermediate | CN-01 | FN-03 | Under threshold; straight to sourcing |
| EV-05 | Requisition approved | Intermediate | FN-02 | CN-02 | Manager signs off |
| EV-06 | Sourcing complete | Intermediate | FN-03 | CN-02 | Vendor and terms confirmed |
| EV-07 | PO dispatched | End | FN-04 | — | PO sent to vendor, PR cycle closed |

## 3. Functions
| ID | Function label | Role / org unit | System / application | Input data | Output data |
|---|---|---|---|---|---|
| FN-01 | Validate requisition | Procurement Buyer | SAP MM | PR header, line items | Validated PR |
| FN-02 | Approve requisition | Cost Center Manager | SAP Workflow | Validated PR | Approval record |
| FN-03 | Select vendor and terms | Procurement Buyer | SAP MM + catalog | Approved PR | Vendor + price |
| FN-04 | Create and dispatch PO | Procurement Buyer | SAP MM | Vendor + price | PO document |

## 4. Connectors (Logical Operators)
| ID | Type | Position | Inputs | Outputs | Semantic |
|---|---|---|---|---|---|
| CN-01 | XOR | Split | EV-02 | EV-03, EV-04 | Threshold check: exactly one path taken |
| CN-02 | AND | Join | EV-05, EV-06 | FN-04 | Both approval and sourcing must complete before PO creation |

## 5. Derived Requirements, Controls, and Consistency Notes
| ID | Source element | Type | Statement | Cross-model reference |
|---|---|---|---|---|
| DR-01 | FN-01 | Control | PR validation must verify GL code and budget availability before acceptance | BPMN NODE-02 |
| DR-02 | CN-01 | Requirement | Threshold value is 5,000 EUR per SOP PR-007; must be configurable | Narrative NAR-PR-03 §4 |
| DR-03 | FN-02 | Test | Approver cannot be the requester (SoD) | QA test TC-PR-11 |
| DR-04 | FN-04 | Consistency | EPC FN-04 maps 1:1 with BPMN service task NODE-08 | BPMN v2.1 |

## 6. Diagram
```mermaid
flowchart TD
    EV1{{EV-01 Requisition submitted}} --> FN1[FN-01 Validate requisition]
    FN1 --> EV2{{EV-02 Requisition validated}}
    EV2 --> CN1((X))
    CN1 -->|Amount >= 5k EUR| EV3{{EV-03 Approval required}}
    CN1 -->|Amount < 5k EUR| EV4{{EV-04 Approval not required}}
    EV3 --> FN2[FN-02 Approve requisition]
    EV4 --> FN3[FN-03 Select vendor and terms]
    FN2 --> EV5{{EV-05 Requisition approved}}
    EV5 --> FN3
    FN3 --> EV6{{EV-06 Sourcing complete}}
    EV6 --> CN2((V))
    EV5 --> CN2
    CN2 --> FN4[FN-04 Create and dispatch PO]
    FN4 --> EV7{{EV-07 PO dispatched}}
```

## 7. Review and Sign-off
- **Reviewers:** H. Kessler (Procurement Lead), N. Abade (Compliance)
- **Validation evidence:** Walkthrough 2026-04-15; 30 sampled PRs reconciled against modeled paths
- **Sign-off status:** Approved — 2026-04-19
- **Change control:** ARIS repository /procure/epc/pr-to-po-v1.0
````
