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

A supplied template overrides layout, not the evidence workflow. If mixed, choose the dominant deliverable and load only relevant secondary guidance. Do not recurse into the router from a specialist.

## Execute
1. Inspect assignment, provided samples, repo, logs and existing outputs. Record route, template, backend and unresolved requirements.
2. Choose a registered layout or derive a custom profile from the sample. Do not treat any default as an official university-wide requirement.
3. Guided mode only when requested: propose outline. Otherwise proceed autonomously for reversible work; use TODO markers for missing metadata.
4. Follow specialist workflow. For substantial work, delegate independent repo audit, literature, data and QA tasks if subagents are available and authorized. Read shared/agents.md for roles and integration rules. Give each agent separate output paths; integrate and verify their evidence centrally.
5. Produce requested source and PDF. Default to XeLaTeX source for scientific work; respect explicit DOCX requests.
6. Read sibling uit-report-qa/SKILL.md. Run build.py --strict where applicable, pdf_qa.py --render, and visually inspect each page, deliver source, PDF and HANDOFF.md. Never claim final-ready with unresolved required evidence.

Use shared/scripts/scaffold.py for new LaTeX projects, build.py for compilation. Do not overwrite existing work. Do not publish or submit reports without authorization.

## Student tooling
Use `shared/scripts/uit_report.py doctor` to check dependencies, `profiles` to list defaults, and `new PROFILE OUTPUT --metadata student.json` to create a draft. For lecturer PDF samples use `inspect PDF observations.json` and inspect rendered pages. Measurements are observations, not requirements. Only pass `--layout reviewed-layout.json` after reviewing the margin/font overrides; other structure must be adapted in source. For Word requests use `new ... --format docx` for an editable scaffold; update fields and export/inspect PDF in Word or another compatible editor. Never commit student metadata or supplied PDFs to public repositories.
