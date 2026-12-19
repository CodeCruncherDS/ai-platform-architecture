# Non-functional Requirements (NFR): Enterprise Reference

[Guide index](README.md) · [SAD](sad.md) · [HLD](hld.md) · [RTM](rtm.md)

## 1. Purpose: make quality testable

NFRs define measurable conditions on how a system behaves and is operated: reliability, performance, capacity, security, privacy, recoverability, accessibility, compatibility, maintainability and cost, among others. They constrain architecture and implementation, shape verification, and clarify what “ready” means.

Avoid adjectives without a metric: *fast*, *secure*, *scalable*, *highly available*. Each requirement needs a subject, population, measurement, threshold or bound, operating condition, time window, owner, verification method and evidence. Requirements must reflect user and business outcomes; an arbitrary target copied from a template is not a requirement.

Keep approved requirements stable with IDs and change history. Link them to HLD/LLD mechanisms, tests, dashboards, SLOs, runbooks and RTM rows. An NFR document is not a promise that the target is achieved; record current evidence and acceptance status separately.

## 2. Requirement statement pattern

A useful pattern is: **For [population/workload] under [conditions], [system/component] shall [measurable behavior] within [threshold/window], measured by [method], with owner [role].**

Example (illustrative only): “For eligible requests at the public API, at least 99% of accepted requests receive a terminal status within 90 seconds over each rolling 30-day window, excluding planned maintenance defined in the service policy; measure from durable acceptance to status persistence using server-side timestamps; product owner owns the target, SRE owns telemetry.” The example forces scope, denominator, endpoint and ownership into view. The actual target must come from business impact and capacity evidence.

Define numerator, denominator, exclusions, clock source, sampling, missing telemetry treatment, aggregation, percentile and window. Specify how low-volume services are handled; a percentile based on very few samples can be misleading. State whether measurement is client-side or server-side and how synthetic probes relate to real user experience.

## 3. SLI, SLO, SLA and error budget

An **SLI** is the measurement definition, such as successful eligible requests divided by all eligible requests. An **SLO** is the internal target and time window for that SLI. An **SLA** is an external commitment with contractual scope and remedy; legal and commercial owners approve it. An **error budget** is the allowed unreliability implied by the SLO over its window, used to guide reliability investment and change risk.

Define eligible events and exclusions carefully. If requests rejected due to the service’s own overload are excluded, the metric can hide an outage. Separate availability, latency and correctness when a successful HTTP response can still be wrong or stale. Google SRE guidance emphasizes meaningful, user-centered service indicators and objectives; see [service-level objectives](https://sre.google/sre-book/service-level-objectives/).

## 4. NFR catalog

| Quality area | Define and verify |
|---|---|
| Availability / reliability | Eligible service, success criteria, window, dependency scope, failure budget, graceful degradation |
| Latency / throughput | Percentile, payload/workload, concurrency, time boundary, queue age and saturation |
| Capacity / scalability | Growth, peak, quota, headroom, scaling trigger, time-to-scale, bottleneck |
| Durability / integrity | Loss/corruption tolerance, consistency, reconciliation and restore verification |
| Recoverability | Critical process, RTO/RPO, recovery validation, dependencies and exercise evidence |
| Security | Threat/control objective, identity, isolation, encryption, logging, patching and test |
| Privacy / data governance | Purpose, minimization, access, retention, deletion, residency and audit |
| Accessibility / usability | Applicable standard, user journeys, assistive tech and acceptance method |
| Compatibility / interoperability | Supported clients, schemas, versions, protocols and deprecation window |
| Maintainability / operability | Diagnosis, ownership, change lead time, runbooks, alert quality and support coverage |
| Portability / exit | Export format, data/config extraction, replacement path and tested exit assumptions |
| Cost | Budget ceiling or unit-cost target, usage basis, allocation and alert/owner |

Tailor areas to the product and risk. A missing NFR may be intentional only when the rationale and risk are understood.

## 5. Security and privacy requirements

Express the protection outcome, boundary, threat, evidence and owner. Examples include authorization denial for cross-tenant access, traceable privileged changes, defined secret revocation time, encryption/key access controls, retention/deletion completion, vulnerability remediation windows, artifact provenance and incident logging. Avoid naming a control without specifying scope and proof.

Identify data category, purpose, lawful/approved use where applicable, minimization, retention start/end trigger, backups, derived stores, access role, residency and deletion evidence. Security, privacy, legal and domain owners decide applicability. Do not infer compliance from an architecture diagram or a passing scan.

## 6. Workload model and performance criteria

Define traffic shapes: average, peak, burst length, concurrency, payload distribution, batch volume, growth, seasonality, read/write ratio, model size, context/token volume and dependency constraints. Record source, confidence and validation date. Test representative cold/warm behavior, cache state, network, region, data size, hardware, concurrency, duration, repetitions and correctness.

Specify percentiles and saturation behavior rather than only average latency. Define queue wait separately from processing time. For batch, specify completion window and freshness. For streaming, define lag and late-event behavior. For AI inference, separate retrieval, model, tool and total user-perceived latency; specify safe token/cost limits and fallback.

## 7. Resilience and recovery criteria

Define acceptable degraded modes, failure boundaries, data-loss tolerance, dependency outage behavior, recovery objective, backup integrity and reconciliation. RTO should state what service capability is restored, for whom, and whether data validation is included. RPO should state the permitted loss interval or transaction count for identified data. The DR plan must show how recovery is measured and proven.

Avoid stacking availability percentages without considering common dependencies and correlated failures. Define failure injection or restore scenarios, expected alert, response owner and exit criteria. A backup job green status is not proof that a usable restore meets recovery objective.

## 8. Verification and acceptance

For every NFR specify evidence: test type, environment, workload/configuration, measurement window, artifact version, pass threshold, evidence location, reviewer and exception path. Map design mechanism to test and operational signal. Verification may include benchmark, chaos/fault test, penetration test, accessibility review, restore exercise, audit review, cost model or manual workflow simulation.

Classify results: Not planned, Planned, Passed, Failed, Waived with authority/expiry, or Not applicable with rationale. A waiver is explicit risk acceptance, not a pass. Production telemetry should confirm targets under observed workload and feed improvement decisions.

## 9. Example NFR table (illustrative)

| ID | Requirement | Verification | Owner |
|---|---|---|---|
| NFR-REL-01 | Eligible requests produce a correct terminal state within the approved objective under defined peak workload | Load + dependency fault test; production SLI | Service owner |
| NFR-SEC-02 | A principal scoped to tenant A cannot read or mutate tenant B records | Negative integration tests; access audit | Security owner |
| NFR-REC-03 | Critical data can be restored and reconciled within approved RTO/RPO | Timed restore exercise and reconciliation evidence | Operations/data owner |
| NFR-DAT-04 | Derived indexes reflect approved deletions within the policy-defined interval | Deletion workflow test and sampled audit | Data steward |

Replace the illustrative IDs and wording with controlled project requirements. Link each row to its RTM ID and release evidence.

## 10. Review and domain prompts

Check every requirement has clear boundaries, population, conditions, unit, denominator, time window, owner, test, evidence and acceptance authority. Confirm assumptions match TCO, topology and DR. Remove duplicate or conflicting targets; separate supplier SLA from system SLO; and ensure telemetry can actually observe the metric.

- **Financial:** critical business service and impact tolerance, transaction integrity, reconciliation, audit, third-party dependencies and access control.
- **Healthcare:** safety consequences, clinical continuity, patient privacy, workflow downtime, data provenance and human escalation.
- **Retail:** seasonal peak, checkout or fulfilment journey, stock accuracy, freshness and partner availability.
- **AI:** intended task quality, evaluation population and limits, safety, latency/cost, drift response, human override and model-change evidence.

Applicable targets and controls require accountable domain and risk owners.

## Further reading

- [Google SRE: Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)
- [Google Cloud Architecture Framework](https://cloud.google.com/architecture/framework)
- [Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/)
