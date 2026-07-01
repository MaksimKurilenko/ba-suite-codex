# Transition Requirements — Worked Example (reference only)

````markdown
# Transition Requirements — Legacy CRM to New CRM Migration

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | TR-DOC-0004 |
| Version | 0.8 |
| Status | In review |
| Date issued | 2026-06-23 |
| Initiative / system | CRM Replacement Programme — SalesForce Legacy → Dynamics 365 |
| Upstream BRD / scope doc | BRD-0021 v2.0 |
| Author | M. Kurilenko, Lead BA |
| Reviewers | P. Shah (Eng Lead), T. Osei (Sales Ops), L. Brennan (Compliance) |
| Approvers | J. Alvarez (Programme Sponsor), P. Shah (Eng Lead) |
| Linked artifacts | C18 Migration/Cutover chain, Risk Register RR-0021, Training Plan TP-0021, Data Dictionary DD-2026-05 |

## 2. Transition Scope
- **As-is state:** SalesForce Classic CRM hosting 14 years of customer, contact, opportunity, and activity data for 120 sales staff across three regions. Legacy integrations with ERP (SAP) and email marketing platform (Mailchimp) are active.
- **To-be state:** Microsoft Dynamics 365 Sales, with migrated historical data, rebuilt ERP and Mailchimp integrations, and 120 sales staff trained and operating on the new platform.
- **Delta summary:**
  - Data: all customer, contact, opportunity, and activity records migrate from SalesForce to Dynamics 365; data model differences require field mapping and transformation.
  - Systems: SalesForce Classic decommissioned; Dynamics 365 becomes the system of record; two integrations rebuilt on new API contracts.
  - Processes: opportunity pipeline workflow changes; forecasting cadence moves from weekly to real-time.
  - Roles: CRM Admin role abolished; replaced by Dynamics 365 System Administrator role with expanded self-service capability.
  - Integrations: SAP integration rebuilt on Dynamics 365 connector; Mailchimp integration rebuilt on new webhook contract.
- **In-scope transition areas:** Data Migration & Conversion; Training & Enablement; Cutover Sequencing; Parallel Run / Phased Rollout; Org Change & Adoption; Legacy Decommissioning; Rollback/Contingency; Go-Live Readiness.
- **Out-of-scope / deferred transition areas:** Migration of archived pre-2015 data (deferred to Phase 2); mobile-app rollout (deferred).
- **Assumptions:**
  - Cutover window is the weekend of 2026-09-05 (Saturday 08:00–Sunday 20:00 local time).
  - SalesForce licence is maintained until 2026-10-31 to support rollback and read-only archive access.
  - All 120 users complete training before the cutover weekend.
  - SAP and Mailchimp API contracts are confirmed by 2026-07-31.

## 3. Transition Requirements
| ID | Category | Description | Trigger | Retirement condition | Owner | Dependency | Readiness criterion |
|---|---|---|---|---|---|---|---|
| TR-001 | Data Migration & Conversion | Extract all customer, contact, opportunity, and activity records from SalesForce and load into Dynamics 365 using agreed field-mapping specification (C18 ref: C18-MAP-001). Transformation rules handle date-format, currency-field, and picklist-value differences. | Migration project kick-off (2026-07-01) | All records verified in Dynamics 365 reconciliation report with zero unresolved discrepancies; SalesForce data frozen post-cutover. | P. Shah (Eng Lead) | TR-003 (data freeze before final load) | ≥ 99.9% of records loaded; 0 reconciliation errors; reconciliation report signed off by T. Osei. |
| TR-002 | Training & Enablement | Deliver role-based Dynamics 365 training to all 120 sales staff (3 regional cohorts) and 2 Dynamics 365 system administrators. Training covers opportunity management, forecasting, and ERP integration workflow. | Training materials approved by T. Osei (2026-07-15) | All 120 users have passed the post-training assessment (≥ 80% score) and go-live date has passed. | T. Osei (Sales Ops) | TR-001 (training environment seeded with migrated data sample) | 100% of users complete training; ≥ 90% pass post-training assessment; completion logged in LMS by 2026-08-29. |
| TR-003 | Cutover Sequencing | Freeze SalesForce data entry at 2026-09-05 08:00, perform final delta data load to Dynamics 365, validate reconciliation, then switch DNS and SSO routing to Dynamics 365. Parallel communications sent to all users. | Cutover window opens 2026-09-05 08:00 | Dynamics 365 confirmed as live system of record; DNS and SSO routing confirmed stable; rollback window closes 2026-09-06 18:00. | P. Shah (Eng Lead) | TR-001 (initial data load complete), TR-002 (training complete), TR-005 (parallel run closed) | Reconciliation report shows ≥ 99.9% records; all integration smoke tests pass; no Sev-1 incidents open at go/no-go gate. |
| TR-004 | Parallel Run / Phased Rollout | Run Dynamics 365 alongside SalesForce for 4 weeks (2026-08-04 to 2026-08-31) with Region 1 (30 users) as the pilot cohort. SalesForce remains the system of record during parallel run; Dynamics 365 used for familiarisation only. Pilot findings feed final configuration. | Pilot cohort training complete (2026-08-01) | Parallel run period ends 2026-08-31; pilot findings documented and configuration changes applied. | T. Osei (Sales Ops) | TR-002 (pilot cohort trained), TR-001 (pilot data loaded) | Pilot cohort reports < 5 unresolved blocking issues; configuration change log closed; pilot sign-off from T. Osei by 2026-09-02. |
| TR-005 | Org Change & Adoption | Communicate programme timeline, role changes, and support channels to all 120 sales staff and 3 regional managers. Designate and brief 6 regional change champions (2 per region) to support peer adoption. | Programme kick-off (2026-07-01) | 30-day post-go-live adoption survey shows ≥ 85% of users rating confidence ≥ 4/5; change-champion role retired. | T. Osei (Sales Ops) | None | Change-champion briefing complete by 2026-07-31; all-staff comms issued by 2026-08-15; adoption survey completed by 2026-10-07. |
| TR-006 | Legacy Decommissioning | Decommission SalesForce Classic after 30-day hypercare period (2026-10-06). Export read-only archive of all SalesForce records in CSV format for audit retention. Cancel SalesForce licence by 2026-10-31. | Go-live confirmed and hypercare period ends (2026-10-06) | SalesForce licence cancelled and archive stored in compliant document repository; decommission sign-off issued. | P. Shah (Eng Lead) | TR-003 (go-live confirmed), L. Brennan (archive retention sign-off) | Archive export complete and stored in compliant repository by 2026-10-06; licence cancellation confirmed by 2026-10-31; L. Brennan sign-off on retention format. |
| TR-007 | Rollback/Contingency | If rollback is triggered during the cutover window (2026-09-05 08:00–2026-09-06 18:00), restore SalesForce as system of record: re-route DNS and SSO to SalesForce, freeze Dynamics 365, notify all users within 1 hour, and schedule a new cutover window. | Rollback trigger conditions met (see Section 5) | Rollback window closes 2026-09-06 18:00; after that point, forward-only remediation applies. | P. Shah (Eng Lead) | TR-003 (SalesForce kept live until rollback window closes) | Rollback procedure tested in staging 2026-08-22; rollback runbook approved by J. Alvarez; rollback test completes within 2 h in staging. |
| TR-008 | Go-Live Readiness | Compile and gate the go-live readiness checklist (Section 6) at the go/no-go meeting (2026-09-04 17:00). All checklist items must be Pass before cutover proceeds. | Go/no-go meeting 2026-09-04 17:00 | Go-live confirmed by J. Alvarez; checklist archived with decision record. | J. Alvarez (Programme Sponsor) | All TR-001 through TR-007 | All GL-01 through GL-07 items are Pass at go/no-go meeting; signed decision record issued within 1 h. |

## 4. Cutover Sequence
| Step | Activity | Owner | Predecessor step | Gate / checkpoint | Estimated duration | Rollback trigger |
|---|---|---|---|---|---|---|
| CS-01 | Go/no-go meeting: review readiness checklist GL-01–GL-07 | J. Alvarez | — | All GL items Pass; written go decision issued | 1 h | Any Sev-1 open or GL item Fail → abort cutover |
| CS-02 | Freeze SalesForce data entry; notify all users; post maintenance page | T. Osei | CS-01 | SalesForce data-entry freeze confirmed in audit log | 30 min | Data entry freeze failure → abort and reschedule |
| CS-03 | Run final delta data load from SalesForce to Dynamics 365 | P. Shah | CS-02 | Delta load complete log; row counts match | 3 h | Load failure or row-count mismatch → rollback per TR-007 |
| CS-04 | Run reconciliation report; validate record counts and spot-check 200 records | P. Shah, T. Osei | CS-03 | 0 unresolved errors; T. Osei sign-off on spot-check | 2 h | Reconciliation errors > 0 → rollback per TR-007 |
| CS-05 | Run integration smoke tests (SAP connector, Mailchimp webhook) | P. Shah | CS-04 | All smoke-test cases pass; no Sev-1 or Sev-2 open | 1 h | Any smoke-test failure → rollback per TR-007 |
| CS-06 | Switch DNS and SSO routing to Dynamics 365 | P. Shah | CS-05 | DNS TTL propagated; SSO login confirmed for 5 test accounts | 30 min | SSO or DNS failure → rollback per TR-007 |
| CS-07 | Notify all users that Dynamics 365 is live; open hypercare support channel | T. Osei | CS-06 | All-user notification sent; hypercare channel active | 30 min | — |
| CS-08 | Begin hypercare monitoring (30 days); SalesForce remains in read-only mode | P. Shah, T. Osei | CS-07 | No Sev-1 incidents within first 4 h | 30 days | Sev-1 in first 24 h → assess rollback per TR-007 rollback window |

## 5. Rollback Plan
- **Rollback trigger conditions:**
  - Reconciliation errors > 0 after CS-04 and errors cannot be resolved within 2 h.
  - Any smoke-test failure after CS-05 that cannot be resolved within 1 h.
  - DNS or SSO routing failure after CS-06 that cannot be resolved within 30 min.
  - Sev-1 production incident within first 24 h of go-live that cannot be mitigated within 4 h.
- **Rollback feasibility window:** Up to 2026-09-06 18:00 (34 h after cutover window opens). After this point, the volume of Dynamics 365 data entered by users makes rollback operationally impractical; forward-only remediation applies.
- **Rollback owner:** P. Shah (Eng Lead); escalation to J. Alvarez (Programme Sponsor) for decision.
- **Rollback procedure:**
  1. P. Shah declares rollback and notifies J. Alvarez and T. Osei.
  2. Freeze Dynamics 365 data entry; post maintenance page on Dynamics 365.
  3. Re-route DNS and SSO to SalesForce; confirm SalesForce login for 5 test accounts.
  4. Notify all users that SalesForce is restored as the system of record (T. Osei, within 1 h of rollback decision).
  5. Log all Dynamics 365 activity during cutover window for post-rollback analysis.
  6. Schedule incident review and new cutover window within 5 business days.
- **Post-rollback verification:** SalesForce login confirmed; SAP and Mailchimp integrations confirmed operational; T. Osei confirms sales ops can resume normal activity within 2 h of rollback decision.
- **Communication on rollback:** J. Alvarez notifies executive sponsors within 30 min; T. Osei notifies all 120 users within 1 h; P. Shah posts incident report within 24 h.

## 6. Go-Live Readiness Checklist
| ID | Transition requirement (TR-NNN) | Readiness criterion | Evidence / measurement method | Accountable owner | Status |
|---|---|---|---|---|---|
| GL-01 | TR-001 | ≥ 99.9% of records loaded; 0 reconciliation errors | Reconciliation report signed off by T. Osei | P. Shah | Pending |
| GL-02 | TR-002 | 100% of 120 users complete training; ≥ 90% pass post-training assessment | LMS completion report; assessment score export | T. Osei | Pending |
| GL-03 | TR-003 | All integration smoke tests pass; no Sev-1 open | Smoke-test results log; incident tracker | P. Shah | Pending |
| GL-04 | TR-004 | Pilot cohort reports < 5 unresolved blocking issues; pilot sign-off issued | Pilot issue log; T. Osei sign-off email | T. Osei | Pending |
| GL-05 | TR-005 | All-staff comms issued; 6 change champions briefed | Comms distribution list; champion briefing attendance log | T. Osei | Pending |
| GL-06 | TR-007 | Rollback procedure tested in staging; runbook approved | Staging test report; J. Alvarez approval email | P. Shah | Pending |
| GL-07 | TR-008 | All GL-01–GL-06 items are Pass; decision record issued | This checklist; written go decision by J. Alvarez | J. Alvarez | Pending |

## 7. Regulated-Domain Flags (Overlay 6)
| TR-NNN | Obligation type | Retention period | Audit evidence required | Compliance owner | Notes |
|---|---|---|---|---|---|
| TR-001 | Data retention — migrated records must be auditable post-migration | 7 years (financial data per local regulation) | Reconciliation report and migration log retained | L. Brennan | C18 ref: confirm retention format with L. Brennan before archive |
| TR-006 | Data retention — SalesForce archive export | 7 years | CSV archive stored in compliant document repository | L. Brennan | Archive must be stored in ISO 27001-certified repository; access log required |
| TR-003 | Audit trail — cutover decision record | 3 years | Go/no-go meeting minutes and signed decision record | L. Brennan | Decision record must include names, roles, and timestamp |

## 8. Open Questions and Change Log
| Type | ID | Description | Owner | Due date / version introduced |
|---|---|---|---|---|
| Open question | OQ-01 | Parallel-run duration is set at 4 weeks (business decision). If Sales Ops require longer, this must be escalated to J. Alvarez as it affects cutover date and licence costs. | J. Alvarez | 2026-07-15 |
| Open question | OQ-02 | Post-2015 archived data deferred to Phase 2 — confirm Phase 2 timeline and whether interim read-only SalesForce access is required beyond 2026-10-31. | P. Shah | 2026-08-01 |
| Change | CH-01 | Added TR-008 (Go-Live Readiness) as a formal transition requirement after programme board review 2026-06-10. | M. Kurilenko | v0.8 |
| Change | CH-02 | Extended rollback feasibility window from 24 h to 34 h based on Eng Lead assessment of Dynamics 365 data-entry volumes. | M. Kurilenko | v0.7 |

## 9. Approval and Sign-off
| Approver | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| J. Alvarez | Programme Sponsor | Pending | TBC — review 2026-07-10 | Conditional on OQ-01 resolution |
| P. Shah | Eng Lead | Approved with conditions | 2026-06-23 | Conditional on SAP API contract confirmation by 2026-07-31 |
| L. Brennan | Compliance | Pending | TBC — review 2026-07-10 | Requires confirmation of archive storage format |
````
