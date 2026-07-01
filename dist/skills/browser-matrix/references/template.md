# Browser & Device Compatibility Matrix — Output Template (customize per project)

Every browser compatibility matrix must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Browser & Device Compatibility Matrix — <Product / Release>

## 1. Metadata
| Field | Value |
|---|---|
| Product / release | <name and version> |
| Matrix owner | <name, role> |
| Effective date | <YYYY-MM-DD> |
| Review cadence | <quarterly / per release> |
| Telemetry source | <analytics tool + sample window> |
| Commercial commitments | <SLA / contractual references> |
| Tier definitions | Fully Supported / Supported with Limitations / Best Effort / Unsupported |

## 2. Supported Browser Matrix
| ID | Browser | Min version | Max version | Device class | Support tier | Usage share | Notes |
|---|---|---|---|---|---|---|---|
| BRW-01 | <name> | <version> | <latest-N> | <desktop / mobile / tablet> | <tier> | <% of sessions> | <caveats> |

## 3. Screen / Input / Connectivity Coverage
| ID | Dimension | Range supported | Degraded range | Unsupported |
|---|---|---|---|---|
| DIM-01 | Viewport width | 320 – 2560 px | — | < 320 px |
| DIM-02 | Input method | <keyboard / mouse / touch / stylus> | <notes> | <excluded> |
| DIM-03 | Connectivity | <4G+ / Wi-Fi> | <3G degraded> | <offline> |

## 4. Known Limitations and Fallbacks
| ID | Browser / version | Feature affected | Limitation | Fallback behavior | Tracking reference |
|---|---|---|---|---|---|
| LIM-01 | <browser + version> | <feature> | <what breaks> | <fallback> | <ticket / issue ID> |

## 5. Validation Plan
| ID | Combination | Test depth | Frequency | Tool / lab | Owner |
|---|---|---|---|---|---|
| VAL-01 | <browser + OS + device> | <smoke / regression / exploratory / automation> | <per PR / per release> | <BrowserStack / device lab> | <name> |

## 6. Deprecation Schedule
| ID | Target | Current tier | New tier | Transition date | Communication plan | Owner |
|---|---|---|---|---|---|---|
| DEP-01 | <browser + version> | <tier> | <tier> | <YYYY-MM-DD> | <channels + lead time> | <name> |

## 7. Governance
| Indicator | Target | Source | Review forum | Cadence |
|---|---|---|---|---|
| <e.g., Critical-tier defect count> | <threshold> | <bug tracker> | <forum> | <cadence> |
````
