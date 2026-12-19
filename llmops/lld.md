# Low-level design · Evidence, authorization and action state

[Home](../README.md) · [LLMOps case](README.md) · [Field guide](../guide.md)

## Retrieval and response contract

The gateway derives tenant and actor from a verified session. It rejects a user-supplied tenant override. A chunk carries `tenant_id`, `document_id`, `revision`, `chunk_id`, `policy_ref`, `effective_at` and a deletion marker. Retrieve only within the authorized scope. Recheck live policy and revision before presenting up to five chunks to the model and again before displaying citations.

Example response to a synthetic support request:

```json
{
  "request_id": "q-104",
  "release": "assist-r8",
  "status": "answered",
  "answer": "Report the damaged keyboard to the service desk.",
  "citations": [{"document_id":"equipment","revision":7,"chunk_id":"c12"}],
  "proposal_id": "act-204"
}
```

A citation must resolve to an allowed excerpt used in this request. A reference check proves membership. Claim support requires separate evaluation. Return `abstained` for insufficient evidence, `denied` for unauthorized access and `unavailable` for a dependency outage. A technical error cannot count as a valid abstention.

## Ticket action contract

```json
{
  "action_id": "act-204",
  "tenant": "demo-a",
  "actor": "operator-7",
  "tool": "create_ticket",
  "payload": {"queue":"equipment","title":"Replace keyboard"},
  "policy_version": "access-12",
  "approved_at": "2026-09-14T10:00:00Z",
  "expires_at": "2026-09-14T10:10:00Z"
}
```

This illustrates trusted server state. Do not accept the approval record from a model or client. Store an immutable copy of the validated fields with the approval and show exactly those fields to the user. Use a server-issued action ID. A changed payload or policy requires a new review. Reject additional fields. Allow only known queues and a trimmed title of 1–120 characters. Approval is valid at or after approval time and strictly before expiry.

## State machine

| Current state | Event | Durable result |
|---|---|---|
| DRAFT | Actor approves the displayed payload | APPROVED with a ten-minute expiry |
| DRAFT or APPROVED | User edits or rejects | CANCELLED. An edit produces a new action ID. |
| APPROVED | Expiry, policy change or revoked access | BLOCKED. No dispatch. |
| APPROVED | Current identity, tool, exact fields and policy pass | Atomically claim the unconsumed action and persist a dispatch record. Only one worker can win. |
| DISPATCHING | Provider returns a receipt | SUCCEEDED. Persist provider ticket ID before acknowledging the user. |
| DISPATCHING | Timeout or worker crash | UNKNOWN. Query the provider with the same tenant and action ID. |
| UNKNOWN | Receipt found | SUCCEEDED. Return the existing ID without submitting another ticket. |
| UNKNOWN | No authoritative answer | Keep the action unresolved and escalate. Never invent a fresh key. |

A validated provider response confirming no effect permits a controlled retry only under the same deduplication key, a still-valid approval and fresh policy checks. Otherwise require a new approval after confirming no effect. A local unique constraint alone cannot prevent external duplicates after a timeout. Without provider support, keep the integration draft-only.

## Execution limits and logging

Bound a request to one retrieval pass, one optional rerank and at most two generation calls within eight seconds. An approval pause persists a minimal reference to the proposed action. Resume by looking up the durable record. Place external writes behind the separate writer so replaying a graph node cannot reissue an action.

Record request ID, action ID, decision reason, model and prompt versions, policy revision, retrieved identifiers, token counts, elapsed time and provider receipt in the appropriate restricted audit stores. Redact query text and ticket content from routine logs. Review access and retention before collecting samples.

The [local approval exercise](../examples/README.md) checks a subset of this policy in memory. It does not implement session authentication, storage transactions or a ticket provider.

---

[Next · Decisions](decisions.md)
