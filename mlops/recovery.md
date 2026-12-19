# Disaster recovery · Restore publication without two writers

[Home](../README.md) · [MLOps case](README.md) · [Field guide](../guide.md)

**Trigger.** The primary region cannot reliably read the ledger or accept controlled writes. The incident commander and platform lead may declare disaster recovery. For one invalid input, stay in the [market runbook](runbook.md).

**RTO** 120 minutes from disruption until a verified regional publication is available. **RPO** 15 minutes for the publication ledger and audit journal. The daily 06:00 deadline remains independent. Restoring on time for DR can still mean a failed business delivery.

## What must survive

| State | Recovery design | Validation before use |
|---|---|---|
| Approved manifest, model, features and runtime | Copy to a separate approved failure domain before activation. Keep the previous compatible version. | Resolve every pinned reference and match its expected digest. |
| Ledger and audit events | Journal changes to a separately protected recovery store. Target five-minute replication and probe lag independently. | Compare last verified event time with disruption. Inspect gaps and conflicts before writes. |
| Sales snapshots and roster | Replicate the accepted input revision before allowing the related publication. Rebuild derived features. | Match roster, revision, schema and counts. |
| Jobs, identities and alert routes | Recreate from reviewed infrastructure definitions with region-specific service identities. | Confirm isolation, denied cross-market reads and working alert delivery. |

## Recovery sequence and time budget

| Elapsed target | Responsible role | Action and stop condition |
|---|---|---|
| 0–10 min | Incident commander | Identify the last healthy time, announce impact, disable scheduled writes and fence the primary. Stop if exclusive control is uncertain. |
| 10–35 min | Platform engineer | Restore infrastructure and read-only access in the approved secondary location. Check identity and dependencies. |
| 35–60 min | Data steward | Restore ledger and journal, measure the gap and compare the latest manifests with immutable outputs. Quarantine uncertain keys. |
| 60–100 min | ML engineer | Reuse verified staged outputs or replay affected partitions against the pinned snapshot. Do not retrain during recovery. |
| 100–120 min | Planning owner | Validate key sets, date, freshness, access and a buyer read. Enable a single publisher and record the actual recovery time. |

A full 90-minute recomputation may exceed the 40-minute replay budget. Pre-position completed batches and test the worst case. If recovery needs full recomputation, report the likely RTO miss and keep the prior forecast visibly stale. The recovery objective is unproven until the exercise passes.

## Drill and failback

Exercise quarterly and after changes to the publication protocol. For an illustrative disruption at 05:10, a last consistent checkpoint at 04:58 leaves 12 minutes of exposure. A validated publication at 06:45 yields a 95-minute recovery. Both DR objectives pass in this example, while the market-day misses its 06:00 SLO.

Before returning to the primary, pause writes, synchronize the authoritative ledger, compare version digests, test a read-only buyer query and transfer the writer role exactly once. Keep the secondary available for rollback. Capture the timeline, gaps, owners and next drill date.

---

[Next · Runbook](runbook.md)
