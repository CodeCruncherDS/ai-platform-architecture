# Solution Architecture Document (SAD)

[Documentation guide](README.md) · [Lifecycle and supporting documents](lifecycle.md)

**Should we commit to this design?**

The SAD connects business goals to a complete technical approach. It gives stakeholders a common baseline for approving scope, funding, risks and delivery. The solution architect owns the narrative and brings unresolved choices to the people authorized to settle them.

## Ownership and timing

During discovery and before committing to a build. Revisit when scope, risk tolerance, funding or a major dependency changes.

## What to include

### Context and scope

Identify users, the decision they need to make, the current limitation, success measures and explicit exclusions. This defines the boundary of the commitment.

### Architecture views

Explain how applications, information, infrastructure and identity work together. Show existing and proposed states, ownership and external dependencies. Link detailed views to the HLD.

### Quality and risk

Map each critical service objective to a design mechanism and verification method. State which risks remain, who owns them and which require approval.

### Delivery and economics

Describe migration stages, coexistence, recovery, operating ownership and cost assumptions. State what would cause the team to pause or reverse the change.

## Why it matters

An architecture review can reconcile conflicting promises before implementation. A tighter recovery objective may require standby capacity that exceeds the original budget. The SAD makes the reviewer choose which constraint changes.

## Review question

Can a sponsor identify what is being funded, an engineer explain why it should work and an operator identify what must be supported?

## Common mistake

A technology inventory leaves the reasons for the design implicit. Connect each major choice to a requirement and an ADR.
