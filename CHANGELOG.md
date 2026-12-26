# Changelog

## v3.1.1 (2026-12-26)

- Made `vietnamese-docx` an automatic secondary style and document-QA layer for
  Vietnamese and bilingual report requests, including LaTeX output.
- Added `supporting_skills` to route plans so callers can see the fused skill
  explicitly.

## v3.1.0 (2026-12-26)

- Integrated the MIT-licensed `vietnamese-docx` skill from
  `bGiaHuy/vietnamese-docs-style`.
- Added Vietnamese academic document guidance, DOCX templates, OOXML layout
  helpers and validation scripts under `skills/vietnamese-docx`.
- Added conservative DOCX routing hints while preserving the existing
  methodology-first report router.
- Added a regression test for the imported skill structure and DOCX route.

## v3.0.0 (development)

- Six optional native Codex role TOMLs and safe opt-in installer.
- Evidence reconciliation and independent review gates, serial fallback.
- Vietnamese beginner guide for user-wide/project-scoped installation, prompts and troubleshooting.
- Structural and installer tests; live delegation not yet benchmarked.

## v2.4.0

- One-entry router and advisory course registry for five course codes.
- Conservative CLI routing hints and ambiguity tests.
- Fix lab demo line overflow and add modest emergency stretch to LaTeX profiles; strict checks unchanged.

## v2.3.0

- Reproducible synthetic reports for all three LaTeX profiles with actual executed evidence.
- Safe tracked upgrades using SHA-256 manifest, dry run and conflict protection.
- Demo build artifacts in CI, Vietnamese demo documentation and contribution guidelines.
- MIT license for the suite.

## v2.2.0

- Unified CLI, local dependency doctor, validated JSON metadata and reviewed font/margin overrides.
- Local PDF layout observations without exporting sample text.
- Basic editable DOCX scaffolds and Vietnamese student quickstart.
- Student workflow tests on Linux and Windows; Word visual QA still required.

## v2.1.0

- Non-overwriting installer, evidence ledger and bibliography hooks.
- Classic template typography/pagination fixes and font fallback.
- Strict compile log checks and PDF diagnostics/rendering.
- Windows/Linux unit CI and Linux LaTeX smoke builds.
- Optional subagent workflow guidance.

## v2.0.0 (initial modular implementation)

- Router, four specialist workflows and independent QA.
- Shared integrity and layout registry.
- Three editable LaTeX scaffolds and build helper.
- Structural tests and manual routing fixtures.
