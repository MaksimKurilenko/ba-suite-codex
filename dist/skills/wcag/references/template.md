# WCAG Accessibility Requirements — Output Template (customize per project)

Every WCAG specification must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# WCAG Accessibility Requirements — <Product / Release>

## 1. Metadata
| Field | Value |
|---|---|
| Product / release | <name and version> |
| Target conformance level | <A / AA / AAA> |
| WCAG version | <2.1 / 2.2> |
| Legal or contractual basis | <EAA / ADA / Section 508 / contractual / voluntary> |
| Supported platforms | <web / iOS / Android / desktop> |
| Supported assistive tech | <NVDA + FF, JAWS + Chrome, VoiceOver iOS, TalkBack, Dragon, ZoomText, …> |
| Accessibility owner | <name, role> |
| Review cadence | <quarterly / per release> |

## 2. Scope and Critical Journeys
| ID | Journey / surface | In scope | Priority | Rationale |
|---|---|---|---|---|
| JRN-01 | <e.g., Sign-up> | Yes / No | <P1 / P2 / P3> | <why it matters> |

## 3. Criterion Conformance Matrix
| ID | WCAG criterion | Level | Components affected | Conformance status | Evidence source |
|---|---|---|---|---|---|
| CRIT-01 | 1.4.3 Contrast (Minimum) | AA | <components> | <conformant / partial / non-conformant / N/A> | <automated scan + manual> |

## 4. High-Risk Patterns
| ID | Pattern | Surface | Risk | Required behavior | Verification method |
|---|---|---|---|---|---|
| RISK-01 | Modal dialog | <page/component> | Focus trap + ARIA | <expected interaction> | Manual SR test |

## 5. Evidence and Test Plan
| ID | Check type | Tool / method | Coverage | Frequency | Owner |
|---|---|---|---|---|---|
| TEST-01 | Automated scan | axe-core | Full site | Per PR | Dev |
| TEST-02 | SR walkthrough | NVDA + Firefox | Critical journeys | Per release | QA |

## 6. Exceptions and Waivers
| ID | Criterion | Surface | Reason | Mitigation | Waiver owner | Expiry date |
|---|---|---|---|---|---|---|
| EXC-01 | <CRIT-ID> | <component> | <why non-conformant now> | <alt path / support flow> | <name> | <YYYY-MM-DD> |

## 7. Defect Log
| ID | Criterion | Severity | Surface | Description | Owner | Due date | Status |
|---|---|---|---|---|---|---|---|
| DEF-01 | 2.4.7 | High | Checkout | Focus indicator missing on CTA | <name> | <YYYY-MM-DD> | Open |

## 8. Governance and KPIs
| Indicator | Target | Measurement source | Owner |
|---|---|---|---|
| Automated scan pass rate | >= 98% | CI pipeline | Dev lead |
| SR-verified critical journeys | 100% | QA report | QA lead |
| Open high-severity a11y defects | 0 at release | Jira | Release manager |
````
