# 02 · Enterprise LLMOps and Agentic AI Platform

[Home](../README.md) · [Field guide](../guide.md) · [Delivery checklist](../delivery.md)

**A support assistant can draft an answer and propose a ticket. A separate service decides whether that ticket may be submitted.**

An enterprise support desk handles questions from different tenants. Agents spend time finding the current policy and retyping cases. The proposed assistant retrieves authorized evidence, cites document revisions and asks for explicit approval before creating one support ticket.

![Two paths for a grounded answer and an independently authorized ticket](architecture.svg)

## Project charter

| Question | Working agreement |
|---|---|
| Business owner | Support director, with security approval for document access and ticket creation |
| Baseline | Search the knowledge base manually, cite a policy and create a ticket in the existing desk application |
| Outcome to validate | Reduce reading and retyping time while maintaining evidence quality, tenant isolation and human authority |
| Allowed actions | Retrieve permitted excerpts, answer with citations, abstain, prepare a draft and submit an approved ticket |
| Out of scope | Financial actions, account changes, autonomous approval, unrestricted browsing and arbitrary tool execution |
| Pilot | One internal tenant in read-only mode. Ticket submission follows only after a separate authorization review. |
| Critical external dependency | The ticket provider must support durable deduplication and receipt lookup by action ID. Otherwise stay draft-only. |

**Review question.** A technician approves the title “Replace keyboard.” The assistant then changes the payload to “Replace laptop.” Is the original approval valid? Follow [the state machine](lld.md) and [the runbook for ambiguous outcomes](runbook.md).

## Design file

| Discovery and design | Delivery and operations |
|---|---|
| [Requirements and evaluation targets](requirements.md) | [Token economics and annual cost](cost.md) |
| [Solution Architecture Document](sad.md) | [Evaluation, rollout and hypercare](release.md) |
| [High-Level Design and trust boundaries](hld.md) | [Disaster recovery exercise](recovery.md) |
| [Low-Level Design and action contract](lld.md) | [On-call runbook](runbook.md) |
| [Architecture decisions](decisions.md) | [Requirements traceability matrix](traceability.md) |

The organization, messages and targets are synthetic. The examples do not process real support records.

---

[Next · Requirements](requirements.md)
