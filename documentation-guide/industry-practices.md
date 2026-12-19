# How to adapt documentation to an industry

[Guide index](README.md) · [Lifecycle documents](lifecycle.md)

Start with the consequence of getting a decision wrong. The same design can require more evidence when it moves money, affects care, exposes restricted information or breaks a chain of custody.

The checks in this guide are a synthesis of public engineering practices and sector guidance. The examples are illustrative. The sources do not establish how many companies use a particular template. A published practice, an internal policy and a binding obligation have different authority.

## Establish the context first

1. **Identify the decision and reader.** Write down who will act on the document, what they can approve and what evidence they need. A sponsor needs impact and alternatives. An operator needs exact observations and stopping conditions.
2. **Check applicability.** Record jurisdiction, business activity, contractual commitments, data classification and responsible reviewer. For each claimed obligation, link the applicable clause, version and scope. Ask the appropriate specialist to confirm uncertain applicability.
3. **Quantify the workload.** Use observed normal and peak volumes, error rates, dependency behavior and staffing. Label estimates, sources, uncertainty and the date to validate them.
4. **Choose review depth.** A reversible internal change may need a short decision note and test result. Cross-team changes warrant interface and failure reviews. High-impact changes warrant independent review, tested recovery and explicit acceptance of remaining risks.
5. **Make evidence durable.** Identify owner, version, date, review status, linked evidence, exceptions and expiry. Keep sensitive operational details in controlled systems. Use synthetic examples in public copies.
6. **Set update triggers.** Reopen the relevant records after incidents, material workload changes, supplier changes, new obligations or a failed exercise.

## What changes by sector

| Setting | Failure to investigate | Evidence worth requesting |
|---|---|---|
| Banking and payments | An external provider fails while funds are in transit | Dependency map, unresolved transaction count, reconciliation proof and recovery timeline |
| Healthcare | A team continues work with incomplete information during downtime | Downtime workflow, handoff responsibilities and reconciliation of manual entries |
| Retail and manufacturing | A product changes location, packaging or ownership and its history becomes ambiguous | Event identifiers, units, timestamps, lot transformation records and a historical retrieval test |
| Software as a service | One tenant or region degrades while fleet averages appear healthy | Segmented service indicators, denied access tests and escalation ownership |
| AI-enabled services across sectors | A change improves aggregate results while introducing high-impact errors | Intended-use boundaries, slice-level evaluation, human review criteria and release provenance |

## Published engineering practices

| Primary source | Practice to examine | Where to apply it |
|---|---|---|
| [Microsoft Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/pillars) | Weigh reliability, security, cost, operational excellence and performance together | SAD, HLD and NFR review |
| [AWS decision record process](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) | Preserve decision context, consequences and status over time | ADR and architecture change history |
| [Stripe API documentation](https://docs.stripe.com/api/idempotent_requests) | Examine the precise behavior of repeated requests and mismatched parameters. Other providers have different contracts. | LLD, interface specification and runbook |
| [Google SRE on service objectives](https://sre.google/workbook/implementing-slos/) and [incident response](https://sre.google/workbook/incident-response/) | Define service indicators around user outcomes and assign incident roles | NFRs, monitoring, readiness and runbooks |
| [FinOps Foundation on unit economics](https://www.finops.org/framework/capabilities/unit-economics/) | Relate spend to a meaningful business unit | TCO and feasibility assessment |
| [NASA software engineering handbook on traceability](https://swehb.nasa.gov/spaces/SWEHBVC/pages/50888903/SWE-052%2B-%2BBidirectional%2BTraceability) | Trace requirements forward and backward across artifacts | RTM, testing and change impact |

## Sector guidance

- [Basel Committee principles for operational resilience](https://www.bis.org/bcbs/publ/d516.htm) — Use critical operations and their interdependencies to frame banking continuity questions.
- [US health IT SAFER contingency planning guide](https://www.healthit.gov/wp-content/uploads/2025/06/SAFER-Guide-2.-Contingency-Planning-Final.pdf) — Review how electronic health record downtime affects people, procedures and restoration.
- [GS1 traceability checklist](https://www.gs1.org/docs/traceability/GS1_Traceability_Checklist_Assessors_Guide_V1.0.pdf) — Identify critical tracking events and the data needed to reconstruct product history.
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) — Connect intended use, risk ownership, measurement and ongoing review.

These materials offer starting points for design reviews. Confirm local obligations and organizational requirements before treating a recommendation as mandatory.
