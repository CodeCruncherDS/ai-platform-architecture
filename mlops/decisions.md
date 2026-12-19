# Architecture decisions · Forecast platform

[Home](../README.md) · [MLOps case](README.md) · [Field guide](../guide.md)

## M-01 · Score in daily regional batches

**Proposed by** Platform lead. **Affected requirements** M-F2, M-N1, M-N3.

Buyers make one decision per day. The platform receives three complete market snapshots. Compare the same 210,000 output rows under three operating models.

| Option | Deadline and failure behavior | Operating consequence |
|---|---|---|
| One global batch | Simple orchestration. One late feed can delay all markets. | Fewer jobs, larger incident scope |
| Independent regional batches | Markets finish independently and rerun only their failed work. | Requires separate publication keys and dashboards |
| Online prediction endpoints | Can answer individual requests quickly. Still need a complete snapshot for buyers. | Adds serving capacity, version consistency and partial-response handling |

**Decision.** Use one reusable job definition, separate market runs and an atomic pointer for each market-day. Give buyers a single read interface.

**Downside.** Regional releases can have different freshness. Display origin time per market and prevent an unmarked global export that mixes dates. Revisit if intraday replenishment requires sub-hour updates.

## M-02 · Pin the approved version at scheduling time

**Proposed by** ML lead. **Affected requirements** M-F3, M-F4, M-N5.

An operator can move a registry alias during a lengthy run. Resolving it in every worker can mix versions. Copying model files into each job image also fixes identity, but forces an image build for each retraining event.

**Decision.** Resolve the approved registry reference once. Store the numeric version, artifact identity and the feature and runtime revisions together. Workers read only that frozen manifest. A new version requires a new release review.

**Downside.** Old versions and compatible runtimes must survive until replay and rollback windows close. Track active references before deletion. Revisit if a regulatory retention change or substrate migration makes historical execution impossible.

**Challenge for a reviewer.** Moving an alias back can influence tomorrow's run. It cannot correct a forecast already read by buyers. That requires a controlled publication correction and a downstream notification.

---

[Next · Cost](cost.md)
