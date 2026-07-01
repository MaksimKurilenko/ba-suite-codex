# Browser & Device Compatibility Matrix — Worked Example (reference only)

````markdown
# Browser & Device Compatibility Matrix — Claims Portal v1.0

## 1. Metadata
| Field | Value |
|---|---|
| Product / release | Claims Portal v1.0 |
| Matrix owner | R. Chen (Eng Lead) |
| Effective date | 2026-04-22 |
| Review cadence | Quarterly + per major release |
| Telemetry source | Mixpanel rolling 90-day sample (n=1.2M sessions) |
| Commercial commitments | Insurer RFP §4.3 requires support for current-1 IE replacement; EU accessibility act |
| Tier definitions | Fully Supported / Supported with Limitations / Best Effort / Unsupported |

## 2. Supported Browser Matrix
| ID | Browser | Min version | Max version | Device class | Support tier | Usage share | Notes |
|---|---|---|---|---|---|---|---|
| BRW-01 | Chrome | 118 | Latest | Desktop | Fully Supported | 52.3% | Primary reference |
| BRW-02 | Safari | 16 | Latest | Desktop (macOS) | Fully Supported | 14.1% | Primary reference |
| BRW-03 | Safari | 16 | Latest | Mobile (iOS) | Fully Supported | 17.8% | Primary reference |
| BRW-04 | Edge Chromium | 118 | Latest | Desktop | Fully Supported | 8.4% | Enterprise |
| BRW-05 | Firefox ESR | 115 | Latest | Desktop | Supported with Limitations | 4.2% | No WebAuthn in some enterprise configs |
| BRW-06 | Chrome | 118 | Latest | Mobile (Android) | Fully Supported | 2.7% | |
| BRW-07 | Samsung Internet | 23 | Latest | Mobile | Best Effort | 0.4% | Smoke tested only |
| BRW-08 | IE 11 | — | — | Desktop | Unsupported | 0.1% | Redirect to upgrade page |

## 3. Screen / Input / Connectivity Coverage
| ID | Dimension | Range supported | Degraded range | Unsupported |
|---|---|---|---|---|
| DIM-01 | Viewport width | 360 – 2560 px | 320 – 359 px (layout reflows) | < 320 px |
| DIM-02 | Input method | Keyboard, mouse, touch, stylus | Voice (dictation via OS) | Game controller |
| DIM-03 | Connectivity | 4G+, Wi-Fi | 3G (degraded image quality, draft save enabled) | Full offline |
| DIM-04 | Color depth | sRGB 8-bit | P3 wide-gamut (render OK, not optimized) | Monochrome only |

## 4. Known Limitations and Fallbacks
| ID | Browser / version | Feature affected | Limitation | Fallback behavior | Tracking reference |
|---|---|---|---|---|---|
| LIM-01 | Firefox ESR 115 (BRW-05) | WebAuthn passkey login | Not available in some locked-down enterprise profiles | Fall back to OTP via email | JIRA CP-1042 |
| LIM-02 | Safari iOS 16 (BRW-03) | Camera photo capture in FNOL | No HEIC upload | Auto-convert to JPEG on client | JIRA CP-1087 |
| LIM-03 | Samsung Internet 23 (BRW-07) | PDF inline preview | Renders blank | Download link shown | JIRA CP-1121 |
| LIM-04 | IE 11 (BRW-08) | All | Unsupported | Redirect to /unsupported page with upgrade guidance | — |

## 5. Validation Plan
| ID | Combination | Test depth | Frequency | Tool / lab | Owner |
|---|---|---|---|---|---|
| VAL-01 | Chrome latest + Windows 11 | Full regression + automation | Per PR | BrowserStack + Playwright CI | QA automation |
| VAL-02 | Safari 16 + iOS 17 (iPhone 14) | Full regression | Per release | Physical device lab | QA mobile |
| VAL-03 | Edge latest + Windows 11 | Regression | Per release | BrowserStack | QA |
| VAL-04 | Firefox ESR 115 + Windows 10 | Smoke + WebAuthn check | Per release | BrowserStack | QA |
| VAL-05 | Samsung Internet 23 + Android 12 | Smoke only | Per major release | BrowserStack | QA |
| VAL-06 | Chrome 118 + low-bandwidth | Exploratory | Pre-launch | Chrome DevTools throttling | QA performance |

## 6. Deprecation Schedule
| ID | Target | Current tier | New tier | Transition date | Communication plan | Owner |
|---|---|---|---|---|---|---|
| DEP-01 | Safari 15 | Unsupported (current) | — | Already removed 2026-01-15 | Completed | R. Chen |
| DEP-02 | Chrome 118 | Fully Supported | Supported with Limitations | 2026-09-01 | 60-day banner notice to < 120 users | R. Chen |
| DEP-03 | Samsung Internet 22 and earlier | Best Effort | Unsupported | 2026-07-01 | Telemetry alert at sign-in | R. Chen |

## 7. Governance
| Indicator | Target | Source | Review forum | Cadence |
|---|---|---|---|---|
| Critical-tier defect count per release | 0 at release | Jira label `browser-crit` | Release readiness review | Per release |
| Usage share of Unsupported tier | < 0.5% | Mixpanel | Architecture review | Quarterly |
| Automation pass rate on Fully Supported tier | >= 98% | Playwright CI | Eng weekly | Weekly |
| Support tickets tagged `browser` | < 15/week | Zendesk | Support ops | Weekly |
````
