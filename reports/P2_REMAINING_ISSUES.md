# SKILLGRAH P2 — Remaining Issues

1. **HTTP security headers — unresolved, hosting-level blocker.** The live response is served by GitHub Pages/Fastly and currently lacks CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy and Permissions-Policy. HSTS is present. The repository cannot set these headers on standard GitHub Pages by adding `_headers` or HTML tags. An approved Cloudflare Worker/proxy or another response-header-capable host is required, followed by direct HTTPS header verification. No production configuration was changed.
2. **Deployment and live SEO verification — outstanding.** `seo-p2` has not been merged or deployed. The live `main` branch will continue to serve the old 8-URL sitemap and query-based category links until an approved release.
3. **Browser and responsive QA — outstanding.** Test the actual preview at desktop and mobile widths, with JavaScript enabled and disabled. Verify no duplicate header and that the no-script fallback remains visible.
4. **Lighthouse/Core Web Vitals/accessibility — not run.** These require a browser runtime and a deployable preview. Do not infer a score from source files.
5. **Fresh WebsiteCrawler re-crawl — outstanding.** The supplied 19 December report is the baseline; a new scan should target a preview or approved deployment.
6. **Legal pages — intentionally noindex.** Privacy and Terms remain placeholders pending accurate, legally reviewed content. Keep them out of the sitemap until complete.
7. **Images — restrained by design.** The official wordmark is used in primary navigation. No skill-specific imagery was available in the supplied catalogue, so no irrelevant stock images were added.
8. **External indexing — outstanding.** Submit the updated sitemap in Search Console only after the branch is approved and deployed. Search engine indexing is not guaranteed.
9. **Local Git working-tree status — unavailable.** The remote GitHub branch was inspected and updated through the connected GitHub API. A local `git status` could not be obtained because cloning the remote repository failed due to network/DNS restrictions in this environment.
