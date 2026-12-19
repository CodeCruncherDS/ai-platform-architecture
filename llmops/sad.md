# Solution architecture · A support assistant with limited authority

[Home](../README.md) · [LLMOps case](README.md) · [Field guide](../guide.md)

**Status** Proposed reference design. **Accountable role** AI platform lead. **Decision sought** Approve a read-only pilot and define the evidence required for a later write-enabled pilot.

## The central design decision

The organization wants faster support without giving a probabilistic model the authority of a support specialist. Separate the **answer path** from the **action path**. A useful answer may end the interaction without a ticket. A user can decline an action without losing the answer.

A FastAPI service running on Kubernetes authenticates callers through the enterprise identity provider. Retrieval-augmented generation (RAG) supplies current, permitted evidence for each answer. A bounded LangGraph workflow coordinates retrieval, answer generation and draft preparation. A model gateway selects an approved model and enforces call budgets. A separate action service owns the only ticket-creation credential. The model never sees that credential.

## Data and decision flow

1. Ingestion processes approved support documents into versioned chunks with tenant, source, revision, effective date and access policy references. A search service builds a versioned hybrid index. Deletion events invalidate affected entries.
2. Every request carries a server-derived identity. Retrieval applies tenant and permission filters and verifies current access again before using evidence. Unavailable authorization causes a denial or safe fallback.
3. The model receives a small set of allowed excerpts treated as untrusted text. A response validator checks that citations belong to those excerpts. Offline reviewers separately evaluate whether the sources support the claims.
4. The workflow can propose one schema-validated ticket. The user sees the exact payload. Approval is short-lived and bound to the action. An independent service rechecks identity, policy and prior execution before dispatch.
5. An audit store records permission decisions, version IDs and action receipts. Restricted traces omit raw customer content by default. The release manifest links prompt, model, index, policy and evaluation versions.

## Threat and dependency register

| What could go wrong? | Preventive control and signal | Owner and residual risk |
|---|---|---|
| An indexed document contains instructions to call a tool | Interpret excerpts as data. A separate service enforces allowed operations. Audit unexpected tool proposals. | Security lead. A misleading answer can still influence a user. |
| A revoked source remains in an index or cache | Recheck live access before context assembly and response. Purge invalid chunks and dependent caches. | Knowledge owner. A policy outage reduces availability. |
| A plausible answer cites irrelevant content | Score retrieval and claim support separately. Sample disagreements and disputed answers. | Evaluation lead. Rare questions remain underrepresented. |
| A timeout hides a successful write | Durable action record, stable provider key and receipt reconciliation | Integration lead. If provider evidence is unavailable, the case remains unresolved. |
| A model or index change raises cost | Cap per-request work, tag traces by release and compare against control | Platform lead. Smaller contexts can omit evidence. |

## Governance and rollout scope

Use synthetic questions for development and approved redacted fixtures for staging. Separate the index builder, answer runtime, approval service and ticket writer identities. Restrict access by tenant and role. Keep sensitive payloads out of default telemetry. Proposed retention is seven days for redacted traces and 90 days for action audit metadata, pending privacy review.

Launch with citations and abstention only. Validate permission revocation before enabling any writes. The ticket integration remains disabled without provider deduplication, a tested reconciliation path and a named operator. [Design decisions](decisions.md) explain the compromises. [Release criteria](release.md) define the review evidence.

---

[Next · HLD](hld.md)
