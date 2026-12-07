# SEO Issues Answer Key - FreshNest Home Decor (demo)

- Pages: **74** HTML pages  
- Images: **51** files  
- Site size: **52.3 MB**  
- Automatically detected issues: **1042**

Keep this file OUT of the `site/` folder you point your tool at. Each page lists *planted* issues (intent) and *audit* findings (mechanically detected).

## Site-wide issues

- No `404.html` custom error page, no favicon, no HTTPS-consistent internal URLs
- Render-blocking CSS (`style.css` @imports another stylesheet + external http font) and sync JS in `<head>`
- `js/tracking-old.js` busy-waits 300 ms; `js/app.js` is a large unminified bundle using `document.write`
- ~4,300 unused CSS rules; hidden keyword-stuffed text in footer on every page
- Footer anchors 'click here', 'here', 'link', keyword-stuffed links; dead social links over http
- Nav: 'Services' is nofollow, 'Gallery' is a javascript: link, 'Offers' is a 404, 'Contact' URL contains a space
- Oversized logo (1400x500 PNG) displayed at 160px without alt on every page
- No structured data (Organization / WebSite / BreadcrumbList) anywhere; no breadcrumbs

### robots.txt
- Blocks /blog/ (all articles)
- Blocks CSS/JS/images (rendering)
- Sitemap URL wrong (http + non-existent file)

### sitemap.xml
- http + non-www URLs (mismatch with canonical domain)
- Includes redirects, noindex, 404 and junk pages
- Unencoded space in URL
- Missing ~60 real pages
- All priority 1.0 / changefreq always / stale lastmod

## Per-page issues

### `About_Us.html`

**Planted:** URL has uppercase + underscore; Title 'About Us' generic & short; Meta description = 'About Us' (too short); No <h1> (starts with h2); 2400px team photo, no alt; Broken image founder.jpg; Link with space in URL

**Audit:**
- title too short (8 chars)
- meta description too short (8)
- no h1
- missing canonical
- meta keywords stuffed
- 3 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- heavy image images/about/team.JPG (2622 KB)
- broken image images/about/founder.jpg
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- unencoded space in link 'contact us.html'
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'About Us' (2 pages)
- duplicate meta description (2 pages)

### `New Page.html`

**Planted:** Test page left live; space in filename; no title/desc/h1; Orphan page

**Audit:**
- missing title
- missing/empty meta description
- no h1
- missing canonical
- meta keywords stuffed
- thin content (133 words)
- 1 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- orphan (no inbound internal links)

### `blog-page-2.html`

**Planted:** Duplicate title/description 'Blog' across paginated pages; Thumbnail = full 1800px images, no alt; Broken pagination link blog-page-3.html

**Audit:**
- title too short (4 chars)
- meta description too short (4)
- missing canonical
- meta keywords stuffed
- thin content (284 words)
- 15 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- heavy image images/blog/image (15).jpg (318 KB)
- heavy image images/blog/image (16).jpg (326 KB)
- heavy image images/blog/image (17).jpg (323 KB)
- heavy image images/blog/image (19).jpg (327 KB)
- heavy image images/blog/image (20).jpg (326 KB)
- heavy image images/blog/image (21).jpg (358 KB)
- heavy image images/blog/image (22).jpg (324 KB)
- heavy image images/blog/image (23).jpg (322 KB)
- heavy image images/blog/image (24).jpg (328 KB)
- heavy image images/blog/image (25).jpg (324 KB)
- heavy image images/blog/image (26).jpg (331 KB)
- heavy image images/blog/image (28).jpg (360 KB)
- heavy image images/blog/image (29).jpg (326 KB)
- heavy image images/blog/image (30).jpg (328 KB)
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- broken link blog-page-3.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Blog' (3 pages)
- duplicate meta description (2 pages)

### `blog.html`

**Planted:** Duplicate title/description 'Blog' across paginated pages; Thumbnail = full 1800px images, no alt

**Audit:**
- title too short (4 chars)
- meta description too short (4)
- missing canonical
- meta keywords stuffed
- thin content (288 words)
- 15 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- heavy image images/blog/image (1).jpg (321 KB)
- heavy image images/blog/image (2).jpg (324 KB)
- heavy image images/blog/image (3).jpg (326 KB)
- heavy image images/blog/image (4).jpg (326 KB)
- heavy image images/blog/image (5).jpg (324 KB)
- heavy image images/blog/image (6).jpg (324 KB)
- heavy image images/blog/image (7).jpg (364 KB)
- heavy image images/blog/image (8).jpg (324 KB)
- heavy image images/blog/image (9).jpg (325 KB)
- heavy image images/blog/image (10).jpg (330 KB)
- heavy image images/blog/image (11).jpg (326 KB)
- heavy image images/blog/image (12).jpg (328 KB)
- heavy image images/blog/image (13).jpg (322 KB)
- heavy image images/blog/image (14).jpg (364 KB)
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Blog' (3 pages)
- duplicate meta description (2 pages)

### `blog/10_Indoor_Plants_That_Thrive_in_Low_Light.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Title > 60 chars; Missing meta description; Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- title too long (155 chars)
- missing/empty meta description
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (2).jpg (324 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/2019/01/sustainable-home-decor-eco-friendly-choices-updated-new-final-version-2-copy.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; Orphan page (no internal links point to it); No Article schema, no author info, no Open Graph

**Audit:**
- title too long (67 chars)
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../../../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../../../images/blog/image (18).jpg (322 KB)
- unencoded space in link '../../../contact us.html'
- javascript: link
- broken link ../../../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/2019/02/how-to-care-for-wooden-furniture-updated-new-final-version-2-copy.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Multiple <h1>; Keyword stuffing ('wooden furniture care'); Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- 3 h1 tags
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../../../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../../../images/blog/image (28).jpg (360 KB)
- unencoded space in link '../../../contact us.html'
- javascript: link
- broken link ../../../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/2019/04/scandinavian-interior-design-a-beginner-s-guide-updated-new-final-version-2-copy.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Multiple <h1>; Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- title too long (71 chars)
- 3 h1 tags
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../../../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../../../images/blog/image (3).jpg (326 KB)
- unencoded space in link '../../../contact us.html'
- javascript: link
- broken link ../../../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/2019/05/boho-chic-decor-tips-and-inspiration-updated-new-final-version-2-copy.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; 3 broken links (internal + dead external); No Article schema, no author info, no Open Graph

**Audit:**
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../../../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../../../images/blog/image (13).jpg (322 KB)
- unencoded space in link '../../../contact us.html'
- javascript: link
- broken link ../../../Offers.html
- broken link ../../old-post-deleted.html
- broken link ../../../products/item_099.html
- insecure/external http link http://www.homedecor-partner-site-closed.com/page
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/2019/06/entryway-ideas-that-make-a-great-first-impression-updated-new-final-version-2-copy.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Fixed-width viewport (width=1200); Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- title too long (72 chars)
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../../../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../../../images/blog/image (23).jpg (322 KB)
- unencoded space in link '../../../contact us.html'
- javascript: link
- broken link ../../../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/2019/09/budget-friendly-kitchen-makeover-ideas-updated-new-final-version-2-copy.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Keyword stuffing ('kitchen makeover'); Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- title too long (61 chars)
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../../../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../../../images/blog/image (8).jpg (324 KB)
- unencoded space in link '../../../contact us.html'
- javascript: link
- broken link ../../../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/Article10.htm`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Canonical points to homepage; Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- title too long (72 chars)
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (10).jpg (330 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/Article15.htm`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Missing <!DOCTYPE>; Missing charset; Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- missing charset
- missing doctype
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (15).jpg (318 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/Article20.htm`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Meta refresh every 15s; Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- title too long (61 chars)
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (20).jpg (326 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/Article25.htm`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- title too long (67 chars)
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (25).jpg (324 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/Article30.htm`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Empty <title>; Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- empty title
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (30).jpg (328 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/Article5.htm`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Thin content (< 100 words); Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- missing canonical
- meta keywords stuffed
- thin content (181 words)
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (5).jpg (324 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/Bathroom_Decor_Ideas_for_a_Spa_Like_Feel.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Duplicate title (shared with other posts); Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (12).jpg (328 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/Home_Office_Setup_for_Productivity.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Title too short/generic; Meta description > 160 chars; Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- title too short (4 chars)
- meta description too long (423)
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (17).jpg (323 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Blog' (3 pages)

### `blog/Japandi_Style_Where_Japan_Meets_Scandinavia.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); noindex on article page; Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; Orphan page (no internal links point to it); No Article schema, no author info, no Open Graph

**Audit:**
- title too long (67 chars)
- missing canonical
- noindex
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (27).jpg (331 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/Lighting_101_Layering_Light_in_Every_Room.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Duplicate body content copied from post #1; Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- title too long (65 chars)
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (7).jpg (364 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/Seasonal_Decor_Refreshing_Your_Home_for_Autumn.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Duplicate meta description; Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- title too long (70 chars)
- meta description too short (26)
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (22).jpg (324 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/choosing-paint-colors-warm-vs-cool-tones.html`

**Planted:** Heading levels skip (h1 -> h4); Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- title too long (64 chars)
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (9).jpg (325 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/choosing-the-right-dining-table-size.html`

**Planted:** Two conflicting canonical tags (one http/non-www); Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- multiple canonicals
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (24).jpg (328 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/how-to-hang-wall-art-at-the-right-height.html`

**Planted:** Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; 2 broken images; No Article schema, no author info, no Open Graph

**Audit:**
- title too long (63 chars)
- missing canonical
- meta keywords stuffed
- 4 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (14).jpg (364 KB)
- broken image ../images/blog/diagram-final.png
- broken image ../images/uploads/2019/03/IMG_9921.jpg
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/kids-room-decor-that-grows-with-them.html`

**Planted:** Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; Non-descriptive anchor text 'click here'; No Article schema, no author info, no Open Graph

**Audit:**
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (19).jpg (327 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/open-plan-living-zoning-your-space.html`

**Planted:** Duplicate body content copied from post #1; Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (29).jpg (326 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/post1.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Missing <title>; Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- missing title
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (1).jpg (321 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/post11.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); No viewport meta; Missing <html lang>; Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- missing html lang
- missing viewport
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (11).jpg (326 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/post16.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Hidden white 1px keyword text; Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- title too long (66 chars)
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (16).jpg (326 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/post21.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); lang='fr' on English content; Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (21).jpg (358 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/post26.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); Missing <title>; Thin content (< 100 words); Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- missing title
- missing canonical
- meta keywords stuffed
- thin content (179 words)
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (26).jpg (331 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/post6.html`

**Planted:** Unfriendly URL (uppercase/underscores/too long/non-descriptive); noindex on article page; Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- missing canonical
- noindex
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (6).jpg (324 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `blog/small-bedroom-ideas-that-make-space-feel-bigger.html`

**Planted:** No <h1> (styled div instead); Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt; No Article schema, no author info, no Open Graph

**Audit:**
- title too long (70 chars)
- no h1
- missing canonical
- meta keywords stuffed
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/blog/image (4).jpg (326 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `careers.html`

**Planted:** Thin content

**Audit:**
- title too short (7 chars)
- meta description too short (7)
- missing canonical
- meta keywords stuffed
- thin content (137 words)
- 1 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `category/Living-Room.html`

**Planted:** Identical title 'Category' and description across all category pages; Thin content; Generic h1 'Category'; Images without alt

**Audit:**
- title too short (8 chars)
- meta description too short (13)
- missing canonical
- meta keywords stuffed
- thin content (153 words)
- 5 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02238.JPG (444 KB)
- heavy image ../images/products/DSC02244.JPG (448 KB)
- heavy image ../images/products/DSC02239.JPG (447 KB)
- heavy image ../images/products/DSC02245.JPG (447 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Category' (5 pages)
- duplicate meta description (5 pages)

### `category/bedroom.html`

**Planted:** Identical title 'Category' and description across all category pages; Thin content; Generic h1 'Category'; Images without alt

**Audit:**
- title too short (8 chars)
- meta description too short (13)
- missing canonical
- meta keywords stuffed
- thin content (152 words)
- 5 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02236.JPG (482 KB)
- heavy image ../images/products/DSC02233.JPG (448 KB)
- heavy image ../images/products/DSC02237.JPG (439 KB)
- heavy image ../images/products/DSC02241.JPG (488 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Category' (5 pages)
- duplicate meta description (5 pages)

### `category/kitchen.html`

**Planted:** Identical title 'Category' and description across all category pages; Thin content; Generic h1 'Category'; Images without alt

**Audit:**
- title too short (8 chars)
- meta description too short (13)
- missing canonical
- meta keywords stuffed
- thin content (152 words)
- 5 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02236.JPG (482 KB)
- heavy image ../images/products/DSC02233.JPG (448 KB)
- heavy image ../images/products/DSC02237.JPG (439 KB)
- heavy image ../images/products/DSC02241.JPG (488 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Category' (5 pages)
- duplicate meta description (5 pages)

### `category/lighting.html`

**Planted:** Identical title 'Category' and description across all category pages; Thin content; Generic h1 'Category'; Images without alt

**Audit:**
- title too short (8 chars)
- meta description too short (13)
- missing canonical
- meta keywords stuffed
- thin content (154 words)
- 5 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02234.JPG (486 KB)
- heavy image ../images/products/DSC02236.JPG (482 KB)
- heavy image ../images/products/DSC02237.JPG (439 KB)
- heavy image ../images/products/DSC02233.JPG (448 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Category' (5 pages)
- duplicate meta description (5 pages)

### `category/living-room/sofas/fabric/grey/index.html`

**Planted:** Very deep URL (6 levels), orphan page; No meta description

**Audit:**
- missing/empty meta description
- missing canonical
- meta keywords stuffed
- thin content (213 words)
- 1 image(s) missing/useless alt
- heavy image ../../../../../images/LOGO_FINAL_new.png (2052 KB)
- unencoded space in link '../../../../../contact us.html'
- javascript: link
- broken link ../../../../../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- orphan (no inbound internal links)

### `category/outdoor.html`

**Planted:** Identical title 'Category' and description across all category pages; Thin content; Generic h1 'Category'; Images without alt

**Audit:**
- title too short (8 chars)
- meta description too short (13)
- missing canonical
- meta keywords stuffed
- thin content (152 words)
- 5 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02236.JPG (482 KB)
- heavy image ../images/products/DSC02233.JPG (448 KB)
- heavy image ../images/products/DSC02237.JPG (439 KB)
- heavy image ../images/products/DSC02241.JPG (488 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Category' (5 pages)
- duplicate meta description (5 pages)

### `contact us.html`

**Planted:** Space in filename/URL; No meta description; No viewport; Thin content; Address only inside an image (no text NAP / LocalBusiness schema); Form inputs without labels; Screenshot image with spaces in filename, no alt

**Audit:**
- title too short (7 chars)
- missing/empty meta description
- missing viewport
- missing canonical
- meta keywords stuffed
- thin content (147 words)
- 2 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- heavy image images/Screen Shot 2019-03-12 at 10.22.33 AM.png (6126 KB)
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `copy-of-about-us.html`

**Planted:** Exact duplicate of About_Us.html (duplicate content, title, desc); Orphan page (not linked)

**Audit:**
- title too short (8 chars)
- meta description too short (8)
- no h1
- missing canonical
- meta keywords stuffed
- 3 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- heavy image images/about/team.JPG (2622 KB)
- broken image images/about/founder.jpg
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- unencoded space in link 'contact us.html'
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- orphan (no inbound internal links)
- duplicate title 'About Us' (2 pages)
- duplicate meta description (2 pages)

### `faq.html`

**Planted:** Two <h1>; Questions not headings (bold text); No FAQPage schema; Title/description too short

**Audit:**
- title too short (3 chars)
- meta description too short (3)
- 2 h1 tags
- missing canonical
- meta keywords stuffed
- 1 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `gallery.html`

**Planted:** Only reachable via javascript: link; 24 full-size 1800px images shown as small thumbnails, no alt, no lazy-loading; No text content; No h1; No meta description; Broken image room-25.jpg

**Audit:**
- title too short (7 chars)
- missing/empty meta description
- no h1
- missing canonical
- meta keywords stuffed
- thin content (131 words)
- 26 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- heavy image images/blog/image (1).jpg (321 KB)
- heavy image images/blog/image (2).jpg (324 KB)
- heavy image images/blog/image (3).jpg (326 KB)
- heavy image images/blog/image (4).jpg (326 KB)
- heavy image images/blog/image (5).jpg (324 KB)
- heavy image images/blog/image (6).jpg (324 KB)
- heavy image images/blog/image (7).jpg (364 KB)
- heavy image images/blog/image (8).jpg (324 KB)
- heavy image images/blog/image (9).jpg (325 KB)
- heavy image images/blog/image (10).jpg (330 KB)
- heavy image images/blog/image (11).jpg (326 KB)
- heavy image images/blog/image (12).jpg (328 KB)
- heavy image images/blog/image (13).jpg (322 KB)
- heavy image images/blog/image (14).jpg (364 KB)
- heavy image images/blog/image (15).jpg (318 KB)
- heavy image images/blog/image (16).jpg (326 KB)
- heavy image images/blog/image (17).jpg (323 KB)
- heavy image images/blog/image (18).jpg (322 KB)
- heavy image images/blog/image (19).jpg (327 KB)
- heavy image images/blog/image (20).jpg (326 KB)
- heavy image images/blog/image (21).jpg (358 KB)
- heavy image images/blog/image (22).jpg (324 KB)
- heavy image images/blog/image (23).jpg (322 KB)
- heavy image images/blog/image (24).jpg (328 KB)
- broken image images/gallery/room-25.jpg
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- orphan (no inbound internal links)

### `index.html`

**Planted:** Title is just 'Home' (too short, no brand/keyword); Empty meta description; 3x <h1> tags; Keyword stuffing in H1 and paragraph; Huge 2600px PNG hero with no alt; Images alt='image'/empty; Relative og:image, no og:description/twitter card; <marquee>/<font> deprecated tags; Broken links: Blog.html (case), Offers.html; Mixed content http:// image (broken); No canonical; Anchor text 'click here'/'Read more'; Render-blocking CSS/JS in head; Heavy iframe embed

**Audit:**
- title too short (4 chars)
- missing/empty meta description
- 3 h1 tags
- missing canonical
- meta keywords stuffed
- 14 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- heavy image images/IMG_0001.PNG (11430 KB)
- heavy image images/products/DSC02231.JPG (465 KB)
- heavy image images/products/DSC02232.JPG (443 KB)
- heavy image images/products/DSC02233.JPG (448 KB)
- heavy image images/products/DSC02234.JPG (486 KB)
- heavy image images/products/DSC02235.JPG (495 KB)
- heavy image images/products/DSC02236.JPG (482 KB)
- heavy image images/blog/image (3).jpg (326 KB)
- heavy image images/blog/image (4).jpg (326 KB)
- heavy image images/blog/image (8).jpg (324 KB)
- heavy image images/blog/image (15).jpg (318 KB)
- heavy image images/banner-final-FINAL-v2.png (9144 KB)
- mixed-content image http://www.freshnestdecor-demo.com/images/award-badge-2016.gif
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- broken link Blog.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Home' (2 pages)

### `index_old.html`

**Planted:** Second hop of redirect chain (meta refresh + JS redirect); Duplicate title 'Home'

**Audit:**
- title too short (4 chars)
- missing/empty meta description
- no h1
- missing canonical
- meta keywords stuffed
- thin content (4 words)
- orphan (no inbound internal links)
- duplicate title 'Home' (2 pages)

### `landing-page-summer-sale-2019-final-new.html`

**Planted:** Expired/outdated campaign page still live; Long URL with 'final-new'; Orphan page

**Audit:**
- meta description too short (37)
- missing canonical
- meta keywords stuffed
- thin content (210 words)
- 1 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- heavy image images/sale-banner.jpg (1877 KB)
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- orphan (no inbound internal links)

### `old-home.html`

**Planted:** Meta-refresh redirect (should be 301); Start of redirect chain old-home -> index_old -> index

**Audit:**
- title too short (14 chars)
- missing/empty meta description
- no h1
- missing canonical
- meta keywords stuffed
- thin content (1 words)
- orphan (no inbound internal links)

### `page1.html`

**Planted:** Meaningless URL/title, thin content; Orphan page

**Audit:**
- title too short (6 chars)
- meta description too short (6)
- missing canonical
- meta keywords stuffed
- thin content (134 words)
- 1 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- orphan (no inbound internal links)

### `privacy-policy.html`

**Planted:** No meta description; Boilerplate filler text

**Audit:**
- title too short (14 chars)
- missing/empty meta description
- missing canonical
- meta keywords stuffed
- 1 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `products/item_001.html`

**Planted:** Non-descriptive URL item_NNN.html; 2000x2000 JPEG q95 product photo (DSC0xxxx.JPG); Duplicate generic title 'Product'; Missing meta description; No Product schema; Product name in <h3>, no <h1>

**Audit:**
- title too short (7 chars)
- missing/empty meta description
- no h1
- missing canonical
- meta keywords stuffed
- thin content (252 words)
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02231.JPG (465 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Product' (10 pages)

### `products/item_002.html`

**Planted:** Non-descriptive URL item_NNN.html; 2000x2000 JPEG q95 product photo (DSC0xxxx.JPG); Duplicate generic title 'Product'; Duplicate manufacturer description shared by 6 products; No Product schema; Product name in <h3>, no <h1>

**Audit:**
- title too short (7 chars)
- meta description too short (30)
- no h1
- missing canonical
- meta keywords stuffed
- thin content (173 words)
- 1 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02232.JPG (443 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Product' (10 pages)

### `products/item_003.html`

**Planted:** Non-descriptive URL item_NNN.html; 2000x2000 JPEG q95 product photo (DSC0xxxx.JPG); Missing meta description; No Product schema; Product name in <h3>, no <h1>

**Audit:**
- missing/empty meta description
- no h1
- missing canonical
- meta keywords stuffed
- thin content (243 words)
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02233.JPG (448 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `products/item_004.html`

**Planted:** Non-descriptive URL item_NNN.html; 2000x2000 JPEG q95 product photo (DSC0xxxx.JPG); Duplicate generic title 'Product'; Canonical points to homepage; No Product schema; Product name in <h3>, no <h1>

**Audit:**
- title too short (7 chars)
- meta description too short (35)
- no h1
- meta keywords stuffed
- thin content (258 words)
- 1 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02234.JPG (486 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Product' (10 pages)

### `products/item_005.html`

**Planted:** Non-descriptive URL item_NNN.html; 2000x2000 JPEG q95 product photo (DSC0xxxx.JPG); Duplicate generic title 'Product'; Missing meta description; Duplicate manufacturer description shared by 6 products; Invalid JSON-LD (trailing comma, wrong @type 'Produkt', price outside Offer); Product name in <h3>, no <h1>

**Audit:**
- title too short (7 chars)
- missing/empty meta description
- no h1
- missing canonical
- meta keywords stuffed
- thin content (174 words)
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02235.JPG (495 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Product' (10 pages)

### `products/item_006.html`

**Planted:** Non-descriptive URL item_NNN.html; 2000x2000 JPEG q95 product photo (DSC0xxxx.JPG); No Product schema; Product name in <h3>, no <h1>

**Audit:**
- meta description too short (31)
- no h1
- missing canonical
- meta keywords stuffed
- thin content (254 words)
- 1 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02236.JPG (482 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `products/item_007.html`

**Planted:** Non-descriptive URL item_NNN.html; 2000x2000 JPEG q95 product photo (DSC0xxxx.JPG); Duplicate generic title 'Product'; Missing meta description; No Product schema; Product name in <h3>, no <h1>

**Audit:**
- title too short (7 chars)
- missing/empty meta description
- no h1
- missing canonical
- meta keywords stuffed
- thin content (247 words)
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02237.JPG (439 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Product' (10 pages)

### `products/item_008.html`

**Planted:** Non-descriptive URL item_NNN.html; 2000x2000 JPEG q95 product photo (DSC0xxxx.JPG); Duplicate generic title 'Product'; Duplicate manufacturer description shared by 6 products; Canonical points to homepage; No Product schema; Product name in <h3>, no <h1>

**Audit:**
- title too short (7 chars)
- meta description too short (34)
- no h1
- meta keywords stuffed
- thin content (173 words)
- 1 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02238.JPG (444 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Product' (10 pages)

### `products/item_009.html`

**Planted:** Non-descriptive URL item_NNN.html; 2000x2000 JPEG q95 product photo (DSC0xxxx.JPG); Missing meta description; No Product schema; Product name in <h3>, no <h1>

**Audit:**
- missing/empty meta description
- no h1
- missing canonical
- meta keywords stuffed
- thin content (240 words)
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02239.JPG (447 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `products/item_010.html`

**Planted:** Non-descriptive URL item_NNN.html; 2000x2000 JPEG q95 product photo (DSC0xxxx.JPG); Duplicate generic title 'Product'; Invalid JSON-LD (trailing comma, wrong @type 'Produkt', price outside Offer); Product name in <h3>, no <h1>

**Audit:**
- title too short (7 chars)
- meta description too short (32)
- no h1
- missing canonical
- meta keywords stuffed
- thin content (238 words)
- 1 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02240.JPG (446 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Product' (10 pages)

### `products/item_011.html`

**Planted:** Non-descriptive URL item_NNN.html; 2000x2000 JPEG q95 product photo (DSC0xxxx.JPG); Duplicate generic title 'Product'; Missing meta description; Duplicate manufacturer description shared by 6 products; No Product schema; Product name in <h3>, no <h1>

**Audit:**
- title too short (7 chars)
- missing/empty meta description
- no h1
- missing canonical
- meta keywords stuffed
- thin content (172 words)
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02241.JPG (488 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Product' (10 pages)

### `products/item_012.html`

**Planted:** Non-descriptive URL item_NNN.html; 2000x2000 JPEG q95 product photo (DSC0xxxx.JPG); Duplicate manufacturer description shared by 6 products; Canonical points to homepage; No Product schema; Product name in <h3>, no <h1>

**Audit:**
- meta description too short (27)
- no h1
- meta keywords stuffed
- thin content (173 words)
- 1 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02242.JPG (485 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `products/item_013.html`

**Planted:** Non-descriptive URL item_NNN.html; 2000x2000 JPEG q95 product photo (DSC0xxxx.JPG); Duplicate generic title 'Product'; Missing meta description; No Product schema; Product name in <h3>, no <h1>

**Audit:**
- title too short (7 chars)
- missing/empty meta description
- no h1
- missing canonical
- meta keywords stuffed
- thin content (251 words)
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02243.JPG (471 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Product' (10 pages)

### `products/item_014.html`

**Planted:** Non-descriptive URL item_NNN.html; 2000x2000 JPEG q95 product photo (DSC0xxxx.JPG); Duplicate generic title 'Product'; Duplicate manufacturer description shared by 6 products; No Product schema; Product name in <h3>, no <h1>

**Audit:**
- title too short (7 chars)
- meta description too short (31)
- no h1
- missing canonical
- meta keywords stuffed
- thin content (173 words)
- 1 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02244.JPG (448 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- duplicate title 'Product' (10 pages)

### `products/item_015.html`

**Planted:** Non-descriptive URL item_NNN.html; 2000x2000 JPEG q95 product photo (DSC0xxxx.JPG); Missing meta description; Invalid JSON-LD (trailing comma, wrong @type 'Produkt', price outside Offer); Product name in <h3>, no <h1>

**Audit:**
- missing/empty meta description
- no h1
- missing canonical
- meta keywords stuffed
- thin content (245 words)
- 2 image(s) missing/useless alt
- heavy image ../images/LOGO_FINAL_new.png (2052 KB)
- heavy image ../images/products/DSC02245.JPG (447 KB)
- unencoded space in link '../contact us.html'
- javascript: link
- broken link ../Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `sale.html`

**Planted:** All content is text inside an image (no HTML text); No h1, no description; Heavy images, no alt

**Audit:**
- title too short (7 chars)
- missing/empty meta description
- no h1
- missing canonical
- meta keywords stuffed
- thin content (130 words)
- 3 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- heavy image images/sale-banner.jpg (1877 KB)
- heavy image images/IMG_0001.PNG (11430 KB)
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- orphan (no inbound internal links)

### `services.html`

**Planted:** Title way too long + repeated words; Meta description too long & repetitive; noindex,nofollow on a money page; Nav link to this page is rel=nofollow; Broken link booking.html

**Audit:**
- title too long (109 chars)
- meta description too long (380)
- missing canonical
- noindex
- meta keywords stuffed
- 1 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- broken link booking.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `shop.html`

**Planted:** Internal product links rel=nofollow; All images alt='product'; Keyword-stuffed meta description; No category intro text

**Audit:**
- title too short (4 chars)
- missing canonical
- meta keywords stuffed
- thin content (205 words)
- 16 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- heavy image images/products/DSC02231.JPG (465 KB)
- heavy image images/products/DSC02232.JPG (443 KB)
- heavy image images/products/DSC02233.JPG (448 KB)
- heavy image images/products/DSC02234.JPG (486 KB)
- heavy image images/products/DSC02235.JPG (495 KB)
- heavy image images/products/DSC02236.JPG (482 KB)
- heavy image images/products/DSC02237.JPG (439 KB)
- heavy image images/products/DSC02238.JPG (444 KB)
- heavy image images/products/DSC02239.JPG (447 KB)
- heavy image images/products/DSC02240.JPG (446 KB)
- heavy image images/products/DSC02241.JPG (488 KB)
- heavy image images/products/DSC02242.JPG (485 KB)
- heavy image images/products/DSC02243.JPG (471 KB)
- heavy image images/products/DSC02244.JPG (448 KB)
- heavy image images/products/DSC02245.JPG (447 KB)
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `sitemap.html`

**Planted:** HTML sitemap with broken links (old-page.html, item_020.html, contact-us.html, lowercase living-room)

**Audit:**
- title too short (7 chars)
- missing/empty meta description
- missing canonical
- meta keywords stuffed
- thin content (142 words)
- 1 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- broken link old-page.html
- broken link products/item_020.html
- broken link category/living-room.html
- broken link contact-us.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `terms.html`

**Planted:** No meta description; Boilerplate filler text

**Audit:**
- missing/empty meta description
- missing canonical
- meta keywords stuffed
- 1 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `testimonials.html`

**Planted:** No h1; No description

**Audit:**
- title too short (12 chars)
- missing/empty meta description
- no h1
- missing canonical
- meta keywords stuffed
- 1 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor

### `under-construction.html`

**Planted:** Thin 'coming soon' page indexable; Broken image

**Audit:**
- title too short (14 chars)
- missing/empty meta description
- missing canonical
- meta keywords stuffed
- thin content (132 words)
- 2 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- broken image images/under-construction.gif
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- orphan (no inbound internal links)

### `untitled-1.html`

**Planted:** Default 'Untitled Document' title; Lorem ipsum placeholder; Orphan page

**Audit:**
- missing/empty meta description
- no h1
- missing canonical
- meta keywords stuffed
- thin content (138 words)
- 1 image(s) missing/useless alt
- heavy image images/LOGO_FINAL_new.png (2052 KB)
- unencoded space in link 'contact us.html'
- javascript: link
- broken link Offers.html
- insecure/external http link http://www.facebook.com/freshnest-decor-old-page-deleted
- insecure/external http link http://twitter.com/freshnest_decor
- orphan (no inbound internal links)
