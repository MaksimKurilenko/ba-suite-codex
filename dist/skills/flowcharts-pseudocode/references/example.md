# Flowchart and Pseudocode — Worked Example (reference only)

````markdown
# Flowchart and Pseudocode — Password Reset Request Validation

## 1. Metadata
| Field | Value |
|---|---|
| Logic name | Password Reset Request Validation |
| Scope | Validation + routing logic for reset requests |
| Representation mode | Flowchart + pseudocode |
| Author | M. Kurilenko (BA) |
| Source evidence | REQ-AUTH-042, Security Policy SP-2024-09 |
| Version | v1.0 |
| Status | Reviewed |

## 2. Inputs and Outputs
| ID | Name | Direction | Type | Source / sink | Preconditions |
|---|---|---|---|---|---|
| IO-01 | userIdentifier | Input | String (email or username) | Web form | Non-empty, trimmed |
| IO-02 | clientIpAddress | Input | String | Request context | Valid IPv4/IPv6 |
| IO-03 | resetTokenEmail | Output | Email message | Email service | User exists, rate limit OK |
| IO-04 | genericAcknowledgement | Output | HTTP 200 body | Web client | Always returned |

## 3. Decision Rules
| ID | Rule | Precedence | Fallback | Linked requirement |
|---|---|---|---|---|
| DR-01 | Accept both email and username formats; normalize to lowercase | 1 | Reject with 400 if empty after trim | REQ-AUTH-042 §2 |
| DR-02 | Enforce rate limit: max 5 requests per identifier per 24h | 2 | Return generic ack; do not send email | SP-2024-09 §4 |
| DR-03 | User lookup must not reveal existence (timing + response uniform) | 3 | Return generic ack regardless of outcome | SP-2024-09 §5 |
| DR-04 | Token TTL = 30 minutes; single-use | 4 | Expired token → force new request | REQ-AUTH-042 §3 |

## 4. Steps
| ID | Type | Label | Predecessor | Successors | Rule ref |
|---|---|---|---|---|---|
| NODE-01 | Start | Receive reset request | — | NODE-02 | — |
| NODE-02 | Action | Normalize identifier | NODE-01 | NODE-03 | DR-01 |
| NODE-03 | Decision | Identifier non-empty? | NODE-02 | NODE-04, NODE-09 | DR-01 |
| NODE-04 | Decision | Rate limit exceeded? | NODE-03 | NODE-09, NODE-05 | DR-02 |
| NODE-05 | Action | Lookup user | NODE-04 | NODE-06 | DR-03 |
| NODE-06 | Decision | User exists? | NODE-05 | NODE-07, NODE-09 | DR-03 |
| NODE-07 | Action | Generate token (TTL 30m) and send email | NODE-06 | NODE-08 | DR-04 |
| NODE-08 | Action | Log rate-limit counter increment | NODE-07 | NODE-09 | DR-02 |
| NODE-09 | End | Return generic acknowledgement | NODE-03 / 04 / 06 / 08 | — | DR-03 |

## 5. Diagram
```mermaid
flowchart TD
    S1([NODE-01 Receive reset request]) --> A1[NODE-02 Normalize identifier]
    A1 --> D1{NODE-03 Identifier non-empty?}
    D1 -->|No| E1([NODE-09 Return generic ack])
    D1 -->|Yes| D2{NODE-04 Rate limit exceeded?}
    D2 -->|Yes| E1
    D2 -->|No| A2[NODE-05 Lookup user]
    A2 --> D3{NODE-06 User exists?}
    D3 -->|No| E1
    D3 -->|Yes| A3[NODE-07 Generate token and send email]
    A3 --> A4[NODE-08 Increment rate counter]
    A4 --> E1
```

## 6. Pseudocode
```pseudocode
function handlePasswordResetRequest(userIdentifier, clientIpAddress):
    # NODE-01 start
    startTime = now()

    # NODE-02 normalize (DR-01)
    id = trim(lowercase(userIdentifier))

    # NODE-03 non-empty check
    if id == "":
        return genericAcknowledgement()

    # NODE-04 rate limit (DR-02)
    attempts = rateLimitStore.count(id, windowHours=24)
    if attempts >= 5:
        audit.log("reset_rate_limited", id, clientIpAddress)
        return genericAcknowledgement()

    # NODE-05 user lookup (DR-03 — uniform timing)
    user = userRepo.findByIdentifier(id)

    # NODE-06 existence check (no user-revealing branch)
    if user == null:
        padTimingTo(startTime, targetMs=250)
        return genericAcknowledgement()

    # NODE-07 token issuance (DR-04)
    token = generateToken(user.id, ttlMinutes=30, singleUse=true)
    emailService.send(user.email, "reset_template", token)

    # NODE-08 rate counter
    rateLimitStore.increment(id)

    # NODE-09 end — uniform response
    padTimingTo(startTime, targetMs=250)
    return genericAcknowledgement()
```

## 7. Derived Acceptance Criteria and Tests
| ID | Source node | Scenario | Given | When | Then |
|---|---|---|---|---|---|
| AC-01 | NODE-07 | Happy path | Valid known user, under rate limit | Request submitted | Email dispatched, token TTL 30m, ack returned |
| AC-02 | NODE-03 | Empty identifier | Form submitted with empty field | Request submitted | Generic ack returned; no email; no DB lookup |
| AC-03 | NODE-04 | Rate limit exceeded | Same identifier used 5 times in 24h | 6th request | Generic ack; no email; audit log entry |
| AC-04 | NODE-06 | Unknown user | Identifier does not match any user | Request submitted | Generic ack returned in ≈250ms (timing-safe) |
| AC-05 | NODE-07 | Token expiry | Token issued at T | User acts at T + 31m | Token rejected; user must request new reset |

## 8. Assumptions and Open Questions
| ID | Statement | Type | Owner | Resolution forum |
|---|---|---|---|---|
| OQ-01 | Rate-limit counter uses identifier only, not IP — acceptable? | Question | Security team | ARB 2026-05-06 |
| AS-01 | Email template SLA = 60s for delivery to provider | Assumption | Platform team | Confirmed |

## 9. Review and Sign-off
- **Reviewers:** R. Chen (Eng Lead), N. Abade (Compliance), S. Weber (PO)
- **Validation evidence:** Logic walkthrough 2026-04-17; test cases mapped to AC-01..05
- **Sign-off status:** Approved — 2026-04-20
- **Change control:** Confluence /auth/logic/password-reset-v1.0
````
