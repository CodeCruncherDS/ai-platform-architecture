# Disaster recovery · Restore trust before restoring writes

[Home](../README.md) · [LLMOps case](README.md) · [Field guide](../guide.md)

**Trigger.** A regional outage, damaged action ledger or failed identity dependency prevents reliable operation. The incident commander declares recovery. A single unknown ticket follows the [action runbook](runbook.md) first.

**Service priority.** Restore authorized, read-only answers within 60 minutes of disruption. Conversation checkpoints may be at most five minutes old at disruption. If current permissions cannot be established, return unavailable. Ticket creation has a separate reopening decision and remains disabled until reconciliation completes.

## Recovery dependency order

| Dependency | Recovery method | Proof required |
|---|---|---|
| Identity and current authorization | Validate secondary connectivity to the authoritative source | A permitted read succeeds and revoked and other-tenant reads fail |
| Source revisions and index | Restore a compatible index snapshot. Apply current deletion and permission events before exposure. | Active source revision and authorized citations match the reference |
| Model, prompt and workflow | Load the last approved compatible bundle from an independent copy | Manifest identities match. A known supported query and abstention pass. |
| Conversation state | Restore encrypted checkpoints with monitored replication below five minutes | Latest consistent time within objective. Missing context causes a new session. |
| Action journal and receipts | Reconcile durable action records against provider outcomes and independent audit events | No unresolved dispatches or evidence gaps. Invalidate old approvals on failover. |

A five-minute RPO for conversation context does not authorize losing or repeating five minutes of ticket writes. Require a durable intent record before dispatch. If provider records cannot establish what happened, continue in read-only mode and escalate to the service owner.

## Recovery budget

1. **0–10 minutes** — Disable the writer, isolate the old region and record the first disruption time. Preserve evidence.
2. **10–25 minutes** — Restore identity connectivity, current policy access and the compatible application release. Verify role boundaries.
3. **25–45 minutes** — Recover the search index and checkpoints. Refresh revocations and measure the checkpoint gap.
4. **45–60 minutes** — Test a permitted answer, denied cross-tenant lookup, revoked document and unsupported question. Open read traffic gradually. Keep writes fenced.
5. **After independent review** — Compare provider receipts, reconcile every unknown action, invalidate outstanding approvals and run a controlled synthetic write test in the approved test tenant. Security and support leads jointly authorize reopening.

## Exercise and failback

An outage at 10:00, a usable checkpoint at 09:56 and a verified answer at 10:48 imply a four-minute gap and 48-minute recovery. Both read-path targets pass. A missing receipt at 10:48 still keeps writes disabled.

Exercise quarterly and after policy or ticket-provider changes. For failback, drain new work, verify authoritative state in the original region, synchronize revocations and receipt history, repeat permission tests and transfer writer ownership once. Record actual times, failed controls, corrective work and the next exercise date.

---

[Next · Runbook](runbook.md)
