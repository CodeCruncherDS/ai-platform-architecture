# Solution Architecture Document (SAD)

[Guide index](README.md) · [Industry practices](industry-practices.md) · [Lifecycle guide](lifecycle.md)

> **Purpose** — Describe the recommended end-to-end solution, why it fits the business need, what it costs, how it will be delivered, and which risks and decisions require approval.

A SAD is the design baseline shared by business sponsors, architects, engineering, security, operations, finance and affected system owners. It connects a business outcome to system boundaries, information flows, technology choices, operating responsibilities, measurable requirements and acceptance evidence. It links to more detailed artifacts instead of copying their implementation detail.

## When to create and update it

Start the SAD after discovery and feasibility work, while scope and options can still change. Agree early on the people who must review and approve it. Update it when scope, data use, a major dependency, risk acceptance, cost, service objectives or delivery approach changes. Retain the version approved for each release.

Typical statuses are **Draft**, **In review**, **Approved**, **Superseded** and **Retired**. A draft is a proposal. Record the decision authority, date, scope, conditions and exceptions.

## Ownership and review

The solution architect coordinates the document and owns its consistency. The sponsor owns business outcomes and risk appetite. Product, data, engineering, security, privacy, operations, finance, procurement and supplier owners review areas they build, authorize or support.

| Reviewer | Review focus |
|---|---|
| Sponsor and product | Outcome, scope, exclusions, success measures and requested decision |
| Architecture and engineering | Feasibility, boundaries, standards, dependencies, migration and alternatives |
| Security and privacy | Identity, trust zones, sensitive data, threat controls, retention and applicability |
| Data owners | Sources of truth, contracts, quality, lineage, permitted use and deletion |
| Operations and SRE | SLOs, capacity, alerting, support, resilience, DR and handover |
| Finance and procurement | TCO, contract assumptions, shared cost, vendor dependence and exit |
| QA and release authority | Verification strategy, approval gates and evidence for the exact release |

## SAD structure

### 1. Document control

Include system name, owner, author, version, status, date, classification, approval record and change summary. Define how readers request changes and where supporting material is stored.

### 2. Executive summary

State the business problem, recommended solution, expected outcomes, major choices, cost range, most important risks and approval requested. Define unavoidable technical terms. A sponsor should understand the decision without reading every appendix.

### 3. Background and current state

Describe current users, process, systems, data, integrations, operational pain points and baseline. Mark statements as observed, measured, reported or assumed. Give key assumptions an owner and validation date. Identify legacy systems that remain authoritative during transition.

### 4. Goals, scope and measures

List objectives in measurable business terms, target users, capabilities included, explicit exclusions, geographic scope and dependencies. Identify the person who owns each outcome and how success is measured. Distinguish a business requirement from a proposed implementation.

### 5. Requirements and constraints

Link functional requirements and NFRs by stable ID. Record source, owner, priority, acceptance criteria, approval status and revision. Identify security, privacy, accessibility, integration, residency, platform, supplier, contract and schedule constraints. Ask the appropriate specialist whether a law, standard or control applies. Do not label an unverified assumption a regulatory requirement.

### 6. Architecture principles and options

State relevant organizational principles and how they apply. Compare feasible alternatives, including the status quo and staged change where reasonable. Hold workload, quality, time horizon and staffing assumptions constant. Compare business fit, delivery time, cost, resilience, security, operational load, skills, reversibility, supplier dependence and exit. Link significant decisions to ADRs.

### 7. Solution views

Include appropriate views for system context, business capability, application/component, information lifecycle, trust boundaries, identity, network, deployment, integration and operational handoffs. A diagram needs a title, legend, owner, version, boundary and short explanation. Mark systems of record, sensitive data, human approvals, external providers, synchronous calls, queues and failure domains.

Provide a high-level view for decision makers and deeper diagrams for reviewers. Avoid a product-stack picture without responsibilities or behavior. Link to the HLD for components and interactions, LLD for interface details, and data-flow/threat models for security-sensitive paths.

### 8. Information and data architecture

Identify each source and system of record, producer, consumer, data owner, purpose, classification, region, lineage, schema, quality rule, freshness, retention, deletion, replication, backup and transfer. Note sensitive data categories. Describe access control, encryption, key ownership, audit, masking and approvals. Link to data contracts and privacy reviews.

### 9. Technology and platform choices

Describe runtime, compute, storage, network, identity, observability, deployment tooling, managed services and relevant version/support assumptions. Explain why each major service fits. Document exceptions, maintenance responsibility, supplier support and exit approach. A service name alone is not a design.

### 10. Security, privacy and governance

Summarize threat model, authentication, authorization, least privilege, separation of duties, secrets, encryption, key ownership, audit, vulnerability response, data governance, privacy impact and retention decisions. Describe secure defaults and failure behavior. Record residual risk with the correct owner and review date.

### 11. Quality attributes and operations

Link NFR IDs to architecture mechanisms and evidence. Cover availability, latency, throughput, capacity, recovery, durability, privacy, accessibility, maintainability, compatibility, observability and supportability as relevant. Specify operating hours, SLO ownership, alert response, service tiers, escalation and third-party support.

### 12. Delivery, migration and retirement

Describe phases, prerequisites, environments, parallel run, data conversion, consumer migration, testing, training, communication, cutover, rollback, hypercare and legacy retirement. Set entry and exit conditions, owner and stop authority for each phase. State when rollback would be unsafe, such as after incompatible data changes.

### 13. Cost and value

Summarize one-time and recurring estimates, scope, currency, horizon, usage, staffing, support, peak capacity, contingency, exit and sensitivity. Label dated quotes separately from estimates. Link to the TCO model and explain benefit assumptions.

### 14. Risks, dependencies and open decisions

For each risk record likelihood, impact, early signal, owner, mitigation, residual exposure, action date and escalation. Distinguish risks from active issues and dependencies. Make unresolved decisions, decision owners and due dates visible.

### 15. Validation and acceptance

Map important claims to design reviews, tests, security evidence, capacity results, DR exercises, UAT, release checks and named acceptance authority. State the environment and build each result covers. A planned test is not a passed test.

### 16. Appendices and references

Include glossary, interface catalog, diagrams, assumptions, ADRs, source links and supporting analyses. Preserve revisions and approval history.

## Quality review

Ask whether a sponsor understands what is funded and who accepts risk. Ask whether security can trace sensitive flows. Ask whether an operator can identify failure behavior, recovery owner and fallback. Ask whether an engineer can find the detailed contract and whether an auditor can trace each requirement to a release.

- [ ] Goals, scope, exclusions, assumptions, stakeholders and authority are explicit.
- [ ] Current state and authoritative data sources are identified.
- [ ] Architecture views agree on names, boundaries, flows and ownership.
- [ ] Each critical dependency has an owner and failure behavior.
- [ ] Security, privacy and control applicability have named reviewers.
- [ ] NFR, TCO, migration, recovery and staffing assumptions are consistent.
- [ ] Alternatives, exceptions, open decisions and residual risks are recorded.
- [ ] Rollout, rollback, handover and retirement can be staffed.
- [ ] Acceptance claims map to versioned evidence.

## Sector considerations

| Sector | Questions to add |
|---|---|
| Banking and payments | Which critical operations depend on each provider? How are unsettled transactions reconciled? Who accepts risk, and what recovery evidence is needed? |
| Healthcare and life sciences | What information and manual workflow are required during downtime? How are records attributed and reconciled? Which clinical, privacy or safety reviewers apply? |
| Retail and FMCG | How do seasonal peaks, stores, warehouses, returns, suppliers and product traceability affect the design? |
| Manufacturing | Which operational technology or safety boundaries apply? Who authorizes restart, and how are lot records and maintenance windows handled? |
| SaaS | How are tenant isolation, region commitments, exports, customer support and shared dependencies designed? |
| AI-enabled services | What are intended and prohibited uses, human authority, evaluation limits, model/data provenance, tool boundaries and change controls? |

## Worked example

A fictional notification service uses the customer registry as its authoritative source and an external provider for delivery. The SAD states which user journey changes, which records remain authoritative, what happens when delivery status is unknown, the expected service target, cost assumptions and approval requested. An ADR compares synchronous and queued delivery. The HLD identifies the queue, provider and reconciliation process. The LLD specifies request identity and outcome states. NFRs define eligible deliveries and timing. The DR plan and runbook explain provider outage response. The RTM connects the requirement to evidence. The example illustrates structure, not compliance or performance claims.

## Common failure modes

| Failure | Improvement |
|---|---|
| A technology inventory replaces architecture | Explain responsibilities, flows, risks and business reasons. |
| Goals lack baseline or measurement | Define owner, source, unit, population and observation window. |
| Assumptions are hidden | Label, source, assign and schedule validation. |
| Risk has no owner | Add signal, mitigation, residual exposure and due date. |
| Costs omit operations or exit | Link full TCO with support, migration and retirement. |
| SAD becomes stale after approval | Version it and review material implementation deviations. |

## References

- [Microsoft Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/what-is-well-architected-framework)
- [Basel Committee operational resilience guidance](https://www.bis.org/committees/bcbs/basel-consolidated-guidelines/module/orr/20)
- [HealthIT SAFER contingency planning](https://www.healthit.gov/wp-content/uploads/2025/06/SAFER-Guide-2.-Contingency-Planning-Final.pdf)

Confirm applicability with the relevant organizational authority.
