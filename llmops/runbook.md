# Runbook · Ticket submission timed out after approval

[Home](../README.md) · [LLMOps case](README.md) · [Field guide](../guide.md)

**Symptom.** The specialist clicked Submit for `act-204`. The assistant timed out. The ticket may already exist. Treat the outcome as unknown until the authoritative provider resolves it.

## Contain and communicate

1. Mark the action UNKNOWN and block further submission for the same operation. Preserve the action ID and tenant. Do not ask the user to click again.
2. If the issue affects several users, pause the writer for that tenant and notify the integration lead. A confirmed duplicate or unauthorized effect triggers immediate incident command and security review.
3. Use the restricted audit view to check the approval time, actor, payload revision, policy version and dispatch record. Keep ticket text and user messages out of the incident channel.

> We are checking whether the service desk received your request. Please do not resubmit. We will confirm the ticket reference or contact you with the next step within 15 minutes.

## Decision table

| Provider or audit finding | Safe next action |
|---|---|
| One receipt matches the original tenant, action and payload | Record SUCCEEDED and return the existing ticket number to the authorized specialist. |
| Provider reports no receipt but replication might be delayed | Keep UNKNOWN. Retry the read-only lookup after one minute and again after five. Escalate to provider support if uncertain at 15 minutes. |
| Provider definitively confirms no effect | Recheck current identity, exact payload, approval and provider deduplication. A controlled retry can use the original key only if all checks pass. |
| Approval expired, actor changed or payload differs | Require a new review once the old outcome is resolved. No replay with modified fields. |
| Multiple receipts, tenant mismatch or unapproved action | Disable the writer, preserve restricted evidence and notify incident command. Only an authorized support owner can decide how to correct external records. |
| Local action history is unreliable | Invoke the [recovery plan](recovery.md). Do not reconstruct approvals from chat messages. |

## Separate alert · An answer exposes restricted evidence

Stop the affected retrieval path immediately. Disable dependent response caches and suppress the affected index revision. Preserve redacted references for authorized investigators. Determine scope with the security lead. Restore only after a permitted query succeeds and the other-tenant and revoked-source checks fail closed. A prompt edit alone cannot restore access controls.

## Close and learn

Reconcile local state with the receipt, verify one external effect or documented absence, confirm the user received the outcome and clear the unresolved-action alert. Keep an incident open for unexplained duplicates or access failures. Add the exact timing pattern as a regression case before re-enabling the affected capability.

---

[Next · Traceability](traceability.md)
