#!/usr/bin/env python3
"""Dependency-free static SEO and integrity checks for the Skillgrah GitHub Pages site."""
from __future__ import annotations

from html.parser import HTMLParser
from html import unescape
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://skillgrah.github.io"
SITEMAP_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.in_title = False
        self.h1_count = 0
        self.meta: dict[str, list[str]] = {}
        self.canonicals: list[str] = []
        self.links: list[str] = []
        self.resources: list[str] = []
        self.images_without_alt: list[str] = []
        self.noscript_depth = 0
        self.noscript_nav = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "title":
            self.in_title = True
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "noscript":
            self.noscript_depth += 1
        elif tag == "nav" and self.noscript_depth:
            self.noscript_nav = True

        if tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                self.meta.setdefault(key, []).append(a.get("content", ""))
        elif tag == "link":
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonicals.append(a.get("href", ""))
            elif a.get("href"):
                self.resources.append(a["href"])
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag in {"img", "script", "source", "iframe"} and a.get("src"):
            self.resources.append(a["src"])
            if tag == "img" and "alt" not in a:
                self.images_without_alt.append(a["src"])

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False
        elif tag == "noscript" and self.noscript_depth:
            self.noscript_depth -= 1

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title += data


def fail(message: str) -> None:
    raise AssertionError(message)


def local_target(value: str, source: Path) -> Path | None:
    value = unescape(value.strip())
    if not value or value.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
        return None
    parsed = urlsplit(value)
    if parsed.scheme and parsed.scheme not in {"http", "https"}:
        return None
    if parsed.netloc and parsed.netloc not in {"skillgrah.github.io", "www.skillgrah.github.io"}:
        return None
    raw_path = unquote(parsed.path)
    if not raw_path:
        return None
    if raw_path.startswith("/"):
        target = ROOT / raw_path.lstrip("/")
    else:
        target = source.parent / raw_path
    target = target.resolve()
    if target.is_dir():
        target = target / "index.html"
    try:
        target.relative_to(ROOT.resolve())
    except ValueError:
        raise AssertionError(f"Path escapes repository: {value} (from {source.relative_to(ROOT)})")
    return target


def main() -> int:
    errors: list[str] = []
    pages: dict[str, PageParser] = {}
    excluded = {"404.html"}
    for path in sorted(ROOT.glob("*.html")):
        if path.name in excluded or path.name.startswith("google"):
            continue
        parser = PageParser()
        parser.feed(path.read_text(encoding="utf-8"))
        pages[path.name] = parser

    noindex = {
        name for name, p in pages.items()
        if any("noindex" in v.lower() for v in p.meta.get("robots", []))
    }
    indexable = {name: p for name, p in pages.items() if name not in noindex}

    if len(indexable) != 27:
        errors.append(f"Expected 27 indexable HTML pages; found {len(indexable)}")

    titles: dict[str, str] = {}
    descriptions: dict[str, str] = {}
    canonicals: dict[str, str] = {}
    for name, p in indexable.items():
        title = unescape(p.title).strip()
        desc_values = p.meta.get("description", [])
        og_title = p.meta.get("og:title", [])
        og_desc = p.meta.get("og:description", [])
        og_url = p.meta.get("og:url", [])
        if not title:
            errors.append(f"{name}: missing title")
        if len(desc_values) != 1:
            errors.append(f"{name}: expected exactly one meta description, found {len(desc_values)}")
        else:
            desc = unescape(desc_values[0]).strip()
            if len(desc) < 100:
                errors.append(f"{name}: meta description is shorter than 100 characters ({len(desc)})")
            if desc in descriptions:
                errors.append(f"{name}: duplicate meta description with {descriptions[desc]}")
            descriptions[desc] = name
        if title in titles:
            errors.append(f"{name}: duplicate title with {titles[title]}")
        titles[title] = name
        if p.h1_count != 1:
            errors.append(f"{name}: expected exactly one H1, found {p.h1_count}")
        if len(p.canonicals) != 1:
            errors.append(f"{name}: expected exactly one canonical, found {len(p.canonicals)}")
        else:
            canonical = p.canonicals[0]
            expected = SITE + ("/" if name == "index.html" else "/" + name)
            if canonical != expected:
                errors.append(f"{name}: canonical {canonical!r} does not equal expected {expected!r}")
            canonicals[name] = canonical
            if og_url != [canonical]:
                errors.append(f"{name}: og:url does not match canonical")
        if len(og_title) != 1 or unescape(og_title[0]).strip() != title:
            errors.append(f"{name}: Open Graph title missing or differs from title")
        if len(og_desc) != 1 or (desc_values and unescape(og_desc[0]).strip() != unescape(desc_values[0]).strip()):
            errors.append(f"{name}: Open Graph description missing or differs from meta description")
        if not p.noscript_nav:
            errors.append(f"{name}: missing static no-script primary navigation")
        if p.images_without_alt:
            errors.append(f"{name}: image(s) missing alt text: {p.images_without_alt}")

        source = ROOT / name
        for ref in p.links + p.resources:
            target = local_target(ref, source)
            if target is not None and not target.exists():
                errors.append(f"{name}: broken local reference {ref!r}")

    catalog = json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))
    cats = catalog.get("cats", [])
    skills = catalog.get("skills", [])
    if len(cats) != 7:
        errors.append(f"Expected 7 categories in catalogue; found {len(cats)}")
    if len(skills) != 14:
        errors.append(f"Expected 14 skills in catalogue; found {len(skills)}")
    for cat in cats:
        slug = cat.get("slug", "")
        if f"category-{slug}.html" not in indexable:
            errors.append(f"Missing indexable category page for {slug}")
    for skill in skills:
        slug = skill.get("id", "")
        if f"skill-{slug}.html" not in indexable:
            errors.append(f"Missing indexable skill page for {slug}")

    sitemap_path = ROOT / "sitemap.xml"
    try:
        root = ET.parse(sitemap_path).getroot()
        sitemap_urls = [node.text or "" for node in root.findall(f"{SITEMAP_NS}url/{SITEMAP_NS}loc")]
    except (ET.ParseError, OSError) as exc:
        errors.append(f"Sitemap XML invalid: {exc}")
        sitemap_urls = []
    expected_urls = set(canonicals.values())
    if len(sitemap_urls) != len(set(sitemap_urls)):
        errors.append("Sitemap contains duplicate URLs")
    if set(sitemap_urls) != expected_urls:
        errors.append(
            f"Sitemap/canonical mismatch: {len(sitemap_urls)} sitemap URLs, "
            f"{len(expected_urls)} canonical URLs"
        )
    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    if SITE + "/sitemap.xml" not in robots:
        errors.append("robots.txt does not reference the canonical sitemap URL")

    js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
    if "if(categoryRoute)params.set('c',categoryRoute[1]);" not in js:
        errors.append("Static category routes do not override conflicting query parameters")
    if "if(skillRoute)params.set('id',skillRoute[1]);" not in js:
        errors.append("Static skill routes do not override conflicting query parameters")
    if "setMeta('meta[name=\"description\"]'" in js:
        errors.append("JavaScript still overwrites page-specific meta descriptions")
    if "explore.html?category=" in js:
        errors.append("Homepage category cards still generate query-parameter category URLs")
    if "category.html?c=" in js or "skill.html?id=" in js:
        errors.append("Legacy query-based detail routes are still generated as links")

    for name in {"category.html", "skill.html", "privacy.html", "terms.html"}:
        if name not in noindex:
            errors.append(f"{name}: expected noindex,follow")

    if errors:
        print("P2 SEO audit: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print("P2 SEO audit: PASS")
    print(f"Indexable pages: {len(indexable)}")
    print(f"Unique titles: {len(titles)}")
    print(f"Unique meta descriptions: {len(descriptions)}")
    print(f"Canonical URLs in sitemap: {len(sitemap_urls)}")
    print(f"Categories preserved: {len(cats)}")
    print(f"Skills preserved: {len(skills)}")
    print("Single H1, Open Graph/canonical consistency, no-script navigation, local links, noindex routes and query routing: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
