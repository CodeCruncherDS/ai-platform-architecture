# Requirements Traceability Matrix (RTM): Enterprise Reference

[Guide index](README.md) · [SAD](sad.md) · [NFR](nfr.md) · [LLD](lld.md)

## 1. Purpose and value

An RTM connects approved needs to design, implementation, verification and release evidence. It helps answer: Did the solution address every approved requirement? Can each important design and test be justified by a need? Which items are unverified, changed, waived or outside scope? It supports impact analysis, quality reviews, audit readiness and controlled delivery.

The matrix is not a substitute for well-written requirements, test management, code review, risk register or sign-off. It is a navigable index across those systems. Store detailed test results in their authoritative system and link stable evidence identifiers; avoid copying evidence that will go stale.

## 2. What a traceable requirement looks like

A requirement should be atomic, uniquely identified, approved, testable and owned. It states a necessary outcome or constraint, not a preferred implementation unless the technology is itself a constraint. Include source/stakeholder, rationale, priority, acceptance criteria, applicability, release, version and change history.

Split statements joined by “and” when they have different owners or verification. Define domain terms, units, boundaries, populations and conditions. Distinguish requirement from assumption, constraint, risk, design choice, test case and acceptance criterion. Give exclusions a rationale and approval.

## 3. Trace relationships and direction

Trace forward: business goal → stakeholder need → requirement → architecture element/control → implementation/configuration → verification evidence → release/operational measure. Trace backward: every major component, test, control and operational signal should support an approved need, risk or explicit platform obligation.

Represent many-to-many links explicitly. One requirement can need several components and tests. One control can support several requirements. Record relationship type such as satisfies, implements, verifies, mitigates, depends on, conflicts with or supersedes. Identify orphan requirements and orphan implementation/evidence.

## 4. Suggested fields

| Field | Meaning |
|---|---|
| Requirement ID/version | Stable key and approved revision |
| Statement and rationale | Atomic outcome and why it matters |
| Source/owner/approver | Origin, accountable owner and authority |
| Type/category/priority | Functional, quality, security, data, legal, operational etc. |
| Applicability/scope | Product, journey, dataset, region and release |
| Acceptance criteria | Observable pass/fail boundary and conditions |
| Design links | SAD/HLD component, LLD operation, ADR, control |
| Implementation links | Repo, package, config, infrastructure or model artifact |
| Verification links | Test ID, method, environment, version and result |
| Operational evidence | SLI/dashboard/alert/runbook or audit record |
| Status | Proposed, approved, implemented, verified, waived, deferred, rejected |
| Risk/exception | Owner, authority, compensating control and expiry |
| Change impact | Affected rows, decision/date and re-verification |

Keep information needed to filter and audit. Avoid making every column mandatory for low-risk requirements, but do not discard ownership, approval, scope or evidence.

## 5. Coverage and status rules

Define statuses and transition authority. “Implemented” means code/config exists; “Verified” means accepted evidence meets criteria for a specified release; “Waived” means authorized risk acceptance with scope, owner, reason, controls and expiry. “Not applicable” needs rationale and approver. Deferred requirements remain visible and cannot be silently counted as complete.

Useful indicators include:
- Approved requirements with at least one design link
- High-risk requirements with passing verification evidence
- Requirements verified for the release candidate
- Open, failed, overdue and waived requirements by owner/priority
- Components/tests without traceable rationale
- Evidence older than the implementation version
- Requirements with changed acceptance criteria but no impact review

A percentage alone can hide severity: show critical/high items separately and define denominator, excluded states and release scope. Do not treat waived or not applicable rows as verified.

## 6. Change and configuration management

When a requirement changes, identify affected architecture choices, interfaces, code, data, controls, NFRs, tests, runbooks, cost and recovery. Assign review and re-test, maintain old/new version mapping, and preserve approval history. For a release, snapshot the RTM against exact code, configuration, model/data artifact, environment and test-evidence IDs.

For iterative delivery, update trace links incrementally at story/PR/test close rather than waiting until release. Automate links from issue tracker, repository, CI, test management and observability where possible, while retaining human review of meaning and evidence validity.

## 7. Example rows (illustrative)

| ID | Requirement | Design / implementation | Verification / evidence | Status |
|---|---|---|---|---|
| REQ-SEC-014 | A user authorized for tenant A cannot read tenant B records | HLD identity boundary; LLD authorization policy; API middleware | Negative integration test + audit review for release R | Verified |
| REQ-DATA-022 | Approved source corrections propagate to derived outputs within the agreed freshness window | Data flow, checkpoint/reconciliation component | Correction propagation test + freshness dashboard | Implemented; verification pending |
| REQ-REC-006 | Critical service restoration meets approved RTO/RPO and passes business reconciliation | DR dependency sequence; backup and promotion design | Timed restore exercise and owner sign-off | Waived until date X with risk approval |
| REQ-AI-031 | External actions require per-tool authorization and an approved human gate above defined impact | LLD tool policy and approval workflow | Adversarial tests, audit evidence and human workflow UAT | Approved |

Rows are examples only. Replace IDs, wording, links, status and evidence for the actual project.

## 8. Governance and tooling

Name the requirements owner, matrix custodian, release authority and evidence owners. Define repository/system of record, ID scheme, permissions, approval workflow, baseline method and retention. A spreadsheet may work for a small bounded initiative; larger portfolios often use requirements, issue, test and source systems with stable linking. Choose tools based on ownership, access controls, history, reporting and integration rather than fashionable tooling.

Protect sensitive evidence links and data. Public repositories should use sanitized examples and synthetic IDs. Validate links automatically where possible and review critical trace paths before a release.

## 9. Review checklist

Confirm every approved need is uniquely identified, atomic, owned, scoped, testable and versioned; each critical item links to design and implementation; each verification points to exact release evidence; changes trigger impact analysis; waivers are authorized and time-bounded; orphan tests/components are understood; and dashboards distinguish failures, gaps, exceptions and applicability.

## Sector prompts

- **Financial:** map control objective, critical operation, risk owner, test evidence, exception expiry and audit record.
- **Healthcare:** trace safety/privacy needs to workflow, clinical validation, downtime procedure, correction and user evidence.
- **Retail/supply chain:** trace product/lot/location events to source, transformation, partner exchange, reconciliation and customer outcome.
- **AI/ML:** trace data rights, lineage, model/prompt version, evaluation cohort, safety control, human gate, monitoring and rollback.

## Further reading

- [GS1 Traceability Standard](https://www.gs1.org/standards/traceability)
- [NIST Risk Management Framework](https://csrc.nist.gov/projects/risk-management)
- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/)
