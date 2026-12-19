# SKILLGRAH P2 — Baseline Audit

**Repository:** `skillgrah/skillgrah.github.io`  
**Baseline branch:** `main`  
**Baseline revision:** `95af7a70a7fff3c8b721b7d1b725053906cf1374`  
**Audit date:** 19 December 2026

## Scope inspected

Inspected the repository tree, all 11 original HTML pages, `assets/app.js`, `assets/style.css`, `assets/config.js`, `data/catalog.json`, `robots.txt`, and `sitemap.xml`. The public catalogue contains 7 categories and 14 skills.

## Confirmed source problems

1. `category.html` and `skill.html` both declared `/explore.html` as canonical. This canonicalized unrelated detail pages to the Explore page.
2. Category and skill content, titles, descriptions and H1 headings were generated after JavaScript loaded. The original HTML response exposed generic titles/descriptions and empty content containers.
3. Category and skill discovery depended on query-parameter routes (`category.html?c=...` and `skill.html?id=...`). These are not independently useful static documents to crawlers that do not execute JavaScript.
4. The homepage had direct category links, but those links targeted the query-driven legacy route.
5. The original sitemap contained only 8 URLs and omitted all category and skill detail documents.
6. Privacy and Terms pages explicitly contained legal-review placeholders. These should not be presented as finished policy documents or promoted as completed search landing pages.
7. The source did not configure HTTP security headers. GitHub Pages does not provide arbitrary response-header configuration through repository HTML or a conventional `.htaccess` file.

## Crawler findings requiring interpretation

- Missing H1 and internal-link findings are consistent with client-rendered content and navigation.
- Duplicate titles/descriptions may have been caused by multiple query-driven detail URLs sharing the same initial HTML metadata.
- “Pages without images”, paragraph-count and text-to-HTML-ratio findings are not automatically defects. They require editorial review and should not be fixed by adding irrelevant stock images or filler.
- Missing security headers must be confirmed from deployed HTTP response headers and addressed at the active CDN/edge layer, not by adding ineffective static files.

## Baseline limitations

No browser-rendered crawl, Lighthouse run, deployed HTTP-header capture, Cloudflare route inspection or Google Search Console inspection was performed as part of this source-only baseline. Those checks remain external/deployment verification tasks.
