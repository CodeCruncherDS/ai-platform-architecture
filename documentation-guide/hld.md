# High-Level Design (HLD): Enterprise Reference

[Guide index](README.md) · [SAD](sad.md) · [LLD](lld.md) · [NFR](nfr.md) · [RTM](rtm.md)

## 1. Purpose, boundaries and authority

An HLD translates the approved solution direction into a coherent system shape: major components, trust and ownership boundaries, interactions, data movement, deployment zones and failure behavior. It gives delivery teams a basis for planning and interface ownership; lets security, data, operations and finance review consequences; and gives LLD authors stable boundaries from which to derive exact contracts.

The HLD answers **what parts exist, why they are separated, how they collaborate, where they run, what they depend on, and what happens when a path fails**. It does not replace code, schemas, IaC, threat models or low-level contracts. Link to these versioned sources.

Name the HLD owner, component owners, data owner, security and operational reviewers, approval authority, status, version, date, related SAD/ADR/requirement IDs, and implementation release. Useful states are Draft, In review, Approved for delivery, Superseded and Retired. Approval establishes that the reviewed boundaries and assumptions are acceptable; it does not claim every detail is implemented.

## 2. Establish context before drawing components

Identify primary actors, initiating systems, external services, system of record and the boundary of the solution. For each external dependency state its owner, direction of initiation, identity, data exchanged, contract, latency/freshness expectation, failure mode, support escalation and exit or substitution path. Mark organizational and trust boundaries, tenant boundaries, regulated zones and data residency constraints.

Create separate views for separate questions: a context view for stakeholders; logical components and responsibilities; data movement and trust; deployment/network topology; and a critical interaction sequence. Diagrams need a scope, legend, owner, version, stable IDs and prose that explains important paths. Avoid merging business workflows, cloud icons, network segments and data lineage into a single unreadable picture.

## 3. Component catalog and ownership

A component is a logical responsibility, not automatically a process, vendor resource or team. Identify the deployable unit separately where it affects isolation, scaling, deployment or blast radius. Each component should have a primary owner for behavior and support.

| Field | Design content |
|---|---|
| ID / name / purpose | Stable identifier, capability and outcome |
| Owner and support | Build owner, on-call team and escalation path |
| Inputs and outputs | Conceptual data shape, producer/consumer and source of truth |
| Dependencies | Required/optional, owner, contract, quota, failure semantics |
| State | Authoritative store, cache, consistency, retention and deletion |
| Identity and trust | Principal, authorization scope, network zone and secrets |
| Scale | Rate, concurrency, volume, growth, burst and sizing evidence |
| Resilience | Deadline, retry owner, backpressure, fallback and recovery |
| Signals | Business and technical telemetry, alert and runbook |
| Lifecycle | Build, promote, migrate, deprecate, retain and retire |

Clarify ownership of shared concerns: schema evolution, deduplication, business-rule enforcement, retries, audit logging, data correction, model selection and feature flags. Ambiguous ownership produces duplicated checks, inconsistent meanings and gaps during incidents.

## 4. Critical flows and contracts

For each major user journey or batch flow, record trigger, sequence, caller, authorization checks, data classification at each boundary, correlation identity, expected latency class, durable state, terminal outcome and failure behavior. Distinguish synchronous request/response from queue/event, stream, schedule and human approval. Link exact API/event/SQL/model schemas in the LLD.

For asynchronous interfaces specify event ID, schema version, ordering/partition needs, delivery semantics, duplicate handling, retention, replay authorization and dead-letter ownership. At-least-once delivery requires duplicate-safe consumers. Precisely scope any exactly-once claim. For pipelines specify source checkpoint, raw preservation, transformation lineage, quality gates, late data, reconciliation, deletion propagation and freshness objective. Job success does not prove the business data is complete.

## 5. Logical architecture view

Use this view to show responsibilities without binding to one vendor implementation.

```mermaid
flowchart TD
  U["User or calling system"] --> I["Ingress, identity and policy"]
  I --> S["Business services"]
  S --> Q["Queue or orchestration"]
  Q --> W["Workers and model services"]
  W --> D["Governed data and feature stores"]
  S --> O["Telemetry, audit and operations"]
```

Annotate which links are synchronous, which are durable, where authorization occurs, and which component owns retries. Data stores should show system-of-record status and classification. The model and retrieval path should make versioning and access filtering visible when relevant.

## 6. Data architecture

For each data domain identify owner/steward, authoritative source, permitted purpose, classification, producer/consumer, schema, quality rules, lineage, freshness, retention, deletion, region, replication, backup and access policy. Identify reference/master data, derived data, caches, search/vector indexes, features, logs and model artifacts distinctly. Define correction and deletion flow across derived stores.

State consistency expectations at the boundary: strong, eventual, bounded staleness, ordered or best effort, plus what consumers do when the bound is exceeded. Specify event-time versus processing-time, timezone, units, precision, null semantics and canonical identifiers with domain owners. Define reconciliation controls for duplicated, dropped, late or contradictory records.

## 7. Deployment, network and identity view

Separate logical design from deployment topology. Show environments, zones, regions, public/private ingress, egress, DNS, certificates, private links, service identities, key management, data residency, administrative access and failure domains. Mark where sensitive content is decrypted, cached, exported, logged and backed up. Identify shared platform dependencies that could defeat apparent zone independence.

Describe build-once promotion, artifact provenance, environment-specific configuration, policy gates, approvals, rollback and secret injection. State test-data restrictions, identity isolation and production access controls. For each privileged path, identify purpose, approver, audit trail, expiry and emergency revocation.

## 8. Capacity and quality attributes

Capture workload assumptions with source and owner: normal/peak rates, concurrency, batch size, user count, data size, model/context size, retention, growth, seasonality and burst duration. Explain sizing approach, benchmark environment, quotas, bottlenecks, scale trigger and headroom. A resource count without workload and evidence is not a capacity design.

For each critical dependency state deadline budget, timeout, retry location and limit, circuit/fallback behavior, backpressure, degraded mode, data-loss risk and recovery condition. Avoid multiplicative retries. Define queue age and saturation response. Tie architecture controls to NFR IDs and SLOs rather than asserting “highly available.”

Operational visibility includes latency, traffic, errors and saturation plus correctness: freshness, completeness, reconciliation deltas, quality rejections and user outcomes. ML/LLM paths may add model and prompt version, evaluation, retrieval provenance, safety results, token spend, human overrides and drift indicators. These measures are signals, not proof of fitness.

## 9. Security, privacy and AI controls

Map sensitive data flows and threat-model findings to design controls. Document workload identity, user delegation, authorization at every service boundary, tenant isolation, secret handling, encryption/key ownership, audit, retention, masking, export and deletion. State egress policy and supplier access. Avoid generic statements such as “secure” or “encrypted” without the actual scope and control owner.

For model/agent systems identify model/data provenance, registry and promotion boundary, evaluation gates, endpoint isolation, retrieval ACL enforcement, prompt injection threat treatment, tool allowlists, per-tool authorization, approval thresholds, action limits, content logging policy, human override, safe stop and rollback. Retrieved text must remain untrusted input; model output alone must not confer execution authority.

## 10. Failure analysis and operational handoff

Build a failure matrix with initiating condition, customer impact, detection, automatic response, operator action, recovery proof and owner. Include dependency timeout, quota exhaustion, region loss, credential expiry, bad schema, corrupt data, duplicate event, queue backlog, model unavailable, unsafe output, compromised secret and failed deployment where relevant.

| Failure | Design question |
|---|---|
| Producer outage | Can work queue, expire, or be safely rejected? |
| Consumer backlog | What is the oldest acceptable item and how does backpressure work? |
| Partial write | Which state is authoritative; what reconciles or compensates? |
| Bad release | Can traffic shift back, or is forward repair required after migration? |
| Sensitive-data exposure | How are access revoked, evidence preserved and affected copies found? |
| Model/provider outage | Is there a safe fallback, pending state, human route or stop condition? |

Handover is complete when operators have dashboard, alert owner, runbook, access, recovery steps, escalation route, capacity limits, maintenance windows, known risks and tested release/restore procedures. Link DR and runbooks to exact component names and versions.

## 11. Decisions and change impact

Keep an assumptions register, dependency register, risks, open questions and decision links. Every unresolved item needs owner, due date or trigger, impact if unanswered and closure evidence. Record long-lived architectural choices in ADRs with alternatives and consequences.

Changes to interface, trust boundary, data classification/purpose, critical dependency, availability target, RTO/RPO, cost envelope or ownership should trigger impact review across SAD, HLD, LLD, ADR, NFR, TCO, DR, runbooks, RTM and verification. Preserve the approved baseline and document migration or compatibility.

## 12. Review checklist and reusable outline

A review is ready when reviewers can identify component owner and support, contracts and data sources, trust boundaries, workload evidence, failure behavior, control mapping, open decisions, migration sequence and acceptance evidence. Confirm names and versions match between diagrams, schemas, tests and telemetry; NFR targets are measurable; topology supports recovery claims; costs reflect the shown topology; and every critical requirement has a verification path.

Suggested outline: document control; executive purpose and scope; actors/context; principles and ADR links; logical components; flow and data diagrams; component catalog; interface inventory; data ownership and lifecycle; identity/network/deployment; capacity and quotas; resilience matrix; security/privacy; observability/support; migration; risks/dependencies/open decisions; NFR/RTM links; approval record.

## Domain review prompts

- **Financial services:** critical operations, transaction integrity, unsettled-work reconciliation, maker-checker authority, third-party concentration, audit, data location and impact tolerance.
- **Healthcare:** patient identity, clinical workflow, downtime method, provenance, correction propagation, privacy, safety escalation and access evidence.
- **Retail/supply chain:** SKU/location/time semantics, peak loads, partner contracts, event ordering, returns, reconciliation and traceability.
- **AI/ML:** training/feature lineage, model release, retrieval permissions, evaluation, drift, human authority, GPU/token quotas and rollback.

Prompts require domain-owner validation; they are not compliance determinations.

## Further reading

- [Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/)
- [Google Cloud Architecture Framework](https://cloud.google.com/architecture/framework)
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html)
- [C4 model](https://c4model.com/)
- [OpenAPI](https://spec.openapis.org/oas/latest.html) · [CloudEvents](https://cloudevents.io/)
