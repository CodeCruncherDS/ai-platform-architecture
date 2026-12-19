# Total Cost of Ownership (TCO): Enterprise Reference

[Guide index](README.md) · [SAD](sad.md) · [HLD](hld.md) · [NFR](nfr.md)

## 1. Purpose and decision use

TCO estimates the full cost of acquiring, building, operating, changing and retiring a solution over a stated horizon. It supports architecture selection, budgeting, pricing, capacity and make/buy decisions. It prevents a low infrastructure quote from hiding engineering, data movement, security, support, licensing, migration or exit costs.

TCO is a decision model, not a single exact forecast. State scope, currency, horizon, discount/inflation treatment if used, tax treatment, date of rates, workload, confidence, exclusions, owner and approval. Separate measured/quoted inputs from estimates and assumptions. Show scenarios and sensitivity for uncertain drivers.

## 2. Define boundary and workload before price

State capabilities included, environments, regions, data volumes, request/batch patterns, retention, model/inference usage, support hours, availability tier, staffing, vendor support, existing shared services and one-time migration. Define whether the comparison is incremental cash cost, fully allocated cost, economic cost or chargeback. Keep comparable alternatives on the same workload and quality assumptions.

Capture assumptions with source, owner, validation date and range. Examples: peak-to-average ratio, storage growth, egress, retained logs, build effort, on-call coverage, token consumption, data refresh, GPU utilization, license tier and disaster-recovery standby. A spreadsheet should expose formulas and units rather than burying all values in a total.

## 3. Cost categories

| Category | Examples to include |
|---|---|
| Discovery and delivery | Architecture, engineering, data migration, testing, UX, project/change management |
| Compute and runtime | Always-on, autoscale, serverless, training, inference, orchestration, development/test |
| Storage and data | Database, object, backup, archive, replicas, indexes/vector store, snapshots |
| Network and integration | Egress, private links, gateways, CDN, API calls, cross-region transfer |
| Software and platform | Licenses, support tier, observability, security, CI/CD, registry, data platform |
| Security and governance | Reviews, identity, key management, audit retention, vulnerability response |
| Operations | SRE/on-call, service desk, incident response, patching, upgrades, capacity management |
| Resilience | Standby region, replication, backup, DR tests, failover capacity |
| Change and lifecycle | Enhancements, compatibility, data quality, model refresh, retraining, deprecation |
| Exit / retirement | Export, replacement, dual running, archive, deletion, contract termination |

Count internal labor using transparent effort and loaded-rate assumptions when evaluating total economics. Do not count sunk costs as future savings; disclose shared platform charges and attribution rules. Avoid double counting services already included in a platform bundle.

## 4. Model formulas and useful units

A simple horizon model:

```text
TCO(H) = one-time delivery + migration
       + sum(monthly recurring cost over H)
       + expected change and incident cost
       + exit and retirement cost
```

For a usage-based service:

```monthly cost = fixed capacity + (units × unit rate) + network + storage
                   + support/licence + operational labor
```

Model unit economics where useful: cost per eligible transaction, active user, 1,000 predictions, training run, GB-month, completed workflow or supported tenant. Define the denominator and include failed/retried work where the business bears the cost. Unit cost must be paired with quality and service target; cheap inaccurate output is not equivalent value.

For AI systems, model input/output token distribution, context, retries, tool calls, embeddings/index updates, evaluation, safety checks, human review, GPU/accelerator utilization, idle capacity and fallback/provider mix. Estimate per workload class, not only average tokens. Protect against runaway loops with budgets and stop limits.

## 5. Scenario, sensitivity and break-even

Create low/base/high scenarios with explicit drivers rather than arbitrary percentage buffers. Identify cost drivers and break-even volume. Sensitivity may include peak duration, growth, utilization, data retention, egress, support tier, model route, token size, staffing, regional standby and incident frequency. Present ranges and confidence.

| Scenario | Workload assumption | Capacity/operating stance | Cost confidence |
|---|---|---|---|
| Low | Validated lower-volume case | Scale-to-zero or shared where allowed | Low/medium/high with source |
| Base | Expected plan | Standard production controls | State quote/estimate split |
| High | Peak/growth/failure case | Required headroom and DR | State trigger for repricing |

Do not use low cost to justify violating NFRs. Show the cost of meeting recovery, security, privacy and support requirements, and the impact if utilization is lower than expected.

## 6. Cost governance and FinOps

Assign accountable owners to shared and product costs. Define allocation tags/labels, unallocated-cost handling, budget thresholds, forecast cadence, anomaly alerts, commitment ownership, chargeback/showback, unit metrics and optimization review. Include non-production idle time and data retention. Maintain cost data lineage from meter to service/team and document exceptions that make allocation approximate.

Use optimization changes with service-owner review: rightsizing, autoscaling, storage lifecycle, caching, batching, reserved commitments, query tuning or model routing can affect reliability, latency, privacy, quality and exit. Record material choices in ADRs and update NFRs and TCO after observed use.

## 7. Worked illustrative example

A hypothetical scoring service has a fixed API layer, variable workers, feature storage, model inference, logs, backups and a second-region recovery footprint. The model should show (1) one-time integration and migration labor; (2) monthly base compute and storage; (3) variable cost per accepted score and retry; (4) egress and feature refresh; (5) on-call and vendor support; (6) DR standby and exercise time; and (7) eventual export, replacement and deletion. Compare synchronous and queued designs under identical throughput, latency and recovery objectives. This explains categories only; no price or service estimate is implied.

## 8. Review checklist

Confirm the model has a defined decision, scope, horizon, currency and owner; workload and quality assumptions; dated rate source; one-time and recurring costs; people and support; security/governance; resilience; migration and exit; scenario range; unit cost; allocation; and sensitivity. Reconcile component inventory to HLD, recovery footprint to DR, service targets to NFR and estimates to procurement quotes. Have Finance/FinOps validate rates and accounting treatment.

## Domain prompts

- **Financial services:** audit retention, regional resilience, vendor support, security controls, dual-run and exit from critical providers.
- **Healthcare:** privacy/security controls, clinical downtime, retention, data exchange and human review.
- **Retail:** seasonal peak, store/partner connectivity, inventory reconciliation, returns and variable demand.
- **AI:** model evaluations, human oversight, token/GPU utilization, embeddings, fallback, data rights and provider price changes.

## Further reading

- [FinOps Framework](https://www.finops.org/framework/)
- [FinOps Unit Economics](https://www.finops.org/framework/capabilities/unit-economics/)
- [Azure pricing guidance](https://azure.microsoft.com/pricing/calculator/)
- [AWS Pricing Calculator](https://calculator.aws/)
- [Google Cloud Pricing Calculator](https://cloud.google.com/products/calculator)
