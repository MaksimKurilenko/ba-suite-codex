# RACI Matrix — Worked Example (reference only)

````markdown
# RACI Matrix — Claims Portal Phase-2 Core Deliverables & Decisions

## 1. Metadata
| Field | Value |
|---|---|
| Scope | BRDs, key decisions, and release deliverables for Claims Portal Phase-2 |
| Version | 1.0.0 |
| Effective date | 2026-05-01 |
| Next review | 2026-08-01 |
| Owner | M. Kurilenko (Lead BA) |
| Governance alignment | Claims Portal Steering Committee + ARB |
| Convention | R = Responsible; A = Accountable (single); C = Consulted; I = Informed |

## 2. Role Legend
| ID | Role label | Who this role is in practice | Named individual(s) | Backup |
|---|---|---|---|---|
| ROLE-01 | Business Analyst | Lead BA for Claims Portal | M. Kurilenko | BA-05 (cross-trained) |
| ROLE-02 | Product Owner | Claims Portal PO | S. Weber | None — single SPOF |
| ROLE-03 | Engineering Lead | Delivery + architecture | R. Chen | N. Silva (Senior Eng) |
| ROLE-04 | Compliance Officer | Compliance sign-off | N. Abade | Compliance Deputy |
| ROLE-05 | Sponsor | SVP Claims | H. Santos | Deputy SVP |
| ROLE-06 | Security Architect | Security sign-off | T. Novak | CISO office |
| ROLE-07 | Ops Lead | Claims Ops | L. Ortiz | Shift Manager |

## 3. RACI Matrix
| Item ID | Activity / deliverable / decision | ROLE-01 | ROLE-02 | ROLE-03 | ROLE-04 | ROLE-05 | ROLE-06 | ROLE-07 |
|---|---|---|---|---|---|---|---|---|
| IT-01 | BRD authoring | R | A | C | C | I | I | C |
| IT-02 | Scope change decision | C | A | C | C | C | I | C |
| IT-03 | SSO approach decision (ARB) | C | C | R | I | A | C | I |
| IT-04 | Retention policy decision | C | C | I | R | A | I | I |
| IT-05 | Acceptance criteria sign-off | R | A | C | C | I | I | C |
| IT-06 | Release go/no-go | I | C | C | C | A | C | C |
| IT-07 | Data model changes | C | I | R | I | I | C | I |
| IT-08 | Ops readiness sign-off | C | C | I | I | I | I | A |
| IT-09 | Security architecture sign-off | I | I | C | I | I | A | I |
| IT-10 | Stakeholder communication plan | R | A | I | I | C | I | I |

## 4. Accountability Integrity Check
| Item ID | Issue type | Detail | Resolution |
|---|---|---|---|
| IC-01 | No backup for ROLE-02 | PO has no backup → SPOF on all 6 `A` assignments | Identify Deputy PO by 2026-05-20 |
| IC-02 | C overpopulation on IT-02 | 5 C roles → slow decisions | Drop ROLE-07 C; move to I; consult only on operational items |
| IC-03 | Orphan risk on IT-07 | No `A` assigned | Assign ROLE-03 as A; add row update |
| IC-04 | ROLE-04 on critical path for 2 A items (IT-04 + annual audit) | Concentration | Compliance Deputy cross-trained by 2026-06-30 |

## 5. Consultation and Approval SLAs
| Item ID | Role | Response type | SLA | Escalation if missed |
|---|---|---|---|---|
| IT-01 | ROLE-03 | Consult | 3 business days | R. Chen → Program Manager |
| IT-02 | ROLE-04 | Consult | 3 business days | N. Abade → CCO |
| IT-03 | ROLE-05 | Accountable (sign-off) | 5 business days after ARB | Sponsor escalation to CTO |
| IT-04 | ROLE-05 | Accountable | 5 business days | Steering Committee |
| IT-06 | ROLE-05 | Accountable | Per release calendar | CTO + SVP Claims |
| IT-09 | ROLE-06 | Accountable | 10 business days | CISO office |

## 6. Governance Mapping and Fast-Path Rules
| Area | Governance body | Required representation | Fast-path condition | Fast-path approver |
|---|---|---|---|---|
| Architecture decisions | Architecture Review Board | ROLE-03 + ROLE-06 | Reversible + no security surface change | ROLE-03 with ARB notify |
| Scope changes (<= 5 days) | Claims Steering | ROLE-02 + ROLE-05 | Within budget + no regulatory touch | ROLE-02 with Steering notify |
| Compliance policy | CCO office | ROLE-04 + Legal | N/A — no fast-path | N/A |
| UI copy (non-regulated) | BA + Design | ROLE-01 + Designer | N/A — delegated authority | ROLE-01 |

## 7. Overlap, Gap, and Overload Findings
| ID | Finding | Affected items | Evidence | Mitigation |
|---|---|---|---|---|
| F-01 | ROLE-02 accountable on 6 items — potential bottleneck | IT-01, IT-02, IT-05, IT-06 (co-A), IT-10 | Count from matrix | Introduce Deputy PO by 2026-05-20 |
| F-02 | ROLE-05 approval on 3 items with 5-day SLA each | IT-03, IT-04, IT-06 | Count | Pre-read + batched decision packs for Steering |
| F-03 | ROLE-07 included as C on 5 items → review whether all needed | IT-01, IT-02, IT-05, IT-06, IT-08 | Count | Review at 2026-06-01; demote where marginal |

## 8. Adoption and Embedding
| Instrument | Change required | Owner | Effective date |
|---|---|---|---|
| Backlog intake form | Add required `Accountable role` field per item | S. Weber | 2026-05-01 |
| BRD template | Add RACI reference section; link to this matrix | M. Kurilenko | 2026-05-01 |
| Decision log template | Add `Decision authority (A role)` field | M. Kurilenko | 2026-05-01 |
| Onboarding doc | Add RACI + fast-path rules walkthrough | M. Kurilenko | 2026-05-08 |
````
