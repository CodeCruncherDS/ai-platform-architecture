# Solution architecture · Regional demand forecasting

[Home](../README.md) · [MLOps case](README.md) · [Field guide](../guide.md)

**Status** Proposed reference design. **Accountable role** ML platform lead. **Decision sought** Fund a one-market pilot with a rehearsed rollback and no automatic ordering.

## Business and system boundary

Sales, catalog and promotion systems own source truth. Planning owns the active-series roster and ordering decision. This platform owns point-in-time features, experiments, model versions, scoring and published forecasts. A forecast includes its origin date and an explicit freshness state. Consumers read a documented serving view. They cannot see staging tables.

A single missed region must not invalidate healthy regions. A shared model is acceptable when it passes all market checks. A shared publish transaction across all regions would couple three deadlines. Those constraints lead to **shared training and independent publication**.

## Proposed solution

1. A data workflow snapshots BigQuery sales and catalog data into access-controlled storage. Separate validation jobs compare each market with its expected roster. They preserve rejected revisions for investigation.
2. A weekly Databricks workflow trains candidate models using point-in-time inputs. MLflow records runs and evaluation artifacts. Unity Catalog controls access to registered versions. An authorized reviewer selects an immutable version for the release manifest.
3. A daily scoring job reads the approved manifest once per run. It writes versioned staging results per market. A separate publisher checks the exact key set and commits a pointer in BigQuery. Consumers see only the selected completed batch.
4. A read-only planning view exposes the active version, origin date, model ID and freshness. Monitoring compares the ledger with the schedule. The on-call engineer can stop a single publisher.

The [HLD](hld.md) identifies connections. The [LLD](lld.md) specifies keys and transaction rules. [ADR M-01 and M-02](decisions.md) explain why daily batch scoring and pinned versions fit the workload.

## Identity, environments and governance

Development uses synthetic records. Staging replays an approved masked snapshot. Production uses distinct service identities for ingestion, training, scoring and publication. The trainer cannot activate a release. The publisher can read validated outputs and update the ledger, with no training privileges. Buyers have market-scoped read access. Keep identities short-lived and audit all approval and publication changes.

Record the source revision, feature definition, training window, evaluation report, image digest, model version and approver in a release manifest. Keep immutable snapshots through the agreed replay window. A data steward must approve retention and residency before enabling replication.

## Dependencies and risk register

| Failure or uncertainty | Impact and signal | Owner and response | Remaining exposure |
|---|---|---|---|
| Missing catalog revision | Wrong set of series even if counts match | Steward freezes the roster at cutoff and compares keys | Late assortment changes require correction |
| Feature leakage | Backtest appears stronger than live results | ML lead enforces availability timestamps and locked folds | Corrections can still change historical labels |
| Holiday or launch demand | One market degrades despite an aggregate win | Analyst inspects market and launch slices before promotion | Rare events have little evidence |
| Region unavailable | Missed deadline despite valid training | Operations restores the [recovery set](recovery.md) | A two-hour recovery can exceed today's deadline |
| Cross-cloud transfer or storage growth | Cost per delivery rises | Finance reviews usage and retention monthly | Budget model excludes migration surprises |

## Migration and acceptance

Run alongside the existing export. Compare key coverage, forecast error after labels mature and the planner's ability to identify stale data. Keep the existing export available during the pilot. Retire it only after approval from every consuming team and a restoration exercise. Review the [annual estimate](cost.md), [release conditions](release.md) and [open evidence](traceability.md) before making a funding decision.

---

[Next · HLD](hld.md)
