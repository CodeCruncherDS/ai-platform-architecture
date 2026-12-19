# Architecture Documentation Lifecycle

This chapter shows how architecture artifacts emerge and change from discovery through production and retirement. It is a workflow aid: organizations tailor approval gates to risk, scale, delivery method, regulation and operating model.

## Lifecycle view

```mermaid
flowchart LR
  D["Discover outcomes"] --> A["Assess options and risk"]
  A --> S["Approve solution baseline"]
  S --> B["Design components and contracts"]
  B --> V["Verify and release"]
  V --> O["Operate and learn"]
  O --> C["Change, recover or retire"]
  C --> A
```

The following SVG animates a small document marker through the lifecycle. Animation is decorative; the labeled static stages carry the same meaning for readers who disable motion.

![Animated architecture documentation lifecycle](animated-document-lifecycle.svg)

## Stage-by-stage artifact work

| Stage | Main work | Artifacts to start or update | Exit evidence |
|---|---|---|---|
| Discover | Define users, outcome, baseline, scope, constraints and accountable owners | SAD, requirement register, initial RTM | Sponsor agrees problem, success measures and authority |
| Assess | Explore feasible options, threats, data sensitivity, dependencies, delivery and cost | SAD, ADRs, NFRs, TCO, risk register | Material choices and assumptions have owners and evidence plan |
| Design | Define system boundaries, flows, interfaces, data and deployment | HLD, LLD, threat/data-flow models, RTM | Required reviews completed; open risks explicitly accepted or resolved |
| Build | Implement versioned contracts, controls, telemetry and automated checks | LLD, ADRs, tests, RTM, runbook drafts | Build traceable to approved baseline; deviations reviewed |
| Verify | Exercise functional behavior, NFRs, security, restore, rollback and acceptance | NFR evidence, RTM, DR plan, runbooks | Release criteria met or named exception approved |
| Release | Promote controlled artifacts; prepare support, monitoring and rollback | SAD/HLD baseline, release plan, runbooks, DR | Readiness authority accepts the exact release and support handover |
| Operate | Monitor service and data outcomes, incidents, costs, SLOs, access and change | Runbooks, TCO, NFR, ADRs, RTM | Operational evidence feeds backlog and risk reviews |
| Recover / retire | Restore service and reconcile, or migrate, archive and delete safely | DR plan, runbooks, SAD, RTM, data-retention evidence | Recovery validated or retirement obligations closed |

## Change impact practice

Use a controlled change record for any change to outcome, scope, data purpose/classification, interface, trust boundary, critical dependency, service target, recovery objective, cost assumption, deployment topology or support ownership. Identify impacted artifacts and requirements; assign reviewers; update versioned sources; re-run affected verification; and record approval or risk acceptance. A design document is a living baseline, not a one-time phase gate.

## Minimum release evidence

Before production, the organization should be able to identify the exact code, configuration, model/data artifact and infrastructure revision; show required verification results; show security and privacy decisions; establish alert and support ownership; exercise rollback or recovery appropriate to the service; and communicate known limitations. The evidence needed varies by consequence of failure and applicable controls.
