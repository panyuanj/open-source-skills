---
license: Apache-2.0
name: company-website-research-report-v2
description: 调研指定公司官方网站并生成可直接对外分享的中文官网调研成果。适用于官网研究、站内遍历、公司定位、业务产品、解决方案、案例、近期信号、数字化能力或网站内容质量分析；仅抓取指定域名，输出公司官网调研报告和官网 URL 整理文件，重点结论使用 Markdown 加粗，公开事实与分析判断严格分离，不包含内部销售策略或未获证实的负面结论。
---

# 中文说明

围绕指定公司的官方网站开展调研，整理公司定位、业务、产品、服务、案例、近期信号和数字化能力，输出可直接分享的中文官网调研报告及 URL 清单。

# Company Website Research Report

## Purpose

Produce a polished, externally shareable company official-website research report. Explain the company's positioning, business, products, services, software/system capabilities, industry solutions, cases, recent signals, contact/recruiting information, and website content quality using only public evidence and clearly labeled analysis.

This is not a full website archive, SEO audit, or raw page dump. Analyze what matters for consultants, product managers, technical architects, and technical experts.

## Required Inputs

- One company official website URL.

## Optional Inputs

- Company name.
- Output directory.
- Whether to analyze multilingual branches in depth.
- Limits for news, blog, case, product, or other detail pages.
- Permission or preference to use browser automation or parallel agents when static crawling is insufficient.

## Preconditions

- Read `references/shared-markdown-report-standard.md`.
- Read `references/shared-fact-judgment-assumption-rules.md`.
- Read `references/shared-target-audience-and-emphasis-rules.md`.
- Read `references/research-method.md`.
- Use `assets/report-template.md` as the report structure unless the user requests another structure.

## Crawl Workflow

1. Normalize the input URL and derive the allowed host from it.
2. Probe common discovery files first: `sitemap.xml`, `sitemap_index.xml`, and `robots.txt`. Treat them as auxiliary discovery hints only; do not trust them as complete or current.
3. Run `scripts/crawl_company_site.py` from the skill directory or adapt it if the environment requires:

   ```bash
   python3 scripts/crawl_company_site.py "https://example.com/" --output /tmp/company-site-crawl.json
   ```

4. Crawl from the homepage with breadth-first traversal. Keep only same-host HTML pages by default.
5. Filter static assets, anchors, telephone links, email links, JavaScript pseudo-links, documents, archives, media, and external domains.
6. Apply detail-page caps for high-volume areas such as news, blog, cases, products, jobs, and downloads. Prefer “list comprehensively, read representative details, summarize themes” over unbounded crawling.
7. If static HTML is too sparse, links are rendered only by JavaScript, or the site is very slow, use available browser automation or server-side browser tools to supplement page discovery and text extraction. For large sites, use parallel agents by section, then merge and deduplicate URLs.

## Analysis Workflow

1. Infer the company name from explicit user input first, then homepage title, meta description, logo alt text, footer, or about page.
2. Classify pages by role: home, about, products, services, software/platforms, solutions, cases, news/blog, recruiting, contact, legal/compliance, search, language branches, and other pages.
3. Extract facts stated by the website and keep them separate from analytical judgments.
4. Analyze the company from these viewpoints:
   - Business positioning and value proposition.
   - Product and service system.
   - Digital/software/system capability.
   - Industry solutions and application scenarios.
   - Customer/case evidence and market positioning.
   - News and recent strategic signals.
   - Recruiting, contact, compliance, and operational clues.
   - Website information architecture and content quality.
5. Identify content anomalies such as template pollution, search failure, missing titles, dead links, outdated sitemap entries, duplicated pages, or legal pages that do not match the company business.
6. Rewrite sensitive or negative observations in neutral evidence-based language, and do not infer sales qualification, budget, willingness to buy, internal capability gaps, or cooperation strategy.
7. Use Markdown bold for **公司定位**、**核心业务与能力**、**重要公开事实**、**近期关键信号**、**重大内容风险** and high-impact **待确认事项**.

## Output Contract

- Output exactly two user-facing Markdown files:
  - `01-<公司名>官网调研报告.md`
  - `02-<公司名>官网URL整理.md`
- The URL inventory format is strict:
  - Title on one line.
  - URL on the next line.
  - One blank line after each pair.
- Keep temporary JSON, screenshots, browser traces, and caches in `/tmp` or another temporary work area. Do not deliver them unless the user explicitly asks.
- Do not include external resource URLs in the URL inventory unless the user explicitly asks for external ecosystem mapping.
- The research report must be suitable for direct external sharing without an internal rewrite; the URL inventory remains a factual source list.

## Evidence and Boundaries

- Treat only website content and explicit user-provided information as known facts.
- Mark consultant conclusions as analytical judgments.
- Mark uncertain premises as assumptions or open questions.
- Do not fabricate revenue, profit, employee count, customer names, project results, or technical architecture that the website does not disclose.
- If website content is insufficient, still write a complete report with clear limits and待确认事项.
- Do not include internal sales strategy, customer qualification, opportunity scoring, pricing speculation, blame-oriented language, or unsupported claims.

## Quality Gate

The result passes when:

- All inventoried URLs are in the specified domain.
- The URL inventory has title/URL/blank-line formatting.
- The report is self-contained and readable.
- The report explains business, products, solutions, digital/system capabilities, cases/news signals, website quality, facts, judgments, assumptions, and open questions.
- The work is a consulting/product/architecture-oriented investigation, not a page-by-page archive.
- Decision-critical content is selectively bolded, and no internal-only or unsupported content remains.
