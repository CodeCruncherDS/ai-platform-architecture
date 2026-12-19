# Low-level design · Publishing a complete regional forecast

[Home](../README.md) · [MLOps case](README.md) · [Field guide](../guide.md)

The implementation must preserve a single invariant. A buyer sees all rows from one completed regional batch, or the previous complete batch with its true date. Staging remains private.

## Input and output contracts

| Dataset | Key and fields | Validation and owner |
|---|---|---|
| Active roster | `market, day, store, sku` with `roster_revision` | Planning freezes exactly 10,000 unique pairs per market for this exercise. |
| Sales snapshot | `market, store, sku, business_date`, integer `units`, UTC `available_at`, `source_revision` | Data owner rejects duplicates, missing pairs and negative sales. Returns require a separate field. |
| Future promotions | `market, store, sku, target_date, known_at`, boolean `promo` | A future promotion is usable only if known by the forecast origin. |
| Predictions | `batch_id, market, store, sku, target_date`, decimal `units_hat` | Reject null, negative or non-finite values. Require exact roster × seven dates, with no duplicates. |
| Publication ledger | Logical key `market, planning_day`, current `batch_id`, `revision`, `committed_at` | A single authorized writer updates one pre-created row per key. Reject ambiguous row counts. |

A valid zero sale is present and explicitly zero. An absent row is unknown. During backtests reconstruct each feature using the availability cutoff of that historical run. Hold out the next seven days for labels. Refit on expanding history for four non-overlapping evaluation weeks. Keep tuning data outside the locked weeks.

## Example run manifest

```json
{
  "release": "demand-r17",
  "market": "B",
  "planning_day": "2026-09-14",
  "cutoff_utc": "2026-09-14T02:00:00Z",
  "input_revision": "sales-913-r2",
  "roster_revision": "roster-914-r1",
  "features": "demand-features-v4",
  "model_uri": "models:/retail.prod.demand/17",
  "build": "forecast-build-42",
  "batch_id": "B-20260914-r17-s2",
  "expected_rows": 70000
}
```

The sample uses readable IDs. A deployed release must resolve the build ID to a source revision, immutable image digest, dependencies, evaluator version and approval record. Include all input revisions in the real batch identity. Never resolve a moving alias partway through a retry.

## Commit protocol

1. The scheduler prepares exactly one empty ledger row for each market-day ahead of time. A single coordinator owns row creation. A duplicate or missing row blocks publication. Do not depend on warehouse uniqueness declarations for enforcement.
2. Compute the expected keys independently from the frozen roster. Compare both set differences against staging. Also compare row count with distinct key count. Freeze the validated staging revision and its digest.
3. The publisher reads the ledger. The same batch and digest means an idempotent success. A different batch for an already published day requires a correction approval recording the previous revision.
4. In a transaction, update the existing ledger row only if the expected revision still matches. Require exactly one changed row, append an audit event and commit. Roll back on conflict. Readers join the ledger to immutable rows. No copy or rename occurs during cutover.
5. After an uncertain commit, read the ledger and digest before any retry. A matching pointer resolves success. A conflicting revision stops the job for reconciliation. After a transient failure, allow two retries with delays of one and four minutes while the deadline permits.

```sql
-- Illustrative predicate inside the transaction. The caller verifies the affected row count.
UPDATE publication_ledger
SET batch_id = @new_batch, revision = revision + 1,
    committed_at = CURRENT_TIMESTAMP(), output_digest = @digest
WHERE market = @market AND planning_day = @day
  AND revision = @expected_revision AND batch_id IS NULL
```

Corrections use a separate approved path with a matching prior batch and revision. To roll back, restore the last verified pointer through that path. A previous day's forecast retains its original date. If no prior batch exists, show unavailable.

## Observable invariants

Store market, release ID, expected count, distinct count, source revision, status, elapsed time and error class in structured logs. Keep sales payloads out. Retain staging for seven days and publication evidence for 90 days in this example, subject to the data owner's decision. Preserve artifacts referenced by any active rollback or incident hold.

---

[Next · Decisions](decisions.md)
