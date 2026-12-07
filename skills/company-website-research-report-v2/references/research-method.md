# Company Website Research Method

## Source Collection

1. Start with the user-provided official website URL and derive the allowed host.
2. Check `robots.txt`, `sitemap.xml`, and `sitemap_index.xml` early, but treat them as hints. They may be missing, stale, incomplete, or generated from an old site.
3. Crawl homepage links with breadth-first traversal so the visible site structure drives discovery.
4. Keep only HTML pages on the allowed host unless the user explicitly asks for external research.
5. Filter static resources and pseudo-links:
   - Images, CSS, JavaScript, fonts, videos, archives, office files, PDFs by default.
   - `#` anchors, `mailto:`, `tel:`, `javascript:`, `sms:`, and similar links.
6. For dynamic sites, supplement static crawling with browser rendering. Use rendered DOM text and links, not screenshots alone.

## Page Classification

Classify pages into these groups when possible:

- Home and primary landing pages.
- About/company profile/history/honor/global layout.
- Product categories and product details.
- Services, software systems, platforms, technical capabilities.
- Industry solutions and application scenarios.
- Cases, customer stories, success stories, projects.
- News, blog, events, media, awards.
- Recruiting, jobs, campus/social hiring.
- Contact, offices, addresses, email, phone.
- Legal/compliance/privacy/disclaimer.
- Search pages, language branches, utility pages.

## High-Volume Content Strategy

Do not try to archive every page on large content sites unless the user explicitly asks.

- Product and solution pages: prioritize full coverage of categories and representative details.
- Cases: read list pages and enough details to identify industries, scenarios, value claims, and repeated delivery patterns.
- News/blog: capture titles, dates, categories, and recent or highly relevant detail pages. Summarize themes rather than reproducing every article.
- Jobs: summarize role families, locations, technical stacks, seniority signals, and hiring emphasis.
- Legal pages: check whether the content matches the company and whether it looks like a template.

## Analysis Angles

Analyze from four professional viewpoints:

1. Digital consulting: business model, value delivery, customer segments, industry scenarios, pain points, and digital transformation signals.
2. Product manager: product/service portfolio, packaging logic, differentiation, users, workflows, and value propositions.
3. Technical architect: software platforms, integrations, data flow hints, automation stack, system boundaries, deployment clues, and scalability signals.
4. Technical expert: algorithms, devices, sensors, industrial protocols, performance claims, reliability claims, and implementation constraints.

## Report Content

The report should cover:

- Company basic information and website positioning.
- Main business, products, services, and capabilities.
- Digital/software/system capabilities.
- Industry solutions and application scenarios.
- Cases and market positioning.
- News and recent strategic signals.
- Recruiting, contact, and compliance information.
- Website information architecture and content quality.
- Facts/evidence, analytical judgments, assumptions, open questions, and boundaries.

Write the report for direct external sharing. Use neutral, evidence-based wording and Markdown `**bold**` for company positioning, core capabilities, important public facts, recent signals, material content risks, and high-impact open questions. Exclude internal sales qualification, budget speculation, pricing strategy, or unsupported criticism.

## Quality Warnings

Call out these issues when observed:

- Search pages fail for promoted keywords.
- Sitemap is absent, stale, or inconsistent with navigation.
- Legal pages contain unrelated template content.
- Page titles are missing, duplicated, or URL-like.
- Content is rendered only by JavaScript and static crawling is incomplete.
- Pages repeat navigation/footer content so heavily that extraction needs cleanup.
- Claims are highly quantitative but lack context, source, or definition.
