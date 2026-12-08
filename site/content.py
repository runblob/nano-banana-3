"""Content shared by the pages: same-prompt comparison scenes, the prompt gallery and FAQ texts.

Facts about Nano Banana 3 come from Google's pages (model card, Gemini API docs, pricing, blogs) and named
third-party tests; SOURCES holds the links shown on the pages.
"""
import html

SOURCES = {
    "card": ("Google DeepMind model card", "https://deepmind.google/models/model-cards/nano-banana-3/"),
    "deepmind": ("Google DeepMind: Nano Banana 3", "https://deepmind.google/models/nano-banana/nano-banana-3/"),
    "api": ("Gemini API model page", "https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-3"),
    "pricing": ("Gemini API pricing", "https://ai.google.dev/gemini-api/docs/pricing"),
    "cloud": ("Google Cloud announcement", "https://cloud.google.com/blog/products/ai-machine-learning/announcing-nano-banana-3"),
    "devguide": ("Google Cloud developer guide", "https://cloud.google.com/blog/topics/developers-practitioners/devs-guide-to-nano-banana-3"),
    "prompting": ("Google's prompting guide for Nano Banana", "https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana"),
    "app": ("Nano Banana 3 in the Gemini app", "https://blog.google/innovation-and-ai/products/gemini-app/nano-banana-3-gemini-app/"),
    "limits": ("Gemini app limits", "https://support.google.com/gemini/answer/16275805"),
    "devto": ("DEV.to test, 175 API calls", "https://dev.to/gde/nano-banana-3-what-changed-whats-new-1le8"),
    "sulat": ("Sulat: six Nano Banana models tested", "https://news.sulat.com/2026/12/09/nano-banana-3/"),
    "aistudio": ("AI Studio test vs Nano Banana 2.1", "https://pasqualepillitteri.it/en/news/40908/nano-banana-3-vs-2-1-ai-studio-test"),
}


def src(*keys: str) -> str:
    return '<span class="src">Sources: ' + " · ".join(
        f'<a href="{SOURCES[k][1]}" rel="nofollow noopener">{html.escape(SOURCES[k][0])}</a>' for k in keys) + "</span>"


# ---------------------------------------------------------------- same-prompt comparison (NB3 / Pro / 2)

SCENES = [
    dict(key="poster", title="Typography poster", title_ru="Постер с текстом", ar="3:4",
         prompt='Minimalist Swiss-style concert poster. Large bold headline text "NANO BANANA" at the top, subtitle "LIVE IN TOKYO · 12.08.2026" below it, '
                "a single giant yellow banana built from simple geometric shapes in the center, off-white paper background, red and black accents, subtle print grain texture.",
         verdict="Nano Banana 3 sets the cleanest type and a real Swiss grid, but repeats one small label and draws a flat banana instead of a geometric one. "
                 "Pro and 2 follow the brief more literally and also keep the text clean — consistent with independent tests where Pro scored 10/10 on exact posters and Nano Banana 3 8/10.",
         verdict_ru="У Nano Banana 3 самая чистая типографика и настоящая швейцарская сетка, но одна мелкая подпись повторилась, а банан плоский, а не из фигур. "
                    "Pro и 2 точнее следуют заданию и тоже пишут текст без ошибок."),
    dict(key="info", title="Infographic", title_ru="Инфографика", ar="16:9",
         prompt="Clean flat infographic titled 'How a banana ripens' with 5 numbered stages from green to brown, each stage labeled with a short caption "
                "and the number of days, white background, modern sans-serif typography.",
         verdict="Nano Banana 3 is publish-ready: title, subtitle, five stages, day ranges, captions and a starchy → sweeter axis, no typos. Pro and 2 also get every stage right.",
         verdict_ru="Nano Banana 3 выдаёт готовую к публикации инфографику: заголовок, подзаголовок, пять стадий, дни, подписи — без опечаток. Pro и 2 тоже справились."),
    dict(key="city", title="Detail & realism", title_ru="Детали и реализм", ar="16:9",
         prompt="Wide aerial photograph of a dense coastal city at golden hour: hundreds of small boats in the harbor, a red lighthouse, narrow streets with tiny people, "
                "terracotta roofs, sharp detail everywhere, realistic DSLR photo.",
         verdict="Nano Banana 3 is the most photographic: haze on the coastline, café umbrellas and tiny people that hold up when you zoom in. Pro and 2 are close behind.",
         verdict_ru="Nano Banana 3 — самая «фотографичная»: дымка у побережья, зонтики кафе и крошечные люди держатся при увеличении. Pro и 2 совсем рядом."),
    dict(key="stickers", title="Sticker sheet", title_ru="Стикеры", ar="1:1",
         prompt="A sheet of six die-cut vinyl stickers on a plain white background: a banana astronaut, a banana skateboarding, a banana DJ with headphones, a banana wizard, "
                "a banana surfing a wave, a banana holding a coffee cup. Bold clean outlines, white sticker border around each, glossy finish, cute modern cartoon style.",
         verdict="All three draw the six characters correctly; Nano Banana 3 keeps one character design across the sheet and adds small details unasked.",
         verdict_ru="Все три нарисовали шесть персонажей; у Nano Banana 3 единый стиль героя и мелкие детали, о которых не просили."),
    dict(key="mug", title="Brand colour (HEX)", title_ru="Точный цвет (HEX)", ar="4:5",
         prompt="Studio product photo of a glossy ceramic coffee mug in vivid orange-red color (hex FF5A1F), standing on a light grey seamless background next to a ripe yellow banana. "
                "Soft daylight from the left, gentle shadow, minimal premium catalog style, sharp focus.",
         verdict="All three land in the same orange-red range — measured on the mug pixels, Nano Banana 3 and Pro are equally close to #FF5A1F. "
                 "In a text prompt a HEX code is a hint for every model; exact colour is what Nano Banana 3's recolour edits and masks are for.",
         verdict_ru="Все три попали в один оранжево-красный диапазон; по замеру пикселей Nano Banana 3 и Pro одинаково близки к #FF5A1F. Точный цвет — это режим правки по HEX и маске у Nano Banana 3."),
]


def compare_html(base: str, lang: str = "en", keys=None) -> str:
    ru = lang == "ru"
    out = []
    for s in SCENES:
        if keys and s["key"] not in keys:
            continue
        title = s["title_ru"] if ru else s["title"]
        figs = [("nb3", f"{base}assets/nano-banana-3-{s['key']}.jpg", "Nano Banana 3", "Gemini app"),
                ("", f"{base}assets/nano-banana-{s['key']}-pro.jpg", "Nano Banana Pro", "от $0.015" if ru else "from $0.015"),
                ("", f"{base}assets/nano-banana-{s['key']}-v2.jpg", "Nano Banana 2", "от $0.011" if ru else "from $0.011")]
        cells = "".join(f'<figure class="{c}"><img src="{u}" alt="{n} — {html.escape(s["title"].lower())} example" loading="lazy">'
                        f"<figcaption>{n}<span>{note}</span></figcaption></figure>" for c, u, n, note in figs)
        label = "Промпт" if ru else "Prompt"
        out.append(f'<h3>{html.escape(title)}</h3><div class="prompt"><span class="mono">{label} · {s["ar"]}</span>{html.escape(s["prompt"])}</div>'
                   f'<div class="cmp">{cells}</div><p class="verdict">{html.escape(s["verdict_ru"] if ru else s["verdict"])}</p>')
    return "\n".join(out)


# ---------------------------------------------------------------- prompt gallery (Pro and 2 tested; NB3 column added when generated)

GALLERY = [
    dict(key="comic", cat="Funny", skill="Speech bubbles", ar="1:1",
         prompt='Four-panel comic strip: a banana superhero tries to catch a falling ice cream cone, slips on his own peel, the ice cream lands perfectly on his head, in the last panel he smiles proudly. Speech bubbles: panel 1 "I GOT THIS!", panel 2 "OH NO...", panel 3 "SPLAT!", panel 4 "NAILED IT." Clean bold comic book style, bright colors.',
         note="Four panels, four correct bubbles — even the sound effects. Text inside comics used to be the first thing to break."),
    dict(key="penguins", cat="Funny", skill="Scene + chart text", ar="16:9",
         prompt='Corporate meeting of penguins in tiny business suits around a conference table, the presentation screen shows a bar chart titled "Q4 FISH TARGETS", one penguin has fallen asleep, documentary-style office photo.',
         note="A joke only works if every detail lands: the chart title, the suits and the one sleeping penguin."),
    dict(key="corgi", cat="Funny", skill="Photorealism + reflections", ar="1:1",
         prompt="A corgi astronaut taking a selfie on the Moon, Earth rising behind him, the lunar lander reflected in the helmet visor, ultra realistic photo.",
         note="Reflections in a curved visor are a classic test of how well a model understands 3D light."),
    dict(key="cat", cat="Funny", skill="Style + anachronism", ar="4:5",
         prompt="Renaissance oil painting of a very serious cat in a red velvet robe taking a selfie with a modern smartphone, ornate gold frame, museum lighting, fine cracked varnish texture.",
         note="Mixing an old painting style with a modern object without breaking either."),
    dict(key="cactus", cat="Funny", skill="Small objects + warmth", ar="4:5",
         prompt="Cozy photo of a grandmother knitting a tiny striped sweater for a cactus in a pot, the cactus is already wearing a small scarf, warm window light, film photo.",
         note="Tiny knitted textures and believable hands are where image models usually slip."),
    dict(key="transp", cat="Educational", skill="Transparent background", ar="1:1",
         prompt="Cute banana mascot wearing sunglasses and giving a thumbs up, sticker style with a thick white outline, isolated on a transparent background, no shadow.",
         note="Lesson: Pro painted a grey checkerboard into the pixels, Nano Banana 2 put the sticker on plain white — neither is real transparency. Nano Banana 3 is the first Nano Banana that returns a real alpha channel (RGBA PNG) — in the API set the background to transparent."),
    dict(key="menu", cat="Educational", skill="Prices and handwriting", ar="3:4",
         prompt='Chalkboard café menu handwritten in white chalk, titled "BANANA BAR", with 5 items and prices: "Banana Bread $4.50", "Banana Split $6.00", "Peanut Butter Toast $5.25", "Banana Smoothie $5.75", "Choco Banana $3.90". Small chalk doodles, realistic chalk texture, photo of the board hanging on a brick wall.',
         note="Five items, five prices, all correct, in chalk handwriting. Put every string you need in quotes."),
    dict(key="board", cat="Educational", skill="Diagram with labels", ar="16:9",
         prompt='Photo of an office whiteboard with a hand-drawn diagram explaining photosynthesis: a sun, a leaf, arrows labeled "CO2 in", "O2 out", "water from roots", "glucose", written in blue and red markers, slightly messy real handwriting.',
         note="Arrows point the right way and every label is where it belongs — a useful format for lessons and explainers."),
    dict(key="bees", cat="Educational", skill="Numbered steps", ar="16:9",
         prompt='Educational isometric cutaway of a beehive showing how honey is made, 5 numbered steps with short labels: "collect nectar", "pass to house bee", "store in cell", "fan with wings", "cap with wax". Warm colors, children\'s science book style.',
         note="Numbered steps in order with short labels: the structure a children's book or a slide needs."),
    dict(key="shoe", cat="Educational", skill="Exploded view + callouts", ar="16:9",
         prompt='Exploded-view technical illustration of a running shoe with every part separated and labeled with thin leader lines: "outsole", "midsole foam", "heel counter", "mesh upper", "laces", "insole". White background, clean product design style.',
         note="Six parts, six callouts. Product teams use this for pitch decks and spec sheets."),
    dict(key="map", cat="Educational", skill="Map with place names", ar="4:5",
         prompt='Illustrated tourist map of Tokyo in a cute flat style with labeled landmarks: "Shibuya Crossing", "Tokyo Tower", "Senso-ji", "Shinjuku", "Ueno Park", "Tokyo Bay". Small icons for each place and a legend in the corner.',
         note="Labels are spelled right; the geography is illustrative, not a real map — models still guess positions."),
    dict(key="ui", cat="Educational", skill="App UI mockup", ar="9:16",
         prompt='Clean mobile app screenshot of a weather app for Tokyo: large "18°C", "Partly cloudy", an hourly forecast row from 9:00 to 15:00 with icons, a 5-day forecast list Mon to Fri, modern iOS style, light theme.',
         note="Times, days and temperatures in a believable layout — good enough for a mockup or a pitch, not for production UI."),
]


def gallery_ready() -> list:
    """Gallery items whose Pro and 2 images are both in assets/gallery (a failed generation leaves its card out)."""
    from pathlib import Path
    root = Path(__file__).resolve().parent.parent / "assets" / "gallery"
    return [g for g in GALLERY if all((root / f"{g['key']}-{m}.jpg").exists() for m in ("pro", "v2"))]


def gallery_html(base: str) -> str:
    out = []
    for g in gallery_ready():
        figs = "".join(
            f'<figure><img src="{base}assets/gallery/{g["key"]}-{m}.jpg" alt="{name} result for the prompt: {html.escape(g["prompt"][:90])}" loading="lazy">'
            f"<figcaption>{name}<span>{price}</span></figcaption></figure>"
            for m, name, price in (("pro", "Nano Banana Pro", "from $0.015"), ("v2", "Nano Banana 2", "from $0.011")))
        out.append(
            f'<article class="gcard" id="{g["key"]}" data-cat="{g["cat"].lower()}">'
            f'<div class="ghead"><span class="mono">{g["cat"]} · {html.escape(g["skill"])} · {g["ar"]}</span>'
            f'<button class="copy" type="button" data-prompt="{html.escape(g["prompt"])}">Copy prompt</button></div>'
            f'<p class="gprompt">{html.escape(g["prompt"])}</p>'
            f'<div class="gimgs">{figs}</div><p class="gnote">{html.escape(g["note"])}</p></article>')
    return "\n".join(out)


# ---------------------------------------------------------------- FAQ

FAQ_INDEX = [
    ("What is Nano Banana 3?",
     "Nano Banana 3 (gemini-nano-banana-3) is Google's image generation and editing model released on December 8, 2026. Google's model card says it is adapted from Gemini 3.6 Flash. "
     "It adds transparent PNG, layer decomposition, layered SVG, object segmentation, hard-mask editing and upscaling up to 8K."),
    ("When was Nano Banana 3 released?", "On December 8, 2026, as a generally available model in the Gemini API, the Gemini app and Gemini for business."),
    ("Is Nano Banana 3 free?",
     "In the Gemini app it is offered with plan-dependent limits. In the Gemini API there is no free tier: the model is paid only. See <a href=\"/nano-banana-3/free/\">Is Nano Banana 3 free?</a>"),
    ("How much does the Nano Banana 3 API cost?",
     "At Google: $0.0336 per 1K image, $0.0504 per 2K, $0.113 per 4K and $0.3402 per 8K; the Batch API is 50% off. On Runblob Nano Banana 3 (model v3) costs from $0.0070 per image, depending on your plan. "
     "See <a href=\"/nano-banana-3/price/\">Nano Banana 3 price</a>."),
    ("What is the Nano Banana 3 model id?", "gemini-nano-banana-3 — in the Gemini API and in Google Cloud (location global)."),
    ("Is Nano Banana 3 better than Nano Banana Pro?",
     "For editing, transparency, layers and SVG — yes, and it is faster in independent tests. For exact text on posters Pro is still slightly more reliable. "
     "See <a href=\"/nano-banana-3/vs-pro/\">Nano Banana 3 vs Nano Banana Pro</a>."),
    ("What is the maximum resolution of Nano Banana 3?", "8K. Google describes native 1K and 2K output with upscaling to 4K and 8K; for 8K upscaling start from an image of about 2K."),
    ("Can Nano Banana 3 make transparent PNGs and SVG?",
     "Yes. It returns transparent RGBA PNGs natively and, through the API, a layered editable SVG with live text plus a PNG preview. Transparent output must be PNG, not JPEG."),
    ("What are the known limitations of Nano Banana 3?",
     "Google's model card lists blurry small text at 1K, weak long paragraphs, imperfect character consistency, mask and doodle edits that are followed only partly, "
     "left/right confusion and occasional timeouts."),
    ("Can I use the Nano Banana 3 API without a Google Cloud account or from Russia?",
     "Yes, through Runblob: one API key, pay as you go, Russian bank cards, SBP and crypto accepted. Nano Banana 3 is live there as model v3, from $0.0070 per image depending on your plan."),
]

FAQ_VS = [
    ("Is Nano Banana 3 better than Nano Banana Pro?",
     "It is better at precise edits, transparency, layers and SVG, and faster (median 7.6 s vs 12.3 s in a 175-call test). Pro is still slightly more reliable on exact poster text (10/10 vs 8/10 in the same test)."),
    ("Is Nano Banana 3 cheaper than Nano Banana Pro?", "At Google, yes: $0.0336 per 1K image; the same test measured a mean of about $0.037 per call for Nano Banana 3 vs $0.137 for Pro. On Runblob, Nano Banana 3 costs from $0.0070 per image and Pro from $0.013."),
    ("Is there a Nano Banana 3 Pro?", "No. Google released one model, Nano Banana 3, with a thinking mode. Sites that sell a \"Nano Banana 3 Pro\" use the name for the older Nano Banana Pro."),
    ("Which one should I use?", "Nano Banana 3 for editing, cutouts, layers, SVG and brand assets; Nano Banana Pro for text-heavy posters; Nano Banana 2 for cheap bulk images."),
]

FAQ_PRICE = [
    ("How much does Nano Banana 3 cost per image?", "$0.0336 at 1K, $0.0504 at 2K, $0.113 at 4K and $0.3402 at 8K in the Gemini API (paid tier). Google Cloud lists $0.034 per 1K image."),
    ("Is there a discount for bulk generation?", "Yes, the Batch API is 50% off: $0.0168 per 1K image. Batch jobs are asynchronous."),
    ("How much do 1,000 Nano Banana 3 images cost?", "$33.60 at 1K, $50.40 at 2K, $113 at 4K and $340.20 at 8K at Google's standard price; half that in Batch."),
    ("Does search grounding cost extra?", "5,000 grounded requests a month are free (shared across Gemini 3 and newer models), then $14 per 1,000."),
    ("What is the cheapest way to use Nano Banana?", "On Runblob: Nano Banana 2 Lite from $0.006, Nano Banana 3 from $0.0070 and Nano Banana 2 from $0.010 per image; the exact price depends on your plan."),
]

FAQ_FREE = [
    ("Is Nano Banana 3 free?", "Not in the API: Google offers no free tier for gemini-nano-banana-3. In the Gemini app access and limits depend on your Google plan."),
    ("Can I use Nano Banana 3 for free in the Gemini app?",
     "Google says Nano Banana 3 is in the Gemini app for users 18+, with limits that vary by plan; some reports say the free plan excludes it in some countries, so check the plans page for your account."),
    ("Can I use Nano Banana 3 for free in Google AI Studio?", "AI Studio needs a paid API key or a Google AI Pro / Ultra subscription for this model."),
    ("What is the cheapest paid option?", "Google's Batch API ($0.0168 per 1K image) or Runblob, where Nano Banana 3 costs from $0.0070 per image depending on your plan, with no Google Cloud account."),
]

FAQ_RU = [
    ("Что такое Nano Banana 3?", "Новая модель Google для генерации и редактирования изображений (gemini-nano-banana-3), вышла 8 декабря 2026 года. Умеет прозрачный PNG, слои, слоёный SVG, вырезание объектов, правку по маске и апскейл до 8K."),
    ("Nano Banana 3 бесплатно?", "В API — нет, бесплатного тарифа у Google нет. В приложении Gemini доступ и лимиты зависят от подписки."),
    ("Сколько стоит Nano Banana 3 API?", "У Google: $0,0336 за картинку 1K, $0,0504 — 2K, $0,113 — 4K, $0,3402 — 8K; в Batch API — вдвое дешевле. На Runblob модель уже доступна — от $0,0070 за картинку в зависимости от тарифа."),
    ("Как пользоваться Nano Banana 3 в России?", "Через Runblob: один API-ключ, без аккаунта Google Cloud и зарубежной карты — российские карты, СБП и криптовалюта. Nano Banana 3 уже доступна (model v3, от $0,0070), а также Pro и 2."),
    ("Nano Banana 3 лучше, чем Nano Banana Pro?", "Для правок, прозрачности, слоёв и SVG — да, и она быстрее. Для точного текста на постерах Pro пока чуть надёжнее."),
    ("Есть ли Nano Banana 3 Pro?", "Нет. Google выпустил одну модель — Nano Banana 3 с режимом «размышления». «Nano Banana 3 Pro» на сторонних сайтах — это старая Nano Banana Pro."),
]


# ---------------------------------------------------------------- Google's evals from the model card (small multiples, one scale per metric)

EVALS = [
    ("Precise edit", "score, 0–1", [("Nano Banana 3", 0.824), ("GPT-Image-2.5", 0.794), ("Nano Banana 2.1", 0.701)]),
    ("Transparency", "score, 0–1", [("Nano Banana 3", 0.93), ("GPT-Image-2.5", 0.922), ("Nano Banana 2.1", 0.429)]),
    ("Layer decomposition", "Elo", [("Nano Banana 3", 1109), ("GPT-Image-2.5", 997)]),
]


def bars_html() -> str:
    out = []
    for metric, unit, rows in EVALS:
        top = max(v for _, v in rows)
        bars = "".join(
            f'<div class="bar-row{" is-focus" if name == "Nano Banana 3" else ""}" title="{name}: {v}">'
            f'<span class="bar-name">{name}</span><span class="bar-track"><span class="bar" style="width:{v / top * 100:.1f}%"></span></span>'
            f'<span class="bar-val">{v}</span></div>' for name, v in rows)
        out.append(f'<div class="bar-group"><h4>{metric} <span class="mono">{unit}</span></h4>{bars}</div>')
    return "".join(out)
