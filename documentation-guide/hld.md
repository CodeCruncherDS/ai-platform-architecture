# High-Level Design (HLD)

[Documentation guide](README.md) · [Lifecycle and supporting documents](lifecycle.md)

**How do the major parts work together?**

The HLD describes a system at the level of services, applications, jobs, stores and external actors. It gives teams enough detail to agree on responsibilities, integrations and failure boundaries before they build separate components.

## Ownership and timing

The architect and engineering leads draft it during solution design. Review it with integration partners whenever a boundary or dependency changes.

## What to include

### Context view

Draw what is inside and outside the system, who uses it and which external services it depends on. Distinguish systems the team can change from those it must accommodate.

### Component view

Give each component a purpose, owner and source of truth. Explain whether it stores durable state or can be recreated.

### Interactions

Label each connection with direction, data exchanged and timing. Distinguish synchronous requests from queued events. Identify who retries when delivery fails.

### Deployment and failure views

Show runtime locations, trust boundaries, redundancy and shared dependencies. Walk through a normal request and a dependency outage.

## Factors to consider before writing

| Decision | What to establish |
|---|---|
| Where does responsibility change hands? | Label each connection with producer, consumer, protocol, data classification and owner. Show who owns authoritative state. |
| Which failures are correlated? | Trace shared identity, network and storage dependencies. Two redundant services may rely on the same unavailable dependency. |
| What happens under load? | Annotate expected peak volume, synchronous waits, queue limits and the path used when a dependency slows down. |

### How the industry changes the document

- **Retail** — Map store, warehouse and carrier events. Identify how delayed shipment events affect stock availability.
- **Banking** — Show the route from payment initiation through settlement and reconciliation. Highlight shared third-party dependencies.

**Evidence to bring to review** — A labeled diagram and a walkthrough of one failure with the affected teams.

[Industry guidance and source notes](industry-practices.md)

## Why it matters

A shared dependency can defeat otherwise independent components. Drawing the full path helps teams spot single points of failure, hidden latency and unclear ownership before they become integration defects.

## Review question

If a dependency stops responding, which capabilities remain usable, what happens to in-flight work and who receives the alert?

## Common mistake

Unlabeled arrows conceal behavior. Add a short flow description and link interface details to the LLD.
