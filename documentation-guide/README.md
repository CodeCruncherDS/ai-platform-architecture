# Architecture Documentation Guide

This repository is an independent, technology-neutral reference for planning, designing, delivering and operating enterprise software, data and AI systems. It explains what each architecture artifact is for, who contributes, what decisions and evidence belong in it, how documents relate, and what reviewers should challenge.

## Guide chapters

| Artifact | Main question answered | Guide |
|---|---|---|
| SAD — Solution Architecture Document | What outcome and end-to-end solution are proposed, and why? | [SAD](sad.md) |
| HLD — High-Level Design | What major components, boundaries, flows and deployment zones make up the solution? | [HLD](hld.md) |
| LLD — Low-Level Design | What exact component behavior and contracts must implementation follow? | [LLD](lld.md) |
| ADR — Architecture Decision Record | What durable choice was made, among which alternatives, and with what consequences? | [ADR](adr.md) |
| NFR — Non-functional Requirements | How will measurable quality, security, reliability and operational needs be verified? | [NFR](nfr.md) |
| TCO — Total Cost of Ownership | What is the full lifecycle cost under explicit workload and staffing assumptions? | [TCO](tco.md) |
| DR Plan — Disaster Recovery Plan | How will critical services be restored and validated after disruption? | [DR plan](dr-plan.md) |
| Runbook | How will operators diagnose and safely act on a known condition? | [Runbook](runbook.md) |
| RTM — Requirements Traceability Matrix | How can each approved requirement be traced to implementation and evidence? | [RTM](rtm.md) |

## How to use this reference

Start with [the lifecycle guide](lifecycle.md) to understand how artifacts evolve. Read the individual chapters as references; do not assume every project needs a separate large file for every artifact. Right-size the format while preserving decision ownership, evidence, review and version control. Tailor for risk, business criticality, data sensitivity, change rate, supplier boundaries and applicable organizational controls.

The guides use **shall** only when describing a requirement to define within a project, not as a claim that a law or standard universally requires a specific artifact. Validate legal, regulatory and contractual applicability with qualified owners. Sector prompts are review questions, not compliance advice.

Examples and diagrams are illustrative. Replace sample values, owners and flows with approved project facts. Never place credentials, personal data, customer secrets or production identifiers in public documentation.

## Artifact relationships

```mermaid
flowchart TD
  R["Business needs and constraints"] --> S["SAD: recommended solution"]
  S --> H["HLD: boundaries and flows"]
  H --> L["LLD: implementable behavior"]
  S --> A["ADR: durable decisions"]
  S --> N["NFR: measurable quality"]
  S --> C["TCO: lifecycle cost"]
  H --> D["DR: restore and validate"]
  L --> O["Runbook: operate safely"]
  R --> T["RTM: trace to evidence"]
  H --> T
  L --> T
  N --> T
```

An artifact set is useful only when links and IDs stay current. A material change to a requirement may affect the design, ADR, NFR target, cost estimate, recovery steps, test evidence and operating instructions.

## Industry reference points

The guidance is synthesized from public architecture, reliability, financial management, traceability and contingency-planning references. Examples include the [Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/), [Google Cloud Architecture Framework](https://cloud.google.com/architecture/framework), [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html), [Google SRE guidance on SLOs](https://sre.google/sre-book/service-level-objectives/), and the [FinOps Foundation framework](https://www.finops.org/framework/). These sources provide principles and practices; they do not make one template suitable for every organization.

## Contribution and tailoring

Keep chapters technology-neutral unless an example explicitly identifies a platform. Cite primary sources for evolving platform, standards or regulatory claims. Use stable links and distinguish recommendations from facts. Prefer concise diagrams with a stated scope and a prose explanation. Capture feedback as an issue or pull request with the artifact, audience and proposed correction.
