# Supporting documents across the software lifecycle

[Documentation guide](README.md)

Use these documents when they support a decision or transfer responsibility. This is a suggested sequence. Requirements, traceability, cost and risk evolve throughout delivery.

[How to adapt these examples to your industry](industry-practices.md)

## 1. Discovery and scope

**Project charter.** Identifies the sponsor, outcome, scope boundaries, budget authority, milestones and decision rights. It establishes who can authorize work and resolve scope disputes.

- **Writing check · Banking** — Identify the critical operation, affected customers and who can accept disruption during transition.
- **Review evidence** — Sponsor-approved scope and tolerance assumptions.

**Business Requirements Document (BRD).** Describes the current process, stakeholder needs, business rules, measurable outcomes and constraints. It lets reviewers assess whether a proposed investment addresses the original problem.

- **Writing check · Retail** — Separate lost demand from unavailable stock. Agree how seasonality and returns affect the business baseline.
- **Review evidence** — A baseline calculation with source dates and exclusions.

**Product Requirements Document (PRD).** Describes users, journeys, prioritized capabilities, exclusions, acceptance criteria and success metrics. It translates a business need into behavior that users can evaluate.

- **Writing check · Healthcare** — Map primary users, shift handoffs and exceptions when information is unavailable.
- **Review evidence** — A workflow reviewed by frontline users.

**Feasibility assessment.** Records uncertain assumptions, available options, evaluation method, evidence and remaining unknowns. It supports a decision to proceed, change direction or stop before committing significant resources.

- **Writing check · AI services** — Compare with the current manual process on representative cases. Agree on a stopping rule before evaluating results.
- **Review evidence** — A reproducible benchmark with errors by user group.

## 2. Requirements and governance

**Functional requirements specification.** Defines actors, triggers, inputs, business rules, expected outputs, exceptions and acceptance criteria. Pair each behavior with applicable [quality requirements](nfr.md) and add its ID to the [RTM](rtm.md).

- **Writing check · Payments** — Define successful, rejected, pending and reversed outcomes, including behavior when confirmation arrives late.
- **Review evidence** — A state table with allowed transitions and acceptance examples.

**RACI matrix.** Maps activities to those responsible for execution, accountable for the outcome, consulted for input and informed of the result. It is particularly useful for approvals and operational handovers.

- **Writing check · Healthcare** — Distinguish clinical approval, technical restoration and reconciliation ownership across shifts.
- **Review evidence** — Named primary and alternate decision makers for each activity.

**Risk and dependency register.** Captures likelihood, impact, warning signals, mitigation, residual exposure, dependency providers, deadlines and owners. Distinguish a potential risk from an issue already affecting delivery.

- **Writing check · Banking** — Identify common providers across services, substitute arrangements and the last safe escalation time.
- **Review evidence** — Dependency map and tested fallback contacts.

## 3. Design and control

**Data contract.** Defines producer and consumers, field types, units, identifiers, quality checks, freshness, permitted uses and schema evolution. It gives both sides an agreed basis for detecting and resolving incompatible changes.

- **Writing check · Retail** — Define lot, location, unit, event time, arrival time and correction ownership at every handoff.
- **Review evidence** — Sample event and rejection rules for missing identifiers.

**Interface specification.** Describes operations, request and response formats, error behavior, permissions, timeouts, retries and compatibility. It allows consumers to integrate independently of internal implementation.

- **Writing check · Payments** — Agree on retry identity, status lookup, timeout behavior and compatibility across clients.
- **Review evidence** — Contract tests for a repeated request and a changed payload.

**Threat model.** Identifies protected assets, actors, trust boundaries, misuse scenarios, safeguards, verification and remaining exposure. It gives reviewers a way to challenge unsafe assumptions before release.

- **Writing check · Multi-tenant SaaS** — Map tenant boundaries, administrative access and the effect of a policy service outage.
- **Review evidence** — Access-control diagram and denial test results.

**Privacy assessment.** Records the purpose of collecting personal information, data flows, permitted access, retention, deletion and outstanding review decisions. It helps identify unnecessary collection and handling risks.

- **Writing check · Healthcare** — Identify data purpose, secondary uses, retention and who can access exports, backups and logs.
- **Review evidence** — Data inventory and approval of remaining privacy questions.

## 4. Verification and acceptance

**Test strategy and test plan.** The strategy defines risk priorities, test levels and coverage goals. The plan identifies specific cases, datasets, environments, owners, entry and exit criteria and when execution will occur. Preserve actual results separately.

- **Writing check · Manufacturing** — Separate the strategy for handling disruption from the plan for exercising each failure. Include delayed and out-of-order events.
- **Review evidence** — Scenario list, test environment and explicit exit conditions.

**User acceptance testing (UAT) report.** Captures representative user tasks, expected outcomes, observations, unresolved defects and the business owner's decision. Technical tests alone may miss a workflow users cannot complete.

- **Writing check · Retail** — Ask store and warehouse users to verify partial fulfillment, cancellations and returns alongside ordinary orders.
- **Review evidence** — Role-specific outcomes and unresolved business objections.

**Operational readiness review.** Checks support ownership, alerts, capacity, dependencies, recovery evidence, access and escalation routes. It exposes gaps between a working build and a service that people can operate.

- **Writing check · SaaS** — Confirm support coverage in each region, alert ownership, capacity headroom and readiness of fallback dependencies.
- **Review evidence** — A dated rehearsal and exception log.

## 5. Deployment and transition

**Release manifest.** Identifies the exact build, dependencies, configuration, schema revisions and approved artifacts. It supports reproducibility and makes the scope of a rollback clear.

- **Writing check · AI services** — Capture the model, prompt, retrieval index, policy, evaluation set and compatible runtime as one release.
- **Review evidence** — An immutable version list linked to evaluation results.

**Deployment and rollback plan.** Defines prerequisites, change window, rollout stages, health checks, abort thresholds, rollback authority and data reconciliation. A previous software version may no longer understand a changed schema, so verify compatibility before release.

- **Writing check · Banking** — Check reconciliation, in-flight transactions and schema compatibility before permitting rollback.
- **Review evidence** — Cutover timeline and a rehearsed stop decision.

**Change record.** Collects impact, risk assessment, affected users, release identity, evidence, approvals and the implementation outcome. It links the decision to proceed with what was actually changed.

- **Writing check · Healthcare** — Identify affected workflows, the maintenance window, staff notification and the contingency if work runs over.
- **Review evidence** — Approval, communication record and actual completion time.

**Hypercare and support handover plan.** Defines the period of heightened monitoring after launch, responsible teams, review cadence, known issues, escalation routes and exit criteria. It prevents support ownership from becoming ambiguous after delivery.

- **Writing check · Retail** — Cover a complete operational cycle including closing, returns and next-day reconciliation before ending heightened support.
- **Review evidence** — Daily defect trend and named support acceptance.

## 6. Operations and retirement

**Monitoring and alert catalog.** Maps each signal to its source, threshold, observation window, severity, owner and [runbook](runbook.md). A useful alert points to a decision an operator can make.

- **Writing check · SaaS** — Check user-visible errors by region and tenant size. Decide how to handle low-volume periods and absent telemetry.
- **Review evidence** — Example alerts linked to tested operator actions.

**Incident review or postmortem.** Records impact, timeline, detection and response gaps, contributing conditions and corrective actions with owners and due dates. Its value comes from verifying that follow-up work reduces recurrence.

- **Writing check · Payments** — Separate detection time, customer impact, unresolved balances and recovery. Assign owners to corrective tests.
- **Review evidence** — Reconciled incident timeline and closure evidence.

**Decommissioning plan.** Identifies remaining consumers, migration checks, retention obligations, data disposal, access revocation and cost closure. The service owner verifies that retirement has removed dependencies and ongoing charges.

- **Writing check · Manufacturing** — Check remaining traceability queries, downstream consumers, archive readability and access revocation before shutdown.
- **Review evidence** — A successful historical lookup and retirement sign-off.
