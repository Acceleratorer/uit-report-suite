# Vietnamese DOCX integration

This folder brings the reusable Vietnamese DOCX workflow from [`bGiaHuy/vietnamese-docs-style`](https://github.com/bGiaHuy/vietnamese-docs-style) into UIT Report Suite.

Use `$uit-report` for routing. For Word output or DOCX revision, the router can load `vietnamese-docx` alongside the methodology specialist. Run the local CLI from this folder with `python scripts/cli.py doctor`; run document validation with `python scripts/validate_docx.py OUTPUT.docx --profile academic` as described in `SKILL.md`.

The imported subset keeps the skill instructions, references, DOCX tooling, schemas and templates. Demo screenshots, evaluation logs and unrelated generated examples are intentionally excluded. The upstream MIT license and attribution are kept in `LICENSE`.
