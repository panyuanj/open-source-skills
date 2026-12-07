# Report Skills Principles

This report skill set is for method validation and human review, not workflow automation. The primary report produced by this skill is a client-facing artifact and must be suitable for direct external review.

## Core Principles

- Simplify artifacts, not professional analysis.
- One skill produces one primary Markdown report by default.
- Keep facts, judgments, assumptions, open questions, boundaries, and self-checks inside the same report.
- Prefer complete, readable reports over fragmented JSON objects, source maps, coverage reports, status files, and gate files.
- Let humans read, edit, and confirm each stage before the next stage.
- Do not build schemas, state machines, orchestration, databases, or web workbenches until the method is stable across real projects.
- Keep internal cost, profitability, sales strategy, resource assessment, and unapproved delivery judgments out of the client-facing report.

## Re-Systemization Conditions

Consider rebuilding structured objects and automation only when the same skill has run stably in three to five real projects, the report structure stops changing materially, repeated fields and objects become obvious, input and output contracts are clear, pass/fail criteria are clear, and human review focuses on local content judgment rather than major structure changes.
