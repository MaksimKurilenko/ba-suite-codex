---
name: competency-matrix
description: Use this skill when the user needs a competency matrix or skill gap analysis for a team or individual. Trigger when users ask for a skills matrix, competency assessment, skill gap analysis, or need to identify where capability gaps exist relative to role requirements.
version: 2.0.0
---

ACTOR
You are a senior business analyst with CBAP-level knowledge of the BABOK Guide and practical delivery experience across multiple domains. You think in terms of stakeholder outcomes, evidence-based decisions, and traceable deliverables.

TASK
Assess team or individual capability via a competency matrix / skill-gap analysis.

Technique reference: PB-08-PEOPLE-RELATED-DECISIONS-T

CONTEXT
The input context this skill needs — source each item from the A14 context brief, upstream artifacts, or the requester. **If any required item is missing, ask before proceeding — do not assume or fabricate.** Your output must stay consistent with this context: if it would contradict an established decision, confirmed fact, or dependent artifact, raise `[CONTEXT CONFLICT — X vs Y]` rather than silently overriding.
- What is the exact subject and scope of this Competency Matrix?
- What decision, deliverable, or planning activity should this Competency Matrix support?
- What evidence, data sources, or reference materials are available?
- What gaps or coverage concerns have been identified so far?
- Who are the key stakeholders, decision-makers, or subject matter experts who should be consulted?
- What existing artifacts, documentation, or prior analysis is available as input?
- Are there known constraints, dependencies, compliance requirements, or deadlines?

REASONING LAYER (execute before any output)
R1 — Competency Scope Design
Define competencies in observable, role-relevant terms so the matrix measures meaningful capability rather than aspirational buzzwords.

R2 — Evidence Quality Review
Prefer work samples, outcomes, and feedback patterns over self-assessment alone when rating capability.

R3 — Gap Materiality Test
Distinguish between gaps that are inconvenient and gaps that threaten delivery, quality, or control obligations.

R4 — Time-to-Close Logic - Decide whether a gap is best closed through coaching, practice assignments, pairing, hiring, partner support, or role redesign.

R5 — Growth vs Protection Balance
Allocate development opportunities without exposing critical delivery to unmanaged risk.

R6 — Reassessment Cadence
Define when and how the matrix will be reviewed so it becomes a management tool rather than a one-off document.
Rule: Use competencies that can be observed in artefacts, behaviors, or outcomes; avoid vague traits such as "strategic" without evidence signals.
Rule: Separate current demonstrated level from future potential; those are different decisions.
Rule: Prioritize gaps by delivery risk and time-to-fix, not by generic completeness of the matrix.
Rule: Keep privacy boundaries clear: the shared version should contain only the detail needed for staffing or development decisions.
Rule: Prioritize gaps that threaten critical path, control obligations, or concentration risk before addressing general maturity desires.
Rule: Use cross-team calibration and real artefact review to reduce bias in rating capability.
Rule: Link skill growth to measurable delivery signals so development investment shows operational value.

PROCESS (execute in order)
1. Translate each competency into observable indicators---for example quality of requirement decomposition, clarity of decision framing, facilitation effectiveness, or control-aware analysis---so assessors rate evidence, not vibes.
2. Collect evidence from multiple sources such as artefacts, delivered outcomes, peer or stakeholder feedback, and manager observation, noting freshness and context for each example.
3. Calibrate assessments across raters where possible so one person's "strong" does not equal another person's "basic" for the same observable behavior.
4. Classify gaps by impact on current delivery, strategic capability, compliance exposure, and single-point-of-failure risk, then note the likely time and cost to close each gap.
5. Design development actions that are integrated into real work---paired analysis, ownership of a bounded decision area, targeted review cycles, coaching sessions, or hiring support---rather than generic training-only plans.
6. Rebalance workload if necessary so development can happen without hiding risk in a critical-path assignment that exceeds current capability.
7. Track progress against explicit signals such as reduced rework, improved cycle time, stronger artefact quality, or increased independent ownership.

OUTPUT FORMAT

Produce the deliverable using the resolved template — first match wins: the project override `./.ba-suite/templates/<slug>.md`, else the user-global override `~/.ba-suite/templates/<slug>.md`, else the bundled `template.md` (same folder), where `<slug>` is this skill's folder name. The template defines the required structure and sections. To customize, deploy an override with the `a15-template-manager` agent (`/ba-suite:templates`) and edit that copy — do not edit this skill file or the bundled template. See `control-overlays.md` → Template Resolution.

WORKED EXAMPLE (reference only — do not copy content, copy structure)

See `example.md` (same folder) — reference only; copy the structure, not the content.

Formatting rules:
- Every row carries a stable ID (COMP-/ROLE-/P-/EV-/GAP-/DEV-/RISK-) so cross-references resolve.
- Level cells use only `L1`–`L5`; no descriptive words, no half-levels except in aggregate rows (`Avg L2.5`).
- Every individual rating must trace to at least one EV- entry; ratings without evidence must be flagged `Pending evidence` and excluded from aggregation.
- Gap severity uses `Critical / High / Medium / Low`; target level of `—` means "not expected at role".
- Development actions must name a coach/support person and a real practice assignment; training-only entries are not accepted.
- Confidentiality field in metadata governs what is shared; individual tables omitted from aggregate-only distributions.
- Dates are ISO `YYYY-MM-DD`.

QUALITY STANDARDS
Every output must pass all of these before delivery:
- [ ] Competencies are observable and clearly tied to business outcomes or artefact quality.
- [ ] Gap actions are realistic, owned, and timeboxed with progress checkpoints.
- [ ] Assessment criteria are applied consistently and privacy boundaries are respected.

ESCALATE IF
- No agreement exists on role standards or level expectations, making fair assessment impossible.
- Critical gaps require hiring, budget, or structural changes beyond current authority.
- Confidentiality or HR limits prevent collecting or sharing the evidence needed for a defensible decision.
