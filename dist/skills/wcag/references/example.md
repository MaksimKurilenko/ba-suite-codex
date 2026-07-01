# WCAG Accessibility Requirements — Worked Example (reference only)

````markdown
# WCAG Accessibility Requirements — Claims Portal MVP

## 1. Metadata
| Field | Value |
|---|---|
| Product / release | Claims Portal v1.0 |
| Target conformance level | AA |
| WCAG version | 2.2 |
| Legal or contractual basis | EAA (EU customers) + contractual (insurer RFP) |
| Supported platforms | Web (responsive), iOS 16+, Android 12+ |
| Supported assistive tech | NVDA + Firefox ESR, JAWS 2024 + Chrome, VoiceOver iOS 16+, TalkBack Android 12+ |
| Accessibility owner | M. Kurilenko (BA), R. Chen (Eng Lead) |
| Review cadence | Per release + quarterly audit |

## 2. Scope and Critical Journeys
| ID | Journey / surface | In scope | Priority | Rationale |
|---|---|---|---|---|
| JRN-01 | Sign-up and SSO login | Yes | P1 | Entry point; blocking if inaccessible |
| JRN-02 | First Notice of Loss (FNOL) submission | Yes | P1 | Core revenue journey |
| JRN-03 | Claim status check | Yes | P1 | Highest-traffic page |
| JRN-04 | Broker admin console | No | — | Phase 2; not customer-facing |

## 3. Criterion Conformance Matrix
| ID | WCAG criterion | Level | Components affected | Conformance status | Evidence source |
|---|---|---|---|---|---|
| CRIT-01 | 1.1.1 Non-text Content | A | All images, icons | Conformant | axe-core + manual review |
| CRIT-02 | 1.4.3 Contrast (Minimum) | AA | Buttons, form fields | Partial — secondary CTA 4.2:1 | Stark plugin scan |
| CRIT-03 | 2.1.1 Keyboard | A | Date picker, file upload | Conformant | Manual keyboard test |
| CRIT-04 | 2.4.7 Focus Visible | AA | All interactive | Conformant | Automated + manual |
| CRIT-05 | 3.3.1 Error Identification | A | FNOL form validation | Conformant | SR walkthrough |
| CRIT-06 | 4.1.3 Status Messages | AA | Toast notifications | Non-conformant | NVDA did not announce |

## 4. High-Risk Patterns
| ID | Pattern | Surface | Risk | Required behavior | Verification method |
|---|---|---|---|---|---|
| RISK-01 | FNOL file-upload modal | FNOL step 3 | Focus trap + return | ESC closes; focus returns to trigger | NVDA + keyboard test |
| RISK-02 | Claim timeline chart | Status page | Data inaccessible to SR | Provide sortable table alternative | Manual SR review |
| RISK-03 | Inline validation toasts | All forms | Not announced | role=status, aria-live=polite | NVDA + VoiceOver |
| RISK-04 | Photo capture (mobile) | FNOL step 2 | Gesture-only path | Button alternative to long-press | Physical device test |

## 5. Evidence and Test Plan
| ID | Check type | Tool / method | Coverage | Frequency | Owner |
|---|---|---|---|---|---|
| TEST-01 | Automated scan | axe-core in CI | Every page | Per PR | Dev |
| TEST-02 | Color-contrast scan | Stark + manual | All components | Per design review | Design |
| TEST-03 | SR walkthrough | NVDA + JAWS + VoiceOver | JRN-01, JRN-02, JRN-03 | Per release | QA a11y lead |
| TEST-04 | Keyboard-only run | Manual | JRN-01 to JRN-03 | Per release | QA |
| TEST-05 | External audit | Deque VPAT | Full product | Pre-launch + annual | External vendor |

## 6. Exceptions and Waivers
| ID | Criterion | Surface | Reason | Mitigation | Waiver owner | Expiry date |
|---|---|---|---|---|---|---|
| EXC-01 | 1.4.3 (CRIT-02) | Secondary CTA in dark mode | Brand-locked color pending rebrand | Primary CTA meets AA; secondary offers keyboard shortcut | S. Weber (PO) | 2026-09-30 |

## 7. Defect Log
| ID | Criterion | Severity | Surface | Description | Owner | Due date | Status |
|---|---|---|---|---|---|---|---|
| DEF-01 | 4.1.3 (CRIT-06) | High | Toast notifications | NVDA does not announce success/error toasts | R. Chen | 2026-05-15 | Open |
| DEF-02 | 2.4.6 | Medium | FNOL step labels | Headings not descriptive enough for SR nav | L. Ortiz | 2026-05-22 | In progress |

## 8. Governance and KPIs
| Indicator | Target | Measurement source | Owner |
|---|---|---|---|
| axe-core pass rate | >= 98% | CI pipeline dashboard | R. Chen |
| Critical journeys SR-verified | 100% | QA release report | QA a11y lead |
| Open high-severity a11y defects at release | 0 | Jira a11y label | Release manager |
| External audit findings open > 30 days | 0 | VPAT tracker | M. Kurilenko |
````
