# Optional subagent orchestration

Use only when supported and authorized. The primary agent is coordinator and remains responsible for route, scope, evidence reconciliation and final integration. Native role assets are in shared/native-agents and may be installed with uit_report.py install-agents PROJECT; otherwise use generic agents with the same instructions or execute serially.

| Role | Scope |
|---|---|
| uit-repo-auditor | Read source, notebooks and logs, never edit |
| uit-literature-verifier | Verify citations and metric definitions |
| uit-data-analyst | Bounded local analysis; assigned figures and evidence only |
| uit-academic-writer | Assigned sections from reconciled claims |
| uit-document-engineer | Assigned document source, build and rendering |
| uit-independent-reviewer | Read-only rubric, evidence and visual QA findings |

## Stages and gates
1. Coordinator reads the actual assignment and sample; selects route, template, format, scope and permitted operations. Simple labs normally stay serial.
2. For substantial reports, if allowed, delegate at most three independent evidence tasks at once (repo, literature, data). Never spawn recursively. Close completed threads where supported. If unavailable, run serially.
3. Reconcile claims centrally. Every quantitative claim needs source, locator, version, value, status and caveat. Conflicting claims remain disputed until direct evidence resolves them. Never choose the most flattering score; separate public/private/validation and filename scores.
4. Write only after reconciliation. Assign disjoint section paths; no concurrent writers in a single file. Coordinator merges and verifies citations and cross-references.
5. Document engineer compiles and renders; reviewer checks source, logs and each rendered page independently. Return prioritized findings, not an unsupported pass. Coordinator fixes material issues and reruns affected QA.
6. Handoff records actual roles used (or serial fallback), commands, evidence, missing items and distinct technical/visual/scientific statuses.

No unapproved GPU experiments, submission, publication, remote writes or disclosure of private files. Native role configurations inherit the user's runtime/model choices; no global settings are changed. The read-only role configuration is defense in depth, not a substitute for user permission and scope. Subagents can increase token use; avoid unnecessary delegation.

Reference: https://learn.chatgpt.com/docs/agent-configuration/subagents
