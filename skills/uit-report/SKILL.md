---
name: uit-report
description: >-
  Route UIT academic reports, lab reports, course projects, literature reviews and research papers; use also when a lecturer supplies a template.
---

# UIT report router

Resolve the suite root from this skill's actual file location (two directories above its folder); read shared/policies.md and shared/templates/registry.json. If installed alone, use the same policies described here and report missing resources. Explicit assignment/template requirements override defaults; never invent evidence or personal metadata.

## Routing
Classify by methodology, not by the label đồ án. Read exactly one primary sibling SKILL.md:
- Lab exercises and practical tasks: uit-lab-report.
- Implementation, deployment, software or system design: uit-do-an.
- Literature survey without original experiments: uit-tieu-luan.
- Empirical ML, Kaggle, algorithm experiments or scientific paper: uit-nckh.
- Review only: uit-report-qa.
- DOCX creation or revision: load `vietnamese-docx` for Vietnamese document
  conventions and DOCX QA tooling, while keeping the methodology specialist as
  the primary workflow when the document is also a project, lab report or paper.

For every Vietnamese or bilingual document/report request, also load
`vietnamese-docx` as a secondary style and document-QA layer, regardless of
whether the production backend is LaTeX or DOCX. It supplies Vietnamese
typography, structure, editorial checks and document validation. The selected
methodology specialist remains primary and controls the evidence workflow.

The user only needs to invoke this router. Read the selected sibling skill yourself; do not ask the user to choose specialist names. Course code alone never determines the report kind. Use shared/courses/registry.json for advisory course guidance only; use the actual assignment, sample and evidence to decide. `uit_report.py plan` provides conservative keyword hints, not authoritative routing. If hints are ambiguous, resolve from the actual task and files; ask only if an essential ambiguity remains.

A supplied template overrides layout, not the evidence workflow. If mixed, choose the dominant deliverable and load only relevant secondary guidance. Do not recurse into the router from a specialist.

## One-entry workflow
Read the assignment and existing project first. Identify missing inputs, choose mode (write, revise, scaffold or review), infer the requested output, and record selected specialist, course, layout and backend. If the user requests a complete report, continue through source creation, compile and QA without requiring them to invoke another skill. For a revision preserve existing files and edit only authorized content. Do not interpret a keyword match as permission to execute costly experiments or submit work.

## Execute
1. Inspect assignment, provided samples, repo, logs and existing outputs. Record route, template, backend and unresolved requirements.
2. Choose a registered layout or derive a custom profile from the sample. Do not treat any default as an official university-wide requirement.
3. Guided mode only when requested: propose outline. Otherwise proceed autonomously for reversible work; use TODO markers for missing metadata.
4. Follow specialist workflow. For substantial work, delegate independent repo audit, literature, data and QA tasks if subagents are available and authorized. Read shared/agents.md for named native roles, scope and integration gates. Prefer serial work for simple labs, and at most three concurrent evidence workers for substantial reports. Use installed native agents when available; otherwise use generic agents or serial fallback. Do not change runtime configuration or permissions. Give each agent separate output paths; integrate and verify their evidence centrally.
5. Produce requested source and PDF. Default to XeLaTeX source for scientific work; respect explicit DOCX requests.
6. Read sibling uit-report-qa/SKILL.md. Run build.py --strict where applicable, pdf_qa.py --render, and visually inspect each page, deliver source, PDF and HANDOFF.md. Never claim final-ready with unresolved required evidence. Report actual delegation and separate compilation, visual and scientific QA statuses.

Use shared/scripts/scaffold.py for new LaTeX projects, build.py for compilation. Do not overwrite existing work. Do not publish or submit reports without authorization.

## Student tooling
Use `shared/scripts/uit_report.py doctor` to check dependencies, `profiles` to list defaults, and `new PROFILE OUTPUT --metadata student.json` to create a draft. For lecturer PDF samples use `inspect PDF observations.json` and inspect rendered pages. Measurements are observations, not requirements. Only pass `--layout reviewed-layout.json` after reviewing the margin/font overrides; other structure must be adapted in source. For Word requests use `new ... --format docx` for an editable scaffold; update fields and export/inspect PDF in Word or another compatible editor. Never commit student metadata or supplied PDFs to public repositories.
