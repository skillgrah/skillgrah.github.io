# SKILLGRAH P2 — Baseline Audit

**Repository:** `skillgrah/skillgrah.github.io`  
**Baseline branch:** `main`  
**Baseline commit:** `95af7a70a7fff3c8b721b7d1b725053906cf1374`  
**Crawler report:** WebsiteCrawler, 19 December 2026, 13:33 UTC  
**Scope:** Source inspection of the main-branch website and crawler findings; no production files changed during baseline inspection.

## Confirmed baseline findings

| Finding | Evidence in baseline source | Root cause |
|---|---|---|
| 7 invalid canonical links | Legacy `category.html` and `skill.html` templates both pointed to `/explore.html` | Query-driven pages were canonicalized to an unrelated page |
| 3 pages without canonical | Several primary pages lacked a canonical tag | Incomplete head metadata |
| 7 parameterized URLs | Category and skill pages used `?c=` and `?id=` | Detail content was generated on shared query-driven templates |
| 7 missing H1s | Category/skill initial HTML exposed empty target containers | H1 was injected after catalogue JavaScript ran |
| 9 short descriptions | Initial template descriptions were generic and under 100 characters | Metadata was not authored per category/skill |
| 1 duplicate title and 1 duplicate description | Shared detail template metadata was reused across query URLs | Dynamic pages had identical initial head metadata |
| Sitemap contained 8 URLs | Baseline `sitemap.xml` | Category and skill detail pages were not represented as crawlable pages |
| Navigation was JavaScript-built | `#site-header` began empty in maintained HTML | Essential links were absent when scripts were unavailable |
| Security headers absent | External response-header scan of the live host | Static GitHub Pages did not emit the requested headers |

The catalogue source contains 7 categories and 14 skills. These records were preserved.

## Findings requiring interpretation

- “Pages without images” is an informational crawler finding, not a reason to add unrelated stock photography. The official brand wordmark is appropriate site-wide branding; individual skill imagery is not a launch requirement without suitable authentic assets.
- Paragraph-count and text-to-HTML-ratio warnings are heuristics. Do not pad short utility pages with filler or repeat keywords.
- Readability and possible-typo findings require editorial review, not automated rewriting.
- Parameterized Explore filter state can remain shareable provided canonical pages resolve to the base Explore URL and no parameterized category/skill landing pages are promoted.
- Privacy and Terms were placeholders for legal review. They should not be indexed until complete and reviewed.

## Baseline hosting evidence

The live HTTPS response identified `server: GitHub.com`, GitHub Pages IP `185.199.110.153`, and Fastly/Varnish delivery headers. The external SecurityHeaders scan dated 19 December 2026 reported HSTS present but CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy and Permissions-Policy missing. No Cloudflare response header or Worker evidence appeared in that response. Repository source also had no Worker configuration, Cloudflare Pages configuration or custom-domain `CNAME`.

GitHub Pages does not consume a repository `_headers` file as an HTTP-header configuration mechanism. Consequently, adding such a file would not prove or deliver header remediation. The live header gap requires an approved edge/hosting change and must be rechecked against actual HTTP responses.

## Baseline limitations

The crawler PDF lists aggregate issue counts, not the exact URL list for each finding. The audit therefore confirmed root causes from source but does not claim a one-to-one mapping for every crawler count. No browser rendering, Lighthouse, Core Web Vitals, screen-reader test, Google Search Console inspection or fresh crawler scan was performed during baseline inspection.
