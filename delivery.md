# From a project brief to an operated service

[Home](README.md) · [Document guide](guide.md) · [Forecast release](mlops/release.md) · [Assistant release](llmops/release.md)

The purpose of a review is to decide whether the next commitment is justified. A team can combine documents. The important thing is to retain the decisions, accountable people and evidence. A prototype may only need a brief, risk assessment and exit criteria. A service that can change external records needs explicit controls, tested failure handling and a named operator.

## Lifecycle and review gates

| Phase | Working documents | Decision and accountable reviewer |
|---|---|---|
| 1. Discover | Business requirements document (BRD), current workflow, baseline, charter, exclusions | Product sponsor agrees whose problem to solve and what improvement is worth paying for. |
| 2. Define | Product requirements (PRD), acceptance examples, data inventory, NFRs, initial RTM | Product owner approves scope and a measurable definition of success. Record missing data access as a blocker. |
| 3. Assess feasibility | Small experiment plan, baseline comparison, dependency map, privacy screening, risk register | Technical lead shows a feasible path or recommends stopping. Capture representative failure cases. |
| 4. Design | SAD, HLD, ADRs, trust boundaries, TCO, recovery objectives | Architecture reviewer records the choice, unresolved risks, owners and budget conditions. |
| 5. Specify and build | LLD, API and data contracts, repository ownership, environment matrix, model or system card | Engineering lead can identify the exact build, data, permissions and compatible runtime. |
| 6. Verify | Test strategy, quality report, permission tests, load results, DR exercise, user acceptance testing (UAT), RTM | QA and business users verify expected and prohibited outcomes against one release. |
| 7. Prepare production | Change record, rollout plan, rollback test, operational readiness review, runbook, staffing plan | Release owner makes a recorded go or hold decision. An untested rollback is a reason to hold. |
| 8. Deploy | Version manifest, rollout log, comparison dashboard, abort rules | On-call engineer observes each cohort and expands only after the stated minimum sample and time. |
| 9. Hypercare | Daily outcome review, defect log, escalation rota, support handover | Service owner accepts operations after the agreed observation period and open risks have owners. |
| 10. Operate or retire | SLO review, drift and feedback report, postmortem, cost review, deletion and retirement checklist | Owner decides to retrain, revise, replace or retire. Verify downstream migration before revoking access. |

## Additional documents worth maintaining

**Business brief and acceptance criteria.** Record the current decision, user, deadline, baseline, scope, responsible owner and one example of a failure that makes the product unusable. In the forecast case, buyers must recognize yesterday's data. In the assistant case, a user must be able to reject a proposed action. Ask the person doing the job to walk through both paths.

**Ownership and dependency register.** RACI separates the person responsible for doing work from the person accountable for accepting it. Consult specialists before the decision and inform affected teams afterward. For each external dependency, record the provider, delivery promise, fallback, escalation route and last safe decision time. A list of team names without a deadline hides the critical path.

**Data contract and lineage.** Agree on producer, grain, business key, event time, arrival time, nullability, quality rules, schema evolution, retention and deletion. Trace a sample from input to model or index to output. A support document's permission revision is part of its lineage. Revoke access immediately even if physical index cleanup runs later.

**Risk register and threat model.** For each trust boundary, ask who can read, who can change state, what a compromised input could influence and how to detect a violation. Rank likelihood and impact separately. Assign a mitigation, owner, detection signal and remaining risk. Escalate unresolved handling of personal or restricted information to the relevant privacy or security reviewer before data access.

**Model card or AI system card.** Describe intended users, prohibited uses, reference baseline, dataset coverage, weak slices, evaluation protocol, human oversight and when to withdraw the version. A model can be sound while a retriever, stale feature or overly broad permission makes the complete system unsafe. Version the system around the model.

**Test strategy and acceptance report.** Establish a baseline, lock the evaluation set, separate development examples from acceptance examples, specify load and failure drills, and record uncertainty. UAT checks the human workflow. An automated quality score cannot tell whether a buyer noticed a stale banner.

**Environment and release manifest.** Promote immutable artifacts across development, staging and production using separate identities. Reconcile approved design with actual configuration. Record any deviation and its owner. A new prompt, policy or schema may need the same review as a new model.

**Observability, incident review and retirement.** Decide which alerts require action, where redacted evidence lives and how long it is retained. After recovery, record impact, timeline, contributing conditions, detection gap, owners and deadlines. When replacing a service, verify consumers have migrated, retain required evidence, revoke old identities and confirm spend has stopped.

## Copyable review records

Use a stable release ID to join these records. Keep the templates with the project so a reviewer can follow an actual change.

### Architecture review

```text
Outcome, user and baseline
Scope, exclusions and success measures
Data owners, permission boundary and dependencies
Options compared under the same workload
Decision, cost ceiling and accepted downside
Requirements affected and tests to rerun
Open issue, responsible owner and date to resolve
Review status, reviewer, date and next review trigger
```

### Deployment decision

```text
Release ID, source revision, build digest and environment
Model, data or index, prompt, policy and schema versions
Approved design revision and explained deviations
Test IDs, evidence locations, failures and accepted exceptions
Rollout owner, first cohort, sample size, duration and abort criteria
Last known good manifest and verified rollback procedure
Operator, escalation route and hypercare exit conditions
Decision, approver and UTC timestamp
```

### Incident and learning review

```text
Impact window, affected population and user-visible behavior
First signal, detection delay and containment action
Timeline in UTC with evidence references
Recovered versions, reconciliation and user validation
Observed recovery time and data gap versus agreed objectives
Contributing factors and missing safeguards
Corrective action, owner, due date, regression test and closure evidence
```

## A change that touches both projects

Suppose an operations team wants to move the planning deadline from 06:00 to 05:00. Recalculate the input cutoff, scheduling window, rollback deadline and staffing cost. Re-run the recovery exercise. If the assistant answers questions about that deadline, update its source, index snapshot and evaluation cases too. Record the changed requirement once per service and link the releases. That is how the document set stays useful after launch.
