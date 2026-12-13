---
name: uit-report-qa
description: >-
  Audit UIT academic reports, LaTeX or Word sources, PDFs, evidence, references and formatting before submission.
---

# uit-report-qa

Resolve the suite root from this skill's actual file location (two directories above its folder); read shared/policies.md and shared/templates/registry.json. If installed alone, use the same policies described here and report missing resources. Explicit assignment/template requirements override defaults; never invent evidence or personal metadata.

Default template: preserve-existing.

Do not restyle unless asked. Check requirements, section order, author fields, evidence, calculations, citations, attribution and contradictions. Check actual compilation exit status, missing glyphs, unresolved references, significant overfull boxes, pagination, captions, tables and every rendered page. For DOCX update fields and inspect rendered output when tooling exists. A successful build is not scientific validation. Record PASS, FAIL, NOT RUN separately for compilation, visual review, evidence and required metadata. Report blockers in HANDOFF.md; distinguish cosmetic warnings from submission blockers.

For writing tasks, finish with the shared QA workflow and deliver editable source plus requested outputs. For QA-only requests, report findings without modifying files unless requested.

## Tooling
For trusted LaTeX projects use `python shared/scripts/build.py PROJECT --strict`. For PDF inspection install `requirements-qa.txt` from the suite checkout, then `python shared/scripts/pdf_qa.py FILE.pdf QA_DIR --render`. Read report.json and inspect every rendered PNG. Automated flags are diagnostic; blank pages and TODOs are expected in some drafts. Never mistake rendered output for completed visual review.
