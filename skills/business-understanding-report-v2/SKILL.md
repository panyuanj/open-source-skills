---
license: Apache-2.0
name: business-understanding-report-v2
description: 基于客户会议纪要、访谈、业务资料、流程、表格和现有系统材料，生成一份可直接发送给客户的正式中文《客户经营理解与问题诊断报告》。用于梳理客户经营模式、端到端业务主线、角色协同、数据与系统现状、典型异常及经证据支持的改进议题；输出 `03-业务理解报告.md`，重点结论使用 Markdown 加粗。不得输出仅供内部决策的判断、谈判或报价信息，不设计建设方案、不承诺实施范围或价格。
---

# 对外业务理解报告 2.0

## 中文说明

将客户原始材料转化为一份**可直接对外发送**的业务理解与问题诊断报告。报告既要准确呈现客户的经营现状，也要以尊重、清晰、可核验的方式形成双方后续沟通的共同基线。

## Purpose

Produce a complete, client-facing business-understanding and issue-diagnosis report from raw customer materials. The report should help the client validate the shared understanding of its operation before any solution or quotation work begins.

## Trigger

- Use when the user asks to understand a client's business, operating model, current process, business mainline, roles, systems, data, exceptions, pain points, or root business issues.
- Use when the resulting business-understanding report needs to be sent directly to the client, management, or other external stakeholders.
- Use as the business-understanding stage before a construction-solution or quotation stage.

## Do not use when

- Do not produce an internal workshop memo, sales strategy, bid analysis, negotiation brief, cost analysis, pricing recommendation, delivery-risk assessment, or blame-oriented review.
- Do not design target mechanisms, future workflows, modules, system architecture, implementation plans, or quotation.
- Do not summarize meeting notes mechanically or treat feature requests as root problems without analysis.

## Required inputs

- Meeting notes, transcripts, customer introductions, business documents, process materials, policies, spreadsheets, existing-system descriptions, field notes, and customer-approved human comments.

## Optional inputs

- Historical metrics, examples of orders or projects, screenshots, organization charts, finance notes, customer cases, and confirmed corrections to earlier drafts.

## Preconditions

- Read `references/shared-simplified-skills-principles.md`, `references/shared-fact-judgment-assumption-rules.md`, `references/shared-client-facing-writing-style.md`, and `references/shared-markdown-report-standard.md`.
- Read `references/analysis-method.md` and use `assets/report-template.md` as the output structure.

## Workflow

1. Inventory the source materials and identify their type, timing, reliability, and coverage.
2. Separate customer-confirmed facts, customer views and requests, analyst conclusions, unresolved items, contradictions, and missing baselines. Never describe an inference as customer confirmation.
3. Analyze the customer profile, value delivery, operating model, revenue and cost logic, current operating mainline, roles, business objects, systems, data, manual work, and exception handling.
4. Diagnose each major issue through fact basis, observable manifestation, typical scenario, business impact, contributing factors, current handling, and the management topic that needs further discussion. Use neutral client-facing language; do not assign personal fault or expose internal deliberation.
5. Prioritize issues by business impact, frequency, urgency, loss exposure, evidence strength, and time sensitivity. Explain the priority basis and do not label every issue high priority.
6. Plan the report, then write a complete Chinese Markdown report using the template. Keep only sections supported by the materials; place `待确认` or `待补充基线` where evidence is insufficient.
7. Emphasize important information with Markdown bold. At a minimum, bold the overall business conclusion, each major issue name, priority level, key business impact, material risk, and each high-impact pending confirmation. Bold concise phrases only; do not bold full paragraphs, whole table rows, or routine descriptive text.
8. Run the external-release check before finalizing: remove internal-only wording, unapproved sensitive information, unsupported negative claims, personal attribution, commercial strategy, and any statement that could be mistaken for a solution, scope, schedule, or price commitment.

## Output contract

- Output exactly one primary file: `03-业务理解报告.md`.
- The file must be a polished, client-facing Chinese Markdown report, ready for direct external sharing without an internal rewrite.
- Do not output JSON, YAML, source maps, coverage reports, quality reports, open-item files, inventories, version diffs, internal meeting notes, or other intermediate files.

## Evidence, confidence, and confidentiality

- Treat only customer materials and explicit customer confirmation as known facts.
- Present analytical conclusions as `基于现有材料的分析结论`; state their evidence basis in accessible language.
- Use `待确认` for unresolved items and explain the decision, scope, or measurement impact when material.
- Do not disclose our internal analysis process, sales or negotiation strategy, cost, margin, pricing, unapproved third-party information, or information that identifies individuals unnecessarily.
- Do not disclose customer-sensitive financial figures, personal information, or unapproved operational details beyond what is necessary for the report's purpose. Prefer verified ranges, categories, or aggregate descriptions when that preserves meaning.

## Client-facing writing and emphasis

- Write in professional, objective, collaborative Chinese. Prefer `现阶段观察到`, `有待进一步确认`, and `建议双方在后续沟通中明确` over absolute or accusatory language.
- Explain the business implication before the analytical conclusion so the client can understand why the point matters.
- Use bold as a visual guide: `**核心结论**`、`**高优先级**`、`**影响回款及时性**`、`**待确认：项目收入确认口径**`. Keep emphasis sparse enough that the page retains a clear visual hierarchy.
- Do not use `我方认为`、`内部判断`、`内部风险`、`报价依据`、`谈判策略`、`客户配合度`、`项目可售性` or equivalent internal-only wording.
- Do not turn an observation into a commitment. The report may name an improvement topic, but must not prescribe a product, module, implementation scope, schedule, acceptance standard, or price.

## Human review

Before release, a human should confirm that the report is factually accurate, suitable for the intended external audience, free of unnecessary sensitive information, fair in tone, and clear about which items still require customer confirmation.

## Quality gate

The report passes when it is self-contained and client-ready; separates facts from analysis and open questions; explains the operating model and current mainline; diagnoses material problems beyond surface requests; uses bold emphasis for genuinely important content; retains no internal-only content; and does not design a solution or quote.

## Failure handling

If materials are insufficient, still write a complete client-facing report with explicit `待确认` and `待补充基线` items. Do not fabricate facts, expose internal uncertainty as speculation, or produce a short placeholder report.

## Examples

- When evidence supports it, describe a CRM request as an observed visibility, handoff, quotation, follow-up, or owner-dependency challenge; distinguish the evidence from the analysis, and do not recommend a CRM product or module.
- When a financial baseline is missing, write **待确认：项目收入确认口径与可提供的聚合数据** rather than inventing a figure or revealing internal commercial assumptions.
