# AI platform architecture

[**Documentation guide**](documentation-guide/README.md) · Learn the purpose, contents and significance of each architecture document independently of the case studies.

**Two enterprise design reviews by [Devesh Singh](https://github.com/CodeCruncherDS)**

How do you keep a regional data outage from disrupting every buyer? How do you let an AI assistant create a support ticket without giving the model permission to act on its own?

[Explore the documentation branch](https://github.com/CodeCruncherDS/ai-platform-architecture/tree/docs/enterprise-platforms) · [Read the architecture field guide](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/guide.md) · [Run the release checks](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/examples/README.md)

## 01 · [Enterprise MLOps Platform](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/mlops/README.md)

A retailer needs seven days of demand forecasts for 30,000 store–SKU pairs by 06:00 UTC. A new model improves overall error by 10% relative to the benchmark, yet one market gets worse. **Should the team ship it?**

[Architecture diagram](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/mlops/hld.md) · [Decision record](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/mlops/decisions.md) · [Release review](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/mlops/release.md) · [Incident at 05:20](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/mlops/runbook.md)

## 02 · [Enterprise LLMOps and Agentic AI Platform](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/llmops/README.md)

A support assistant retrieves authorized sources, cites evidence and drafts a ticket. A technician approves the draft. The ticket service times out. **How can the team recover without creating a duplicate?**

[Architecture diagram](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/llmops/hld.md) · [Approval and action states](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/llmops/lld.md) · [Evaluation plan](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/llmops/release.md) · [Lost receipt exercise](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/llmops/runbook.md)

## Compare the engineering choices

| Design question | Forecast platform | Support assistant |
|---|---|---|
| What is the scope? | [Solution architecture](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/mlops/sad.md) | [Solution architecture](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/llmops/sad.md) |
| What is measurable? | [Freshness and accuracy](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/mlops/requirements.md) | [Grounding and safety](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/llmops/requirements.md) |
| How is cost modeled? | [Cost per market-day](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/mlops/cost.md) | [Cost per useful answer](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/llmops/cost.md) |
| What must survive an outage? | [Publication ledger](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/mlops/recovery.md) | [Permissions and receipts](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/llmops/recovery.md) |
| What evidence would justify release? | [Forecast traceability](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/mlops/traceability.md) | [Assistant traceability](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/llmops/traceability.md) |

## Run a design review locally

Clone the dedicated documentation branch. The exercises require Python 3.10 or later and use only the standard library.

```sh
git clone --branch docs/enterprise-platforms --single-branch https://github.com/CodeCruncherDS/ai-platform-architecture.git
cd ai-platform-architecture
python3 examples/review.py
python3 -m unittest discover -s examples -v
```

Both initial scenarios should return **HOLD**. Change the synthetic input and see which rule changes the outcome. The [delivery checklist](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/delivery.md) includes reusable architecture, release and incident records.

These are illustrative designs with synthetic workloads and hypothetical cost assumptions. The local checks cover selected rules and document consistency. Production sign-off and real-world performance would require evidence from a deployed environment.

[Technical references](https://github.com/CodeCruncherDS/ai-platform-architecture/blob/docs/enterprise-platforms/references.md)
