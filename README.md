# UIT Report Suite v2

Modular academic reporting skills for UIT students. Community-maintained conventions, not an official UIT standard.

| Skill | Purpose |
|---|---|
| uit-report | Router, template selection, orchestration |
| uit-lab-report | Exercises, lab evidence |
| uit-do-an | Engineering and software projects |
| uit-tieu-luan | Literature review |
| uit-nckh | Empirical research, ML and scientific papers |
| uit-report-qa | Independent document/evidence QA |

## Install in a Codex project
Clone this repository outside or inside your project. Copy the whole `skills/` directory contents into the target project's `.agents/skills/`, and copy `shared/` to `.agents/shared/`. Preserve sibling layout; do not install only the router. Review existing files before copying. Restart the agent session if needed. Invoke `$uit-report` or the specialist directly. For example: "$uit-report Viết báo cáo CS116 theo PDF mẫu, tạo paper/main.tex và PDF".

## Generate and build
From this repository root, Python 3.10+:
```sh
python shared/scripts/scaffold.py scientific-article paper
python shared/scripts/build.py paper
python -m unittest discover -s tests
```
Available profiles: classic-technical, scientific-article, lab-report. Source templates are placeholders, not completed reports. Edit metadata and sections; add verified bibliography and figures. Build needs XeLaTeX, latexmk and relevant TeX packages. Fonts must be installed locally; fallback is Latin Modern Roman. DOCX is a supported specialist workflow when appropriate tools exist, not an automated generator in this release.

## Design
Content workflows and layout profiles are independent. Lecturer template overrides defaults. The classic profile is inspired by an NT536 technical report; scientific profile by a CS116 single-column report. No sample PDF or personal data is distributed. The lab profile is a proposed default. Routing cases are manual evaluation fixtures, not proof of LLM routing accuracy. QA must inspect rendered pages and evidence; scripts alone do not certify readiness.

Subagents are optional, subject to runtime support and user authorization. Use separate evidence outputs and integrate centrally. See shared/policies.md.
