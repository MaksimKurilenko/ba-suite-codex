# Value Proposition Canvas — Worked Example (reference only)

```markdown
# Value Proposition Canvas — Mid-Market Finance Teams / Clearpath Spend Analytics SaaS

## 1. Metadata
| Field | Value |
|---|---|
| Canvas date | 2026-06-26 |
| Author | S. Morrow, Senior BA |
| Customer segment | Finance managers and controllers at mid-market companies (200–1,000 employees) |
| Product / initiative | Clearpath Spend Analytics — v2.0 launch |
| Decision supported | Go-to-market strategy: target segment prioritisation and messaging brief |
| Evidence basis | 14 customer discovery interviews (May–Jun 2026); NPS survey n=87; 3 competitor win/loss reviews |
| Version / status | v1.0 approved |
| Review date | 2026-07-10 — GTM planning workshop |

## 2. Customer Profile

### 2a. Jobs-to-Be-Done
| ID | Job | Type | Importance | Evidence |
|---|---|---|---|---|
| J-01 | Consolidate spend data from multiple ERPs and cost centres into a single view | Functional | High | 11/14 interviewees named this as primary pain driver; NPS verbatim analysis |
| J-02 | Produce monthly board-ready spend reports without manual spreadsheet work | Functional | High | 9/14 interviewees; avg 12h/month reported on manual reporting |
| J-03 | Identify budget overruns before month-end close | Functional | High | 12/14 interviewees; 3 win/loss reviews confirm competitor gap here |
| J-04 | Demonstrate cost-saving outcomes to the CFO | Social | Med | 7/14 interviewees; framed as career-visibility goal |
| J-05 | Reduce dependence on IT for ad-hoc spend queries | Functional | Med | 6/14 interviewees |
| J-06 | Feel confident the data is accurate before presenting to leadership | Emotional | Med | 8/14 interviewees; linked to J-02 and J-03 |

### 2b. Pains
| ID | Pain | Severity | Evidence |
|---|---|---|---|
| P-01 | Spend data lives in 3–5 disconnected systems; reconciliation takes 2–3 days per cycle | High | 12/14 interviews; confirmed by operational audit of 2 reference customers |
| P-02 | Monthly spend reports require 10–15 hours of manual Excel work, prone to formula errors | High | NPS survey: 78% of respondents rated "manual reporting burden" as top-3 pain |
| P-03 | Budget overruns discovered at month-end close, too late to course-correct | High | 10/14 interviews; 3 win/loss reviews show this drove competitor switches |
| P-04 | Finance team cannot answer CFO's ad-hoc questions without raising an IT ticket (avg 4-day wait) | Med | 6/14 interviews |
| P-05 | Audit trail for spend approvals is incomplete or requires manual document retrieval | Med | 4/14 interviews; [ASSUMED] to be higher severity in regulated industries |
| P-06 | No confidence in data freshness — reports may reflect stale ERP exports | Med | 8/14 interviews; linked to P-01 |

### 2c. Gains
| ID | Gain | Relevance | Evidence |
|---|---|---|---|
| G-01 | Single, reconciled spend view available in real time without IT involvement | High | 13/14 interviews; ranked #1 desired outcome |
| G-02 | Board-ready reports generated in under 30 minutes | High | NPS survey: cited by 71% as "would strongly influence purchase decision" |
| G-03 | Proactive alerts when spend is trending to exceed budget — before month-end | High | 10/14 interviews; confirmed as key buying criterion in win/loss reviews |
| G-04 | Self-service ad-hoc analysis without SQL or IT dependency | Med | 7/14 interviews |
| G-05 | Audit-ready spend trail exportable for compliance reviews | Med | 4/14 interviews; [ASSUMED] higher relevance for customers in regulated sectors |
| G-06 | Visible ROI report showing cost savings attributed to Clearpath | Med | 5/14 interviews; linked to J-04 |

## 3. Value Map

### 3a. Products and Features
| ID | Product / Feature | Description |
|---|---|---|
| PR-01 | Universal ERP Connector | Pre-built connectors to SAP, NetSuite, QuickBooks, Xero; auto-reconciles spend data hourly |
| PR-02 | Automated Board Report Builder | Template library; one-click report generation from live data; exports to PDF and PowerPoint |
| PR-03 | Real-Time Budget Alerting | Configurable threshold alerts via email/Slack when spend tracks to exceed budget by >5% |
| PR-04 | Self-Service Analytics Workbench | Drag-and-drop query builder; no SQL required; results in under 10 seconds |
| PR-05 | Audit Trail Module | Immutable spend approval log; exportable to CSV/PDF for compliance reviews |

### 3b. Pain Relievers
| Pain Reliever | Addresses Pain(s) | PR Reference | Notes |
|---|---|---|---|
| Auto-reconciliation across ERP sources eliminates manual data consolidation | P-01, P-06 | PR-01 | Requires all ERPs to be connected; migration effort estimated at 2–5 days per customer |
| One-click report generation from live data removes manual Excel work | P-02 | PR-02 | Template library covers 80% of standard board report formats; custom templates billable |
| Budget trend alerts delivered mid-month, before close | P-03 | PR-03 | Alert latency is hourly (ERP sync frequency); near-real-time, not instant |
| Self-service query builder removes IT ticket dependency for ad-hoc questions | P-04 | PR-04 | Power-user feature; basic licence tier has limited query depth |
| Immutable audit log with document linkage | P-05 | PR-05 | Covers spend approval trail; does not yet cover procurement contracts (roadmap item) |

### 3c. Gain Creators
| Gain Creator | Creates Gain(s) | PR Reference | Notes |
|---|---|---|---|
| Live, reconciled spend dashboard available immediately after ERP connection | G-01 | PR-01 | Real-time view dependent on ERP sync schedule; hourly by default |
| Board report generated in under 15 minutes from live data | G-02 | PR-02 | Internal benchmark: 14-minute average in beta cohort of 12 customers |
| Mid-month budget alerts allow corrective action 2–3 weeks before close | G-03 | PR-03 | Alert sensitivity configurable per cost centre |
| Drag-and-drop analytics answers ad-hoc CFO questions without IT | G-04 | PR-04 | Available on Professional tier and above |
| Audit-ready export for compliance reviews | G-05 | PR-05 | CSV and PDF export; SOC 2 Type II certification in progress (expected Q3 2026) |

## 4. Fit Assessment

### 4a. Coverage Summary
| Dimension | Total High-Priority | Addressed | Not Addressed | Coverage |
|---|---|---|---|---|
| Pains | 3 (P-01, P-02, P-03) | 3 | 0 | 3 / 3 (100%) |
| Gains | 3 (G-01, G-02, G-03) | 3 | 0 | 3 / 3 (100%) |

### 4b. Fit Gaps — High-Priority Items Not Addressed
_None recorded for High-priority items. See below for unaddressed Med-priority items carried forward as strategic risks._

| ID | Item | Type | Why Unaddressed | Strategic Risk / Opportunity |
|---|---|---|---|---|
| G-06 | Visible ROI report showing cost savings attributed to Clearpath | Gain | No ROI attribution feature in current product | Customers in renewal conversations may struggle to justify spend; opportunity to add lightweight ROI dashboard to roadmap |

## 5. Recommendation
- **Overall fit strength:** Strong — all three High-priority pains and all three High-priority gains are addressed by existing product features. Clearpath v2.0 is well-positioned for this segment.
- **Top fit gaps to address:** G-06 (ROI attribution report) is the primary unaddressed item; while Med-priority today, 5/14 interviewees linked it to renewal and expansion conversations — recommend scoping as a v2.1 roadmap candidate.
- **[ASSUMED] items requiring validation:** P-05 and G-05 are tagged `[ASSUMED]` for regulated-industry severity — commission a targeted 4–6 interview study with finance managers in financial services and healthcare via A4 (elicitation) to confirm whether compliance pain warrants a dedicated compliance tier.
- **Suggested next actions:** Proceed with GTM messaging brief using this canvas as the segment anchor; brief product management on G-06 gap and P-05/G-05 research need; re-validate canvas at v2.1 planning cycle (target 2026-10-01).
```
