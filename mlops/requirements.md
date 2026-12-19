# Forecast requirements and service objectives

[Home](../README.md) · [MLOps case](README.md) · [Field guide](../guide.md)

**Business clock.** D is the UTC planning date. By 02:00 UTC, each market supplies a revisioned snapshot through D−1. At 06:00 UTC, planners need forecasts for D through D+6. A market-day is one scheduled publication for one market on D. Three markets imply three opportunities per day.

## Functional acceptance

| ID | Required behavior | Example acceptance check |
|---|---|---|
| M-F1 | Validate each input against the independent active-series list and the agreed cutoff. Reject late, duplicate or invalid records. | Remove one expected pair and duplicate another. A count of 10,000 still fails exact set and uniqueness checks. |
| M-F2 | Publish one complete version per market and planning date. Mark the last good version stale if today's release misses the deadline. | Markets A and B publish while C remains unchanged and shows its actual date. |
| M-F3 | Reconstruct a forecast from the pinned model, input revision, code, environment and feature definition. | Changing an alias during a rerun leaves the pinned model unchanged. |
| M-F4 | Compare a candidate to a locked benchmark before promotion. Keep weekly training independent of daily scoring. | An improvement for the full portfolio cannot override a market regression beyond tolerance. |

## Quality and operating limits

| ID | Numerical objective and measurement | Breach action |
|---|---|---|
| M-N1 | At least 99% of scheduled market-days publish a complete, valid result by 06:00 over a rolling 90 days. Join the schedule to commit times. Missing, stale and late results count as failures. | Page on each miss. The third miss in 270 consumes more than the two allowed. Freeze discretionary releases. |
| M-N2 | Before promotion, reduce pooled WAPE by at least 2% relative to the reference with no market regression above 1 percentage point. Evaluate four locked seven-day folds. | Hold the candidate if any slice is missing, undefined or outside bounds. |
| M-N3 | With 30,000 pairs, complete each market within 90 minutes of starting its batch in all three staging runs. No cross-market reads in the authorization suite. | Split slow partitions or correct grants, then repeat all three runs and access tests. |
| M-N4 | Restore regional publishing within 120 minutes of disruption. Recover the publication ledger to within 15 minutes of that disruption. | Escalate an objective miss and reconcile all uncertain dates before reopening writes. |
| M-N5 | Zero partial or duplicate visible publications in a 100-attempt replay and concurrent-writer test. Inspect the serving view and ledger together. | Stop publishing, isolate the affected revision and investigate the transaction boundary. |

## How to calculate quality

Weighted absolute percentage error (WAPE) is `100 × sum(abs(actual − forecast)) / sum(abs(actual))`. Pool numerators and denominators across series and horizons before division. A small market can disappear in that aggregate, so check every market too. A zero denominator or a zero reference error requires explicit review. Never replace it with an arbitrary constant.

If benchmark WAPE is 20% and the candidate reaches 18%, the relative gain is `(20 − 18) / 20 = 10%`. A market moving from 16% to 18% regresses by **2 percentage points**. The proposed gate blocks the release. Measure change against both the seasonal baseline and the current approved model during review. Use the approved model as the gate reference after the first release.

**Open acceptance item.** The buyer must specify how to value stockouts and slow sellers. Until then, present those slices separately and require a human review of atypical demand.

---

[Next · SAD](sad.md)
