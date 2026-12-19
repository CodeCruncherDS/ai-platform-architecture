# High-level design · Answering and acting

[Home](../README.md) · [LLMOps case](README.md) · [Field guide](../guide.md)

![The model proposes a draft while a separate gate enforces approval and writes](architecture.svg)

## Component responsibilities

| Boundary | Contract | Failure behavior |
|---|---|---|
| Support UI → identity gateway | Authenticated user, tenant, request ID and question | Reject an invalid session. Ignore any tenant asserted in the prompt. |
| Gateway → workflow | Approved request context with a deadline and bounded call count | Stop when the budget expires. No background tool action survives a canceled request. |
| Retrieval → policy service | Live checks on source IDs, revisions and principal before context assembly | On uncertainty, exclude restricted evidence. If current policy is unavailable, deny protected retrieval. |
| Workflow → model gateway | Pinned model, prompt and permitted excerpts | Return a grounded answer or explicit abstention. The model can only propose a structured draft. |
| Workflow → support UI | Citations and separate proposed action | The user can reject, edit or approve. Edits create a new proposal. |
| Approval service → writer | Current policy check, one exact approved action and an execution record | Expired, changed or already consumed approvals cannot cause a new write. |
| Writer → ticket provider | Stable action ID and minimal payload | On uncertain outcome, look up the original receipt before further attempts. |

## Knowledge flow

A background job ingests source revisions, removes expired content, applies permissions metadata and builds a candidate search index. A locked set of queries checks retrieval before a version switch. A rollback may restore the former index structure. It must still apply current document revocations, deletions and tenant policy.

## Request flow and latency

A planning budget for a typical four-second answer reserves 300 ms for identity, 700 ms for retrieval and permission checks, 2,500 ms for model generation and 500 ms for validation and transport. These are engineering allocations. Measure end-to-end p95 directly because component percentiles cannot simply be added to prove an SLO.

Return an answer before requesting approval. Waiting for a person occurs outside the answer latency clock. A later approval creates a separate measured action. Recheck policy at dispatch even if the paused workflow has a valid checkpoint.

## Proposed implementation

| Concern | Pilot choice | What to measure before committing |
|---|---|---|
| Search | A PostgreSQL document catalog with full-text search and a vector index using pgvector. Filter before returning results and recheck each source against current policy. | Recall by tenant and language, revocation lag and time to rebuild an index |
| Orchestration | LangGraph inside a FastAPI service. Keep approved action records in a separate transactional store with a unique tenant and action key. | Resume behavior after restarts and contention for the same action |
| Model serving | A gateway to an approved metered endpoint for the cost example. Benchmark a self-hosted vLLM endpoint separately. | Output quality, request concurrency and token spend versus actual GPU operating hours |
| Evaluation | Store versioned evaluation results and release metadata in MLflow. Use OpenTelemetry spans for gateway, retrieval, model and tool calls. | Trace completeness, redaction, overhead and the ability to identify the first failing stage |

A self-hosted comparison needs GPU hours, utilization, standby capacity, maintenance and operator time. Do not add metered token charges to the same self-hosted workload unless a paid fallback actually handles traffic.

## Production signals

Join request, release and action IDs without logging raw prompts or private excerpts. Measure retrieval misses, grounded answers, abstentions, latency, model spend, denied actions, unresolved receipts and duplicate writes separately. Page immediately on confirmed unauthorized data use or duplicate effects. Investigate a quality regression by comparing the same evaluation set on both release manifests.

---

[Next · LLD](lld.md)
