"""Builds the GitHub Pages site (https://runblob.github.io/nano-banana-3/) from site/.  python3 site/build.py

site/site.css            shared styles (written to assets/site.css)
site/nav.html, footer.html  shared layout
site/pages/<name>.html   page bodies; PAGES below holds each page's path, language and meta
site/content.py          comparison scenes, gallery prompts and FAQ texts

Every link to runblob.io carries UTM tags and the campaign link code (rb_cl), so site analytics attributes
visits from these pages: utm_source=github, utm_medium=pages, utm_campaign=nano-banana-3, utm_content=<page>-<place>.
"""
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlencode

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent
sys.path.insert(0, str(SITE))
import content  # noqa: E402

BASE = "/nano-banana-3/"
ORIGIN = "https://runblob.github.io"
INDEXNOW_KEY = "9c1f4e7a2b6d4f0e8a3c5b7d9e1f2a4c"
PUBLISHED = "2026-12-08"
TODAY = "2026-12-09"
NUMBERS = {9: "Nine", 10: "Ten", 11: "Eleven", 12: "Twelve"}

PAGES = {
    "index": dict(path="", lang="en", alt="ru/", crumb="Nano Banana 3",
                  title="Nano Banana 3 — features, API price, examples and prompts",
                  description="Nano Banana 3 (gemini-nano-banana-3) by Google: what's new, where to use it, API price per image, real examples next to Nano Banana Pro and 2, prompts and FAQ. Live on Runblob API from $0.0070 per image.",
                  image="assets/nano-banana-3-info.jpg", faq=content.FAQ_INDEX),
    "vs-pro": dict(path="vs-pro/", lang="en", alt="ru/", crumb="Nano Banana 3 vs Nano Banana Pro",
                   title="Nano Banana 3 vs Nano Banana Pro (and Nano Banana 2) — same prompts, side by side",
                   description="Nano Banana 3 vs Nano Banana Pro vs Nano Banana 2 on identical prompts: text, infographics, photos, stickers, brand color. Features, price per image and which one to use.",
                   image="assets/nano-banana-3-poster.jpg", faq=content.FAQ_VS),
    "price": dict(path="price/", lang="en", alt="ru/", crumb="Nano Banana 3 price",
                  title="Nano Banana 3 price — API cost per image at 1K, 2K, 4K and 8K",
                  description="How much Nano Banana 3 costs: Gemini API price per image at 1K/2K/4K/8K, Batch API, token pricing, search grounding, cost per 1,000 images, and Nano Banana 3 on Runblob from $0.0070 per image.",
                  image="assets/nano-banana-3-info.jpg", faq=content.FAQ_PRICE),
    "free": dict(path="free/", lang="en", alt="ru/", crumb="Is Nano Banana 3 free?",
                 title="Is Nano Banana 3 free? Where to use it for free and what the API costs",
                 description="Can you use Nano Banana 3 for free? Gemini app access and limits, why the Gemini API has no free tier, and the cheapest way to generate with Nano Banana models.",
                 image="assets/nano-banana-3-stickers.jpg", faq=content.FAQ_FREE),
    "prompts": dict(path="prompts/", lang="en", alt="ru/", crumb="Nano Banana 3 prompts",
                    title="Nano Banana 3 prompts — tested prompt gallery with results",
                    description="Tested Nano Banana prompts with real results: comics, menus, maps, infographics, app UI, product shots, funny photos. Copy a prompt and run it on Nano Banana 3, Pro or 2.",
                    image="assets/gallery/comic-pro.jpg", faq=[]),
    "ru": dict(path="ru/", lang="ru", alt="", crumb="Nano Banana 3 на русском",
               title="Nano Banana 3 — что умеет, цена, как пользоваться в России",
               description="Nano Banana 3 от Google: прозрачный PNG, слои, SVG, правка по маске, до 8K. Цена API, бесплатно ли, сравнение с Nano Banana Pro и 2, промпты и в Runblob — от $0,0070 за картинку, из России без зарубежной карты.",
               image="assets/nano-banana-3-info.jpg", faq=content.FAQ_RU),
}

T = {
    "en": {"get-key": "Get an API key", "lang-label": "RU",
           "disclaimer": "Nano Banana, Gemini and SynthID are trademarks of Google LLC. This site is independent and is not affiliated with or endorsed by Google."},
    "ru": {"get-key": "Получить API-ключ", "lang-label": "EN",
           "disclaimer": "Nano Banana, Gemini и SynthID — товарные знаки Google LLC. Сайт независимый и не связан с Google."},
}


def tagged(path: str, place: str) -> str:
    q = [("utm_source", "github"), ("utm_medium", "pages"), ("utm_campaign", "nano-banana-3"),
         ("utm_content", place), ("utm_term", "nano-banana-3"), ("rb_cl", "gh-nano-banana-3")]
    return f"https://runblob.io{path}?" + urlencode(q)


def url(page: dict) -> str:
    return ORIGIN + BASE + page["path"]


def jsonld(name: str, page: dict) -> str:
    data = [
        {"@context": "https://schema.org", "@type": "TechArticle", "headline": page["title"], "description": page["description"],
         "inLanguage": page["lang"], "about": "Nano Banana 3 (gemini-nano-banana-3)", "datePublished": PUBLISHED, "dateModified": TODAY,
         "image": ORIGIN + BASE + page["image"], "mainEntityOfPage": url(page),
         "author": {"@type": "Organization", "name": "Runblob", "url": "https://runblob.io"},
         "publisher": {"@type": "Organization", "name": "Runblob", "url": "https://runblob.io"}},
    ]
    if name != "index":
        data.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Nano Banana 3", "item": url(PAGES["index"])},
            {"@type": "ListItem", "position": 2, "name": page["crumb"], "item": url(page)}]})
    if page["faq"]:
        data.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in page["faq"]]})
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


def head(name: str, page: dict) -> str:
    alt_links = []
    if page["lang"] == "en":
        alt_links += [f'<link rel="alternate" hreflang="en" href="{url(page)}">', f'<link rel="alternate" hreflang="ru" href="{url(PAGES["ru"])}">',
                      f'<link rel="alternate" hreflang="x-default" href="{url(page)}">']
    else:
        alt_links += [f'<link rel="alternate" hreflang="ru" href="{url(page)}">', f'<link rel="alternate" hreflang="en" href="{url(PAGES["index"])}">',
                      f'<link rel="alternate" hreflang="x-default" href="{url(PAGES["index"])}">']
    e = html.escape
    return f"""<!doctype html>
<html lang="{page['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(page['title'])} | Runblob</title>
<meta name="description" content="{e(page['description'])}">
<link rel="canonical" href="{url(page)}">
{chr(10).join(alt_links)}
<meta name="theme-color" content="#0a0a0d">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Nano Banana 3 guide by Runblob">
<meta property="og:title" content="{e(page['title'])}">
<meta property="og:description" content="{e(page['description'])}">
<meta property="og:url" content="{url(page)}">
<meta property="og:image" content="{ORIGIN + BASE + page['image']}">
<meta property="og:locale" content="{'ru_RU' if page['lang'] == 'ru' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🍌</text></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500&family=Unbounded:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{BASE}assets/site.css">
<script type="application/ld+json">{jsonld(name, page)}</script>
</head>
<body>
"""


def faq_html(items) -> str:
    return "".join(f"<details><summary>{html.escape(q)}</summary><p>{a}</p></details>" for q, a in items)


def fill(text: str, name: str, page: dict) -> str:
    lang = page["lang"]
    text = (text.replace("{{COMPARE}}", content.compare_html(BASE, lang))
                .replace("{{GALLERY}}", content.gallery_html(BASE))
                .replace("{{GALLERY_COUNT}}", NUMBERS.get(len(content.gallery_ready()), str(len(content.gallery_ready()))))
                .replace("{{FAQ}}", faq_html(page["faq"]))
                .replace("{{BARS}}", content.bars_html())
                .replace("{{BASE}}", BASE)
                .replace("{{ALTLANG_PATH}}", PAGES["ru"]["path"] if lang == "en" else "")
                .replace("{{ALTLANG}}", "ru" if lang == "en" else "en")
                .replace("{{ALTLANG_LABEL}}", T[lang]["lang-label"]))
    text = re.sub(r"\{\{T:([a-z-]+)\}\}", lambda m: T[lang][m.group(1)], text)
    text = re.sub(r"\{\{SRC:([a-z,]+)\}\}", lambda m: content.src(*m.group(1).split(",")), text)
    if lang == "ru":
        text = text.replace('<span class="src">Sources: ', '<span class="src">Источники: ')
    prefix = "home" if name == "index" else name
    text = re.sub(r"\{\{L:([a-z0-9-]+)\}\}", lambda m: html.escape(tagged("/", f"{prefix}-{m.group(1)}")), text)
    text = re.sub(r"\{\{P:([a-z0-9-]+)(?::(ru|en))?\}\}",
                  lambda m: html.escape(tagged(f"/{m.group(2) or lang}/models/nano-banana-3", f"{prefix}-{m.group(1)}")), text)
    left = re.findall(r"\{\{[^}]*\}\}", text)
    if left:
        raise SystemExit(f"{name}: unfilled placeholders {left}")
    return text


def build() -> None:
    nav = (SITE / "nav.html").read_text()
    footer = (SITE / "footer.html").read_text()
    (ROOT / "assets").mkdir(exist_ok=True)
    (ROOT / "assets" / "site.css").write_text((SITE / "site.css").read_text())
    for name, page in PAGES.items():
        body = (SITE / "pages" / f"{name}.html").read_text()
        doc = head(name, page) + fill(nav + "\n" + body + "\n" + footer, name, page) + "</body>\n</html>\n"
        out = ROOT / page["path"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(doc)
        print(f"{BASE}{page['path']:10s} {len(doc):6d} bytes")
    (ROOT / ".nojekyll").write_text("")
    (ROOT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY)
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {ORIGIN}{BASE}sitemap.xml\n")
    urls = "".join(f"  <url><loc>{url(p)}</loc><lastmod>{TODAY}</lastmod></url>\n" for p in PAGES.values())
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')


if __name__ == "__main__":
    build()
