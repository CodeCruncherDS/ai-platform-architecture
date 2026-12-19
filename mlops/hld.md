# High-level design · Two clocks and one publication boundary

[Home](../README.md) · [MLOps case](README.md) · [Field guide](../guide.md)

![Source data flows into validation, training and scoring, with a guarded publication step](architecture.svg)

**Read the diagram from left to right.** Training can fail this week while the approved model still scores tomorrow. A scoring job can finish while its result stays invisible because the publication check failed.

## Component contracts

| Producer → consumer | Data and trigger | Responsibility when it fails |
|---|---|---|
| BigQuery sources → snapshot job | UTC cutoff, revisioned sales, active-series roster and known promotions, daily | Data engineering quarantines the affected market. A valid zero is distinct from a missing row. |
| Snapshot store → training workflow | Historical features with event and availability timestamps, weekly | ML engineering checks label maturity. An incomplete window cannot create a release candidate. |
| Training → MLflow and Unity Catalog | Model, environment, feature revision, signature and fold metrics | Registry owner retains the current approved version until review. |
| Approved manifest + market snapshot → batch scoring | One pinned version, one market and one planning date | Platform team retries a transient read with the same manifest. |
| Staged predictions → publisher | 70,000 distinct forecast keys per market with nonnegative finite values | Publisher verifies content and commits one pointer or leaves the old one intact. |
| Serving view → planners | Market-scoped data, origin date, freshness, version | Planning UI shows the true age. Stale data cannot be exported as today's new forecast. |

## Deployment boundaries

The orchestration layer triggers jobs and records run state. It cannot approve a candidate. The data layer holds immutable revisions and a transactional publication ledger. The serving view reads that ledger. A monitoring identity reads only status, counts, timing, version IDs and aggregated quality metrics.

Every market uses the same pipeline definition with a validated market parameter and isolated publication key. Concurrency is bounded per market. Prioritize daily scoring over experimental training when capacity is scarce.

## Build, release and runtime

Use Terraform to describe environment-specific storage, service accounts, permissions, schedules and monitoring. Separate state and identities by environment. Review the proposed infrastructure change before applying it. A GitHub Actions pipeline would validate contracts and build a versioned Python wheel and runtime image. A separate promotion job consumes a reviewed manifest. The daily scheduler uses those pinned artifacts without rebuilding them.

A proposed promotion record connects the reviewer to the actual change.

| Change | Evidence that must change with it |
|---|---|
| Feature availability logic | Leakage tests, historical rebuild and four-fold evaluation |
| Compute or partition sizing | Cost estimate, three timed staging runs and regional isolation checks |
| Release version only | Candidate report, manifest diff and replay of a representative batch |
| Ledger or serving schema | Consumer compatibility, concurrent-writer test and recovery rehearsal |

## Capacity and failure propagation

Three markets × 10,000 active pairs × seven dates produce **210,000 forecast rows daily**. Staging and replay add storage beyond those rows. Benchmark launch days and skewed stores, since a single partition can dominate elapsed time.

At 02:00 the input window closes. Reserve time for validation, then launch parallel scoring by 03:00. A 90-minute run should finish by 04:30. At 05:00 investigate any absent commit. At 05:30 switch to deadline protection. A publication at 06:01 counts as late even if every prediction is accurate.

## Observability

Join every scheduled market-day to a commit marker. Compare expected with distinct output keys, track runtime and queue delay, and alert on missing commits. Join delayed actuals to the exact forecast version for quality review. A feature drift alert starts an investigation. It cannot authorize model promotion.

---

[Next · LLD](lld.md)
