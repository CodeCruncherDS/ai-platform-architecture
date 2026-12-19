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

## Why it matters

“Fast” is open to interpretation. “At least 95% of eligible requests complete within two seconds under 100 concurrent users over 30 minutes” gives engineering a workload and QA a pass condition. Count timeouts explicitly so slow failures cannot disappear.

## Review question

Can two reviewers calculate the same result from the same observations? What happens when samples are missing?

## Common mistake

An average can conceal slow users. A service level indicator (SLI) is the measurement, a service level objective (SLO) is the target, and a service level agreement (SLA) states agreed commitments and consequences.
