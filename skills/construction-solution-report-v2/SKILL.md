---
license: Apache-2.0
name: construction-solution-report-v2
description: 基于客户原始材料、`03-业务理解报告.md`、客户确认意见及允许对外披露的平台与技术能力材料，生成可直接发送给客户的正式中文数智化建设方案。用于设计目标经营机制、业务主线、模块、数据、集成、架构、实施阶段、双方责任、交付物、验收和范围边界；只输出 `04-建设方案.md`，重点结论使用 Markdown 加粗。不得包含内部成本、利润、报价策略、资源评估、销售判断或未批准承诺。
---

# 对外数智化建设方案 2.0

## 中文说明

将已确认的业务理解转化为一份**可直接对外发送**、可评审、可实施、可验收的数智化建设方案，并保持问题、目标机制、能力、模块、交付与边界之间的可追溯关系。

## Purpose

Turn confirmed business understanding into a formal client-facing digital construction solution. Move from evidenced business problems to target mechanisms, digital capabilities, module design, delivery scope, responsibilities, and acceptance logic without exposing internal commercial or delivery deliberations.

## Trigger

- Use after `03-业务理解报告.md` exists or equivalent business understanding has been confirmed.
- Use when the user requests a complete external construction solution, digital transformation plan, business mechanism design, module plan, data and integration plan, architecture, phased roadmap, delivery scope, or acceptance framework.
- Use when the resulting solution must be suitable for direct customer or external stakeholder review.

## Do not use when

- Do not calculate or disclose internal cost, effort, margin, bottom price, discount space, payment strategy, quotation logic, sales strategy, internal resource capacity, or delivery confidence scoring.
- Do not expose confidential product roadmaps, platform limitations, reusable internal assets, third-party terms, or technical details that are not approved for external disclosure.
- Do not stack customer feature requests into a function list without mechanism design.
- Do not make unsupported commitments on scope, schedule, staffing, outcome, acceptance, integration, migration, automation, AI capability, or third-party services.

## Required inputs

- Original customer materials, `03-业务理解报告.md`, customer or human confirmations and revisions, externally disclosable product/platform/technical capability materials, and existing-system materials.

## Optional inputs

- Customer-approved proposal drafts, architecture notes, delivery constraints, deployment requirements, data samples, procurement requirements, acceptance requirements, brand materials, and contractual boundary guidance.

## Preconditions

- Read `references/shared-simplified-skills-principles.md`, `references/shared-fact-judgment-assumption-rules.md`, `references/shared-client-facing-writing-style.md`, and `references/shared-markdown-report-standard.md`.
- Read `references/solution-method.md` and use `assets/report-template.md` as the output structure.
- Treat any source marked confidential, internal, draft, or unapproved as analysis input only; do not reproduce its sensitive content in the external report.

## Workflow

1. Recheck the business-understanding report, original materials, confirmations, contradictions, and unresolved baselines.
2. Validate whether each proposed construction topic has an evidenced business problem, avoids duplication, and addresses a mechanism rather than merely repeating a requested feature.
3. Design the target operating mechanism for each core issue: managed object, lifecycle state, roles, rules, control points, approvals, validation, alerts, escalation, exceptions, closure, review, and business metrics.
4. Design the target operating mainline and map mechanisms to externally presentable digital capabilities, modules, data, permissions, reports, integration, architecture, deployment, security, and non-functional requirements.
5. Define automation and AI boundaries explicitly. State which decisions remain manual, which outputs require review, and which capabilities depend on data quality or third-party conditions.
6. Plan phases by business value, certainty, prerequisite readiness, external dependency, rollout complexity, and ability to form an independently usable and acceptable business loop.
7. Define delivery scope, exclusions, responsibilities, deliverables, implementation assumptions, acceptance suggestions, dependencies, and risks using collaborative language. Distinguish `建议方案`, `待确认`, and `双方已确认` content.
8. Write the complete Chinese Markdown solution using the template. Emphasize important content with Markdown bold: overall solution conclusion, construction objectives, major business value, module names, phase-one scope, key boundaries, material dependencies and risks, responsibility points, acceptance conditions, and high-impact pending confirmations.
9. Run the external-release check before finalizing. Remove internal-only content, unsupported claims, blame-oriented wording, unapproved sensitive information, excessive technical implementation detail, and any provisional statement that could be read as a binding commitment.

## Output contract

- Output exactly one primary file: `04-建设方案.md`.
- The file must be polished, coherent, and ready for direct customer review without an internal rewrite.
- Do not output cost calculations, quotation files, effort estimates, internal risk notes, JSON, YAML, source maps, coverage reports, quality reports, independent gate files, or other intermediate artifacts.

## Evidence and confidence

- Base problem statements on the business-understanding report and original customer materials.
- Distinguish confirmed facts, analytical conclusions, recommended design, solution premises, and open questions.
- Do not present industry practice, product capability, platform preference, integration feasibility, schedule, or expected benefit as customer-confirmed fact unless explicitly confirmed.
- When evidence or authority is insufficient, use `待确认` and explain its effect on scope, design, schedule, responsibility, acceptance, or expected value.

## External-release and confidentiality

- Use only externally approved product, platform, architecture, security, case, performance, and third-party information.
- Do not disclose internal cost, profitability, negotiation position, sales qualification, staffing pressure, reusable internal implementation details, confidential roadmap, or an unapproved assessment of the customer.
- Express risks as shared project conditions with impact and mitigation direction. Do not assign fault to a person or describe the customer as uncooperative.
- Avoid naming individuals unless the customer has approved the attribution and the name is necessary. Prefer roles and organizational responsibilities.
- State proposed scope, timeline, acceptance, and value as proposals or assumptions until formally confirmed; do not imply contractual commitment.

## Client-facing writing and emphasis

- Use formal, objective, restrained, and collaborative Chinese. Prefer `本方案建议`, `根据现阶段调研与资料理解`, `建议双方进一步确认`, and `具体以双方最终确认文件为准`.
- Explain business value before implementation detail. Keep the main narrative readable for customer management while retaining enough detail for business and technical reviewers.
- Use bold selectively as a visual guide: `**总体建设目标**`、`**一期建设范围**`、`**缩短业务交接周期**`、`**关键前提：主数据口径统一**`、`**待确认：历史数据迁移范围**`.
- Bold concise phrases, labels, or short conclusions. Do not bold full paragraphs, all headings, whole tables, or routine feature descriptions.
- Do not use `内部评估`、`销售判断`、`客户配合度`、`可售范围`、`利润空间`、`交付把握` or equivalent internal-only wording in the report.

## Human review

Before release, a human should confirm the accuracy of problem statements, suitability for the intended external audience, approved disclosure of platform and technical details, phase-one scope, responsibilities, data and integration premises, implementation dependencies, acceptance wording, exclusions, and any language that could create a contractual commitment.

## Quality gate

The report passes when it is client-ready; each major module has evidenced business value; mechanism logic precedes system design; phase one forms an independently usable business loop; automation and AI boundaries are realistic; current-system relationships are clear; delivery, responsibility, acceptance, risk, dependencies, and exclusions are complete; key content is selectively bolded; and no internal-only or unapproved content remains.

## Failure handling

If key facts, permissions, or baselines are missing, preserve a coherent external proposal and mark affected design points as `待确认` or `待补充基线`. Do not invent ROI, implementation certainty, integration feasibility, delivery dates, or customer approval. If sensitive source content cannot be safely transformed, omit it and retain only the necessary externally appropriate conclusion.

## Examples

- A repeated manual reconciliation problem should become an evidenced target reconciliation mechanism, followed by data rules, responsibilities, checks, alerts, reports, module design, and a clearly stated **自动化与人工复核边界**.
- If historical data quality is unknown, write **待确认：历史数据清洗与迁移范围** and explain its impact on implementation and acceptance instead of promising complete migration.
