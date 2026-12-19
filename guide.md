# A field guide to architecture documentation

[Home](README.md) · [Delivery checklist](delivery.md) · [Technical sources](references.md)

Start with a decision someone needs to make. A buyer wants to know whether to place an order. An operator wants to know whether a timed-out ticket already exists. Those questions determine which documents earn their maintenance cost.

One small team can keep these sections in a single design proposal. Separate them when their readers, approval authorities or update schedules differ. The names below reflect this repository's conventions. Some organizations use “solution design” for both the SAD and HLD.

## Document map

| Question | Document | Forecast case | Assistant case |
|---|---|---|---|
| What outcome, scope and constraints govern the design? | [SAD](#solution-architecture-document) | [Solution](mlops/sad.md) | [Solution](llmops/sad.md) |
| Which components communicate and where can a failure spread? | [HLD](#high-level-design) | [Data flow](mlops/hld.md) | [Trust boundaries](llmops/hld.md) |
| What exact behavior must engineering implement? | [LLD](#low-level-design) | [Publication contract](mlops/lld.md) | [Action contract](llmops/lld.md) |
| Why did we choose this approach? | [ADR](#architecture-decision-record) | [Batch and versions](mlops/decisions.md) | [Tools and retrieval](llmops/decisions.md) |
| How good must the service be? | [NFR](#non-functional-requirements) | [Targets](mlops/requirements.md) | [Targets](llmops/requirements.md) |
| What does the whole service cost? | [TCO](#total-cost-of-ownership) | [Cost per market](mlops/cost.md) | [Cost per answer](llmops/cost.md) |
| How do we restore service and reconcile state? | [DR plan](#disaster-recovery-plan) | [Restore publishing](mlops/recovery.md) | [Restore authority](llmops/recovery.md) |
| What should the on-call engineer do now? | [Runbook](#runbook) | [Missed batch](mlops/runbook.md) | [Uncertain write](llmops/runbook.md) |
| Can we demonstrate delivery against the agreed scope? | [RTM](#requirements-traceability-matrix) | [Evidence map](mlops/traceability.md) | [Evidence map](llmops/traceability.md) |

## Solution Architecture Document

**The SAD is the design agreement.** The solution architect drafts it after discovery. Product, security, engineering and operations review the parts they will own. A review should leave an explicit scope, a recommendation, residual risks and a list of unresolved decisions with owners.

Start with the stakeholder and the business decision. State what happens today, what must change, what stays outside scope and which constraints are fixed. Outline the data, application, infrastructure, identity and operational designs. Link to decisions, cost assumptions, measurable requirements, dependencies and a migration path. A release owner can then compare what shipped with what was approved.

In the forecast case, a business requirement for independent markets determines the failure boundary. In the assistant case, the support team retains authority to approve a ticket. Those decisions must be understandable without knowing Spark or LangGraph.

**Review test.** If a supplier disappears tomorrow, can the reader identify the business impact, the fallback and the person who accepts the risk? A list of cloud products alone cannot answer this.

## High-Level Design

**The HLD explains how the parts cooperate.** A platform lead and solution architect draw it early enough to identify integration owners. It changes when a boundary, dependency, trust relationship or major flow changes.

Draw a context boundary around the system. Name external people and services. Inside it, show deployable services, jobs, queues and stores. Label the direction and meaning of every major connection. Describe which calls block a response, which happen in the background and where durable state lives. Add a short failure path alongside the normal one.

A stack diagram placing a model next to a database misses an important detail. In the assistant HLD, the component allowed to suggest a ticket cannot write it. In the forecast HLD, scoring can succeed while publication remains blocked. Both facts change what the team must test.

**Review test.** Remove one box. Someone should be able to predict which users notice, which data remains valid and which components must stop.

## Low-Level Design

**The LLD removes ambiguity for implementers and testers.** The engineer who owns the interface drafts it before coding. A consumer and a tester walk through a successful request, a duplicate, malformed input and an interrupted write.

Specify the schema and grain, required types and units, authorization source, versioning, state transitions, transaction boundaries, retries, timeouts, error responses, logging and retention. Include one small example with consistent identifiers. Name the system of record for each field.

Consider “retry a failed write.” A network timeout may occur after a successful commit. For a regional batch, compare the publication key and version before committing. For a ticket, look up the original receipt. A new request ID would hide the earlier attempt and could duplicate the action.

**Review test.** Two independent engineers should implement compatible clients and agree on the outcome of every failure case.

## Architecture Decision Record

**An ADR preserves the reasoning behind a costly choice.** Write it at decision time. A short title should say what was chosen. Add status, decision owner, context, constraints, realistic alternatives, comparison criteria, disadvantages, mitigation and a trigger to revisit.

A useful comparison holds the workload constant. For a daily deadline, compare batch and online serving on deadline fit, idle cost, failure isolation and operational effort. For tools, compare autonomous actions, draft-only behavior and explicit approval using the same costs of delay and mistaken writes.

Keep an accepted ADR as history. A replacement gets a new ID and points back to the superseded record. Update the SAD, diagrams, tests and runbook when the choice changes. These examples use **proposed** status because no real review board signed them.

**Review test.** A future engineer should know what new evidence would justify reversing the decision.

## Non-functional requirements

**An NFR states the conditions under which a feature is acceptable.** Product sets user impact. Engineering and operations define instruments, budgets and an action for missing the objective. Security supplies invariants such as tenant isolation.

“Return a forecast” is functional. “Publish a complete forecast by 06:00 UTC for at least 99% of scheduled market-days over 90 days” is measurable. Define the denominator before setting a percentage. Three markets over 90 days give 270 opportunities. At least 268 must succeed. A missing observation cannot silently leave the denominator.

An **SLI** is the observed indicator, an **SLO** is its target over a window and an **SLA** is a commitment with agreed consequences. A **p95** of four seconds means at least 95% of the measured requests meet that bound under the specified convention. An average hides slow requests. A perfect latency score cannot compensate for an unauthorized action.

**Review test.** Can an independent tester reproduce the result from a named data source, including exclusions and missing samples?

## Total Cost of Ownership

**TCO makes infrastructure, labor and failure handling comparable.** The architect and finance partner agree on currency, horizon, expected volume and service level before comparing alternatives.

List setup and migration once. Add recurring compute, storage, network, observability, support, evaluations, standby capacity and engineering time. Separate fixed and variable drivers. State whether tax, discounts and shared services are included. Use a common unit that matters to the user, such as a delivered market forecast or a grounded answer.

For a constant monthly workload, `year-one TCO = setup + 12 × (fixed + variable + labor)`. This is a planning estimate. Replace each rate with measured usage or a dated quote before funding. Double one driver at a time. Doubling input tokens changes one bill line. Doubling staff coverage changes another.

**Review test.** Can finance explain what changes the bill most, and can engineering say which quality or recovery promise would weaken if that line were cut?

## Disaster recovery plan

**DR covers loss of a system or location.** The service owner and recovery lead agree on the minimum useful service. The business sets tolerable downtime and data loss. Operations demonstrates whether the design can achieve both.

The **recovery time objective (RTO)** bounds elapsed time from disruption to validated recovery. Include detection, decision, provisioning, restoration, reconciliation and user checks. The **recovery point objective (RPO)** bounds the age of recoverable state at disruption. A backup schedule alone proves neither recoverability nor restore time.

If a failure starts at 10:00 and the latest usable checkpoint is 09:48, the gap is 12 minutes. A 10-minute RPO fails even if service is back in five minutes. If restored approval state is uncertain, a write-capable assistant stays disabled until it reconciles with the authoritative receipt store.

**Review test.** Restore into isolation, prevent two writers, verify the recovered state independently and practice returning to the primary. Record actual timestamps and unresolved gaps.

## Runbook

**A runbook guides the person on call through one recognizable symptom.** Write it before go-live, exercise it with someone outside the design team and revise it after incidents.

Start with the alert, impact and severity. Identify the first safe containment step, the evidence to preserve, diagnostic branches, escalation authority, rollback preconditions and observable exit criteria. Include an update that a business owner could send. Keep credentials and personal data outside the document.

A partial regional batch calls for isolating that market. A ticket timeout calls for reconciliation. “Restart the job” is inadequate until the operator knows which side effects already occurred. Link to DR when the incident exceeds local recovery capacity.

**Review test.** Can an engineer who did not build the service tell when to stop, when to escalate and how to prove the user is safe?

## Requirements Traceability Matrix

**An RTM connects intent to verification.** Start it with the first requirement. QA and the release owner maintain it alongside implementation and use it in both directions.

Read forward from a requirement to a design section, decision, implementing component, test, expected result, owner and evidence. Read backward from a changed component to the promises that must be rechecked. Distinguish a proposed test, a locally executed example and a real environment result. An empty evidence field means the release is still open.

For example, [A-F2](llmops/requirements.md) binds approval to one action. Follow it to the [state machine](llmops/lld.md), [negative tests](llmops/traceability.md) and [incident procedure](llmops/runbook.md). If a team changes the ticket schema, that chain identifies what may become unsafe.

**Review test.** Every requirement has a test, every release-blocking test has an owner, and every claim of success has evidence for the exact version being released.

Continue to [the project lifecycle and reusable review forms](delivery.md).
