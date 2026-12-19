# Industry Practices and Tailoring

[Guide index](README.md) · [Lifecycle](lifecycle.md)

This chapter helps readers adapt the document guides to organization, sector and risk. It summarizes recurring practices in public architecture and operational references; it is not a certification checklist or legal interpretation. Confirm applicability with authorized risk, compliance, security, privacy, data and business owners.

## Practices that recur across organizations

### 1. Outcome and ownership first

Architecture guidance from major cloud providers commonly starts with business outcomes, system context and accountable stakeholders. A document set is useful when each material outcome, control, decision and operation has an owner, measure and evidence path. State who approves scope, residual risk, production readiness and recovery.

### 2. Design for quality attributes

Reliability, security, cost, performance, operational excellence and sustainability influence architecture together. NFRs should be measurable and HLD/SAD should show mechanisms, risks, trade-offs and verification. An SLO needs an eligible population, measurement and time window; a supplier SLA is not automatically the system's user-facing SLO.

### 3. Map dependencies and critical operations

Operational resilience depends on understanding people, processes, technology, information and third-party interconnections. Identify critical user/business outcomes and what must be restored first. Validate both technical recovery and business results; a green health check cannot establish data integrity.

### 4. Use evidence-based lifecycle cost

FinOps guidance encourages allocation, forecasting, unit economics and optimization in the context of business value. Compare options with consistent workload and NFR assumptions. Include labor, support, data, resilience, transition and exit. Track estimates to dated sources and update with observed use.

### 5. Preserve decision rationale and traceability

ADRs make material choices and consequences discoverable. RTMs link approved requirements to design and verification evidence. Together, these support change impact and help reviewers distinguish an intentional exception from an accidental omission.

### 6. Build privacy, security and data quality into flows

Identify data purpose, ownership, classification, lineage, access, retention, deletion and derived copies. Map trust boundaries and threat controls. Data quality needs domain rules, rejection/quarantine paths, correction and reconciliation—not just pipeline success.

### 7. Treat AI as a governed system lifecycle

For AI/ML/LLM systems, design for data/model/prompt provenance, evaluation, access to retrieval sources, tool authority, human oversight, safety boundaries, drift/quality monitoring, cost limits and safe fallback. Version both artifacts and runtime configuration. Validate intended use and limitations with product and domain owners.

## Tailoring by sector

| Sector | Typical additional review areas |
|---|---|
| Financial services | Critical operations, transaction integrity, reconciliation, access governance, third-party concentration, auditability, impact tolerance |
| Healthcare / life sciences | Patient privacy, safety escalation, clinical workflow, provenance, correction, downtime and human validation |
| Retail / consumer goods | Seasonal peaks, product/location semantics, supplier/partner events, stock correctness, returns and traceability |
| Manufacturing / energy | Operational technology separation, safety review, maintenance windows, local operation and controlled restart |
| SaaS / platforms | Tenant isolation, shared-service blast radius, region commitments, customer export, support and provider exit |
| Public sector | Records, accessibility, residency, procurement and approved service constraints |

These are prompts, not universal legal requirements. A sector label does not establish that a rule applies.

## Review questions by artifact

- **SAD/HLD:** Are context, boundaries, data, dependencies, trust zones and support ownership clear?
- **LLD:** Are values, identity, state transitions, duplicate behavior, errors, migration and telemetry explicit?
- **ADR:** Are alternatives feasible, assumptions visible, reversibility and consequences understood?
- **NFR:** Are targets measurable under realistic load and linked to verification?
- **TCO:** Do costs include whole lifecycle, people, resilience, data and exit under comparable assumptions?
- **DR:** Are objectives business-owned and proven by restore, reconciliation and user workflow?
- **Runbook:** Can an authorized operator safely act with the access and signals available during an incident?
- **RTM:** Can a reviewer trace each critical need to exact release evidence and see gaps/waivers?

## Public references used in this guide

- [Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/)
- [Google Cloud Architecture Framework](https://cloud.google.com/architecture/framework)
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html)
- [Google SRE: Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)
- [FinOps Foundation Framework](https://www.finops.org/framework/)
- [Basel Committee operational resilience guidance](https://www.bis.org/committees/bcbs/basel_consolidated_guidelines/module/orr/20)
- [GS1 Traceability Standards](https://www.gs1.org/standards/traceability)
- [HealthIT SAFER Guides](https://www.healthit.gov/topic/safety/safer-guides)

Review source dates and current applicability before using external references in a live project.
