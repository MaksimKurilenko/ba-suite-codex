# UX Guidelines — Worked Example (reference only)

````markdown
# UX Guidelines — Claims Portal FNOL Flow

## 1. Metadata
| Field | Value |
|---|---|
| Product / journey | Claims Portal — First Notice of Loss (FNOL) |
| Scope | FNOL wizard (5 steps), error states, save-and-resume |
| Guideline owner | M. Kurilenko (BA), T. Novak (Design Lead) |
| Design system reference | Helios DS v4.2 |
| Effective date | 2026-04-22 |
| Review cadence | Per release + quarterly with design council |
| Related standards | WCAG 2.2 AA, Brand voice guide v3, Content style v2 |

## 2. Journeys Protected
| ID | Journey | Primary user | Critical moment | Source of guidance |
|---|---|---|---|---|
| JRN-01 | Submit FNOL (desktop) | Policyholder | Photo upload step 2 | Usability test UT-041, support tickets STF-2024Q1 |
| JRN-02 | Submit FNOL (mobile) | Policyholder on site | Network drop mid-flow | Session recordings, analytics drop-off |
| JRN-03 | Resume FNOL after interruption | Returning policyholder | Recovery prompt | Research interview R-18 |

## 3. Guidelines
| ID | Category | Rule | Applies to | Rationale | Source evidence |
|---|---|---|---|---|---|
| GUID-01 | Screen | Every step shows progress indicator with step name, not only number | FNOL wizard | Users lost context on step 3 in UT-041 | UT-041 finding F2 |
| GUID-02 | Feedback | Save auto-draft every 30s; show "Saved HH:MM" label | FNOL wizard | 18% drop-off at step 4 due to data loss fear | Analytics Q1 |
| GUID-03 | Error | Inline validation fires on blur, not on keystroke | All FNOL forms | Keystroke validation scored 2.1/5 in UT-039 | UT-039 |
| GUID-04 | Wording | Error messages state cause + recovery in plain language, < 140 chars | All forms | Support volume on "invalid policy" errors | STF-2024Q1 |
| GUID-05 | Navigation | Back button preserves all entered data; no confirmation dialog unless fields would be lost | FNOL wizard | Confirmation dialog friction in UT-041 F5 | UT-041 |

## 4. Component-Level Rules
| ID | Component | Rule | Pass criterion | Fail example |
|---|---|---|---|---|
| GUID-C-01 | Date picker | Accept both typed input (DD/MM/YYYY) and calendar selection | Both paths produce same state | Calendar-only on mobile |
| GUID-C-02 | File upload | Show filename, size, and remove action after upload | All three visible within 500ms of completion | Silent upload, no feedback |
| GUID-C-03 | CTA button | Primary CTA always rightmost in action row | Visual audit across 20 screens | "Cancel" on right |

## 5. Wording and Feedback Timing
| ID | Situation | Required message style | Timing constraint | Tone |
|---|---|---|---|---|
| GUID-W-01 | Form submission loading | Use "Submitting your claim…" with spinner | Appear within 100ms of submit | Calm, active voice |
| GUID-W-02 | Validation error | "<field>: <what went wrong>. <how to fix>." | Within 200ms of blur | Neutral, no blame |
| GUID-W-03 | Success toast | "Claim #<N> submitted. We'll email a confirmation." | Show >= 5s, dismissible | Reassuring |
| GUID-W-04 | Network failure | "Connection lost. Your draft is saved. Retry when ready." | Within 2s of timeout | Calm, actionable |

## 6. Usability Acceptance Checklist
| ID | Check | Journey / component | Method | Pass threshold | Review stage |
|---|---|---|---|---|---|
| CHK-01 | Task success for FNOL on mobile | JRN-02 | Moderated usability test, n=8 | >= 87% success | Pre-release |
| CHK-02 | Error message clarity score | All forms | Post-task survey | >= 4.0 / 5.0 | Pre-release |
| CHK-03 | Draft recovery works after refresh | JRN-03 | Manual QA | 100% of 10 trials | Per release |
| CHK-04 | Visual audit of CTA placement | All screens | Design review | 0 deviations | Design review |

## 7. Exceptions
| ID | Guideline ID | Surface | Reason | Mitigation | Approver | Expiry |
|---|---|---|---|---|---|---|
| EXC-01 | GUID-C-03 | Legal consent screen | Legal requires "Decline" on right for precedent | Primary action bolded and larger | T. Novak + Legal | 2026-12-31 |

## 8. Measurement and Review
| Indicator | Target | Source | Owner | Cadence |
|---|---|---|---|---|
| FNOL task success rate | >= 87% | Mixpanel funnel | Product analytics | Weekly |
| Validation-error support tickets | < 20/week | Zendesk tag | Support lead | Weekly |
| Draft-recovery invocations | Tracked (no target) | Event telemetry | T. Novak | Monthly |
| SUS score post-FNOL | >= 72 | In-app survey | M. Kurilenko | Per release |
````
