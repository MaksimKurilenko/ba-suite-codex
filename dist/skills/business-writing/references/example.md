# Business Writing Package — Worked Example (reference only)

````markdown
# Business Writing Package — Decision Memo: Defer Fraud Engine Commit by Two Weeks

## 1. Document Metadata
| Field | Value |
|---|---|
| Document title | Decision Memo — Fraud Engine Build vs Buy: Request to Defer Commit to 2026-05-15 |
| Document type | Decision memo |
| Author (BA) | M. Kurilenko |
| Version | v1.0, 2026-04-22 |
| Intended reader (primary) | CFO (Decide), CTO (Decide), Chief Compliance Officer (Decide) |
| Secondary readers | Head of Fraud, Procurement Lead, Board Risk Committee (Inform) |
| Required response | Approve |
| Response deadline | 2026-04-24, 17:00 CET |
| Confidentiality | Restricted |

## 2. BLUF & Ask (Bottom Line Up Front)
- **Decision / outcome requested:** "Exec Risk Committee to approve a 2-week deferral of the fraud-engine build/buy commit to 2026-05-15, funded from contingency (~€80K), by 2026-04-24."
- **Why it matters now:** Three load-bearing unknowns (data sufficiency, vendor explainability commitment, regulator acceptance) cannot be closed before the current 2026-05-01 commit date; committing now locks a 3-year choice on weak evidence.
- **Top-line recommendation:** Defer 2 weeks, authorize three validation workstreams immediately, decide 2026-05-15 — still beats the 2026-08-31 contract cliff.

## 3. Purpose, Scope & Boundaries
| Field | Value |
|---|---|
| Purpose | Request and justify a 2-week deferral of the build/buy commit and approve interim validation workstreams. |
| In scope | Build vs buy decision; interim validation workstreams; funding for 2-week defer. |
| Out of scope | Detailed model architecture; vendor selection beyond Vendor Y; fraud rule tuning. |
| Not addressed here (routed elsewhere) | Vendor Y contract renegotiation (Procurement memo PM-044); regulator explainability technical spec (CCO memo CM-012). |

## 4. Context & Evidence
| EV ID | Claim / statement | Evidence source | Authority | Confidence | Where used |
|---|---|---|---|---|---|
| EV-01 | Vendor Y contract ends 2026-08-31 | Vendor Y MSA §12 | Primary | H | §2, §5 |
| EV-02 | Regulator requires per-transaction explainability by 2027-01 | Regulator letter 2025-12-18 | Primary | H | §2, §5 |
| EV-03 | Data sufficiency for in-house training unresolved | Fact vs Assumption map A-01 | Primary | H | §4, §6 |
| EV-04 | Vendor Y explainability roadmap unwritten | Procurement email thread | Primary | M | §4, §6 |
| EV-05 | Regulator acceptance of vendor attestation unknown | Fact vs Assumption map A-06 / C-03 | Primary | H | §4, §6 |
| EV-06 | Reversal cost €1.8M / 6-9 months if wrong choice | Eng capacity plan + Finance memo | Primary | M | §2, §5 |
| EV-07 | Defer cost ~€80K contingency | CFO contingency model | Primary | M | §2, §5 |
| EV-08 | Validation workstreams fit 2-week window | Action plan from Fact vs Assumption map | Primary | M | §5 |

## 5. Options & Analysis
| OPT ID | Option | Pros | Cons | Effort / cost | Risk | Reversibility | Recommended? |
|---|---|---|---|---|---|---|---|
| OPT-01 | Commit now (build or buy) on current evidence | Decision speed | High chance of wrong 3-year commit | €0 incremental | H | L | N |
| OPT-02 | Defer 2 weeks; run 3 validations; commit 2026-05-15 | Closes load-bearing unknowns; still beats contract cliff | €80K contingency; perceived slip | €80K | M | M | Y |
| OPT-03 | Extend Vendor Y 12 months | Maximum time | Contract does not support 12-month extension; vendor relationship risk | Unknown | M | L | N |

## 6. Assumptions, Risks & Open Questions
| ID | Item | Type | Owner | Invalidating evidence / trigger | Impact if wrong | Due date |
|---|---|---|---|---|---|---|
| A-01 | DS team can complete feasibility study in ≤3 weeks | assumption | Head of DS | Study slips past 2026-05-13 | H — invalidates defer plan | 2026-05-13 |
| A-02 | Vendor Y will respond to written explainability commitment request | assumption | Procurement | Vendor silence past 2026-04-30 | M | 2026-04-30 |
| A-03 | Regulator will respond to formal inquiry within 3 weeks | assumption | CCO | Regulator silence past 2026-05-13 | H | 2026-05-13 |
| R-01 | Vendor Y uses defer as leverage in renewal price | risk | Procurement | Vendor pricing signal | M | ongoing |
| R-02 | Eng capacity drift if build is chosen late | risk | Eng Lead | Eng capacity plan v4 | M | 2026-05-15 |
| Q-01 | Do we need board ratification for defer or is CFO+CTO+CCO sufficient? | open-question | Corp Sec | Governance confirmation | L | 2026-04-23 |

## 7. Approval Path & Sign-off
| STEP ID | Approver | Authority | Ask | Deadline | Status |
|---|---|---|---|---|---|
| AP-01 | CFO | Decide | Approve defer + €80K contingency | 2026-04-24, 17:00 CET | Pending |
| AP-02 | CTO | Decide | Approve defer + validation workstreams | 2026-04-24, 17:00 CET | Pending |
| AP-03 | CCO | Decide | Approve regulator-inquiry workstream | 2026-04-24, 17:00 CET | Pending |
| AP-04 | Head of Fraud | Advise | Comment by | 2026-04-23, 17:00 CET | Pending |
| AP-05 | Board Risk Committee | Inform | Acknowledge | 2026-04-25 | Pending |

**Escalation path if any approver misses deadline:** Corp Sec flags to CEO office by 2026-04-25 09:00 CET; default action on silence is reversion to 2026-05-01 commit — which the author explicitly does not recommend.

## 8. Distribution & Follow-up
| ACT ID | Action after sign-off | Owner | Due date | Destination artifact |
|---|---|---|---|---|
| ACT-01 | Open RAID entries for A-01..A-03, R-01..R-02 | M. Kurilenko | 2026-04-25 | RAID register |
| ACT-02 | Launch 3 validation workstreams | Head of DS, Procurement, CCO | 2026-04-25 | Workstream plans WS-31..WS-33 |
| ACT-03 | Update decision pack DEC-19 with approved memo | M. Kurilenko | 2026-04-25 | Decision pack |
| ACT-04 | Schedule reconvene session for 2026-05-15 | Corp Sec | 2026-04-25 | Exec calendar |

- **Recipients:** Exec Risk Committee, Head of Fraud, Procurement Lead, Board Risk Committee (Inform), CEO office (FYI)
- **Comment / correction channel:** Reply-all to the decision memo email thread; redlines accepted in document review tool until 2026-04-23 17:00 CET.
- **Storage & version control:** corp-drive://decisions/2026/dec-19-fraud-engine/
- **Archive / retention policy:** Corp Records Policy §2 — decision memos retained 10 years.
````
