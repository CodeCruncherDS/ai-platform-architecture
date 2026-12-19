# Enterprise AI platform architecture

[**Documentation guide**](documentation-guide/README.md) · Learn the purpose, contents and significance of each architecture document independently of the case studies.

**Two design reviews, from the initial brief to the first production incident.**

A retailer has 30,000 store–SKU pairs to forecast before its buyers start work. A support team wants an AI assistant that can open tickets. Both teams need reliable data and repeatable releases. For the retailer, a safe failure keeps unaffected markets running. For the support team, it prevents an uncertain action from being repeated.

| | [01 · Enterprise MLOps](mlops/README.md) | [02 · Enterprise LLMOps and agentic AI](llmops/README.md) |
|---|---|---|
| Decision under pressure | A regional feed is late. Can two other markets publish? | A support ticket changed after approval. May the agent submit it? |
| Design | [Regional publication and a versioned registry](mlops/hld.md) | [Permission-aware retrieval and an approval boundary](llmops/hld.md) |
| Hardest trade-off | [One batch or many endpoints?](mlops/decisions.md) | [How much authority should the model have?](llmops/decisions.md) |
| Evidence | [Forecast quality and recovery tests](mlops/traceability.md) | [Grounding and tool safety tests](llmops/traceability.md) |
| Incident exercise | [A partial forecast at 05:20](mlops/runbook.md) | [A write times out after approval](llmops/runbook.md) |

These are independent reference designs with synthetic data. Workload sizes, costs, objectives, approvals and incident timelines are illustrative. The repository contains architecture documents and executable examples. There is no provisioned infrastructure or claim of client deployment.

## Two decisions worth inspecting

- **MLOps** — A model improves overall forecast error by 10% relative to the benchmark. One region gets worse by two percentage points. [See why promotion stops](mlops/release.md).
- **LLMOps** — A retrieval-augmented generation (RAG) assistant answers 154 of 160 supported questions correctly. One unauthorized tool action still blocks release. [Review the safety evaluation](llmops/release.md).

## Choose your route

- **Two minutes** — Open either diagram above. Read the design decision and the condition that would reverse it.
- **One design review** — Start with the [architecture field guide](guide.md). Compare the same nine documents side by side, then follow a requirement to a test and an operational response.
- **Hands-on** — [Run the release examples](examples/README.md). A model that wins on average can still fail a regional check. An assistant with excellent answers can still fail an authorization check.
- **Planning your own project** — Adapt the [delivery checklist and review templates](delivery.md), then check the [technical references](references.md).

## Try it locally

From the root of this documentation branch, with Python 3.10 or later and no third-party packages:

```sh
python3 examples/review.py
python3 -m unittest discover -s examples -v
```

The examples read local JSON fixtures. They do not contact a model, cloud account or ticketing system. A passing example proves only the documented calculation or rule.

## The common thread

**What must remain true when a dependency fails?** For the forecast, each market sees exactly one complete version or an explicit stale state. For the assistant, a timeout leaves an unresolved action that must be reconciled before another attempt. Each case follows that promise through an interface, a test, a recovery drill and a support procedure.
