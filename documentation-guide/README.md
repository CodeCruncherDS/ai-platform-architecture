# Software architecture documentation guide

A standalone reference for readers who want to understand the documents used to design, deliver and operate software. No project background is required.

**[Industry practices and writing checklist](industry-practices.md)** — Compare banking, healthcare, retail, manufacturing, SaaS and AI services. Review the published sources behind the examples.

Start with the question you need to answer. Each chapter covers the document's purpose, ownership, contents, significance, a review question and a common mistake.

| Document | Question it answers |
|---|---|
| [Solution Architecture Document (SAD)](sad.md) | Should we commit to this design? |
| [High-Level Design (HLD)](hld.md) | How do the major parts work together? |
| [Low-Level Design (LLD)](lld.md) | What exactly must the implementation do? |
| [Architecture Decision Record (ADR)](adr.md) | Why was one option selected? |
| [Non-functional Requirements (NFRs)](nfr.md) | How well must the service perform, and under what conditions? |
| [Total Cost of Ownership (TCO)](tco.md) | What will the solution cost across its useful life? |
| [Disaster Recovery Plan (DR Plan)](dr-plan.md) | How can service be restored after a major disruption? |
| [Operational Runbook](runbook.md) | What should an operator do when a specific symptom appears? |
| [Requirements Traceability Matrix (RTM)](rtm.md) | How do we know every approved requirement was delivered and verified? |

[Read the lifecycle guide](lifecycle.md) for supporting documents from discovery through retirement.

## SAD, HLD, LLD and ADR compared

Consider one generic requirement about restoring service after an outage. Each design document explains a different aspect of it.

| Document | Level of detail | What the reader should learn |
|---|---|---|
| SAD | Whole solution | Which capabilities must recover first, what the organization can spend and which risks it accepts |
| HLD | Components and interactions | Which dependencies must be available and how traffic reaches the standby environment |
| LLD | Precise implementation | Which state transitions prevent concurrent writers and how a failed transfer is detected |
| ADR | One decision | Why a particular standby strategy was selected, which alternatives were considered and when to reconsider |

The NFR sets the measurable recovery target. The TCO estimates the cost of maintaining it. The DR plan coordinates recovery, the runbook guides an operator through a specific action, and the RTM links the requirement to the drill result.

## How to maintain the set

Document names and boundaries vary by organization. A small team can combine related sections. Separate them when reviewers, access needs or update schedules differ. Give each maintained document an owner, status, revision, last review date and a trigger for the next review. Link to the authoritative definition of a requirement instead of copying thresholds into multiple places.
