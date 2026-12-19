# Technical reading and design assumptions

[Home](README.md) · [Field guide](guide.md)

The documents apply published design practices to two fictional organizations. The exact controls, pricing assumptions, traffic volumes and thresholds are choices for these exercises. Validate them locally before adopting a design.

| Source | How to use it here |
|---|---|
| [C4 model · Container diagram](https://c4model.com/diagrams/container) | Check whether responsibilities and communication paths are visible. The diagrams here are simplified logical views. |
| [AWS · Architectural decision record process](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) | Compare context, options, consequences, decision status and supersession. |
| [NASA · Bidirectional traceability](https://swehb.nasa.gov/display/SWEHBVD/SWE-052%2B-%2BBidirectional%2BTraceability) | Follow a requirement forward to a verification and backward from a changed interface. |
| [Google SRE · Implementing SLOs](https://sre.google/workbook/implementing-slos/) | Establish an indicator, objective, window and error budget around a user outcome. |
| [FinOps Foundation · Unit economics](https://www.finops.org/framework/capabilities/unit-economics/) | Distinguish the cost of a technical request from the cost of a useful outcome. |
| [Google Cloud · Disaster recovery planning](https://cloud.google.com/architecture/dr-scenarios-planning-guide) | Compare backup age, recovery time and the cost of standby resources. |
| [Google SRE · Canary releases](https://sre.google/workbook/canarying-releases/) and [incident response](https://sre.google/workbook/incident-response/) | Review exposure limits, comparison cohorts, incident roles and recovery communications. |
| [Google Cloud · MLOps pipelines](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning) | Separate the pipeline release from retraining and from serving predictions. |
| [MLflow · Model registry](https://mlflow.org/docs/latest/ml/model-registry/workflow/) and [Databricks · Model lifecycle in Unity Catalog](https://docs.databricks.com/gcp/en/machine-learning/manage-model-lifecycle/) | Understand version identity, aliases and governance. The publication ledger in this design is an application component. |
| [LangGraph · Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | Review pause and resume behavior. Place irreversible actions behind a separate authorization service and idempotency boundary. |
| [NIST · AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) | Identify accountable owners, intended uses, evaluation gaps and monitoring obligations. |
| [OWASP · Prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) and [excessive agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) | Examine retrieved content as untrusted data and limit what an assistant can do through tools. |

The local exercises are intentionally small. They do not measure cloud performance, prove security, validate vendor pricing or certify compliance.
