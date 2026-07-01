# DPIA — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

```markdown
# DPIA — <System / Feature Name>

## 1. Metadata
| Field | Value |
|---|---|
| Assessment date | <YYYY-MM-DD> |
| Author / assessor | <name, role> |
| System / feature assessed | <name and brief description of processing activity> |
| Applicable regime(s) | <GDPR / CCPA / LGPD / other — jurisdiction required> |
| DPO / legal reviewer | <name or TBC> |
| Version / status | <v0.1 draft / v1.0 approved> |
| Review date | <YYYY-MM-DD or TBC — <forum/date>> |

## 2. Data Inventory and Flows
| Data category | Source | Storage location | Recipients / processors | Retention period |
|---|---|---|---|---|
| <e.g., Full name, email> | <e.g., User registration form> | <e.g., CRM database, EU region> | <e.g., Email platform (Processor A), internal marketing team> | <e.g., 3 years post account closure> |

_Cross-border transfers: identify each transfer, the destination country, and the transfer mechanism (SCCs / adequacy decision / BCRs / derogation / `[NEEDS INPUT]`). If none, write "None."_

## 3. Lawful Basis and Necessity
| Processing activity | Personal data involved | Lawful basis | Necessity rationale | Flag |
|---|---|---|---|---|
| <e.g., Account creation> | <e.g., Name, email, password hash> | <Consent / Contract / Legal obligation / Vital interests / Public task / Legitimate interests / [NEEDS INPUT]> | <Why is this processing necessary for the stated purpose? Could less data achieve the same goal?> | <blank / ⚑ Needs DPO/legal review> |

## 4. Risks to Data Subjects
| DPR ID | Risk description | Likelihood | Severity | Mitigation(s) | Residual risk |
|---|---|---|---|---|---|
| DPR-01 | <e.g., Unauthorised access to personal data via insecure API endpoint> | <High / Med / Low> | <High / Med / Low> | <e.g., Enforce OAuth 2.0 bearer tokens; rate-limit API; encrypt data in transit (TLS 1.2+)> | <High / Med / Low> |

_Any row with Residual risk = `High` must also appear in Section 5._

## 5. Items Requiring Legal / DPO Sign-Off
| Item | Type | Description | Assigned to | Target date |
|---|---|---|---|---|
| <DPR-ID or topic> | <Lawful basis / Special-category data / Cross-border transfer / High residual risk / Children's data / [NEEDS INPUT]> | <What needs to be confirmed or decided> | <name or role> | <YYYY-MM-DD or TBC> |

_If no items: None recorded._

## 6. Audit-Evidence Tags
| Evidence item | Source artifact / reference | A14 tag |
|---|---|---|
| <e.g., Confirmed lawful basis — contract> | <e.g., Terms of Service v2.1, Section 4> | <e.g., A14-EVD-001> |

_If no tagged items: None recorded._
```
