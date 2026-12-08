"""Builds index.html for GitHub Pages from site/index.src.html.  python3 site/build.py

Every link to runblob.io carries UTM tags and the campaign link code (rb_cl), so site analytics
attributes visits from this page: utm_source=github, utm_medium=pages, utm_campaign=nano-banana-3.
"""
import html
import json
import re
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parent.parent
TAGS = dict(utm_source="github", utm_medium="pages", utm_campaign="nano-banana-3", utm_term="nano-banana-3", rb_cl="gh-nano-banana-3")


def tagged(path: str, content: str) -> str:
    q = dict(TAGS)
    q["utm_content"] = content
    order = ["utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term", "rb_cl"]
    return f"https://runblob.io{path}?" + urlencode([(k, q[k]) for k in order])


FAQ = [
    ("What is Nano Banana 3?",
     "Nano Banana 3 (gemini-nano-banana-3) is Google's image generation and editing model released on December 8, 2026. "
     "It adds transparent PNG, layer decomposition, layered SVG, object segmentation, hard-mask editing and upscaling up to 8K."),
    ("When was Nano Banana 3 released?",
     "On December 8, 2026, as a generally available model in the Gemini API and the Gemini app."),
    ("Is Nano Banana 3 free?",
     "In the Gemini app it is available to users 18+ with limits that depend on the Google plan. "
     "In the Gemini API there is no free tier: the model is paid only."),
    ("How much does the Nano Banana 3 API cost?",
     "At Google: $0.0336 per 1K image, $0.0504 per 2K, $0.113 per 4K and $0.3402 per 8K; the Batch API is 50% off. "
     "Runblob will offer Nano Banana 3 below Google's price."),
    ("What is the Nano Banana 3 model id?", "gemini-nano-banana-3."),
    ("Is Nano Banana 3 better than Nano Banana Pro?",
     "In our same-prompt test it was better at typography, infographics and photorealism, and it adds features Pro does not have: "
     "transparency, layers, SVG, masks and 8K. Nano Banana Pro remains a strong, cheaper choice for most images."),
    ("What is the maximum resolution of Nano Banana 3?",
     "8K. Google describes native 1K and 2K output with upscaling to 4K and 8K; the model can also upscale existing images."),
    ("Can Nano Banana 3 make transparent PNGs and SVG?",
     "Yes. It generates transparent RGBA PNGs natively and can return a layered, editable SVG with live text plus a PNG preview."),
    ("Can I use the Nano Banana 3 API without a Google Cloud account or from Russia?",
     "Yes, through Runblob: one API key, pay as you go, Russian bank cards, SBP and crypto accepted. "
     "Nano Banana 3 is coming next; Nano Banana Pro and Nano Banana 2 work today."),
]

SCENES = [
    ("poster", "Typography poster", "3:4",
     'Minimalist Swiss-style concert poster. Large bold headline text "NANO BANANA" at the top, subtitle "LIVE IN TOKYO · 12.08.2026" below it, '
     "a single giant yellow banana built from simple geometric shapes in the center, off-white paper background, red and black accents, subtle print grain texture.",
     "Nano Banana 3 sets the cleanest type and a real Swiss grid (one small label repeats); its banana is flat rather than geometric. "
     "Pro and 2 follow the geometric brief more literally and also keep the text clean."),
    ("info", "Infographic", "16:9",
     "Clean flat infographic titled 'How a banana ripens' with 5 numbered stages from green to brown, each stage labeled with a short caption "
     "and the number of days, white background, modern sans-serif typography.",
     "Nano Banana 3 is publish-ready: title, subtitle, five stages, day ranges, captions and a starchy → sweeter axis, no typos. "
     "Pro and 2 also get every stage and day range right."),
    ("city", "Detail & realism", "16:9",
     "Wide aerial photograph of a dense coastal city at golden hour: hundreds of small boats in the harbor, a red lighthouse, narrow streets with tiny people, "
     "terracotta roofs, sharp detail everywhere, realistic DSLR photo.",
     "Nano Banana 3 is the most photographic: haze on the coastline, café umbrellas and tiny people that hold up when you zoom in. Pro and 2 are close behind."),
    ("stickers", "Sticker sheet", "1:1",
     "A sheet of six die-cut vinyl stickers on a plain white background: a banana astronaut, a banana skateboarding, a banana DJ with headphones, a banana wizard, "
     "a banana surfing a wave, a banana holding a coffee cup. Bold clean outlines, white sticker border around each, glossy finish, cute modern cartoon style.",
     "All three draw the six characters correctly; Nano Banana 3 keeps one character design across the sheet and adds small details unasked."),
    ("mug", "Brand colour (HEX)", "4:5",
     "Studio product photo of a glossy ceramic coffee mug in vivid orange-red color (hex FF5A1F), standing on a light grey seamless background next to a ripe yellow banana. "
     "Soft daylight from the left, gentle shadow, minimal premium catalog style, sharp focus.",
     "All three land in the same orange-red range; in a text prompt a HEX code is a hint for every model. "
     "Exact colour is what Nano Banana 3's HEX recolouring and mask editing are for."),
]


def compare() -> str:
    out = []
    for key, title, ar, prompt, verdict in SCENES:
        figs = [
            ("nb3", f"assets/nano-banana-3-{key}.jpg", "Nano Banana 3", "Gemini app"),
            ("", f"assets/nano-banana-{key}-pro.jpg", "Nano Banana Pro", "from $0.015"),
            ("", f"assets/nano-banana-{key}-v2.jpg", "Nano Banana 2", "from $0.011"),
        ]
        cells = "".join(
            f'<figure class="{cls}"><img src="{src}" alt="{name} — {html.escape(title.lower())} example" loading="lazy">'
            f"<figcaption>{name}<span>{note}</span></figcaption></figure>"
            for cls, src, name, note in figs
        )
        out.append(
            f'<h3>{html.escape(title)}</h3><div class="prompt"><span class="mono">Prompt · {ar}</span>{html.escape(prompt)}</div>'
            f'<div class="cmp">{cells}</div><p class="verdict">{html.escape(verdict)}</p>'
        )
    return "\n".join(out)


def faq_html() -> str:
    return "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in FAQ)


def jsonld() -> str:
    data = [
        {
            "@context": "https://schema.org", "@type": "TechArticle",
            "headline": "Nano Banana 3 — features, API price, examples and prompts",
            "about": "Nano Banana 3 (gemini-nano-banana-3)", "datePublished": "2026-12-08", "dateModified": "2026-12-08",
            "image": "https://runblob.github.io/nano-banana-3/assets/nano-banana-3-info.jpg",
            "author": {"@type": "Organization", "name": "Runblob", "url": "https://runblob.io"},
            "publisher": {"@type": "Organization", "name": "Runblob", "url": "https://runblob.io"},
            "mainEntityOfPage": "https://runblob.github.io/nano-banana-3/",
        },
        {
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ],
        },
    ]
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


def build() -> None:
    src = (ROOT / "site" / "index.src.html").read_text()
    src = src.replace("{{COMPARE}}", compare()).replace("{{FAQ}}", faq_html()).replace("{{JSONLD}}", jsonld())
    src = re.sub(r"\{\{L:([a-z0-9-]+)\}\}", lambda m: html.escape(tagged("/", m.group(1))), src)
    src = re.sub(r"\{\{P:([a-z0-9-]+)(?::(ru|en))?\}\}",
                 lambda m: html.escape(tagged(f"/{m.group(2) or 'en'}/models/nano-banana-3", m.group(1))), src)
    left = re.findall(r"\{\{[^}]*\}\}", src)
    if left:
        raise SystemExit(f"unfilled placeholders: {left}")
    (ROOT / "index.html").write_text(src)
    (ROOT / ".nojekyll").write_text("")
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://runblob.github.io/nano-banana-3/sitemap.xml\n")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        "  <url><loc>https://runblob.github.io/nano-banana-3/</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>\n")
    print("index.html", len(src), "bytes")


if __name__ == "__main__":
    build()
