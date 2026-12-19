# SKILLGRAH P2 — Remaining Issues

1. **Security headers:** Not configured. The live traffic path and Cloudflare Worker/zone route must be verified before changing edge configuration. Do not claim header remediation until actual HTTPS response headers are captured.
2. **Legal pages:** Privacy and Terms remain placeholders and are intentionally noindex. Replace them with accurate, legally reviewed policies before enabling public user-data collection or a full commercial launch.
3. **Live deployment:** Changes are on `seo-p2`; they have not been merged or deployed.
4. **Browser QA:** Run mobile/desktop browser checks and a fresh WebsiteCrawler audit after a preview deployment.
5. **External indexing:** Submit the updated sitemap in Google Search Console after deployment. Indexing is controlled by search engines and is not guaranteed.
6. **Image findings:** Do not add decorative or irrelevant imagery solely to silence the crawler. Add genuine page-specific images only when they improve the experience.
7. **Forms:** Existing static-mode forms remain disabled; P2 did not activate backend functionality.
