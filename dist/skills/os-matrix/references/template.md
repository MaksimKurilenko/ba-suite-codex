# OS & Environment Compatibility Matrix — Output Template (customize per project)

Every OS/environment matrix must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# OS & Environment Compatibility Matrix — <Product / Release>

## 1. Metadata
| Field | Value |
|---|---|
| Product / release | <name and version> |
| Deployment model | <SaaS / on-prem / hybrid / customer-managed> |
| Matrix owner | <name, role> |
| Effective date | <YYYY-MM-DD> |
| Review cadence | <quarterly / per release / on advisory> |
| Tier definitions | Certified / Supported / Best Effort / Unsupported |
| Lifecycle policy | <reference doc> |

## 2. Supported Operating Systems
| ID | OS / distribution | Version | Architecture | Support tier | Vendor EOL | Notes |
|---|---|---|---|---|---|---|
| OS-01 | <OS name> | <version> | <x86_64 / arm64> | <tier> | <YYYY-MM-DD> | <kernel / kernel min / special> |

## 3. Runtime, Container, and Cloud Environments
| ID | Component | Version range | Support tier | Prerequisites | Notes |
|---|---|---|---|---|---|
| RT-01 | <runtime / container base / cloud platform> | <min – max> | <tier> | <dependencies> | <caveats> |

## 4. Compatibility Dimensions
| ID | Dimension | Requirement | Risk if unmet |
|---|---|---|---|
| DIM-01 | Filesystem | <e.g., ext4, case-sensitive> | <what breaks> |
| DIM-02 | Timezone | <UTC stored; local presented> | <drift> |
| DIM-03 | TLS library | <OpenSSL 1.1.1+> | <handshake failures> |
| DIM-04 | Process / FD limits | <ulimits> | <starvation> |
| DIM-05 | Networking | <egress / ports> | <connection failures> |
| DIM-06 | Environment variables | <list> | <startup failure> |

## 5. Known Limitations and Fallbacks
| ID | Environment | Feature affected | Limitation | Fallback / workaround | Tracking reference |
|---|---|---|---|---|---|
| LIM-01 | <OS / runtime> | <feature> | <what breaks> | <workaround> | <ticket> |

## 6. Validation Plan
| ID | Environment | Test depth | Frequency | Tool / runner | Owner |
|---|---|---|---|---|---|
| VAL-01 | <OS + runtime> | <install / upgrade / rollback / drift / smoke / regression> | <per PR / per release / on advisory> | <CI / lab> | <name> |

## 7. Deprecation Schedule
| ID | Target | Current tier | New tier | Transition date | Communication | Owner |
|---|---|---|---|---|---|---|
| DEP-01 | <OS / runtime + version> | <tier> | <tier> | <YYYY-MM-DD> | <channels + lead time> | <name> |

## 8. Governance
| Indicator | Target | Source | Review forum | Cadence |
|---|---|---|---|---|
| <e.g., Unsupported-tier install attempts> | <threshold> | <telemetry> | <forum> | <cadence> |
````
