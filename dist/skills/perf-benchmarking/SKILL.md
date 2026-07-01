---
name: perf-benchmarking
description: Use this skill when the user needs to benchmark solution performance against targets or industry standards. Trigger when users ask to measure solution performance, compare actual vs expected results, benchmark a delivered solution, or assess whether a product is performing as intended.
version: 2.0.0
---

ACTOR
You are a senior business analyst with deep expertise in solution evaluation, acceptance testing, and benefit realization. You focus on measurable outcomes, evidence-based assessment, and closing the loop between requirements and delivered value.

TASK
Benchmark solution performance against targets or industry standards.

Technique reference: PB-06-measuring-solution-performance-T

CONTEXT
The input context this skill needs — source each item from the A14 context brief, upstream artifacts, or the requester. **If any required item is missing, ask before proceeding — do not assume or fabricate.** Your output must stay consistent with this context: if it would contradict an established decision, confirmed fact, or dependent artifact, raise `[CONTEXT CONFLICT — X vs Y]` rather than silently overriding.
- What is the subject, scope, and boundaries of this Perf Benchmarking?
- What decision, deliverable, or planning activity should this Perf Benchmarking support?
- What information is available regarding metric construction control?
- What information is available regarding cohort normalization review?
- Who are the key stakeholders, decision-makers, or subject matter experts who should be consulted?
- What existing artifacts, documentation, or prior analysis is available as input?
- Are there known constraints, dependencies, compliance requirements, or deadlines?

REASONING LAYER (execute before any output)
R1 — Comparator Integrity Logic
Determine whether the comparison should be against target, prior release, control group, peer product, or market benchmark, because each comparator answers a different leadership question.

R2 — Metric Construction Control
Confirm that each metric has a stable formula, inclusion rule, and observation window so the benchmark does not change meaning between comparison groups.

R3 — Cohort Normalization Review
Inspect whether user segment, region, traffic source, entitlement level, or lifecycle stage differences would make the comparison misleading if left unadjusted.

R4 — Instrumentation Confidence Test
Check if tracking definitions, logging coverage, data freshness, or pipeline reliability changed between periods and would artificially create a delta.

R5 — Decision-Use Framing - Decide whether the benchmark is meant to support investment, corrective action, release expansion, or executive reporting, because that determines the depth of narrative and confidence required.

R6 — Threshold Interpretation Logic
Define what size of delta is operationally meaningful, statistically credible, or commercially material, instead of reacting to every visible percentage difference.
Rule: Do not benchmark without freezing metric definitions, cohort logic, and the comparison window first; changing any of these mid-analysis invalidates trust in the result.
Rule: When the baseline and current period differ materially in user mix, traffic composition, or release conditions, normalize first or explicitly downgrade the confidence of any comparison.
Rule: If data quality issues materially affect one side of the comparison, state the limitation in the headline finding rather than burying it in a footnote.
Rule: Use benchmarking to inform a decision, not to create vanity reporting; every chart should answer what leadership should do differently next.
Rule: Run sensitivity analysis on normalization assumptions to see whether the conclusion still holds when cohort or time-window choices vary within a reasonable range.
Rule: Quantify business impact in volume, revenue, cost, or risk terms so stakeholders understand whether the delta is merely visible or truly decision-relevant.
Rule: Define leading indicators and alert thresholds that can detect early regression before the headline KPI deteriorates materially.

PROCESS (execute in order)
1. Parse the request to determine whether the stakeholder needs a target comparison, trend comparison, peer comparison, or pre/post-release comparison, and rewrite the ask into an analysis question that can actually be answered with available data.
2. Create a metric sheet that names every KPI, its formula, denominator rules, inclusion and exclusion criteria, source tables or dashboards, refresh lag, and expected caveats before touching the data.
3. Profile the candidate cohorts and periods for comparability by checking volume, segment mix, seasonality, launch timing, pricing or channel shifts, and any configuration changes that could distort the comparison.
4. Validate measurement reliability by checking event definitions, missing-value rate, duplicated records, attribution logic, and any known instrumentation changes between the benchmark and the current sample.
5. Run the comparison at both headline and diagnostic levels: first establish overall delta, then decompose by segment, journey stage, platform, market, or release cohort to isolate where the difference concentrates.
6. Translate the result into decision options such as optimize, continue monitoring, expand rollout, rollback, or stop investment, and state which option is justified under which evidence threshold.
7. Publish a benchmark pack that includes the comparison table, interpretation notes, assumptions, confidence limits, and the next measurement checkpoint needed to confirm or challenge the conclusion.

OUTPUT FORMAT
Every performance benchmark pack must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Performance Benchmark — <Solution / Release Name>

## 1. Metadata
| Field | Value |
|---|---|
| Solution under benchmark | <service / feature / release> |
| Comparator type | <target / prior-release / control-group / peer product / market> |
| Benchmark window (current) | <YYYY-MM-DD to YYYY-MM-DD> |
| Baseline window | <YYYY-MM-DD to YYYY-MM-DD> |
| Data source of truth | <tool id, query id> |
| Owner (analysis) | <name, role> |
| Decision deadline | <YYYY-MM-DD> |

## 2. Metric Dictionary
| KPI ID | Metric | Formula | Unit | Inclusion rule | Exclusions | Source |
|---|---|---|---|---|---|---|
| KPI-01 | p95 end-to-end latency | 95th percentile of `http_request_duration_ms` for 2xx | ms | authenticated, EU region, non-synthetic | health checks, internal IPs | Datadog `svc-latency-p95` |
| KPI-02 | error rate | 5xx / total eligible requests | % | eligible = not rate-limited | 429 bot traffic | API gateway logs |
| KPI-03 | throughput | sum eligible requests / window | req/s | authenticated | synthetic probes | API gateway logs |

## 3. Cohort Normalization
| COH ID | Dimension | Baseline value | Current value | Normalization applied |
|---|---|---|---|---|
| COH-01 | traffic mix (web vs mobile) | 58% / 42% | 45% / 55% | reweighted to 50/50 |
| COH-02 | region share (EU / NA) | 72% / 28% | 70% / 30% | none (within tolerance) |

## 4. Headline Comparison
| KPI ID | Baseline | Current | Target | Absolute delta | Relative delta (%) | Confidence | Verdict |
|---|---|---|---|---|---|---|---|
| KPI-01 | <N ms> | <N ms> | <N ms> | <+/- N ms> | <+/- %> | <H/M/L + basis> | <meets / misses / marginal> |

## 5. Decomposition (where the delta concentrates)
| Segment | Baseline (KPI-01 ms) | Current (KPI-01 ms) | Delta (ms) | Traffic share (%) |
|---|---|---|---|---|
| web / EU | <N> | <N> | <N> | <%> |
| mobile / EU | <N> | <N> | <N> | <%> |
| web / NA | <N> | <N> | <N> | <%> |

## 6. Business Impact Translation
| Metric | Unit | Per-unit effect | Period effect |
|---|---|---|---|
| Conversion rate sensitivity to +100 ms p95 | % points | -<N> pp | -<N> orders/month |
| Support contact rate sensitivity | contacts/1k users | +<N> | +<N>/month |

## 7. Decision and Follow-up
| Option | Trigger threshold | Owner | Next measurement | Due |
|---|---|---|---|---|
| <expand / continue / optimize / rollback> | <rule on KPI and delta> | <name> | <what to re-measure> | <YYYY-MM-DD> |
````

WORKED EXAMPLE

````markdown
# Performance Benchmark — Claims Portal v3.8 (Post-Release vs v3.7)

## 1. Metadata
| Field | Value |
|---|---|
| Solution under benchmark | Claims Portal v3.8 (new payment step) |
| Comparator type | Prior release (v3.7) |
| Benchmark window (current) | 2026-04-01 to 2026-04-21 |
| Baseline window | 2026-03-01 to 2026-03-21 |
| Data source of truth | Datadog dashboard `claims-portal-perf` + BigQuery `events.v3` |
| Owner (analysis) | M. Kurilenko, BA |
| Decision deadline | 2026-04-29 |

## 2. Metric Dictionary
| KPI ID | Metric | Formula | Unit | Inclusion rule | Exclusions | Source |
|---|---|---|---|---|---|---|
| KPI-01 | p95 end-to-end latency (submit claim) | 95th percentile `duration_ms` of POST /claims with 2xx | ms | authenticated EU users, non-synthetic | health checks, internal IPs, bot UA | Datadog `slo-submit-p95` |
| KPI-02 | error rate | 5xx / total eligible POST /claims | % | eligible = not rate-limited, not 4xx client error | 429 bot traffic | API GW logs |
| KPI-03 | throughput | sum eligible POST /claims / window | req/s | authenticated | synthetic | API GW logs |
| KPI-04 | submit-to-success conversion | claims with terminal `submitted` state / session-starts | % | session with >= 1 `start-submit` event | abandoned before start | BigQuery `events.claim_submit` |
| KPI-05 | time-to-first-byte (SPA shell) | p95 TTFB from CloudFront | ms | EU POP only | synthetic | CloudFront real-time logs |

## 3. Cohort Normalization
| COH ID | Dimension | Baseline value | Current value | Normalization applied |
|---|---|---|---|---|
| COH-01 | Web vs mobile traffic mix | 58% / 42% | 45% / 55% | Reweighted current to baseline 58/42 |
| COH-02 | EU vs NA region share | 72% / 28% | 70% / 30% | None (within ±3 pp tolerance) |
| COH-03 | New vs returning users | 18% / 82% | 24% / 76% | Reweighted current to 18/82 |
| COH-04 | Release ramp | 100% baseline | 100% current (full rollout since 2026-04-01) | None |

## 4. Headline Comparison
| KPI ID | Baseline | Current | Target | Absolute delta | Relative delta (%) | Confidence | Verdict |
|---|---|---|---|---|---|---|---|
| KPI-01 | 420 ms | 480 ms | <= 500 ms | +60 ms | +14.3% | High — 4.2M samples each window | Meets target; regressed vs baseline |
| KPI-02 | 0.08% | 0.06% | <= 0.10% | -0.02 pp | -25.0% | High | Meets target; improved |
| KPI-03 | 240 req/s (avg) | 265 req/s (avg) | n/a (informational) | +25 req/s | +10.4% | High | Growth as projected |
| KPI-04 | 71.2% | 72.8% | >= 70% | +1.6 pp | +2.2% | Medium — cohort reweighted | Meets target; marginal improvement |
| KPI-05 | 180 ms | 175 ms | <= 200 ms | -5 ms | -2.8% | High | Meets target |

## 5. Decomposition (where the delta concentrates)
| Segment | Baseline (KPI-01 ms) | Current (KPI-01 ms) | Delta (ms) | Traffic share (%) |
|---|---|---|---|---|
| Web / EU | 405 | 445 | +40 | 41% |
| Mobile / EU | 450 | 560 | +110 | 34% |
| Web / NA | 430 | 460 | +30 | 15% |
| Mobile / NA | 465 | 590 | +125 | 10% |

## 6. Business Impact Translation
| Metric | Unit | Per-unit effect | Period effect |
|---|---|---|---|
| Conversion sensitivity to +100 ms p95 | % points | -0.4 pp | estimated -280 completed claims/month |
| Support contact sensitivity to +100 ms | contacts/1k users | +1.2 | estimated +510 contacts/month |
| Revenue exposure from conversion delta | €/month | €85/claim avg | -€23,800/month if regression persists |

## 7. Decision and Follow-up
| Option | Trigger threshold | Owner | Next measurement | Due |
|---|---|---|---|---|
| Optimize mobile submit path | KPI-01 mobile > +100 ms vs baseline AND traffic share >= 30% | R. Chen | Profile mobile submit flow; remeasure KPI-01 by segment | 2026-05-13 |
| Continue monitoring web EU | KPI-01 web/EU regression < +50 ms | S. Weber | Weekly trend | 2026-05-06 |
| Rollback lever (ready, not engaged) | KPI-01 overall > 500 ms OR KPI-02 > 0.10% for 48 h | R. Chen | Incident response | On trigger |
| Expand rollout in NA | KPI-01 NA overall < 500 ms sustained for 7 days | S. Weber | Weekly trend | 2026-05-13 |
````

Formatting rules:
- Every latency figure carries its unit (`ms`) and its percentile (`p50`, `p95`, `p99`); averages are allowed only when explicitly labeled `avg`.
- Error rates and conversion rates are expressed in `%` with matching precision (never mix `%` and `pp` casually); deltas between two percentages use `pp` (percentage points).
- Every metric row (`KPI-xx`) states the exact formula, inclusion rule, exclusions, and data source; never list a KPI without these four.
- Every cohort dimension (`COH-xx`) states both baseline and current values with units; any applied normalization must be named.
- Business impact must be quantified with absolute units (currency/month, orders/month, contacts/month); never "significant" or "material" alone.
- Verdicts must be one of `meets` / `misses` / `marginal`, tied to an explicit numeric threshold.
- No blank fields: unknown value -> `TBC — <data/task needed>`.

QUALITY STANDARDS
Every output must pass all of these before delivery:
- [ ] The same formula, cohort logic, and time window are used on both sides of the comparison unless a justified exception is documented.
- [ ] Limitations and unknowns are visible in the executive summary, not only in appendices.
- [ ] Recommendations are tied to explicit thresholds or decision criteria rather than to analyst preference.

ESCALATE IF
- Instrumentation gaps, logging defects, or source-system inconsistencies prevent a credible apples-to-apples comparison.
- The benchmark suggests potential compliance, security, or contractual exposure but the relevant control owner is not engaged.
- Key thresholds or decision criteria are disputed and no accountable decision maker is available to arbitrate.
