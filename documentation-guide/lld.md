# Low-Level Design (LLD): Enterprise Reference

[Guide index](README.md) · [HLD](hld.md) · [ADR](adr.md) · [NFR](nfr.md) · [RTM](rtm.md)

## 1. Purpose and implementation boundary

An LLD turns an approved HLD component boundary into precise behavior that developers can implement, reviewers can compare with intent, and operators can diagnose. It specifies operations, field meanings, validation, identity, state transitions, transaction boundaries, concurrency, errors, migrations, telemetry and tests. It should eliminate consequential ambiguity without duplicating source code or replacing machine-readable contracts.

Link to versioned OpenAPI/protobuf/event schemas, SQL/data models, IaC, model signatures and test suites. The LLD is an index and design contract; the implementation is authoritative for current behavior only when it is reviewed against and updates the approved design. Link parent SAD/HLD, requirements, ADRs, NFRs, threat model, RTM and release version.

## 2. Ownership and change control

Record component and implementation owner, data steward, security reviewer, operational owner, document ID/version/status, code path, release, approval date and revision history. An unresolved decision has an owner and closure condition; avoid ownerless “TBD”.

For a behavioral change, identify affected consumers, schemas, stored records, data migrations, compatibility period, deployment order, rollback/roll-forward feasibility, operator action, tests and communication. A code change that alters semantics without updating contract documentation is design drift. Preserve the baseline for each deployed release.

## 3. Modules, lifecycle and operation inventory

Describe modules, responsibility, call direction and dependency boundary. Separate domain behavior from transport and vendor-specific adapters where useful. Specify process/thread model, initialization, readiness, graceful shutdown, draining, cancellation, background work and resource limits when they affect correctness.

For each operation document: stable ID, caller, purpose, preconditions, authorization, inputs/outputs, state read/written, side effects, transaction boundary, timeout, idempotency, errors, telemetry, and verification. A stateful workflow should have a state diagram with allowed transitions, actor, trigger, durable update, timeout, terminal state and recovery after partial failure.

## 4. Exact contract semantics

### HTTP/RPC

Link the schema and define method/path, headers, authentication, authorization scope, payload limits, validation, pagination, rate limit, deadline, response, stable error shape, retryability, versioning and deprecation. Include examples for success, boundary and invalid input. Errors should not reveal stack traces, secrets, sensitive payloads or internal topology.

### Events and jobs

Define event ID, source/type, subject, occurrence time, schema version, correlation and causation IDs, partition key, ordering, delivery semantics, retention, replay permission, duplicate policy, poison-message action and owner. State how unknown event versions are treated. A replay must be attributable and cannot silently repeat an irreversible effect.

### Data and model contracts

For each field specify type, unit, precision, allowed values, null/absent/empty behavior, timezone, default, provenance and sensitivity. For ML inference, specify feature names/types/units, preprocessing ownership, model and artifact version, output meaning, threshold owner, calibration semantics if used, batch behavior, resource/timeout budget and fallback. Tie preprocessing and model version together where mismatch changes meaning.

## 5. Validation and business rules

Define validation layers and ownership: parsing, schema/type, domain invariants, cross-field consistency, authorization/tenant scope, freshness and business decision. State whether invalid input is rejected, quarantined, accepted with warning or sent for human review. Document deterministic evaluation order only when it is part of the contract.

Use explicit identifiers and units; specify canonicalization, rounding, date boundaries, time zones, locale, case sensitivity, numeric bounds, maximum string length and duplicate resolution. Distinguish unknown, not applicable, withheld and genuinely missing values where those meanings differ. Sentinels must not collide with valid values.

## 6. Persistence, transactions and lifecycle

For every table/object/cache/state record document logical and physical key, uniqueness, relationships, indexes/partitioning rationale, read/write patterns, consistency, owner, retention, archival, deletion, encryption, backup and restore. State which record is authoritative when stores disagree.

Describe atomic boundaries. For cross-service work, specify outbox/inbox, idempotent consumer, saga or compensation. Identify partial-commit states and reconciliation mechanism. Migration plans should define expand/migrate/contract phases; old/new version compatibility; backfill rate and checkpoint; validation; locks/downtime; rollback feasibility; and removal criteria. Follow deletion through derived tables, caches, search/vector indexes, features, exports and backups according to policy.

## 7. Identity, privacy and threat controls

Distinguish end-user authentication, delegated authority, workload identity and service authorization. Name principals and minimum scopes; specify tenant/resource isolation, deny behavior, audit event, expiry and emergency revocation. Describe secret retrieval, rotation and certificate renewal without putting actual secrets in documentation.

Classify each field and define permitted storage, transform, display, cache, log, export and training use. Specify masking/redaction, encryption, key owner, retention and deletion. Review relevant threats: injection, confused deputy, replay, privilege escalation, insecure deserialization, SSRF, path traversal, supply-chain compromise and denial of service.

For LLM/agent systems, specify source permissions at retrieval time, tenant filters, trust labels for retrieved content, prompt/version, model route, tool allowlist, authorization for every tool call, structured output validation, approval thresholds, maximum steps/tokens/cost, audit minimization and stop behavior. Treat retrieved content and model output as untrusted. Output does not itself authorize a write, payment, message or external action.

## 8. Concurrency, idempotency and resilience

Define idempotency key scope, retention and payload binding. Same key plus same semantic request should yield the documented prior outcome; same key with changed content should have an explicit conflict behavior. Persist key and side effect atomically where possible. State how concurrent duplicate requests are serialized and how key expiry affects delayed retries.

Set an end-to-end deadline and allocate budgets to dependencies. Specify connect/read/write timeout, cancellation propagation, retryable errors, bounded attempts, exponential backoff/jitter and total elapsed time. Never retry a non-idempotent side effect blindly. Avoid retries at multiple layers causing amplification. Define circuit-breaker threshold and reset, bulkhead, queue backpressure, fallback, degraded-state indicator and recovery test.

## 9. Errors, observability and operator hooks

Use stable error categories: caller invalid, unauthenticated, unauthorized, conflict, throttled, dependency unavailable/timeout, partial completion, policy block and internal defect. For each say response code, caller retry action, operator action, audit/telemetry record and safe user message. Preserve protected diagnostic details with correlation IDs, not in public responses.

Define structured logs, metrics, traces and audit records. Include operation ID, component, release, environment, dependency outcome/duration and correlation, while excluding secrets, raw sensitive content and high-cardinality IDs from metric labels. For async systems expose queue depth, oldest age, attempts, dead-letter count, lag and completion. ML/LLM systems may expose model/prompt version, feature freshness, schema rejection, retrieval coverage, evaluation/safety outcomes, cost, timeout and human override with privacy-aware sampling.

Specify liveness, readiness and startup semantics. Define safe operator actions to pause intake, drain, replay, disable a feature, shift traffic, rotate credentials or invoke fallback. Link each action to authorization, expected impact and runbook.

## 10. Performance and secure delivery

Benchmark representative payload and workload distributions, concurrency, cold/warm start, dataset size, model/context size, hardware/runtime, duration and repeat count. Report percentile latency, throughput, utilization, errors and correctness. State the target from NFR and variance/measurement method. Document cache key safety, invalidation, TTL, tenant isolation and privacy.

Define dependency pinning, artifact provenance, build identity, scanning, signed artifacts where required, image/package verification, secrets injection, configuration validation and patch ownership. Describe deployment strategy, health gates, rollback and the point at which data migration makes rollback unsafe.

## 11. Verification matrix

| Behavior/risk | Suitable evidence |
|---|---|
| Domain rules and edge cases | Unit/property tests and reviewed examples |
| Producer-consumer compatibility | Schema/contract tests and compatibility report |
| Authorization and tenant boundaries | Negative integration tests and audit inspection |
| Duplicate, race and partial write | Concurrency/fault injection tests and reconciliation |
| Migration and deletion | Upgrade/downgrade or forward-repair test; deletion evidence |
| Dependency outage and overload | Resilience/load test with measured recovery |
| Model or retrieval change | Versioned evaluation set, approval and rollback evidence |
| Production readiness | End-to-end acceptance, dashboards, alerts, runbook and release record |

Include happy path, malformed, boundary, null/missing, duplicate, concurrent, stale version, expired credentials, unauthorized tenant, timeout, partial commit, replay, migration, deletion and rollback. Test records identify code/config/model/data versions, environment and evidence location. Unit-test success alone does not establish release readiness.

## 12. Domain-specific semantics to resolve

- **Financial:** decimal/currency precision, effective versus processing date, posting idempotency, reversals, reconciliation, dual control and immutable audit references.
- **Healthcare:** patient matching, encounter context, units/ranges, provenance, correction history, access reason and downtime reconciliation.
- **Retail/supply chain:** SKU and location identity, unit conversion, event/processing time, late arrivals, inventory reservation, partner replay and traceability.
- **ML/LLM:** feature and prompt version, dataset lineage, signature, evaluation fixtures, vector index and ACL, tool authority, human gate, budget and fallback.

These are design prompts to be validated by domain experts, not universal interpretations.

## 13. Reusable LLD operation template and review

For each operation capture: ID/owner; purpose; parent HLD component; requirement IDs; schema link/version; callers and identities; authorization; preconditions; validation; state and side effects; consistency; idempotency; limits/deadlines; error mapping; telemetry/audit; retry/compensation; security classification; tests/evidence; rollout and migration; runbook link.

Reviewers should be able to implement without inventing external semantics. Confirm schema links, units/null behavior, authorization, state machine, concurrency, error/retry policy, data lifecycle, migration, telemetry, tests, deployment and rollback. Trace high-risk behaviors into the RTM and ensure design, code and evidence all reference the same version.

## Further reading

- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html)
- [CloudEvents](https://cloudevents.io/)
- [OWASP Application Security Verification Standard](https://owasp.org/www-project-application-security-verification-standard/)
- [NIST Secure Software Development Framework](https://csrc.nist.gov/Projects/ssdf)
- [Google SRE Workbook](https://sre.google/workbook/table-of-contents/)
