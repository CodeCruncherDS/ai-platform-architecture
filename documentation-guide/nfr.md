# Non-functional Requirements (NFRs)

[Documentation guide](README.md) · [Lifecycle and supporting documents](lifecycle.md)

**How well must the service perform, and under what conditions?**

NFRs define the quality attributes and constraints that make a capability acceptable. They can live in a requirements specification or a dedicated catalog. Each entry should be independently verifiable.

## Ownership and timing

Product owners set tolerable impact with engineering, operations and security during discovery. Revisit targets when workload, obligations or risk tolerance change.

## What to include

### Quality attributes

Cover response time, throughput, availability, scalability, accessibility, security, maintainability and recoverability where relevant. State which user journey each protects.

### Measurement contract

Specify a stable ID, population, workload, threshold, unit, observation period, exclusions, missing-data policy and source of measurement.

### Verification

Name the test method, environment, dataset, evidence, frequency and reviewer. Differentiate a one-time acceptance test from continuous monitoring.

### Consequence

Define what happens on breach. Some failures consume an error budget. A prohibited action may require immediate containment regardless of averages.

## Factors to consider before writing

| Decision | What to establish |
|---|---|
| Whose experience counts? | Define the eligible population, time window, geographic or user slices, peak concurrency and minimum useful sample size. |
| Can a metric hide failure? | Specify timeouts, missing observations, retries and exclusions. Report high-percentile latency alongside success rates. |
| Which limits block release? | Distinguish an objective measured over time from a prohibited event. Record the measurement source, breach response and owner. |

### How the industry changes the document

- **Retail** — Measure checkout completion during a promotion separately from ordinary traffic. Count abandoned requests consistently.
- **AI services** — Evaluate supported answers, inappropriate refusals and unauthorized disclosure separately. Set thresholds with domain reviewers.

**Evidence to bring to review** — A reproducible query or test specification with a worked numerator, denominator and boundary case.

[Industry guidance and source notes](industry-practices.md)

## Why it matters

“Fast” is open to interpretation. “At least 95% of eligible requests complete within two seconds under 100 concurrent users over 30 minutes” gives engineering a workload and QA a pass condition. Count timeouts explicitly so slow failures cannot disappear.

## Review question

Can two reviewers calculate the same result from the same observations? What happens when samples are missing?

## Common mistake

An average can conceal slow users. A service level indicator (SLI) is the measurement, a service level objective (SLO) is the target, and a service level agreement (SLA) states agreed commitments and consequences.
