# Use Case Specification — Output Template (customize per project)

Every use-case deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Use Case Specification — <System / Module Name>

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | UCS-<NNNN> |
| Version | <x.y> |
| Status | <Draft / In review / Approved / Baselined> |
| Date issued | <YYYY-MM-DD> |
| System / module | <name> |
| Author | <name, role> |
| Reviewers | <name (role), …> |
| Linked artifacts | <BRD, FRS, business rules catalog, scenarios, test plan> |

## 2. Actors and Goals
| ID | Actor | Type | Goal(s) | Interaction mode |
|---|---|---|---|---|
| ACT-01 | <name> | <Primary / Secondary / System / Off-stage> | <goal statement> | <UI / API / batch> |

## 3. Use Case Index
| UC ID | Use case name | Primary actor | Stakeholders & interests | Level | Scope | Priority |
|---|---|---|---|---|---|---|
| UC-01 | <Verb + object> | ACT-<NN> | <stakeholder: interest> | <User goal / Subfunction / Summary> | <System / Subsystem> | <Must/Should/Could> |

## 4. Use Case Specifications (repeat block per UC)

### UC-<NN> — <Name>
| Field | Value |
|---|---|
| ID | UC-<NN> |
| Level | <User goal / Subfunction / Summary> |
| Primary actor | ACT-<NN> |
| Secondary actors | ACT-<NN>, … |
| Stakeholders & interests | <stakeholder: interest>; … |
| Preconditions | <bullet list> |
| Trigger | <event that starts the use case> |
| Minimal guarantees | <what the system guarantees even if use case fails> |
| Success guarantees | <post-conditions on success> |

**Main Success Scenario (MSS)**
| Step | Actor | Action |
|---|---|---|
| 1 | <actor> | <action> |
| 2 | <actor> | … |
| N | <actor> | <success end state> |

**Extensions / Alternate flows**
| Extension ID | Trigger at step | Condition | Flow steps | Rejoin / End | Linked BR |
|---|---|---|---|---|---|
| UC-<NN>.1a | <step> | <condition> | 1a1. … 1a2. … | Return to step <N> / End | BR-<NN> |

**Exception flows**
| Exception ID | Trigger at step | Condition | Flow steps | End state | Linked BR / ERR |
|---|---|---|---|---|---|
| UC-<NN>.1e | <step> | <condition> | 1e1. … | <failure state> | BR-<NN>, ERR-<NN> |

| Special requirements / NFR | Business rules referenced | Frequency | Open issues |
|---|---|---|---|
| <performance, security, UX> | BR-<NN> | <N per day> | <links to Section 6> |

## 5. Use Case Diagram (textual notation)
```
<Actor> ──uses──> (UC-01 …)
<Actor> ──uses──> (UC-02 …)
(UC-02) ──includes──> (UC-03 …)
(UC-04) ──extends──> (UC-01)
```
Legend: `uses` = actor association, `includes` = mandatory sub-flow, `extends` = optional extension at defined point.

## 6. Traceability and Gaps
| UC ID | Linked FR / BR | Test case ID | Validation method | Gap / open question |
|---|---|---|---|---|
| UC-01 | FR-<NN>, BR-<NN> | TC-<NNN> | <Integration / UAT> | GAP-<NN> or None |

| GAP ID | Type | Description | Owner | Resolution forum | Due date |
|---|---|---|---|---|---|
| GAP-01 | <missing flow / unresolved rule / actor ambiguity> | … | <name> | <forum> | <YYYY-MM-DD> |

## 7. Sign-off
| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| <name> | <role> | <Approved / Approved with conditions / Rejected / Pending> | <YYYY-MM-DD> | … |
````
