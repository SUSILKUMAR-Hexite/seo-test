"""
Generates a deliberately BAD-SEO demo website ("FreshNest Home Decor", fictional brand)
for testing an automatic SEO-fixing tool.

Run:   python generator/build_site.py
Out:   site/            -> the website (73 HTML pages + images + css/js + robots/sitemap)
       SEO_ISSUES.md    -> answer key (planted issues + automated audit per page)
       seo_issues.json  -> same, machine readable

Re-running wipes and regenerates site/ deterministically (fixed random seed).
"""
import json
import os
import random
import re
import shutil
from html.parser import HTMLParser
from urllib.parse import unquote

from PIL import Image, ImageDraw, ImageFont, ImageOps

random.seed(42)
HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(HERE)
OUT = os.path.join(PROJECT, "site")
DOMAIN = "https://www.freshnestdecor-demo.com"
BRAND = "FreshNest Home Decor"

PLANTED = {}  # page path -> list of intentionally planted issues


def plant(path, *msgs):
    PLANTED.setdefault(path, []).extend(msgs)


def rel(frm, to):
    """relative link from page `frm` to site path `to` (both relative to site root)."""
    r = os.path.relpath(to, os.path.dirname(frm) or ".").replace("\\", "/")
    return r


def write(path, text, mode="w"):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, mode, encoding="utf-8", newline="\n") as f:
        f.write(text)


# ----------------------------------------------------------------------------------------
# IMAGES
# ----------------------------------------------------------------------------------------
def font(size):
    for name in ("arialbd.ttf", "arial.ttf", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default(size=size)


WALLS = [(238, 231, 219), (228, 232, 222), (241, 234, 226), (224, 229, 229), (239, 227, 214), (233, 236, 228)]
ITEMS = [(47, 79, 58), (200, 105, 63), (169, 124, 80), (91, 110, 92), (214, 190, 150), (126, 84, 60),
         (64, 86, 104), (185, 150, 120), (140, 154, 120), (72, 70, 66), (222, 205, 180)]
FLOORS = [(176, 138, 98), (150, 112, 76), (196, 165, 128), (128, 96, 68)]


def rcol(rnd, lo=30, hi=220):
    """earthy curated palette: soft walls (lo >= 150) or decor item colors."""
    return rnd.choice(WALLS if lo >= 150 else ITEMS)


def make_logo(path, w=1400, h=500):
    """oversized PNG logo (intentionally 1400x500, displayed at ~170px, uncompressed)."""
    img = Image.new("RGB", (w, h), (247, 243, 236))
    d = ImageDraw.Draw(img)
    green, clay = (47, 79, 58), (200, 105, 63)
    d.ellipse([60, 90, 380, 410], fill=green)
    leaf = Image.new("RGBA", (320, 320), (0, 0, 0, 0))
    ld = ImageDraw.Draw(leaf)
    pts_top = [(40 + t * 240 / 30, 160 - 70 * __import__("math").sin(3.14159 * t / 30)) for t in range(31)]
    pts_bot = [(40 + t * 240 / 30, 160 + 70 * __import__("math").sin(3.14159 * t / 30)) for t in range(30, -1, -1)]
    ld.polygon(pts_top + pts_bot, fill=(247, 243, 236))
    ld.line([(50, 160), (270, 160)], fill=green, width=8)
    leaf = leaf.rotate(40, resample=Image.BICUBIC)
    img.paste(leaf, (60, 90), leaf)
    serif = None
    for name in ("georgiab.ttf", "georgia.ttf", "timesbd.ttf", "DejaVuSerif-Bold.ttf"):
        try:
            serif = ImageFont.truetype(name, 160)
            break
        except OSError:
            pass
    d.text((430, 110), "FreshNest", font=serif or font(160), fill=green)
    d.text((440, 330), "H O M E   D E C O R", font=font(62), fill=clay)
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    img.save(full, "PNG", compress_level=0)


def darker(c, k=40):
    return tuple(max(0, v - k) for v in c)


def add_noise(img, amount):
    if amount <= 0:
        return img
    n = Image.effect_noise(img.size, 60).convert("RGB")
    return Image.blend(img, n, amount)


def draw_item(d, kind, cx, cy, s, rnd):
    """draw a simple decor object centered at (cx, cy), scale s (px)."""
    c = rcol(rnd)
    if kind == "sofa":
        d.rounded_rectangle([cx - s, cy - s * 0.35, cx + s, cy + s * 0.35], radius=int(s * 0.1), fill=c)
        d.rounded_rectangle([cx - s * 1.12, cy - s * 0.2, cx - s * 0.9, cy + s * 0.4], radius=int(s * 0.06), fill=darker(c))
        d.rounded_rectangle([cx + s * 0.9, cy - s * 0.2, cx + s * 1.12, cy + s * 0.4], radius=int(s * 0.06), fill=darker(c))
        for i in range(3):
            x0 = cx - s * 0.85 + i * s * 0.58
            d.rounded_rectangle([x0, cy - s * 0.62, x0 + s * 0.52, cy - s * 0.3], radius=int(s * 0.06), fill=darker(c, -25))
        d.rectangle([cx - s * 0.95, cy + s * 0.35, cx - s * 0.88, cy + s * 0.5], fill=(60, 40, 20))
        d.rectangle([cx + s * 0.88, cy + s * 0.35, cx + s * 0.95, cy + s * 0.5], fill=(60, 40, 20))
    elif kind == "vase":
        d.ellipse([cx - s * 0.45, cy - s * 0.3, cx + s * 0.45, cy + s * 0.6], fill=c)
        d.rectangle([cx - s * 0.15, cy - s * 0.8, cx + s * 0.15, cy - s * 0.1], fill=c)
        d.ellipse([cx - s * 0.22, cy - s * 0.9, cx + s * 0.22, cy - s * 0.72], fill=darker(c))
    elif kind == "lamp":
        d.rectangle([cx - s * 0.03, cy - s * 0.5, cx + s * 0.03, cy + s * 0.8], fill=(50, 50, 50))
        d.ellipse([cx - s * 0.3, cy + s * 0.75, cx + s * 0.3, cy + s * 0.9], fill=(50, 50, 50))
        d.polygon([(cx - s * 0.25, cy - s * 0.95), (cx + s * 0.25, cy - s * 0.95),
                   (cx + s * 0.45, cy - s * 0.45), (cx - s * 0.45, cy - s * 0.45)], fill=c)
    elif kind == "mirror":
        d.ellipse([cx - s * 0.7, cy - s * 0.7, cx + s * 0.7, cy + s * 0.7], fill=(201, 162, 39))
        d.ellipse([cx - s * 0.6, cy - s * 0.6, cx + s * 0.6, cy + s * 0.6], fill=(205, 225, 235))
        d.line([cx - s * 0.3, cy - s * 0.2, cx - s * 0.05, cy - s * 0.45], fill=(255, 255, 255), width=max(2, int(s * 0.04)))
    elif kind == "plant":
        d.polygon([(cx - s * 0.35, cy + s * 0.2), (cx + s * 0.35, cy + s * 0.2),
                   (cx + s * 0.25, cy + s * 0.8), (cx - s * 0.25, cy + s * 0.8)], fill=c)
        for _ in range(9):
            ox, oy = rnd.uniform(-0.5, 0.5) * s, rnd.uniform(-0.9, 0.05) * s
            r = s * rnd.uniform(0.15, 0.3)
            g = (rnd.randint(20, 70), rnd.randint(110, 170), rnd.randint(30, 80))
            d.ellipse([cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r], fill=g)
    elif kind == "rug":
        d.rectangle([cx - s, cy - s * 0.55, cx + s, cy + s * 0.55], fill=c)
        for i in range(5):
            k = 0.1 + i * 0.09
            d.rectangle([cx - s * (1 - k), cy - s * (0.55 - k * 0.5), cx + s * (1 - k), cy + s * (0.55 - k * 0.5)],
                        outline=darker(c, 60 if i % 2 else -40), width=max(2, int(s * 0.03)))
    elif kind == "chair":
        d.rectangle([cx - s * 0.4, cy - s * 0.9, cx + s * 0.4, cy - s * 0.1], fill=c)
        d.rectangle([cx - s * 0.45, cy - s * 0.15, cx + s * 0.45, cy + s * 0.05], fill=darker(c))
        for x in (-0.4, 0.35):
            d.rectangle([cx + s * x, cy + s * 0.05, cx + s * (x + 0.05), cy + s * 0.8], fill=(80, 55, 30))
    else:  # frame
        d.rectangle([cx - s * 0.5, cy - s * 0.4, cx + s * 0.5, cy + s * 0.4], fill=(40, 30, 20))
        d.rectangle([cx - s * 0.42, cy - s * 0.32, cx + s * 0.42, cy + s * 0.32], fill=c)


def scene_image(path, w, h, seed, label=None, noise=0.06, fmt="JPEG", quality=100, product=None):
    rnd = random.Random(seed)
    wall = rcol(rnd, 150, 240)
    img = ImageOps.colorize(Image.linear_gradient("L").resize((w, h)), wall, darker(wall, 60)).convert("RGB")
    d = ImageDraw.Draw(img)
    if product:
        draw_item(d, product, w / 2, h / 2, min(w, h) * 0.32, rnd)
    else:
        fy = int(h * 0.72)
        d.rectangle([0, fy, w, h], fill=rnd.choice(FLOORS))
        d.rectangle([0, fy, w, fy + max(4, h // 120)], fill=(250, 248, 243))  # skirting board
        draw_item(d, "frame", w * rnd.uniform(0.3, 0.6), h * 0.3, h * 0.25, rnd)
        draw_item(d, "sofa", w * rnd.uniform(0.35, 0.55), fy - h * 0.06, w * 0.2, rnd)
        draw_item(d, "plant", w * 0.12, fy - h * 0.12, h * 0.16, rnd)
        draw_item(d, "lamp", w * 0.85, fy - h * 0.18, h * 0.2, rnd)
    if label:
        f = font(int(h * 0.09))
        tw = d.textlength(label, font=f)
        d.rectangle([w / 2 - tw / 2 - 30, h * 0.06, w / 2 + tw / 2 + 30, h * 0.2], fill=(200, 105, 63))
        d.text((w / 2 - tw / 2, h * 0.075), label, font=f, fill=(255, 255, 255))
    img = add_noise(img, noise)
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    if fmt == "PNG":
        img.save(full, "PNG", compress_level=0)
    else:
        img.save(full, "JPEG", quality=quality, subsampling=0)


# ----------------------------------------------------------------------------------------
# CONTENT
# ----------------------------------------------------------------------------------------
BLOG_TOPICS = [
    ("How to Choose the Perfect Sofa for Your Living Room", "sofa", "living room"),
    ("10 Indoor Plants That Thrive in Low Light", "indoor plants", "apartment"),
    ("Scandinavian Interior Design: A Beginner's Guide", "Scandinavian design", "living room"),
    ("Small Bedroom Ideas That Make Space Feel Bigger", "small bedroom ideas", "bedroom"),
    ("How to Mix Patterns Like a Pro", "pattern mixing", "living room"),
    ("The Ultimate Guide to Area Rugs", "area rugs", "living room"),
    ("Lighting 101: Layering Light in Every Room", "home lighting", "home"),
    ("Budget-Friendly Kitchen Makeover Ideas", "kitchen makeover", "kitchen"),
    ("Choosing Paint Colors: Warm vs Cool Tones", "paint colors", "home"),
    ("Minimalist Living: Declutter Your Home in 30 Days", "minimalist living", "home"),
    ("How to Style a Bookshelf", "bookshelf styling", "study"),
    ("Bathroom Decor Ideas for a Spa-Like Feel", "bathroom decor", "bathroom"),
    ("Boho Chic Decor: Tips and Inspiration", "boho decor", "bedroom"),
    ("How to Hang Wall Art at the Right Height", "wall art", "hallway"),
    ("Outdoor Patio Decorating on a Budget", "patio decor", "patio"),
    ("Choosing Curtains: Length, Fabric and Style", "curtains", "living room"),
    ("Home Office Setup for Productivity", "home office", "home office"),
    ("Sustainable Home Decor: Eco-Friendly Choices", "sustainable decor", "home"),
    ("Kids Room Decor That Grows With Them", "kids room decor", "kids room"),
    ("Mid-Century Modern Furniture Explained", "mid-century modern furniture", "living room"),
    ("How to Make a Rental Feel Like Home", "rental decorating", "apartment"),
    ("Seasonal Decor: Refreshing Your Home for Autumn", "autumn decor", "home"),
    ("Entryway Ideas That Make a Great First Impression", "entryway ideas", "entryway"),
    ("Choosing the Right Dining Table Size", "dining table", "dining room"),
    ("Mirrors: Decorating Tricks to Brighten Rooms", "decorative mirrors", "hallway"),
    ("Textured Decor: Adding Depth With Throws and Pillows", "throws and pillows", "bedroom"),
    ("Japandi Style: Where Japan Meets Scandinavia", "Japandi style", "living room"),
    ("How to Care for Wooden Furniture", "wooden furniture care", "dining room"),
    ("Open Plan Living: Zoning Your Space", "open plan living", "open plan space"),
    ("Gallery Wall Layouts You Can Copy", "gallery wall", "living room"),
]

MATERIALS = ["linen", "oak", "rattan", "velvet", "ceramic", "jute", "walnut", "brass", "wool", "marble", "cotton", "bamboo"]
COLORS = ["sage green", "warm white", "terracotta", "charcoal", "navy blue", "soft beige", "mustard", "blush pink", "olive", "cream"]
STYLES = ["modern", "rustic", "coastal", "industrial", "traditional", "eclectic", "minimal", "farmhouse"]

SENTENCES = [
    "When it comes to {kw}, the most important rule is to start with how you actually use your {room}.",
    "Many homeowners rush the process and end up with pieces that look great online but feel wrong in real life.",
    "Take accurate measurements before you buy anything, and leave at least 90 cm of walking space around large furniture.",
    "Natural materials such as {mat} add warmth and texture without overwhelming a space.",
    "A palette built around {color} works beautifully with both {style} and {style2} interiors.",
    "Lighting changes everything, so look at your {room} in the morning, afternoon and evening before committing to a color.",
    "Investing in one quality statement piece is usually better than filling a room with cheap filler items.",
    "Do not be afraid to mix old and new; a vintage find next to a modern piece gives a room personality.",
    "If you rent, focus on changes you can take with you, like rugs, lamps, textiles and freestanding storage.",
    "Repeating a color or material three times across a room creates a sense of harmony.",
    "Scale matters: tiny accessories scattered everywhere look cluttered, while fewer larger pieces feel calm.",
    "Our design team often recommends sketching a simple floor plan before moving any heavy furniture.",
    "Textiles like throws, cushions and curtains are the easiest way to refresh your {room} for each season.",
    "Plants bring life into any space and pair especially well with {mat} and {color} accents.",
    "Think about maintenance too; light fabrics look fresh but need more care in busy family homes.",
    "Layering different heights, from floor lamps to low baskets, draws the eye around the room.",
    "A good rule of thumb is the 60-30-10 rule: 60 percent main color, 30 percent secondary and 10 percent accent.",
    "Budget-friendly upgrades such as new hardware, fresh paint or a rearranged layout can make a big difference.",
    "Before buying, check reviews, delivery times and return policies so there are no surprises later.",
    "Ultimately, {kw} should reflect your personality rather than the latest trend you saw on social media.",
    "Storage is often overlooked, but hidden storage keeps surfaces clear and makes the {room} feel larger.",
    "Mixing finishes like matte {mat} with glossy metal adds visual interest without needing extra color.",
    "Start with the largest items first and work your way down to accessories and decorative details.",
    "If you are unsure, order fabric swatches and paint samples and live with them for a week.",
]

SECTION_HEADS = [
    "Why {Kw} Matters", "Getting Started With {Kw}", "Choosing the Right Materials", "Colors and Finishes",
    "Common Mistakes to Avoid", "Styling Tips for Your {Room}", "Budget Considerations", "Care and Maintenance",
    "Expert Advice From Our Designers", "Final Thoughts",
]


def fill(s, kw, room, rnd):
    st = rnd.sample(STYLES, 2)
    return s.format(kw=kw, room=room, mat=rnd.choice(MATERIALS), color=rnd.choice(COLORS), style=st[0], style2=st[1])


def paragraph(kw, room, rnd, n=None):
    n = n or rnd.randint(4, 6)
    return " ".join(fill(s, kw, room, rnd) for s in rnd.sample(SENTENCES, n))


def article_sections(kw, room, rnd, count=5):
    heads = rnd.sample(SECTION_HEADS[:-1], count - 1) + [SECTION_HEADS[-1]]
    out = []
    for h in heads:
        h = h.format(Kw=kw.title(), Room=room.title())
        out.append((h, [paragraph(kw, room, rnd) for _ in range(2)]))
    return out


PRODUCTS = [
    ("Oslo Linen 3-Seater Sofa", "sofa", 899), ("Terra Ceramic Vase", "vase", 49), ("Arc Floor Lamp", "lamp", 179),
    ("Round Brass Wall Mirror", "mirror", 129), ("Fiddle Leaf Fig Planter", "plant", 65), ("Kilim Wool Area Rug", "rug", 349),
    ("Nordic Oak Dining Chair", "chair", 149), ("Velvet Accent Armchair", "chair", 429), ("Stoneware Bud Vase Set", "vase", 35),
    ("Rattan Pendant Light", "lamp", 119), ("Sunburst Mirror", "mirror", 159), ("Jute Runner Rug", "rug", 89),
    ("Snake Plant in Concrete Pot", "plant", 45), ("Modular Corner Sofa", "sofa", 1499), ("Ceramic Table Lamp", "lamp", 99),
]
MANUFACTURER_COPY = ("High quality product. Made from premium materials. Perfect for any home. Modern design. "
                     "Easy to clean. Buy now best price. Free shipping on orders.")

STUFF = "home decor, best home decor, cheap home decor, home decor online, home decor shop, buy home decor, home decor store"

# ----------------------------------------------------------------------------------------
# PAGE BUILDING
# ----------------------------------------------------------------------------------------
PAGES = {}  # path -> html


def head(path, title=None, desc=None, *, charset=True, viewport=True, canonical=None, robots=None, keywords=True,
         extra="", og=False, css=True, jsblock=True):
    r = lambda t: rel(path, t)
    h = []
    if charset:
        h.append('<meta http-equiv="Content-Type" content="text/html; charset=utf-8">')
    if title is not None:
        h.append(f"<title>{title}</title>")
    if desc is not None:
        h.append(f'<meta name="description" content="{desc}">')
    if keywords:
        h.append(f'<meta name="keywords" content="{STUFF}, furniture, sofa, cheap sofa, best sofa, lamps, rugs">')
    if viewport:
        h.append('<meta name="viewport" content="width=1200">' if viewport == "bad" else
                 '<meta name="viewport" content="width=device-width, initial-scale=1">')
    if canonical:
        h.append(f'<link rel="canonical" href="{canonical}">')
    if robots:
        h.append(f'<meta name="robots" content="{robots}">')
    if og:
        h.append(f'<meta property="og:title" content="{title or BRAND}">')
        h.append('<meta property="og:image" content="images/IMG_0001.PNG">')  # relative og:image = invalid
    if css:
        h.append(f'<link rel="stylesheet" href="{r("css/style.css")}">')
        h.append(f'<link rel="stylesheet" href="{r("css/old-theme-2017.css")}">')
        h.append('<link rel="stylesheet" href="http://fonts.example-cdn.com/css?family=Comic+Sans">')
    if jsblock:
        h.append(f'<script src="{r("js/app.js")}"></script>')
        h.append(f'<script src="{r("js/tracking-old.js")}"></script>')
    h.append(extra)
    return "\n".join(x for x in h if x)


def header(path):
    r = lambda t: rel(path, t)
    return f"""<div class="topbar">Free delivery on orders over $75 &middot; 30-day easy returns</div>
<div id="header">
  <a href="{r('index.html')}" class="logo"><img src="{r('images/LOGO_FINAL_new.png')}" width="160"></a>
  <div class="nav">
    <a href="{r('index.html')}">Home</a> |
    <a href="{r('About_Us.html')}">About</a> |
    <a href="{r('shop.html')}">Shop</a> |
    <a href="{r('blog.html')}">Blog</a> |
    <a href="{r('services.html')}" rel="nofollow">Services</a> |
    <a href="{r('contact us.html')}">Contact</a> |
    <a href="javascript:void(0)" onclick="location.href='{r('gallery.html')}'">Gallery</a> |
    <a href="{r('Offers.html')}">Offers</a>
  </div>
</div>"""


def footer(path):
    r = lambda t: rel(path, t)
    return f"""<div class="newsletter"><div class="nl-inner">
  <div><span class="col-title light">Join the Nest</span><p>Seasonal styling ideas and early access to new collections.</p></div>
  <form onsubmit="return false"><input placeholder="Your email address"><button>Subscribe</button></form>
</div></div>
<div id="footer">
  <div class="cols">
    <div class="about"><span class="brand">FreshNest</span>
      <p>Thoughtfully chosen furniture, lighting and decor for calm, lived-in homes. Designed in small batches since 2009.</p></div>
    <div><span class="col-title">Shop</span>
      <a href="{r('category/Living-Room.html')}">home decor</a> <a href="{r('category/bedroom.html')}">home decor online</a>
      <a href="{r('category/kitchen.html')}">cheap home decor</a> <a href="{r('category/outdoor.html')}">best home decor</a>
      <a href="{r('category/lighting.html')}">home decor shop</a> <a href="{r('shop.html')}">buy home decor</a></div>
    <div><span class="col-title">Help</span>
      <a href="{r('faq.html')}">click here</a> <a href="{r('privacy-policy.html')}">here</a>
      <a href="{r('terms.html')}">link</a> <a href="{r('sitemap.html')}">sitemap</a>
      <a href="{r('testimonials.html')}">read more</a> <a href="{r('careers.html')}">Careers</a></div>
    <div><span class="col-title">Follow</span>
      <a href="http://www.facebook.com/freshnest-decor-old-page-deleted">Facebook</a>
      <a href="http://twitter.com/freshnest_decor">Twitter</a></div>
  </div>
  <center><font size="1">Copyright &copy; 2018 {BRAND}. All rights reserved. Last updated 2019.</font></center>
  <div style="display:none">home decor home decor cheap home decor best home decor online home decor shop home decor
  sofa sofas cheap sofas best sofas lamp lamps rug rugs decor decor decor buy now cheap best</div>
</div>"""


def doc(path, head_html, body_html, *, lang="en", doctype=True, chrome=True, layout=""):
    lang_attr = f' lang="{lang}"' if lang else ""
    content = f'<div class="page {layout}">\n{body_html}\n</div>' if chrome else body_html
    body = (header(path) + "\n" if chrome else "") + content + ("\n" + footer(path) if chrome else "")
    html = (("<!DOCTYPE html>\n" if doctype else "") +
            f"<html{lang_attr}>\n<head>\n{head_html}\n</head>\n"
            f"<body>\n{body}\n"
            "<script>/* inline analytics */ var _t=new Date();document.write('<span style=\"display:none\">'+_t+'</span>');</script>\n"
            "</body>\n</html>\n")
    PAGES[path] = html


def img(path, src, alt=None, extra=""):
    a = f' alt="{alt}"' if alt is not None else ""
    return f'<img src="{rel(path, src)}"{a}{extra}>'


def render_sections(sections, skip_levels=False):
    out = []
    for h, paras in sections:
        tag = "h4" if skip_levels else "h2"
        out.append(f"<{tag}>{h}</{tag}>")
        out += [f"<p>{p}</p>" for p in paras]
    return "\n".join(out)


# ----------------------------------------------------------------------------------------
# BUILD
# ----------------------------------------------------------------------------------------
def build_images():
    print("Generating images...")
    scene_image("images/IMG_0001.PNG", 2600, 1500, 1, noise=0.12, fmt="PNG")
    scene_image("images/banner-final-FINAL-v2.png", 2400, 1300, 2, label="WELCOME TO FRESHNEST", noise=0.04, fmt="PNG")
    scene_image("images/Screen Shot 2019-03-12 at 10.22.33 AM.png", 1900, 1100, 3, noise=0.02, fmt="PNG")
    make_logo("images/LOGO_FINAL_new.png")
    scene_image("images/sale-banner.jpg", 2200, 1000, 5, label="SUMMER SALE 50% OFF ALL SOFAS", noise=0.05)
    scene_image("images/about/team.JPG", 2400, 1600, 6, noise=0.03)
    for i, (_, kind, _) in enumerate(PRODUCTS, 1):
        scene_image(f"images/products/DSC0{2230 + i}.JPG", 2000, 2000, 100 + i, product=kind, noise=0.015, quality=95)
    for i in range(1, len(BLOG_TOPICS) + 1):
        scene_image(f"images/blog/image ({i}).jpg", 1800, 1200, 200 + i, noise=0.02, quality=95,
                    label=("READ THIS GUIDE" if i % 7 == 0 else None))


def build_pages():
    # ---------------- HOME ----------------
    p = "index.html"
    rnd = random.Random(1)
    feat = "\n".join(
        f'<div class="card"><a href="{rel(p, f"products/item_{i:03d}.html")}">'
        f'{img(p, f"images/products/DSC0{2230 + i}.JPG", "image")}</a><div class="body"><span class="name">{PRODUCTS[i - 1][0]}</span>'
        f'<span class="price">${PRODUCTS[i - 1][2]}</span> '
        f'<a class="more" href="{rel(p, f"products/item_{i:03d}.html")}">click here</a></div></div>' for i in range(1, 7))
    cats = "\n".join(f'<a class="cat" href="{rel(p, f)}">{img(p, f"images/blog/image ({k}).jpg")}<span>{n}</span></a>'
                     for n, f, k in [("Living Room", "category/Living-Room.html", 3), ("Bedroom", "category/bedroom.html", 4),
                                     ("Kitchen", "category/kitchen.html", 8), ("Outdoor", "category/outdoor.html", 15)])
    doc(p, head(p, "Home", None, og=True, extra='<meta name="description" content="">'),
        f"""<marquee><font color="red">!!! FREE SHIPPING ON ALL ORDERS !!! BEST HOME DECOR CHEAP !!!</font></marquee>
<section class="hero">
{img(p, "images/IMG_0001.PNG")}
<div class="hero-text">
<h1>Welcome</h1>
<h1>Home Decor, Cheap Home Decor, Best Home Decor Online</h1>
<p>Home decor is our passion. We sell home decor, cheap home decor, best home decor and home decor online. Our home decor
store has the best home decor. Buy home decor today from the best home decor shop. Home decor home decor home decor.</p>
<a class="btn" href="shop.html">Shop the collection</a> <a class="btn ghost" href="services.html">Book a stylist</a>
</div></section>
<div class="usp"><div><b>Free delivery</b><span>On orders over $75</span></div><div><b>Made to last</b><span>Natural, durable materials</span></div>
<div><b>30-day returns</b><span>No questions asked</span></div><div><b>Styling help</b><span>Free design advice</span></div></div>
<div class="section-head"><h1>Featured Products</h1><a href="shop.html">View all</a></div>
<div class="grid">{feat}</div>
<h3 class="section-title">Shop by room</h3>
<div class="cats">{cats}</div>
<div class="split"><div>
<h3>Latest from the blog</h3>
<p>{paragraph("home decor", "home", rnd)}</p>
<p><a href="blog.html">Read more</a> | <a href="blog/post1.html">click here</a> | <a href="Blog.html">Blog</a></p>
</div><div><iframe src="https://www.youtube.com/embed/xxxxxxxx" width="800" height="450"></iframe></div></div>
<div class="banner">{img(p, "images/banner-final-FINAL-v2.png", "")}</div>
<img src="http://www.freshnestdecor-demo.com/images/award-badge-2016.gif">""", layout="home")
    plant(p, "Title is just 'Home' (too short, no brand/keyword)", "Empty meta description", "3x <h1> tags",
          "Keyword stuffing in H1 and paragraph", "Huge 2600px PNG hero with no alt", "Images alt='image'/empty",
          "Relative og:image, no og:description/twitter card", "<marquee>/<font> deprecated tags",
          "Broken links: Blog.html (case), Offers.html", "Mixed content http:// image (broken)", "No canonical",
          "Anchor text 'click here'/'Read more'", "Render-blocking CSS/JS in head", "Heavy iframe embed")

    # ---------------- ABOUT + DUPLICATE ----------------
    rnd = random.Random(2)
    about_body = f"""<h2>About Us</h2>
{img("About_Us.html", "images/about/team.JPG")}
<p>{BRAND} was founded in 2009 by a small team of interior lovers who believed that a beautiful home should not cost a fortune.
{paragraph("home decor", "home", rnd)}</p>
<p>{paragraph("interior design", "home", rnd)}</p>
<h2>Our Mission</h2><p>{paragraph("sustainable decor", "home", rnd)}</p>
<p>Want to know more? <a href="contact us.html">Click here</a>.</p>
{img("About_Us.html", "images/about/founder.jpg")}"""
    doc("About_Us.html", head("About_Us.html", "About Us", "About Us"), about_body, layout="narrow")
    plant("About_Us.html", "URL has uppercase + underscore", "Title 'About Us' generic & short", "Meta description = 'About Us' (too short)",
          "No <h1> (starts with h2)", "2400px team photo, no alt", "Broken image founder.jpg", "Link with space in URL")
    doc("copy-of-about-us.html", head("copy-of-about-us.html", "About Us", "About Us"), about_body, layout="narrow")
    plant("copy-of-about-us.html", "Exact duplicate of About_Us.html (duplicate content, title, desc)", "Orphan page (not linked)")

    # ---------------- CONTACT (space in filename) ----------------
    p = "contact us.html"
    doc(p, head(p, "Contact", None, viewport=False),
        f"""<h1>Contact</h1>
<p class="lead">Call us: 555-0100 (Mon-Fri). Or email info at freshnest dot com.</p>
<div class="contact-grid"><form class="panel" action="send.php" method="post"><input name="n" placeholder="Name"><br><input name="e" placeholder="Email"><br>
<textarea name="m" placeholder="How can we help?"></textarea><br><input type="submit" value="Send"></form>
<iframe src="https://maps.example.com/embed?q=fake" width="600" height="400"></iframe></div>
<p>Address shown in image below:</p>{img(p, "images/Screen Shot 2019-03-12 at 10.22.33 AM.png")}""")
    plant(p, "Space in filename/URL", "No meta description", "No viewport", "Thin content",
          "Address only inside an image (no text NAP / LocalBusiness schema)", "Form inputs without labels",
          "Screenshot image with spaces in filename, no alt")

    # ---------------- SERVICES ----------------
    p = "services.html"
    rnd = random.Random(3)
    secs = article_sections("interior design consultation", "home", rnd, 4)
    doc(p, head(p, "Services | Services | Our Services | FreshNest Home Decor Interior Design Services Cheap Best Services Online",
                "We offer services. " * 20, robots="noindex, nofollow"),
        f"<h1>Our Services</h1>\n{render_sections(secs)}\n<p class='cta'>Book now: <a class='btn' href='booking.html'>here</a></p>", layout="narrow")
    plant(p, "Title way too long + repeated words", "Meta description too long & repetitive",
          "noindex,nofollow on a money page", "Nav link to this page is rel=nofollow", "Broken link booking.html")

    # ---------------- FAQ ----------------
    p = "faq.html"
    rnd = random.Random(4)
    qa = "".join(f"<p class='faq'><b>Q: {q}</b><br>A: {paragraph('home decor', 'home', rnd, 3)}</p>\n" for q in [
        "Do you ship internationally?", "What is your return policy?", "How long does delivery take?",
        "Can I book a design consultation?", "Do you offer gift cards?", "How do I care for linen products?",
        "Are your products sustainable?", "Do you have a showroom?"])
    doc(p, head(p, "FAQ", "faq"), f"<h1>FAQ</h1>\n<h1>Frequently Asked Questions</h1>\n{qa}", layout="narrow")
    plant(p, "Two <h1>", "Questions not headings (bold text)", "No FAQPage schema", "Title/description too short")

    # ---------------- GALLERY ----------------
    p = "gallery.html"
    imgs = "\n".join(img(p, f"images/blog/image ({i}).jpg", ) for i in range(1, 25))
    doc(p, head(p, "Gallery", None), f"<h2>Gallery</h2>\n<div class='gallery'>{imgs}\n{img(p, 'images/gallery/room-25.jpg')}</div>")
    plant(p, "Only reachable via javascript: link", "24 full-size 1800px images shown as small thumbnails, no alt, no lazy-loading",
          "No text content", "No h1", "No meta description", "Broken image room-25.jpg")

    # ---------------- SHOP ----------------
    p = "shop.html"
    items = "\n".join(
        f'<div class="card">'
        f'<a href="{rel(p, f"products/item_{i:03d}.html")}" rel="nofollow">{img(p, f"images/products/DSC0{2230 + i}.JPG", "product")}</a>'
        f'<div class="body"><span class="name">{n}</span><span class="price">${pr}</span></div></div>' for i, (n, _, pr) in enumerate(PRODUCTS, 1))
    doc(p, head(p, "Shop", "Shop home decor. " + STUFF), f"<h1>Shop</h1>\n<p class='lead'>Furniture, lighting and accessories for every room.</p>\n<div class='grid'>{items}</div>")
    plant(p, "Internal product links rel=nofollow", "All images alt='product'", "Keyword-stuffed meta description",
          "No category intro text")

    # ---------------- BLOG POSTS ----------------
    defects_cycle = [
        {"no_title"}, {"long_title", "no_desc"}, {"multi_h1"}, {"no_h1"}, {"thin"}, {"noindex"}, {"dup_content"},
        {"stuffing"}, {"skip_headings"}, {"canonical_wrong"}, {"no_viewport", "no_lang"}, {"dup_title"},
        {"broken_links"}, {"missing_img"}, {"no_doctype", "no_charset"}, {"hidden_text"}, {"short_title", "long_desc"},
        {"orphan"}, {"click_here"}, {"meta_refresh"}, {"wrong_lang"}, {"dup_desc"}, {"bad_viewport"},
        {"canonical_multi"}, {"good-ish"}, {"no_title", "thin"}, {"orphan", "noindex"}, {"stuffing", "multi_h1"},
        {"dup_content"}, {"empty_title"},
    ]
    posts = []
    for i, (title, kw, room) in enumerate(BLOG_TOPICS, 1):
        slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
        mode = i % 5
        if mode == 1:
            path = f"blog/post{i}.html"
        elif mode == 2:
            path = "blog/" + re.sub(r"[^A-Za-z0-9]+", "_", title).strip("_") + ".html"
        elif mode == 3:
            path = f"blog/2019/0{(i % 9) + 1}/{slug}-updated-new-final-version-2-copy.html"
        elif mode == 4:
            path = f"blog/{slug}.html"
        else:
            path = f"blog/Article{i}.htm"
        posts.append((i, title, kw, room, path, defects_cycle[i - 1]))

    first_post_body = {}
    for i, title, kw, room, path, df in posts:
        rnd = random.Random(1000 + i)
        msgs = []
        if "_" in path or any(c.isupper() for c in path) or len(path) > 70 or path.endswith(".htm") or re.search(r"post\d", path):
            msgs.append("Unfriendly URL (uppercase/underscores/too long/non-descriptive)")
        t = title + " - " + BRAND
        d = f"Read our article about {kw}. {title}."
        if "no_title" in df: t = None; msgs.append("Missing <title>")
        if "empty_title" in df: t = ""; msgs.append("Empty <title>")
        if "long_title" in df: t = f"{title} | {kw} | best {kw} | cheap {kw} | {kw} ideas 2019 | {BRAND} Blog"; msgs.append("Title > 60 chars")
        if "short_title" in df: t = "Blog"; msgs.append("Title too short/generic")
        if "dup_title" in df: t = "Blog Post - " + BRAND; msgs.append("Duplicate title (shared with other posts)")
        if "no_desc" in df: d = None; msgs.append("Missing meta description")
        if "long_desc" in df: d = (f"This is a really long description about {kw}. " * 8).strip(); msgs.append("Meta description > 160 chars")
        if "dup_desc" in df: d = "Read our latest blog post."; msgs.append("Duplicate meta description")
        canonical = None
        extra = ""
        if "canonical_wrong" in df: canonical = DOMAIN + "/"; msgs.append("Canonical points to homepage")
        if "canonical_multi" in df:
            canonical = "http://freshnestdecor-demo.com/blog/" + os.path.basename(path)
            extra += f'<link rel="canonical" href="{DOMAIN}/blog/other-post.html">'
            msgs.append("Two conflicting canonical tags (one http/non-www)")
        if "meta_refresh" in df:
            extra += '<meta http-equiv="refresh" content="15">'
            msgs.append("Meta refresh every 15s")
        robots = "noindex" if "noindex" in df else None
        if robots: msgs.append("noindex on article page")
        viewport = False if "no_viewport" in df else ("bad" if "bad_viewport" in df else True)
        if "no_viewport" in df: msgs.append("No viewport meta")
        if "bad_viewport" in df: msgs.append("Fixed-width viewport (width=1200)")
        lang = None if "no_lang" in df else ("fr" if "wrong_lang" in df else "en")
        if "no_lang" in df: msgs.append("Missing <html lang>")
        if "wrong_lang" in df: msgs.append("lang='fr' on English content")
        doctype = "no_doctype" not in df
        charset = "no_charset" not in df
        if not doctype: msgs.append("Missing <!DOCTYPE>")
        if not charset: msgs.append("Missing charset")

        secs = article_sections(kw, room, rnd, rnd.randint(4, 6))
        if "dup_content" in df and first_post_body:
            src_i = 1 if i != 1 else 2
            body_inner = first_post_body[src_i]
            msgs.append(f"Duplicate body content copied from post #{src_i}")
        elif "thin" in df:
            body_inner = f"<p>{paragraph(kw, room, rnd, 2)}</p><p>More coming soon!</p>"
            msgs.append("Thin content (< 100 words)")
        else:
            body_inner = render_sections(secs, skip_levels="skip_headings" in df)
            if "skip_headings" in df: msgs.append("Heading levels skip (h1 -> h4)")
        first_post_body.setdefault(i, body_inner)

        h1 = f"<h1>{title}</h1>"
        if "no_h1" in df: h1 = f'<div class="fake-h1">{title}</div>'; msgs.append("No <h1> (styled div instead)")
        if "multi_h1" in df: h1 = f"<h1>{BRAND} Blog</h1>\n<h1>{title}</h1>\n<h1>{kw.title()}</h1>"; msgs.append("Multiple <h1>")
        if "stuffing" in df:
            body_inner = f"<p><b>{kw} {kw} best {kw} cheap {kw} {kw} online {kw} {kw} ideas {kw} {kw} tips {kw}.</b></p>" + body_inner
            msgs.append(f"Keyword stuffing ('{kw}')")
        if "hidden_text" in df:
            body_inner += f'<p style="color:#fff;font-size:1px">{(kw + " ") * 40}</p>'
            msgs.append("Hidden white 1px keyword text")

        im = img(path, f"images/blog/image ({i}).jpg", None if i % 3 else "IMG")
        msgs.append("Hero image 1800px JPEG q95, filename 'image (n).jpg', missing/useless alt")
        extra_links = ""
        if "broken_links" in df:
            extra_links = (f'<p>See also <a href="{rel(path, "blog/old-post-deleted.html")}">this post</a>, '
                           f'<a href="{rel(path, "products/item_099.html")}">this product</a> and '
                           f'<a href="http://www.homedecor-partner-site-closed.com/page">our partner</a>.</p>')
            msgs.append("3 broken links (internal + dead external)")
        if "missing_img" in df:
            extra_links += img(path, "images/blog/diagram-final.png") + img(path, "images/uploads/2019/03/IMG_9921.jpg")
            msgs.append("2 broken images")
        if "click_here" in df:
            extra_links += "".join(f'<p>For more ideas <a href="{rel(path, posts[j][4])}">click here</a>.</p>' for j in range(3))
            msgs.append("Non-descriptive anchor text 'click here'")
        else:
            nxt = posts[i % len(posts)]
            extra_links += f'<p>Next: <a href="{rel(path, nxt[4])}">read more</a></p>'

        date = f"<p><small>Posted on 0{(i % 9) + 1}/1{i % 9}/2019 by admin</small></p>"
        doc(path, head(path, t, d, charset=charset, viewport=viewport, canonical=canonical, robots=robots, extra=extra),
            f'<a class="eyebrow" href="{rel(path, "blog.html")}">Journal</a>\n{h1}\n{date}\n{im}\n{body_inner}\n<div class="post-nav">{extra_links}</div>', lang=lang, doctype=doctype, layout="article")
        if "orphan" in df: msgs.append("Orphan page (no internal links point to it)")
        msgs.append("No Article schema, no author info, no Open Graph")
        plant(path, *msgs)

    # ---------------- BLOG LISTING (2 pages) ----------------
    linked = [x for x in posts if "orphan" not in x[5]]
    for n, chunk in ((1, linked[:14]), (2, linked[14:])):
        p = "blog.html" if n == 1 else "blog-page-2.html"
        lis = "\n".join(f'<div class="card post"><a href="{rel(p, c[4])}">{img(p, f"images/blog/image ({c[0]}).jpg", extra=" width=120")}</a>'
                        f'<div class="body"><span class="tag">{c[3].title()}</span><a class="name" href="{rel(p, c[4])}">{c[1]}</a>'
                        f'<a class="more" href="{rel(p, c[4])}">read more</a></div></div>' for c in chunk)
        nav = '<a href="blog-page-2.html">Next page</a>' if n == 1 else '<a href="blog.html">Previous</a> <a href="blog-page-3.html">Next</a>'
        doc(p, head(p, "Blog", "Blog"), f"<h1>Blog</h1>\n<p class='lead'>Ideas, guides and inspiration for a home that feels like you.</p>\n<div class='grid blog-grid'>{lis}</div>\n<div class='pager'>{nav}</div>")
        plant(p, "Duplicate title/description 'Blog' across paginated pages", "Thumbnail = full 1800px images, no alt")
    plant("blog-page-2.html", "Broken pagination link blog-page-3.html")

    # ---------------- PRODUCTS ----------------
    for i, (name, kind, price) in enumerate(PRODUCTS, 1):
        p = f"products/item_{i:03d}.html"
        rnd = random.Random(500 + i)
        msgs = ["Non-descriptive URL item_NNN.html", "2000x2000 JPEG q95 product photo (DSC0xxxx.JPG)"]
        title = "Product" if i % 3 else f"{name} | {BRAND}"
        if title == "Product": msgs.append("Duplicate generic title 'Product'")
        desc_meta = None if i % 2 else f"Buy {name} online."
        if desc_meta is None: msgs.append("Missing meta description")
        if i in (2, 5, 8, 11, 12, 14):
            pdesc = f"<p>{MANUFACTURER_COPY}</p>"
            msgs.append("Duplicate manufacturer description shared by 6 products")
        else:
            pdesc = f"<p>The {name} is a {rnd.choice(STYLES)} piece crafted from {rnd.choice(MATERIALS)} in {rnd.choice(COLORS)}. " \
                    f"{paragraph(name.lower(), 'living room', rnd, 5)}</p>"
        canonical = DOMAIN + "/" if i % 4 == 0 else None
        if canonical: msgs.append("Canonical points to homepage")
        if i % 5 == 0:
            schema = ('<script type="application/ld+json">{"@context":"http://schema.org","@type":"Produkt",'
                      f'"name":"{name}","price":"{price}",}}</script>')
            msgs.append("Invalid JSON-LD (trailing comma, wrong @type 'Produkt', price outside Offer)")
        else:
            schema = ""
            msgs.append("No Product schema")
        alt = None if i % 2 else name
        doc(p, head(p, title, desc_meta, canonical=canonical, extra=schema),
            f"""<div class="product"><div class="product-media">{img(p, f"images/products/DSC0{2230 + i}.JPG", alt, ' width="400"')}</div>
<div class="product-info"><p class="crumbs"><a href="{rel(p, 'shop.html')}">back</a> / {kind.title()}</p>
<h3>{name}</h3>
<p class="price-lg">${price}.00</p>
{pdesc}
<button onclick="alert('Added!')">Add to cart</button>
<ul class="perks"><li>Free delivery over $75</li><li>30-day returns</li><li>2-year warranty</li></ul>
<p><a href="{rel(p, f'products/item_{i % 15 + 1:03d}.html')}">next</a></p></div></div>""")
        msgs.append("Product name in <h3>, no <h1>")
        plant(p, *msgs)

    # ---------------- CATEGORIES ----------------
    for name, file in [("Living Room", "category/Living-Room.html"), ("Bedroom", "category/bedroom.html"),
                       ("Kitchen", "category/kitchen.html"), ("Outdoor", "category/outdoor.html"),
                       ("Lighting", "category/lighting.html")]:
        p = file
        sample = random.Random(len(name)).sample(range(1, 16), 4)
        prods = " ".join(f'<div class="card"><a href="{rel(p, f"products/item_{k:03d}.html")}">{img(p, f"images/products/DSC0{2230 + k}.JPG", extra=" width=150")}</a>'
                         f'<div class="body"><span class="name">{PRODUCTS[k - 1][0]}</span><span class="price">${PRODUCTS[k - 1][2]}</span></div></div>' for k in sample)
        doc(p, head(p, "Category", "Category page"), f"<h1>Category</h1>\n<p class='lead'>Browse our {name.lower()} products.</p>\n<div class='grid'>{prods}</div>")
        plant(p, "Identical title 'Category' and description across all category pages", "Thin content",
              "Generic h1 'Category'", "Images without alt")

    # deep nested page
    p = "category/living-room/sofas/fabric/grey/index.html"
    rnd = random.Random(77)
    doc(p, head(p, "Grey Fabric Sofas", None), f"<h1>Grey Fabric Sofas</h1>\n<p>{paragraph('grey fabric sofa', 'living room', rnd)}</p>", layout="narrow")
    plant(p, "Very deep URL (6 levels), orphan page", "No meta description")

    # ---------------- LEGAL ----------------
    for p, t in (("privacy-policy.html", "Privacy Policy"), ("terms.html", "Terms and Conditions")):
        rnd = random.Random(len(p))
        text = "".join(f"<h2>Section {k}</h2><p>{paragraph('privacy', 'website', rnd)}</p>" for k in range(1, 6))
        doc(p, head(p, t, None, robots="index, follow"), f"<h1>{t}</h1>\n{text}", layout="narrow")
        plant(p, "No meta description", "Boilerplate filler text")

    # ---------------- REDIRECT CHAIN ----------------
    doc("old-home.html", head("old-home.html", "Redirecting...", None, css=False, jsblock=False,
                              extra='<meta http-equiv="refresh" content="0;url=index_old.html">'),
        "<p>Redirecting...</p>", chrome=False)
    plant("old-home.html", "Meta-refresh redirect (should be 301)", "Start of redirect chain old-home -> index_old -> index")
    doc("index_old.html", head("index_old.html", "Home", None, css=False, jsblock=False,
                               extra='<meta http-equiv="refresh" content="3;url=index.html">'),
        "<p>Our site has moved.</p><script>setTimeout(function(){location='index.html'},2500)</script>", chrome=False)
    plant("index_old.html", "Second hop of redirect chain (meta refresh + JS redirect)", "Duplicate title 'Home'")

    # ---------------- JUNK / WEIRD PAGES ----------------
    doc("untitled-1.html", head("untitled-1.html", "Untitled Document", None), "<p>Lorem ipsum dolor sit amet, consectetur adipiscing elit.</p>")
    plant("untitled-1.html", "Default 'Untitled Document' title", "Lorem ipsum placeholder", "Orphan page")
    doc("New Page.html", head("New Page.html", None, None), "<p>test test test</p>")
    plant("New Page.html", "Test page left live; space in filename; no title/desc/h1", "Orphan page")
    doc("page1.html", head("page1.html", "Page 1", "Page 1"), "<h1>Page 1</h1><p>Under construction.</p>", layout="narrow")
    plant("page1.html", "Meaningless URL/title, thin content", "Orphan page")
    p = "under-construction.html"
    doc(p, head(p, "Coming Soon!!!", None), "<h1>Coming Soon!!!</h1>" + img(p, "images/under-construction.gif"), layout="narrow")
    plant(p, "Thin 'coming soon' page indexable", "Broken image")

    p = "sale.html"
    doc(p, head(p, "SALE!!!", None), img(p, "images/sale-banner.jpg") + "<br>" + img(p, "images/IMG_0001.PNG"), layout="stack")
    plant(p, "All content is text inside an image (no HTML text)", "No h1, no description", "Heavy images, no alt")

    p = "landing-page-summer-sale-2019-final-new.html"
    rnd = random.Random(2019)
    doc(p, head(p, "Summer Sale 2019 - 50% Off", "Summer sale 2019 ends 31 August 2019!"),
        f"<h1>Summer Sale 2019</h1>\n<p>Hurry! Offer ends 31 August 2019. {paragraph('summer sale', 'home', rnd)}</p>"
        + img(p, "images/sale-banner.jpg", "sale"), layout="narrow")
    plant(p, "Expired/outdated campaign page still live", "Long URL with 'final-new'", "Orphan page")

    p = "testimonials.html"
    rnd = random.Random(9)
    names = ["Anna K.", "Mark T.", "Priya S.", "Luis G.", "Chen W.", "Fatima R."]
    tst = "".join(f"<blockquote>&ldquo;{paragraph('the store', 'home', rnd, 2)}&rdquo;<br>- {n} (fictional demo testimonial)</blockquote>" for n in names)
    doc(p, head(p, "Testimonials", None), f"<h2>What customers say</h2><div class='quotes'>{tst}</div>")
    plant(p, "No h1", "No description")

    p = "careers.html"
    doc(p, head(p, "Careers", "Careers"), "<h1>Careers</h1><p>No open positions. Check back later.</p>", layout="narrow")
    plant(p, "Thin content")

    # ---------------- HTML SITEMAP ----------------
    p = "sitemap.html"
    links = ["index.html", "About_Us.html", "shop.html", "blog.html", "faq.html", "old-page.html", "products/item_020.html",
             "category/Living-Room.html", "category/living-room.html", "services.html", "contact-us.html"]
    lis = "".join(f'<li><a href="{l}">{l}</a></li>' for l in links)
    doc(p, head(p, "Sitemap", None), f"<h1>Sitemap</h1><ul class='plain'>{lis}</ul>", layout="narrow")
    plant(p, "HTML sitemap with broken links (old-page.html, item_020.html, contact-us.html, lowercase living-room)")
    return posts


DESIGN_CSS = """
/* ===== FreshNest design system ===== */
:root{--bg:#f7f3ec;--paper:#fffdf9;--ink:#2b2a26;--muted:#6f6a5e;--green:#2f4f3a;--green-2:#3f6b4f;--clay:#c8693f;
--sand:#ebe4d6;--line:#e6dfd1;--r:16px;--serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;
--sans:"Segoe UI",system-ui,-apple-system,Roboto,"Helvetica Neue",Arial,sans-serif;--shadow:0 18px 40px -22px rgba(47,79,58,.45)}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:17px;line-height:1.7;-webkit-font-smoothing:antialiased}
a{color:var(--green-2);text-decoration:none;transition:color .2s}
a:hover{color:var(--clay)}
img{max-width:100%;height:auto;display:block;border:0}
h1,h2,h3,h4,.fake-h1{font-family:var(--serif);font-weight:600;line-height:1.15;color:var(--green);letter-spacing:-.01em}
h1,.fake-h1{font-size:clamp(2.1rem,4.2vw,3.2rem);margin:.15em 0 .45em}
h2{font-size:1.75rem;margin:1.9em 0 .55em}
h3{font-size:1.35rem;margin:1.6em 0 .5em}
h4{font-size:1.2rem;margin:1.7em 0 .45em}
p{margin:0 0 1.15em}
small{color:var(--muted);font-size:.85rem;letter-spacing:.02em}
.lead{font-size:1.15rem;color:var(--muted);max-width:640px}
/* top bars */
.topbar{background:var(--green);color:#e3ebe2;text-align:center;font-size:.8rem;letter-spacing:.08em;text-transform:uppercase;padding:8px 16px}
marquee{display:block;background:var(--clay);color:#fff;font-size:.82rem;letter-spacing:.1em;padding:9px 0;border-radius:999px;margin:0 0 28px}
marquee font{color:#fff!important}
/* header */
#header{position:sticky;top:0;z-index:20;display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap;
padding:14px max(24px,calc((100vw - 1200px)/2));background:rgba(247,243,236,.9);backdrop-filter:saturate(1.4) blur(12px);border-bottom:1px solid var(--line)}
#header .logo img{width:170px}
#header .nav{font-size:0;display:flex;flex-wrap:wrap;gap:4px}
#header .nav a{font-size:15px;font-weight:500;color:var(--ink);padding:9px 15px;border-radius:999px;transition:background .2s,color .2s}
#header .nav a:hover{background:var(--sand);color:var(--green)}
#header .nav a:last-child{background:var(--clay);color:#fff;margin-left:8px}
#header .nav a:last-child:hover{background:var(--green)}
/* page shells */
.page{max-width:1200px;margin:0 auto;padding:48px 24px 90px}
.page.narrow,.page.article{max-width:780px}
.page img{border-radius:var(--r)}
.page.stack img{margin:0 auto 24px}
.page.article>img{width:100%;margin:28px 0 36px;box-shadow:var(--shadow)}
.page.article p:first-of-type{color:var(--muted)}
.page.article h2,.page.article h4{padding-top:.4em;border-top:1px solid var(--line)}
.eyebrow{display:inline-block;font-size:.78rem;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--clay);margin-bottom:6px}
.post-nav{margin-top:48px;padding:22px 26px;background:var(--paper);border:1px solid var(--line);border-radius:var(--r)}
.post-nav p{margin:.3em 0}
.post-nav img{display:inline-block;width:48%;margin:10px 1% 0}
/* buttons */
.btn,button,input[type=submit]{display:inline-block;background:var(--green);color:#fff!important;border:0;cursor:pointer;
padding:13px 28px;border-radius:999px;font:600 15px var(--sans);letter-spacing:.02em;transition:transform .2s,background .2s}
.btn:hover,button:hover,input[type=submit]:hover{background:var(--clay);transform:translateY(-2px)}
.btn.ghost{background:transparent;color:var(--green)!important;box-shadow:inset 0 0 0 1.5px var(--green)}
.btn.ghost:hover{background:var(--green);color:#fff!important}
.cta{margin-top:40px;padding:28px;background:var(--sand);border-radius:var(--r);display:flex;align-items:center;gap:18px;justify-content:space-between}
/* home */
.hero{position:relative;border-radius:24px;overflow:hidden;box-shadow:var(--shadow);margin-bottom:28px}
.hero>img{width:100%;height:min(68vh,620px);object-fit:cover;border-radius:0}
.hero-text{position:absolute;left:40px;bottom:40px;max-width:560px;background:rgba(255,253,249,.94);backdrop-filter:blur(6px);
padding:34px 38px;border-radius:20px}
.hero-text h1:first-child{font-family:var(--sans);font-size:.8rem;letter-spacing:.2em;text-transform:uppercase;color:var(--clay);margin:0 0 8px}
.hero-text h1{font-size:clamp(1.8rem,3vw,2.5rem);margin:0 0 14px}
.hero-text p{font-size:.98rem;color:var(--muted)}
.hero-text .btn{margin:6px 8px 0 0}
.usp{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:var(--line);border:1px solid var(--line);border-radius:var(--r);overflow:hidden;margin:0 0 64px}
.usp div{background:var(--paper);padding:22px 24px}
.usp b{display:block;font-family:var(--serif);font-size:1.1rem;color:var(--green)}
.usp span{font-size:.9rem;color:var(--muted)}
.section-head{display:flex;align-items:baseline;justify-content:space-between;gap:16px}
.section-head h1{font-size:2.1rem;margin:0}
.section-head a{font-weight:600}
.section-title{font-size:2.1rem;margin:56px 0 20px}
.cats{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.cat{position:relative;display:block;border-radius:var(--r);overflow:hidden}
.cat img{aspect-ratio:3/4;object-fit:cover;width:100%;border-radius:0;transition:transform .5s}
.cat:hover img{transform:scale(1.05)}
.cat span{position:absolute;left:16px;bottom:16px;background:var(--paper);color:var(--green);font:600 1rem var(--serif);padding:8px 16px;border-radius:999px}
.split{display:grid;grid-template-columns:1fr 1.1fr;gap:48px;align-items:center;margin:72px 0}
.split h3{font-size:2.1rem;margin-top:0}
iframe{width:100%;max-width:100%;aspect-ratio:16/9;height:auto;border:0;border-radius:var(--r);background:var(--sand)}
.banner img{width:100%;border-radius:24px;box-shadow:var(--shadow)}
/* grid + cards */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:28px;margin:26px 0 40px}
.home .grid{grid-template-columns:repeat(3,1fr)}
.home .card img{aspect-ratio:4/3}
.card{background:var(--paper);border:1px solid var(--line);border-radius:var(--r);overflow:hidden;transition:transform .25s,box-shadow .25s}
.card:hover{transform:translateY(-5px);box-shadow:var(--shadow)}
.card img{width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:0}
.card.post img{aspect-ratio:3/2}
.card .body{padding:16px 20px 20px}
.card .name{display:block;font:600 1.12rem/1.3 var(--serif);color:var(--green);margin-bottom:6px}
.card .tag{display:block;font-size:.72rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--clay);margin-bottom:6px}
.price{color:var(--clay);font-weight:600}
.card .more{float:right;font-size:.85rem;font-weight:600}
.pager{display:flex;gap:12px}
.pager a{padding:10px 20px;border-radius:999px;background:var(--paper);border:1px solid var(--line);font-weight:600}
/* product */
.product{display:grid;grid-template-columns:1.05fr 1fr;gap:56px;align-items:start}
.product-media img{width:100%;box-shadow:var(--shadow)}
.product-info h3{font-size:clamp(2rem,3.4vw,2.8rem);margin:.2em 0 .2em}
.crumbs{font-size:.85rem;text-transform:uppercase;letter-spacing:.12em;color:var(--muted)}
.price-lg{font:600 1.6rem var(--serif);color:var(--clay)}
.perks{list-style:none;padding:0;margin:26px 0;border-top:1px solid var(--line)}
.perks li{padding:12px 0;border-bottom:1px solid var(--line);color:var(--muted)}
.perks li:before{content:"\\2713";color:var(--green-2);font-weight:700;margin-right:10px}
/* faq, quotes, gallery, contact */
.faq{background:var(--paper);border:1px solid var(--line);border-radius:var(--r);padding:22px 26px;margin-bottom:16px}
.faq b{display:block;font:600 1.15rem var(--serif);color:var(--green);margin-bottom:6px}
.quotes{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:22px}
blockquote{margin:0;background:var(--paper);border:1px solid var(--line);border-radius:var(--r);padding:28px;font-family:var(--serif);font-size:1.05rem;position:relative}
blockquote:before{content:"\\201C";position:absolute;top:-6px;left:20px;font-size:4rem;color:var(--clay);line-height:1}
.gallery{columns:4 240px;column-gap:16px}
.gallery img{width:100%;margin-bottom:16px;break-inside:avoid;transition:opacity .2s}
.gallery img:hover{opacity:.85}
.contact-grid{display:grid;grid-template-columns:1fr 1.2fr;gap:28px;margin:28px 0}
.panel{background:var(--paper);border:1px solid var(--line);border-radius:var(--r);padding:28px}
input,textarea{width:100%;font:inherit;padding:13px 16px;border:1px solid var(--line);border-radius:12px;background:#fff;margin-bottom:6px}
input:focus,textarea:focus{outline:2px solid var(--green-2);border-color:transparent}
textarea{min-height:140px}
.panel input[type=submit]{width:auto}
ul.plain{padding-left:20px}
/* newsletter + footer */
.newsletter{background:var(--sand);padding:56px 24px}
.nl-inner{max-width:1200px;margin:0 auto;display:flex;gap:32px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.nl-inner p{margin:0;color:var(--muted)}
.nl-inner form{display:flex;gap:10px;flex:1;max-width:480px}
.nl-inner input{margin:0;border-radius:999px}
.col-title{display:block;font:600 .78rem var(--sans);letter-spacing:.16em;text-transform:uppercase;color:#a8bba9;margin-bottom:14px}
.col-title.light{font:600 1.7rem var(--serif);letter-spacing:0;text-transform:none;color:var(--green);margin-bottom:4px}
#footer{background:#21382a;color:#b9c7b9;padding:64px 24px 28px;font-size:.92rem}
#footer .cols{max-width:1200px;margin:0 auto 40px;display:grid;grid-template-columns:1.6fr 1fr 1fr 1fr;gap:40px}
#footer .cols a{display:block;color:#e6ede4;padding:3px 0;text-transform:capitalize}
#footer .cols a:hover{color:#f0b48f}
#footer .brand{font:600 1.8rem var(--serif);color:#fff;display:block;margin-bottom:10px}
#footer center{border-top:1px solid rgba(255,255,255,.1);padding-top:24px;max-width:1200px;margin:0 auto}
#footer font{color:#8fa391!important;font-size:.82rem}
/* responsive */
@media (max-width:900px){
 .usp,.cats{grid-template-columns:repeat(2,1fr)}
 .split,.product,.contact-grid{grid-template-columns:1fr}
 #footer .cols{grid-template-columns:1fr 1fr}
 .hero-text{position:static;max-width:none;border-radius:0}
 #header{justify-content:center}
}
"""


def build_assets(posts):
    rules = []
    for k in range(1800):
        rules.append(f".unused-class-{k} {{ margin: {k % 20}px; padding: {k % 13}px; color: #{k * 2654435761 % 0xFFFFFF:06x}; "
                     f"background: url('../images/bg/pattern-{k % 40}.png'); }}")
    write("css/style.css", "@import url('old-theme-2017.css');\n@import url('http://fonts.example-cdn.com/legacy.css');\n"
          + DESIGN_CSS + "\n/* legacy rules - unused */\n" + "\n".join(rules))
    write("css/old-theme-2017.css", "\n".join(f".legacy-{k}{{float:left;width:{k % 100}%}}" for k in range(2500)))
    fns = "\n".join(f"function unusedHelper{k}(a, b) {{\n  var result = [];\n  for (var i = 0; i < a; i++) {{ result.push(i * b + {k}); }}\n"
                    f"  console.log('helper {k}', result.length);\n  return result;\n}}" for k in range(1500))
    write("js/app.js", "// Unminified bundle, loaded synchronously in <head>\n"
          "document.write('<script src=\"http://cdn.example-old.com/jquery-1.4.2.js\"><\\/script>');\n" + fns)
    write("js/tracking-old.js", "// Legacy tracker - blocks rendering\nvar start=Date.now();while(Date.now()-start<300){} // busy wait 300ms\n")

    write("robots.txt", "User-agent: *\nDisallow: /blog/\nDisallow: /css/\nDisallow: /js/\nDisallow: /images/\n"
          "Allow: /index.html\n\nSitemap: http://www.freshnestdecor-demo.com/sitemap_index.xml\n")
    plant("robots.txt", "Blocks /blog/ (all articles)", "Blocks CSS/JS/images (rendering)", "Sitemap URL wrong (http + non-existent file)")

    urls = ["index.html", "old-home.html", "services.html", "products/item_099.html", "blog/old-post-deleted.html",
            posts[5][4], posts[26][4], "category/Living-Room.html", "untitled-1.html", "New Page.html"]
    entries = "\n".join(f"  <url><loc>http://freshnestdecor-demo.com/{u}</loc><lastmod>2018-01-01</lastmod>"
                        f"<priority>1.0</priority><changefreq>always</changefreq></url>" for u in urls)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{entries}\n</urlset>\n')
    plant("sitemap.xml", "http + non-www URLs (mismatch with canonical domain)", "Includes redirects, noindex, 404 and junk pages",
          "Unencoded space in URL", "Missing ~60 real pages", "All priority 1.0 / changefreq always / stale lastmod")


# ----------------------------------------------------------------------------------------
# AUDIT (answer key)
# ----------------------------------------------------------------------------------------
class Grab(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = None
        self._in = None
        self.meta = {}
        self.h = []
        self.imgs = []
        self.links = []
        self.text = []
        self.lang = None
        self.canon = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html": self.lang = a.get("lang")
        if tag == "title": self._in = "title"; self.title = ""
        if tag in ("script", "style"): self._in = "skip"
        if tag == "meta" and a.get("name"): self.meta[a["name"].lower()] = a.get("content", "")
        if tag == "meta" and a.get("http-equiv", "").lower() == "content-type": self.meta["charset"] = "y"
        if tag == "link" and a.get("rel") == "canonical": self.canon += 1
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"): self.h.append(tag)
        if tag == "img": self.imgs.append((a.get("src", ""), a.get("alt")))
        if tag == "a" and a.get("href"): self.links.append(a["href"])

    def handle_endtag(self, tag):
        if tag in ("title", "script", "style"): self._in = None

    def handle_data(self, data):
        if self._in == "title": self.title += data
        elif self._in is None: self.text.append(data)


def resolve(page, href):
    if href.startswith(("http:", "https:", "mailto:", "javascript:", "#", "tel:")):
        return None
    target = unquote(href.split("#")[0].split("?")[0])
    if not target:
        return None
    full = os.path.normpath(os.path.join(OUT, os.path.dirname(page), target))
    if os.path.isdir(full):
        full = os.path.join(full, "index.html")
    return full


def exists_exact(full):
    """case-sensitive existence check (Windows FS is case-insensitive, real web servers are not)."""
    if not os.path.exists(full):
        return False
    d, name = os.path.split(full)
    return name in os.listdir(d)


def audit():
    report = {}
    titles, descs, inbound = {}, {}, {p: 0 for p in PAGES}
    for page, html in PAGES.items():
        g = Grab()
        g.feed(html)
        iss = []
        words = len(" ".join(g.text).split())
        if g.title is None: iss.append("missing title")
        elif not g.title.strip(): iss.append("empty title")
        else:
            titles.setdefault(g.title.strip(), []).append(page)
            if len(g.title) > 60: iss.append(f"title too long ({len(g.title)} chars)")
            if len(g.title) < 15: iss.append(f"title too short ({len(g.title)} chars)")
        d = g.meta.get("description")
        if not d: iss.append("missing/empty meta description")
        else:
            descs.setdefault(d, []).append(page)
            if len(d) > 160: iss.append(f"meta description too long ({len(d)})")
            if len(d) < 50: iss.append(f"meta description too short ({len(d)})")
        h1 = g.h.count("h1")
        if h1 == 0: iss.append("no h1")
        if h1 > 1: iss.append(f"{h1} h1 tags")
        if not g.lang: iss.append("missing html lang")
        if "viewport" not in g.meta: iss.append("missing viewport")
        if "charset" not in g.meta: iss.append("missing charset")
        if not html.startswith("<!DOCTYPE"): iss.append("missing doctype")
        if g.canon == 0: iss.append("missing canonical")
        if g.canon > 1: iss.append("multiple canonicals")
        if "noindex" in g.meta.get("robots", ""): iss.append("noindex")
        if "keywords" in g.meta: iss.append("meta keywords stuffed")
        if words < 300: iss.append(f"thin content ({words} words)")
        no_alt = sum(1 for s, a in g.imgs if not a or a.lower() in ("image", "img", "product"))
        if no_alt: iss.append(f"{no_alt} image(s) missing/useless alt")
        for s, _ in g.imgs:
            if s.startswith("http:"): iss.append(f"mixed-content image {s}"); continue
            full = resolve(page, s)
            if full and not exists_exact(full): iss.append(f"broken image {s}")
            elif full and os.path.getsize(full) > 300_000: iss.append(f"heavy image {s} ({os.path.getsize(full) // 1024} KB)")
        for href in g.links:
            if href.startswith("javascript:"): iss.append("javascript: link"); continue
            if href.startswith("http:"): iss.append(f"insecure/external http link {href}"); continue
            if " " in href: iss.append(f"unencoded space in link '{href}'")
            full = resolve(page, href)
            if full is None: continue
            relp = os.path.relpath(full, OUT).replace("\\", "/")
            if not exists_exact(full): iss.append(f"broken link {href}")
            elif relp in inbound and relp != page: inbound[relp] += 1
        report[page] = iss
    for pg, n in inbound.items():
        if n == 0 and pg != "index.html": report[pg].append("orphan (no inbound internal links)")
    for t, pgs in titles.items():
        if len(pgs) > 1:
            for pg in pgs: report[pg].append(f"duplicate title '{t}' ({len(pgs)} pages)")
    for d, pgs in descs.items():
        if len(pgs) > 1:
            for pg in pgs: report[pg].append(f"duplicate meta description ({len(pgs)} pages)")
    return report


def main():
    os.makedirs(OUT, exist_ok=True)
    for name in os.listdir(OUT):  # empty site/ (keep the folder itself; it may be open in a shell/server)
        full = os.path.join(OUT, name)
        shutil.rmtree(full, ignore_errors=True) if os.path.isdir(full) else os.remove(full)
    build_images()
    posts = build_pages()
    for path, html in PAGES.items():
        write(path, html)
    build_assets(posts)
    print("Auditing...")
    report = audit()
    total_imgs = sum(len(fs) for _, _, fs in os.walk(os.path.join(OUT, "images")))
    size_mb = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(OUT) for f in fs) / 1e6
    n_issues = sum(len(v) for v in report.values()) + sum(len(PLANTED.get(k, [])) for k in ("robots.txt", "sitemap.xml"))

    md = [f"# SEO Issues Answer Key - {BRAND} (demo)\n",
          f"- Pages: **{len(PAGES)}** HTML pages  \n- Images: **{total_imgs}** files  \n- Site size: **{size_mb:.1f} MB**  \n"
          f"- Automatically detected issues: **{n_issues}**\n",
          "Keep this file OUT of the `site/` folder you point your tool at. "
          "Each page lists *planted* issues (intent) and *audit* findings (mechanically detected).\n",
          "## Site-wide issues\n",
          "- No `404.html` custom error page, no favicon, no HTTPS-consistent internal URLs",
          "- Render-blocking CSS (`style.css` @imports another stylesheet + external http font) and sync JS in `<head>`",
          "- `js/tracking-old.js` busy-waits 300 ms; `js/app.js` is a large unminified bundle using `document.write`",
          "- ~4,300 unused CSS rules; hidden keyword-stuffed text in footer on every page",
          "- Footer anchors 'click here', 'here', 'link', keyword-stuffed links; dead social links over http",
          "- Nav: 'Services' is nofollow, 'Gallery' is a javascript: link, 'Offers' is a 404, 'Contact' URL contains a space",
          "- Oversized logo (1400x500 PNG) displayed at 160px without alt on every page",
          "- No structured data (Organization / WebSite / BreadcrumbList) anywhere; no breadcrumbs\n"]
    for f in ("robots.txt", "sitemap.xml"):
        md.append(f"### {f}\n" + "\n".join(f"- {m}" for m in PLANTED[f]) + "\n")
    md.append("## Per-page issues\n")
    for page in sorted(PAGES):
        md.append(f"### `{page}`\n")
        if PLANTED.get(page):
            md.append("**Planted:** " + "; ".join(PLANTED[page]) + "\n")
        md.append("**Audit:**\n" + "\n".join(f"- {x}" for x in report[page]) + "\n")
    with open(os.path.join(PROJECT, "SEO_ISSUES.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    with open(os.path.join(PROJECT, "seo_issues.json"), "w", encoding="utf-8") as f:
        json.dump({"planted": PLANTED, "audit": report}, f, indent=2)
    print(f"Done: {len(PAGES)} pages, {total_imgs} images, {size_mb:.1f} MB, {n_issues} issues -> {OUT}")


if __name__ == "__main__":
    main()
