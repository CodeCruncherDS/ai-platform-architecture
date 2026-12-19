# Supporting documents across the software lifecycle

[Documentation guide](README.md)

Use these documents when they support a decision or transfer responsibility. This is a suggested sequence. Requirements, traceability, cost and risk evolve throughout delivery.

## 1. Discovery and scope

**Project charter.** Identifies the sponsor, outcome, scope boundaries, budget authority, milestones and decision rights. It establishes who can authorize work and resolve scope disputes.

**Business Requirements Document (BRD).** Describes the current process, stakeholder needs, business rules, measurable outcomes and constraints. It lets reviewers assess whether a proposed investment addresses the original problem.

**Product Requirements Document (PRD).** Describes users, journeys, prioritized capabilities, exclusions, acceptance criteria and success metrics. It translates a business need into behavior that users can evaluate.

**Feasibility assessment.** Records uncertain assumptions, available options, evaluation method, evidence and remaining unknowns. It supports a decision to proceed, change direction or stop before committing significant resources.

## 2. Requirements and governance

**Functional requirements specification.** Defines actors, triggers, inputs, business rules, expected outputs, exceptions and acceptance criteria. Pair each behavior with applicable [quality requirements](nfr.md) and add its ID to the [RTM](rtm.md).

**RACI matrix.** Maps activities to those responsible for execution, accountable for the outcome, consulted for input and informed of the result. It is particularly useful for approvals and operational handovers.

**Risk and dependency register.** Captures likelihood, impact, warning signals, mitigation, residual exposure, dependency providers, deadlines and owners. Distinguish a potential risk from an issue already affecting delivery.

## 3. Design and control

**Data contract.** Defines producer and consumers, field types, units, identifiers, quality checks, freshness, permitted uses and schema evolution. It gives both sides an agreed basis for detecting and resolving incompatible changes.

**Interface specification.** Describes operations, request and response formats, error behavior, permissions, timeouts, retries and compatibility. It allows consumers to integrate independently of internal implementation.

**Threat model.** Identifies protected assets, actors, trust boundaries, misuse scenarios, safeguards, verification and remaining exposure. It gives reviewers a way to challenge unsafe assumptions before release.

**Privacy assessment.** Records the purpose of collecting personal information, data flows, permitted access, retention, deletion and outstanding review decisions. It helps identify unnecessary collection and handling risks.

## 4. Verification and acceptance

**Test strategy and test plan.** The strategy defines risk priorities, test levels and coverage goals. The plan identifies specific cases, datasets, environments, owners, entry and exit criteria and when execution will occur. Preserve actual results separately.

**User acceptance testing (UAT) report.** Captures representative user tasks, expected outcomes, observations, unresolved defects and the business owner's decision. Technical tests alone may miss a workflow users cannot complete.

**Operational readiness review.** Checks support ownership, alerts, capacity, dependencies, recovery evidence, access and escalation routes. It exposes gaps between a working build and a service that people can operate.

## 5. Deployment and transition

**Release manifest.** Identifies the exact build, dependencies, configuration, schema revisions and approved artifacts. It supports reproducibility and makes the scope of a rollback clear.

**Deployment and rollback plan.** Defines prerequisites, change window, rollout stages, health checks, abort thresholds, rollback authority and data reconciliation. A previous software version may no longer understand a changed schema, so verify compatibility before release.

**Change record.** Collects impact, risk assessment, affected users, release identity, evidence, approvals and the implementation outcome. It links the decision to proceed with what was actually changed.

**Hypercare and support handover plan.** Defines the period of heightened monitoring after launch, responsible teams, review cadence, known issues, escalation routes and exit criteria. It prevents support ownership from becoming ambiguous after delivery.

## 6. Operations and retirement

**Monitoring and alert catalog.** Maps each signal to its source, threshold, observation window, severity, owner and [runbook](runbook.md). A useful alert points to a decision an operator can make.

**Incident review or postmortem.** Records impact, timeline, detection and response gaps, contributing conditions and corrective actions with owners and due dates. Its value comes from verifying that follow-up work reduces recurrence.

**Decommissioning plan.** Identifies remaining consumers, migration checks, retention obligations, data disposal, access revocation and cost closure. The service owner verifies that retirement has removed dependencies and ongoing charges.
