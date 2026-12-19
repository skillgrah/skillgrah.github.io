# SKILLGRAH P2 — Test Results

**Branch:** `seo-p2`  
**Tested commit:** `d0e9a9865f11477cd87317dd0c19c97ad9edc478`  
**Workflow:** [P2 SEO quality checks run #1](https://github.com/skillgrah/skillgrah.github.io/actions/runs/50495663943)  
**Run ID:** `50495663943`  
**Overall conclusion:** **SUCCESS**

## Executed checks

| Check | Result | Evidence |
|---|---|---|
| Static SEO audit | **PASS** | `python scripts/p2_seo_audit.py` |
| JavaScript syntax | **PASS** | `node --check assets/app.js` |
| Indexable HTML pages | **PASS** | 27 found |
| Unique page titles | **PASS** | 27 unique |
| Unique meta descriptions | **PASS** | 27 unique; all at least 100 characters |
| Canonical URLs | **PASS** | One expected canonical on each indexable page |
| Open Graph consistency | **PASS** | OG title/description/URL align with page metadata and canonical |
| Primary headings | **PASS** | Exactly one H1 on each indexable page |
| Static navigation fallback | **PASS** | No-script navigation present on all indexable pages |
| Internal links and local resources | **PASS** | No broken local references found by the audit script |
| Sitemap | **PASS** | Valid XML, 27 unique URLs, matches the canonical set |
| Robots | **PASS** | Crawl access allowed and sitemap declared |
| Noindex routes | **PASS** | Legacy category/skill query pages and legal placeholders excluded |
| Catalogue preservation | **PASS** | 7 categories and 14 skills |
| Static route query handling | **PASS** | Static category/skill path takes precedence over conflicting query values |
| Generic description overwrite | **PASS** | JavaScript no longer replaces page-specific descriptions |

## CI environment

- Runner: Ubuntu 26.04
- Python: 3.12.16
- Node.js: 22.24.0
- Workflow job: `Static SEO and integrity audit`
- Job status: completed
- Job conclusion: success

A non-blocking runner warning reported that the pinned major versions of `actions/checkout`, `actions/setup-python` and `actions/setup-node` currently reference Node 20 and were run under the runner's Node 24 compatibility transition. The audit steps themselves passed.

## Not tested / deployment dependent

- W3C Nu HTML validation.
- Full browser end-to-end testing with JavaScript on and off.
- Mobile layout and keyboard/screen-reader testing.
- Lighthouse, Core Web Vitals and image/layout-shift measurements.
- A fresh WebsiteCrawler scan.
- Google Search Console sitemap acceptance/indexing.
- Security headers on the `seo-p2` preview (no preview deployment was created).
- Security headers on the live site after any future hosting configuration change.

## Live security-header evidence

A SecurityHeaders scan of the currently deployed `https://skillgrah.github.io/` on 19 December 2026 found HSTS present, but CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy and Permissions-Policy missing. The live host reported GitHub.com/Fastly delivery. This check applies to the deployed site on `main`, not to an undeployed branch preview.

## Reproducible commands

```bash
python scripts/p2_seo_audit.py
node --check assets/app.js
```
