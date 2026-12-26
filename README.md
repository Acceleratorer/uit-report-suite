# UIT Report Suite v3.1

**New student? Read [Hướng dẫn từ A–Z (tiếng Việt)](docs/START-HERE.vi.md) first.**

Modular academic reporting skills for UIT students. Community-maintained conventions, not an official UIT standard.

| Skill | Purpose |
|---|---|
| uit-report | Router, template selection, orchestration |
| uit-lab-report | Exercises, lab evidence |
| uit-do-an | Engineering and software projects |
| uit-tieu-luan | Literature review |
| uit-nckh | Empirical research, ML and scientific papers |
| uit-report-qa | Independent document/evidence QA |
| vietnamese-docx | Vietnamese academic DOCX conventions, templates and layout QA |

## Install in a Codex project
Clone this repository separately from the target project. Install using `python shared/scripts/install.py PATH_TO_PROJECT` (add `--dry-run` for a preview). The installer copies all skills and shared resources, skips byte-identical files, and refuses conflicting files before copying. For tracked installations, use `python shared/scripts/uit_report.py install PATH_TO_PROJECT --upgrade --dry-run`, then rerun without `--dry-run`. Only files matching their last installed SHA-256 may be updated. Older untracked installations require manual reconciliation; obsolete files are never automatically deleted. Preserve sibling layout; do not install only the router. Restart the agent session if needed. Invoke `$uit-report` once; the router loads the specialist itself. See [one-entry workflow](docs/ROUTING.vi.md). For example: "$uit-report Viết báo cáo CS116 theo PDF mẫu, tạo paper/main.tex và PDF".

## Generate and build
From this repository root, Python 3.10+:
```sh
python shared/scripts/scaffold.py scientific-article paper
python shared/scripts/build.py paper --strict
python -m unittest discover -s tests
```
Available profiles: classic-technical, scientific-article, lab-report. Source templates are placeholders, not completed reports. To enable BibTeX after adding citations and verified entries, uncomment the two commands in `sections/references.tex`. Only compile trusted LaTeX projects; disabling shell escape is not a full sandbox. Edit metadata and sections; add verified bibliography and figures. Build needs XeLaTeX, latexmk and relevant TeX packages. Fonts must be installed locally; fallback is Latin Modern Roman. A basic DOCX scaffold is available through the unified CLI; it is not a pixel-identical conversion of LaTeX.

## Design
Content workflows and layout profiles are independent. Lecturer template overrides defaults. The classic profile is inspired by an NT536 technical report; scientific profile by a CS116 single-column report. No sample PDF or personal data is distributed. The lab profile is a proposed default. Routing cases are manual evaluation fixtures, not proof of LLM routing accuracy. QA must inspect rendered pages and evidence; scripts alone do not certify readiness.

Subagents are optional, subject to runtime support and user authorization. Use separate evidence outputs and integrate centrally. See shared/policies.md.

## PDF diagnostics and smoke tests
```sh
pip install -r requirements-qa.txt
python shared/scripts/pdf_qa.py paper/build/main.pdf paper/qa --render
python tests/smoke_build.py smoke-output
```
PDF diagnostics report page sizes, font usage, TODOs, extraction anomalies and out-of-page text spans. This is not visual or scientific QA; inspect all rendered pages and the evidence. The same tool can inspect a supplied PDF template without rendering or copying text. CI runs unit tests on Windows/Linux and builds all profiles with a bibliography on Linux. Smoke output is explicitly a synthetic layout fixture, not student data. Native Codex role files are available through the explicit install-agents command; generic/serial fallback remains available.

## Bắt đầu nhanh cho sinh viên UIT

Xem [hướng dẫn tiếng Việt](docs/QUICKSTART.vi.md). Công cụ chạy local; không yêu cầu API key và không gửi PDF mẫu lên mạng.

```powershell
pip install -r requirements-student.txt
python shared/scripts/uit_report.py doctor
python shared/scripts/uit_report.py profiles
python shared/scripts/uit_report.py new scientific-article paper
python shared/scripts/uit_report.py build paper --strict
```

Use `--metadata student.json` for plain-text author/course fields. Use `--format docx` for a basic Word draft and export PDF manually. Use `inspect sample.pdf observations.json` to extract layout observations, not the source text; then review them and create an explicit `--layout layout.json` override (margins and font only). See examples/ for empty configuration files. No exact PDF-to-template reconstruction or scientific verification is promised.

## Vietnamese DOCX integration

The `skills/vietnamese-docx` folder integrates the reusable Vietnamese document
workflow from
[`bGiaHuy/vietnamese-docs-style`](https://github.com/bGiaHuy/vietnamese-docs-style).
It adds Vietnamese academic writing guidance, editable templates, OOXML layout
helpers and selective DOCX validation. Invoke `$uit-report` once and load this
skill as secondary guidance for every Vietnamese or bilingual document/report,
including LaTeX reports. DOCX requests additionally use its editable templates
and OOXML tooling. The import keeps the upstream MIT license and attribution. Demo screenshots,
evaluation logs and unrelated generated examples are excluded from the suite.

## Demo reports / Báo cáo mẫu

See [three reproducible examples](docs/DEMOS.vi.md) with synthetic data and actual computed results. Try:
```powershell
python shared/scripts/uit_report.py demo scientific-article demo-paper
python shared/scripts/uit_report.py build demo-paper --strict
```
CI publishes compiled examples and evidence in the `student-demo-reports` artifact. These are educational examples, not ready-to-submit assignments.

## Community

MIT-licensed suite code and original templates; see [LICENSE](LICENSE) and [CONTRIBUTING.md](CONTRIBUTING.md). The suite is community-maintained, not endorsed by UIT. Student content and third-party assets retain their own rights.

## Course-aware routing

The community registry contains advisory guidance for CS116, IT005, IT010, IT002 and NT536. It does not prescribe official rubrics, scores or formatting. A course can have multiple deliverable types. Inspect assignment and sample before choosing a layout. Debug with `python shared/scripts/uit_report.py plan "Đồ án Kaggle CS116" --sample`. The agent must review keyword hints; unknown and ambiguous requests are not silently forced into a profile.

## Optional native Codex roles

```powershell
python shared/scripts/uit_report.py install "$HOME"
python shared/scripts/uit_report.py install-agents "$HOME" --dry-run
python shared/scripts/uit_report.py install-agents "$HOME"
```
User-scope installation places resources in ~/.agents and optional role files in ~/.codex/agents. Replace "$HOME" with a project path for project scope. Native roles are opt-in; no model, permissions or config.toml changes. See shared/agents.md and the [Codex custom agent documentation](https://learn.chatgpt.com/docs/agent-configuration/subagents). Local tools are not an autonomous report-writing engine without an agent runtime. Tests validate files and install behavior, not live model delegation.
