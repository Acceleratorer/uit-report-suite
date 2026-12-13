# Optional subagent orchestration

Use for substantial reports only when the runtime supports agents and the user authorizes delegation. This file is a workflow reference, not a runtime-specific agent registration.

- Coordinator: owns route, template, deliverable scope, evidence ledger and final integration.
- Repository auditor: read-only source inspection; record file/commit/function/log locators and distinguish code from execution.
- Literature verifier: verify original papers, citations and metric definitions; return bibliography candidates with sources.
- Data analyst: run lightweight permitted analysis; record inputs, split and reproducible scripts; own figures only.
- Writer: use reconciled evidence to edit designated sections; no invented results.
- QA reviewer: inspect source, logs, rendered PDF pages and evidence independently of writing; report PASS/FAIL/NOT RUN.

Parallelize independent audit, literature and data tasks; wait for their evidence before final writing. Give every agent unique paths or read-only scope. Reconcile discrepancies centrally. If agents are unavailable, run these phases serially. Do not claim subagent use unless actually performed. No unapproved GPU experiments, submission, publication or remote writes.
