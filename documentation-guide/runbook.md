# Production Runbook: Enterprise Reference

[Guide index](README.md) · [DR plan](dr-plan.md) · [HLD](hld.md) · [NFR](nfr.md)

## 1. Purpose and scope

A runbook gives an authorized operator a safe, repeatable path to understand and respond to a known operational condition. It should reduce diagnosis time and accidental harm by stating prerequisites, checks, decision points, permitted actions, expected results, escalation and recovery validation.

A runbook is not a dashboard, architecture document, full incident-management policy or collection of unreviewed commands. It is versioned operational procedure tied to a service/component, release, alerts and access model. Keep live endpoints, account IDs, internal contacts and privileged commands in appropriate controlled systems; do not place secrets or sensitive production data in public docs.

## 2. Document control and readiness

Each procedure needs stable ID, title, service/component, owner, on-call/support group, severity/alert trigger, last tested date, reviewer, version, environments, permissions, prerequisites, related dashboard/alerts, DR plan, escalation path and change history. State the exact software/configuration or known conditions it covers.

Define roles: incident commander or lead, operator, subject-matter/data owner, security/privacy, business decision owner, communications and vendor liaison. A single person may hold multiple roles in small teams, but high-impact operations may require separation of duties. Provide alternatives for unavailable owners.

Before an action, state required authorization, change/incident record, customer-impact approval, backup/checkpoint and stop condition. Distinguish read-only diagnosis from mutating action. Prefer least privilege, dry-run and reversible steps.

## 3. Safe response structure

Use a consistent flow:

1. **Recognize:** alert name, symptoms, affected population, time window and known false positives.
2. **Triage:** confirm current impact, error budget, scope, recent releases, dependency status and data integrity.
3. **Contain:** limit blast radius; pause unsafe writes or jobs if authorized; preserve evidence.
4. **Mitigate:** choose the approved branch for the observed cause; document action and result.
5. **Validate:** confirm recovery at technical and business levels; check for backlog or latent damage.
6. **Communicate and close:** update status, hand off, remove temporary controls, create follow-up and record timeline.

At every decision, record observation, timestamp, action, executor role, approval and result in incident system. Stop and escalate if observed conditions differ from assumptions.

## 4. Triage details

Capture alert/run ID, environment/region, service release, correlation ID, start time, affected journey/tenant scope using approved identifiers, recent changes, dependency symptoms, queue age, saturation, error rate, freshness/completeness and customer reports. Compare multiple signals; one metric can be misleading.

Use read-only diagnostic steps first. Check service health, SLO dashboard, dependency status, deployment history, certificate/identity expiry, quota, data quality and logs/traces with access controls. Do not dump sensitive payloads into tickets or chat. Preserve a minimal, approved evidence set with timestamps and access trail.

## 5. Decision and action table

| Observation | Safe next step | Stop / escalate when |
|---|---|---|
| Elevated errors after a release | Compare release/config, verify scope, use approved rollback path | Migration is incompatible or rollback safety is unknown |
| Queue age increasing | Check worker capacity, dependency latency, poison/dead-letter rate | Replay could duplicate irreversible effects or violate freshness |
| Data quality/reconciliation fails | Pause downstream publication if authorized; preserve checkpoint | Source-of-truth or correction authority is unclear |
| Credential failures | Confirm expiry/rotation status; use approved identity recovery | Suspected compromise or privilege boundary breach |
| Model/LLM output concern | Apply approved feature disable/fallback and preserve version/evaluation evidence | Potential harm, privacy exposure or unapproved action |
| Region/provider outage | Follow DR/provider procedure and record activation authority | Recovery exceeds objective or integrity is uncertain |

This is an example layout, not universal action authorization. Service owners must fill in actual thresholds, approval and exact procedure.

## 6. Action instructions

For every mutating step include: purpose; authorized role; prerequisite state; exact controlled command/UI procedure; expected output; timeout; impact; verification; rollback or forward-repair; and stop condition. Use placeholders only when they cannot be confused with real credentials. Prefer link to maintained scripts with code review rather than copy-pasted destructive commands.

If an action can delete, overwrite, replay, reprocess, change access, shift traffic, charge money, message a customer or alter a clinical/financial record, explain idempotency and approval explicitly. Require a checkpoint or peer review where risk policy calls for it. Never use an untested command from an old incident as a production procedure.

## 7. Common operational branches

### Queue backlog

Confirm producer volume, worker health, dependency throughput, oldest message age and duplicate/dead-letter rate. Estimate drain time using observed processing capacity. Scale only within quota and downstream-safe limits. Do not replay dead letters in bulk until poison cause and idempotency are understood. Validate result counts and business freshness after recovery.

### Data quality or pipeline failure

Identify source partition/checkpoint, schema version, data arrival/freshness and failed quality rule. Prevent bad output from becoming authoritative if procedure allows. Preserve raw input and lineage. Decide whether to retry, quarantine, correct upstream or backfill with data-owner approval. Reconcile downstream records and avoid silent overwrite.

### Model or retrieval degradation

Confirm model/prompt/index version, feature freshness, evaluation/safety signal, provider status and affected task. Use approved fallback or disable path where available. Route unsafe or high-impact decisions to human review. Do not promote an unvalidated model to silence an alert. Record affected outputs for policy-approved review/correction.

### Identity or security incident

Treat unusual privilege use, secret exposure or cross-tenant access as potential security incident. Stop unsafe access through approved process, preserve audit evidence and involve security incident commander. Avoid rotating credentials in a way that blocks recovery without coordinating dependent services. Follow the dedicated incident-response plan.

## 8. Escalation, communication and closure

Define severity and escalation thresholds locally. State when to page SRE, data owner, security, product/business owner, supplier, privacy/legal or executive incident command. Include response expectations, alternate path, update cadence, status channel and approval authority. External and regulatory communications belong to authorized roles.

Closure requires: service restored to approved state; business outcomes and data integrity checked; queue/backlog reconciled; temporary access/flags removed or owned; monitoring stable for stated period; stakeholders updated; timeline and decisions recorded; and follow-ups assigned. Link a post-incident review when impact or policy requires.

## 9. Testing and maintenance

Exercise runbooks in staging or tabletop with realistic role and access constraints. Verify alerts link to the right procedure, command output matches expected steps, permissions still work, dependencies are current, rollback is safe, and operators can execute within the target. Record date, version, participants, findings, owners, due dates and retest.

Review after incidents, architecture/dependency changes, alert changes, staff/team transfer, recovery exercise and at risk-based intervals. Remove stale instructions. Maintain version and change history. A runbook with no tested date is a known uncertainty and should be treated as such.

## 10. Reusable runbook template

- **ID/title/service/version/status/owner/reviewer**
- **Trigger and severity:** alert, symptom, threshold, affected population
- **Impact and scope:** business journey, data/system boundary, start time
- **Roles and permissions:** executor, approver, escalation, alternate
- **Prerequisites:** dashboards, access, approvals, safe checkpoint
- **Read-only triage:** ordered checks and expected observations
- **Decision branches:** condition, action, stop criteria
- **Mutating procedures:** exact approved steps and impact
- **Validation:** technical, data and business completion criteria
- **Rollback/forward repair:** decision authority and validation
- **Communication:** audience, cadence, approved messenger
- **Closure:** stability window, reconciliation, cleanup, evidence
- **Test history and follow-up**

## Domain prompts

- **Financial:** transaction hold/release authority, ledger reconciliation, maker-checker, audit and customer communication.
- **Healthcare:** clinical escalation, downtime records, patient safety, correction/provenance and restart approval.
- **Retail:** store/warehouse impact, stock and order reconciliation, peak trading and partner recovery.
- **AI/data:** model/data version, drift or freshness, safe disable/fallback, human review and affected-output handling.

Validate procedures with the actual operational and domain owners.

## Further reading

- [Google SRE Workbook](https://sre.google/workbook/table-of-contents/)
- [Google Cloud Architecture Framework: operational excellence](https://cloud.google.com/architecture/framework/operational-excellence)
- [NIST SP 800-61 Computer Security Incident Handling Guide](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
