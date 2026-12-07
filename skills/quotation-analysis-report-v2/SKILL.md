---
license: Apache-2.0
name: quotation-analysis-report-v2
description: 基于 `04-建设方案.md`、客户需求、交付要求、内部费率或成本、历史报价、第三方费用和商务指导，生成可直接供管理层、销售与交付负责人决策的中文内部报价分析报告。评估报价成熟度、范围、工作量、完整成本、风险、价格区间与承接建议，只输出 `10-报价分析报告.md`；关键判断使用 Markdown 加粗，文件属于内部机密，严禁直接对外发送。
---

# 中文说明

将建设方案转化为可直接供内部决策使用的报价依据，并显式呈现范围、成本、风险、不确定性、价格边界和是否承接的判断。

# Purpose

Produce an internal confidential quotation-analysis report for pricing and go/no-go decisions. This report may include internal effort, cost, margin, risk reserve, price floor, and acceptance advice.

# Trigger

- Use after `04-建设方案.md` exists or equivalent construction scope is available.
- Use when the user asks for internal estimation, cost analysis, pricing design, quotation readiness, or project acceptance judgment.

# Do not use when

- Do not produce a client-facing quotation.
- Do not hide uncertainty behind a precise fixed price.
- Do not estimate only development work while omitting requirements, product, testing, data, integration, deployment, training, project management, quality, warranty, and documents.

# Required inputs

- `04-建设方案.md`, original customer requirements and special requirements, internal cost or role rates, historical similar projects, third-party fees, travel and onsite policies, target gross margin, commercial and delivery policies, and human price guidance.

# Optional inputs

- Procurement constraints, payment preferences, tax rules, resource plans, delivery calendar, vendor quotations, and customer budget signals.

# Preconditions

- Read `references/shared-simplified-skills-principles.md`, `references/shared-fact-judgment-assumption-rules.md`, `references/shared-estimation-rules.md`, `references/shared-delivery-profile-levels.md`, `references/shared-commercial-terms-rules.md`, `references/shared-confidentiality-rules.md`, `references/shared-target-audience-and-emphasis-rules.md`, and `references/shared-markdown-report-standard.md`.
- Read `references/quotation-analysis-method.md` and use `assets/report-template.md` as the output structure.

# Workflow

1. Assess quotation readiness across scope, process, technology, interfaces, data, deployment, delivery, acceptance, and customer cooperation.
2. Recommend quotation mode: fixed total, range, fixed plus provisional items, phased quotation, or paid discovery.
3. Build a module-level scope baseline with included, optional, provisional, future-stage, customer-responsibility, third-party, and excluded items.
4. Identify delivery standard, UI standard, documentation, testing, project management, deployment, training, source code, operations, and SLA requirements.
5. Estimate effort by module and cross-cutting work, including complexity, certainty, optimistic, most-likely, pessimistic effort, risks, and assumptions.
6. Identify third-party, external, travel, onsite, recurring, and pass-through costs.
7. Model full cost, risk, pricing scenarios, customer total investment, payment and cash flow, 15 percent major-change trigger, and project acceptance value.
8. Write the complete internal Markdown report with the required confidentiality warning at the top.
9. Use Markdown bold for **报价成熟度**、**推荐报价方式**、**关键范围边界**、**成本与价格区间**、**重大风险**、**承接建议** and high-impact **待确认事项**. Do not bold full paragraphs or all numeric cells.

# Output contract

- Output exactly one primary file: `10-报价分析报告.md`.
- The file must begin with: `> **内部保密文件，不得直接对外发送。**`
- Do not output separate JSON, estimation objects, price-line objects, gate reports, source maps, or review files.

# Evidence and confidence

- Separate confirmed scope, estimate assumptions, internal pricing judgments, customer budget signals, and third-party quotations.
- Use ranges, provisional treatment, phased quotation, or paid discovery when confidence is low.
- Do not turn missing interface, data, deployment, or acceptance information into fixed-price certainty.

# Human review

Humans must approve the recommended price, acceptable range, discount boundary, quotation mode, third-party handling, payment advice, and final project acceptance decision before any client-facing quotation is created. This report itself must remain internal.

# Quality gate

The report passes when it covers scope, delivery, effort, cost, risk, pricing, cash flow, third-party fees, customer total investment, change mechanism, and acceptance recommendation; selectively bolds decision-critical content; and never presents itself as a client quotation.

# Failure handling

If price inputs are incomplete, recommend range, provisional, phased, or paid-discovery treatment. Do not invent approved prices or use customer budget as the only basis.

# Examples

- Unknown ERP interface openness should become a provisional or risk item, not a hidden fixed-price commitment.
