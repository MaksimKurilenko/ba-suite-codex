# OS & Environment Compatibility Matrix — Worked Example (reference only)

````markdown
# OS & Environment Compatibility Matrix — Claims Portal Server v1.0

## 1. Metadata
| Field | Value |
|---|---|
| Product / release | Claims Portal Server v1.0 (on-prem deployable) |
| Deployment model | Hybrid — SaaS primary, on-prem for Tier-1 insurers |
| Matrix owner | R. Chen (Eng Lead), J. Patel (SRE) |
| Effective date | 2026-04-22 |
| Review cadence | Quarterly + on CVE advisory |
| Tier definitions | Certified / Supported / Best Effort / Unsupported |
| Lifecycle policy | Platform Lifecycle Policy v2.1 (doc PL-21) |

## 2. Supported Operating Systems
| ID | OS / distribution | Version | Architecture | Support tier | Vendor EOL | Notes |
|---|---|---|---|---|---|---|
| OS-01 | Red Hat Enterprise Linux | 9.3 | x86_64 | Certified | 2032-05-31 | Reference platform |
| OS-02 | Red Hat Enterprise Linux | 8.9 | x86_64 | Supported | 2029-05-31 | SELinux enforcing |
| OS-03 | Ubuntu Server LTS | 22.04 | x86_64, arm64 | Certified | 2027-04-30 | |
| OS-04 | Ubuntu Server LTS | 20.04 | x86_64 | Supported | 2025-04-30 | Upgrade required before EOL |
| OS-05 | Amazon Linux | 2023 | x86_64, arm64 | Supported | Rolling | |
| OS-06 | Windows Server | 2022 | x86_64 | Best Effort | 2031-10-14 | Connector-only; no primary services |
| OS-07 | CentOS 7 | — | — | Unsupported | 2024-06-30 (passed) | Reject at installer |

## 3. Runtime, Container, and Cloud Environments
| ID | Component | Version range | Support tier | Prerequisites | Notes |
|---|---|---|---|---|---|
| RT-01 | Node.js | 20.x LTS | Certified | glibc >= 2.28 | Default runtime |
| RT-02 | PostgreSQL | 15.x, 16.x | Certified | locale en_US.UTF-8 | Primary DB |
| RT-03 | Docker Engine | 24.0+ | Certified | cgroups v2 | |
| RT-04 | Kubernetes | 1.27 – 1.29 | Supported | CSI driver v2+ | |
| RT-05 | AWS EKS | Matching K8s versions | Certified | VPC endpoints | Primary cloud |
| RT-06 | Azure AKS | Matching K8s versions | Supported | Azure CNI | Enterprise customers |
| RT-07 | OpenShift | 4.14 | Best Effort | SCC constraints documented | |

## 4. Compatibility Dimensions
| ID | Dimension | Requirement | Risk if unmet |
|---|---|---|---|
| DIM-01 | Filesystem | ext4 or xfs, case-sensitive, POSIX ACLs enabled | File collisions, permission errors |
| DIM-02 | Timezone | All servers UTC; locale-aware rendering client-side | Claim timestamp drift |
| DIM-03 | TLS library | OpenSSL 1.1.1+ or equivalent with TLS 1.2 and 1.3 | Handshake failures with IdP |
| DIM-04 | Process / FD limits | ulimit -n >= 65535; ulimit -u >= 32768 | Connection starvation under load |
| DIM-05 | Networking | Egress 443 to IdP, artifact registry, telemetry endpoints | Startup and auth failures |
| DIM-06 | Environment variables | `NODE_ENV`, `DB_URL`, `IDP_ISSUER`, `TELEMETRY_KEY` required | Startup crash with explicit message |
| DIM-07 | Hardware | 4 vCPU / 8 GiB RAM minimum per app node | Performance degradation |

## 5. Known Limitations and Fallbacks
| ID | Environment | Feature affected | Limitation | Fallback / workaround | Tracking reference |
|---|---|---|---|---|---|
| LIM-01 | Windows Server 2022 (OS-06) | Async file watcher | Uses polling instead of inotify | 5s polling interval, documented perf impact | JIRA CP-1208 |
| LIM-02 | OpenShift 4.14 (RT-07) | Privileged init container | Blocked by default SCC | Provide custom SCC manifest | JIRA CP-1233 |
| LIM-03 | Ubuntu 20.04 (OS-04) | — | glibc 2.31 approaching runtime minimum | Upgrade path to 22.04 documented | JIRA CP-1199 |

## 6. Validation Plan
| ID | Environment | Test depth | Frequency | Tool / runner | Owner |
|---|---|---|---|---|---|
| VAL-01 | RHEL 9.3 + Node 20 + PG 16 | Full install + upgrade + rollback + regression | Per release | Packer + Ansible lab | SRE |
| VAL-02 | Ubuntu 22.04 + Node 20 + PG 15 | Install + regression | Per release | GitHub Actions matrix | SRE |
| VAL-03 | EKS 1.28 | Smoke + chaos | Per release | Helm + k6 | SRE |
| VAL-04 | Windows Server 2022 connector | Smoke only | Per major release | Manual lab | SRE |
| VAL-05 | RHEL 8.9 | Regression + drift | Quarterly | Ansible | SRE |
| VAL-06 | All Certified | CVE scan | Weekly | Trivy + Grype | Security |

## 7. Deprecation Schedule
| ID | Target | Current tier | New tier | Transition date | Communication | Owner |
|---|---|---|---|---|---|---|
| DEP-01 | Ubuntu 20.04 (OS-04) | Supported | Unsupported | 2025-04-30 (vendor EOL) | 180-day customer notice via account team | J. Patel |
| DEP-02 | Kubernetes 1.27 | Supported | Unsupported | 2026-10-01 | 90-day release-note banner | J. Patel |
| DEP-03 | Node.js 18.x | Unsupported (current) | — | Already removed 2026-01-01 | Completed | R. Chen |

## 8. Governance
| Indicator | Target | Source | Review forum | Cadence |
|---|---|---|---|---|
| Unsupported-tier install attempts | 0 (rejected at installer) | Installer telemetry | SRE weekly | Weekly |
| CVE patch lag on Certified platforms | < 14 days | Trivy dashboard | Security review | Weekly |
| Env-drift incidents | < 2 per quarter | Ansible drift report | SRE | Quarterly |
| CI matrix pass rate on Certified | >= 98% | GitHub Actions | Eng weekly | Weekly |
````
