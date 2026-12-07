# Bad-SEO demo website (FreshNest Home Decor, fictional)

A deliberately broken website for testing an automatic SEO-fixing tool.

| Path | What |
|---|---|
| `site/` | The website: 74 HTML pages, 51 images, CSS/JS, `robots.txt`, `sitemap.xml`. Point your tool here. |
| `SEO_ISSUES.md` | Answer key: site-wide issues and per-page planted issues plus audit findings. |
| `seo_issues.json` | The same answer key in machine-readable form, for scoring your tool. |
| `generator/build_site.py` | Rebuilds everything from scratch, deterministically. |

## Run locally
```
cd site
python -m http.server 8080
# open http://localhost:8080/
```

## Regenerate / reset after your tool modifies the site
```
python generator/build_site.py
```
Running the generator wipes `site/` and restores the original broken version, so you can rerun your tool against the same baseline.

## Issue categories covered
Titles (missing, empty, short, long, duplicate) · meta descriptions (missing, short, long, duplicate, stuffed) ·
H1 (missing, multiple, skipped heading levels) · images (no alt, useless alt, 2–11 MB, oversized dimensions,
bad file names with spaces, text baked into images, broken src, mixed-content http) · links (broken internal/external,
case-mismatch, spaces in URL, javascript:, nofollow internal, "click here" anchors) · canonical (missing, wrong,
multiple) · noindex on key pages · missing lang/viewport/charset/doctype · thin, duplicate and lorem-ipsum content ·
keyword stuffing and hidden text · orphan and junk/test pages · deep and ugly URLs · meta-refresh redirect chains ·
invalid or missing JSON-LD · broken robots.txt and sitemap.xml · render-blocking and unused CSS/JS · deprecated tags.
