# Nano Banana 3: guide, API, price, examples and prompts

**Nano Banana 3** (`gemini-nano-banana-3`) is Google's newest image generation and editing model, released on **December 8, 2026**. This page collects everything in one place: what Nano Banana 3 can do, where to use it, how much the Nano Banana 3 API costs, real examples next to Nano Banana Pro and Nano Banana 2, and prompts that work.

**Website:** [runblob.github.io/nano-banana-3](https://runblob.github.io/nano-banana-3/) · **Official Runblob page:** [runblob.io/models/nano-banana-3](https://runblob.io/en/models/nano-banana-3?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3&utm_content=intro-page&utm_term=nano-banana-3&rb_cl=gh-nano-banana-3) · [на русском](https://runblob.io/ru/models/nano-banana-3?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3&utm_content=intro-page-ru&utm_term=nano-banana-3&rb_cl=gh-nano-banana-3)

**Guides:** [Nano Banana 3 vs Nano Banana Pro](https://runblob.github.io/nano-banana-3/vs-pro/) · [Nano Banana 3 price](https://runblob.github.io/nano-banana-3/price/) · [Is Nano Banana 3 free?](https://runblob.github.io/nano-banana-3/free/) · [Prompt gallery](https://runblob.github.io/nano-banana-3/prompts/) · [Nano Banana 3 на русском](https://runblob.github.io/nano-banana-3/ru/)

<p align="center">
  <img src="assets/nano-banana-3-poster.jpg" width="32%" alt="Nano Banana 3 example: Swiss-style typography poster">
  <img src="assets/nano-banana-3-stickers.jpg" width="32%" alt="Nano Banana 3 example: sticker sheet">
  <img src="assets/nano-banana-3-mug.jpg" width="32%" alt="Nano Banana 3 example: product photo">
</p>

> **Nano Banana 3 API is live on Runblob — from $0.0070 per image**, depending on your plan (Google charges $0.0336 per 1K image). Model `v3`: 1K, 2K and 4K, 14 aspect ratios plus `auto`, up to 8 reference images. No Google Cloud account, pay as you go (cards, crypto, Russian cards and SBP). [Try Nano Banana 3 on Runblob →](https://runblob.io/en/models/nano-banana-3?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3&utm_content=status&utm_term=nano-banana-3&rb_cl=gh-nano-banana-3)

## Contents

- [What is Nano Banana 3](#what-is-nano-banana-3)
- [What's new](#whats-new-in-nano-banana-3)
- [Where to use Nano Banana 3](#where-to-use-nano-banana-3)
- [Nano Banana 3 price](#nano-banana-3-price)
- [Examples: Nano Banana 3 vs Nano Banana Pro vs Nano Banana 2](#examples-nano-banana-3-vs-nano-banana-pro-vs-nano-banana-2)
- [Nano Banana 3 API](#nano-banana-3-api)
- [Prompt guide](#nano-banana-3-prompt-guide)
- [FAQ](#faq)
- [Nano Banana 3 на русском](#nano-banana-3-на-русском)

## What is Nano Banana 3

| | |
| --- | --- |
| Model id | `gemini-nano-banana-3` |
| Developer | Google (Gemini) |
| Released | December 8, 2026 — generally available |
| Input | text, images, video |
| Output | images (PNG, transparent PNG, layered SVG) and text |
| Resolution | native `1K` (default) and `2K`; upscaling to `4K` and `8K` |
| Thinking | `minimal`, `medium` (default), `high` |
| Grounding | Google Web and Image Search |
| Watermark | SynthID on every image |
| Previous models | Nano Banana Pro, Nano Banana 2.1, Nano Banana 2 |

Google positions Nano Banana 3 as its most precise image model: instead of regenerating a whole picture, it understands the separate parts of an image — objects, text, background — and lets you edit, recolor, cut out or export each part on its own.

## What's new in Nano Banana 3

| Feature | What it does | In the Gemini API (`generateContent`) |
| --- | --- | --- |
| **Up to 8K** | Native 1K and 2K; upscaling to 4K and 8K | output sizes `1K` … `8K` |
| **Transparent PNG** | Real alpha channel for product shots, icons, stickers, logos | `imageConfig.background` |
| **Layer decomposition** | Split an image into 3–6 full-canvas layers (background, objects, text), hidden background filled in | layer decomposition mode |
| **Layered SVG** | Editable `image/svg+xml` with live `<text>` and `<g>` groups, plus a flat PNG preview | `imageConfig.task: "SVG_LAYERING"` |
| **Object segmentation** | Cut one or several objects onto transparent PNGs | segmentation prompt |
| **Hard-mask editing** | Change only the white area of a binary mask; every other pixel stays identical | `image_metadata.reference_type: "BASE_IMAGE"` / `"MASK"` |
| **Upscaling** | Upscale an existing image to 2K, 4K or 8K without changing the composition | `imageConfig.task: "UPSCALE"` |
| **Depth, normals, segmentation maps** | Pixel-aligned maps for 3D, VFX and compositing | perception prompt |
| **Brand control** | Recolor with exact HEX codes, restyle text by font name | in the prompt |
| **Consistency** | Characters and products stay the same across many edit turns | multi-turn editing |

## Where to use Nano Banana 3

| Where | Who | Notes |
| --- | --- | --- |
| **Gemini app** | everyone 18+ | free with limits; higher limits on paid Google AI plans |
| **Gemini API / Google AI Studio** | developers | model `gemini-nano-banana-3`, **paid tier only — no free tier** |
| **Google Cloud (Gemini for business)** | companies | generally available via the API |
| **[Runblob API](https://runblob.io/en/models/nano-banana-3?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3&utm_content=where-table&utm_term=nano-banana-3&rb_cl=gh-nano-banana-3)** | developers, teams, agents | **live now, from $0.0070 per image** (depends on plan); model `v3`, one REST API, no GCP project, Russian cards / SBP / crypto accepted |

## Nano Banana 3 price

Official Gemini API price for `gemini-nano-banana-3` (paid tier):

| Resolution | Google, per image | Google Batch API | Runblob |
| --- | --- | --- | --- |
| 1K | $0.0336 | 50% off | **from $0.0070**, depends on plan |
| 2K | $0.0504 | 50% off | available, price depends on plan |
| 4K | $0.113 | 50% off | available, price depends on plan |
| 8K | $0.3402 | 50% off | — |

Token pricing behind these numbers: $1.50 per 1M input tokens, $30 per 1M image output tokens, $7.50 per 1M text and thinking tokens. Search grounding: 5,000 free requests a month, then $14 per 1,000.

Nano Banana models live on Runblob, price per image from: **Nano Banana 3 $0.0070**, **Nano Banana Pro $0.013**, **Nano Banana 2.1 $0.010**, **Nano Banana 2 $0.010**, **Nano Banana 2 Lite $0.006**. [Current prices →](https://runblob.io/?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3&utm_content=pricing&utm_term=nano-banana-3&rb_cl=gh-nano-banana-3)

## Examples: Nano Banana 3 vs Nano Banana Pro vs Nano Banana 2

Same prompt, first result, no edits. Nano Banana 3 images were made in the Gemini app on December 8, 2026; Nano Banana Pro and Nano Banana 2 through the Runblob API. Full comparison with Nano Banana 2.1 and 2 Lite and all five tests: [runblob/nano-banana-3-api](https://github.com/runblob/nano-banana-3-api#nano-banana-3-vs-nano-banana-pro-vs-21-vs-2--same-prompt-comparison).

**Typography poster** — *Minimalist Swiss-style concert poster. Large bold headline text "NANO BANANA" at the top, subtitle "LIVE IN TOKYO · 12.08.2026" below it…*

<table>
<tr>
<td width="33%" align="center"><img src="assets/nano-banana-3-poster.jpg" alt="Nano Banana 3 poster with text" width="100%"><br><b>Nano Banana 3</b></td>
<td width="33%" align="center"><img src="https://raw.githubusercontent.com/runblob/nano-banana-3-api/main/assets/compare/nano-banana-poster-pro.jpg" alt="Nano Banana Pro poster with text" width="100%"><br><b>Nano Banana Pro</b></td>
<td width="33%" align="center"><img src="https://raw.githubusercontent.com/runblob/nano-banana-3-api/main/assets/compare/nano-banana-poster-v2.jpg" alt="Nano Banana 2 poster with text" width="100%"><br><b>Nano Banana 2</b></td>
</tr>
</table>

**Infographic** — *Clean flat infographic titled 'How a banana ripens' with 5 numbered stages from green to brown…*

<table>
<tr>
<td width="33%" align="center"><img src="assets/nano-banana-3-info.jpg" alt="Nano Banana 3 infographic" width="100%"><br><b>Nano Banana 3</b></td>
<td width="33%" align="center"><img src="https://raw.githubusercontent.com/runblob/nano-banana-3-api/main/assets/compare/nano-banana-info-pro.jpg" alt="Nano Banana Pro infographic" width="100%"><br><b>Nano Banana Pro</b></td>
<td width="33%" align="center"><img src="https://raw.githubusercontent.com/runblob/nano-banana-3-api/main/assets/compare/nano-banana-info-v2.jpg" alt="Nano Banana 2 infographic" width="100%"><br><b>Nano Banana 2</b></td>
</tr>
</table>

**Aerial photo** — *Wide aerial photograph of a dense coastal city at golden hour: hundreds of small boats in the harbor, a red lighthouse…*

<table>
<tr>
<td width="33%" align="center"><img src="assets/nano-banana-3-city.jpg" alt="Nano Banana 3 aerial city photo" width="100%"><br><b>Nano Banana 3</b></td>
<td width="33%" align="center"><img src="https://raw.githubusercontent.com/runblob/nano-banana-3-api/main/assets/compare/nano-banana-city-pro.jpg" alt="Nano Banana Pro aerial city photo" width="100%"><br><b>Nano Banana Pro</b></td>
<td width="33%" align="center"><img src="https://raw.githubusercontent.com/runblob/nano-banana-3-api/main/assets/compare/nano-banana-city-v2.jpg" alt="Nano Banana 2 aerial city photo" width="100%"><br><b>Nano Banana 2</b></td>
</tr>
</table>

What we saw: Nano Banana 3 sets the cleanest type, makes the most publish-ready infographic and the most photographic city shot. Nano Banana Pro and Nano Banana 2 are close behind. All three are available through the Runblob API — Nano Banana 3 from $0.0070 per image.

## Nano Banana 3 API

**Through Google** — `POST https://generativelanguage.googleapis.com/v1beta/models/gemini-nano-banana-3:generateContent` with a Gemini API key from Google AI Studio (billing must be enabled; there is no free tier).

**Through Runblob** — Nano Banana 3 is live as `"model": "v3"`, from $0.0070 per image depending on your plan; the same request works for every Nano Banana model:

```bash
curl -X POST https://platform.runblob.io/v1/gemini/generate \
  -H "Authorization: Bearer $RUNBLOB_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Minimalist Swiss-style poster, headline \"NANO BANANA\"", "model": "v3", "quality": "2k", "aspect_ratio": "3:4"}'
```

Quality `standard` (1K), `2k` or `4k`; aspect ratios `auto`, 8:1 … 1:8; up to 8 reference images. Python and Node.js clients, webhooks, editing: **[runblob/nano-banana-3-api](https://github.com/runblob/nano-banana-3-api)**.

## Nano Banana 3 prompt guide

1. **Put exact text in quotes.** `headline "NANO BANANA", subtitle "LIVE IN TOKYO"` — Nano Banana 3 renders quoted text letter-for-letter, even small print.
2. **Name the format.** "vertical 3:4 poster", "16:9 infographic", "square sticker sheet".
3. **Ask for transparency directly.** "isolated on a transparent background, no shadow" — in the Gemini API set the background to transparent.
4. **Use HEX codes and font names for brand work.** "recolor the mug to #FF5A1F", "set the headline in Helvetica Neue Bold".
5. **Say what must not change when editing.** "change only the jacket color, keep the face, pose and background exactly the same" — or send a mask.
6. **Ask for layers when you will keep editing.** Background, product and text as separate layers, or a layered SVG for vector tools.
7. **Raise thinking for complex layouts.** `high` for dense infographics, menus and diagrams; `minimal` for fast drafts.
8. **Ground facts in search.** For infographics with real numbers, let the model use Google Search grounding instead of inventing figures.

Five tested prompts with results from Nano Banana 3, Pro, 2.1, 2 and 2 Lite: [comparison](https://github.com/runblob/nano-banana-3-api#nano-banana-3-vs-nano-banana-pro-vs-21-vs-2--same-prompt-comparison).

## FAQ

**What is Nano Banana 3?**
Nano Banana 3 (`gemini-nano-banana-3`) is Google's image generation and editing model released on December 8, 2026. It adds 8K output, transparent PNG, layer decomposition, layered SVG, object segmentation, mask editing and upscaling.

**When was Nano Banana 3 released?**
On December 8, 2026, as a generally available model in the Gemini API and the Gemini app.

**Is Nano Banana 3 free?**
In the Gemini app it is available to users 18+ with limits that depend on the subscription. In the Gemini API there is no free tier — it is paid only.

**How much does the Nano Banana 3 API cost?**
At Google: $0.0336 per 1K image, $0.0504 per 2K, $0.113 per 4K and $0.3402 per 8K; the Batch API is 50% off. On Runblob Nano Banana 3 costs from $0.0070 per image, depending on your plan.

**What is the Nano Banana 3 model id?**
`gemini-nano-banana-3`.

**Is Nano Banana 3 better than Nano Banana Pro?**
In our same-prompt test it was better at typography, infographics and photorealism, and it adds features Pro does not have: transparency, layers, SVG, masks and 8K. Nano Banana Pro remains a strong, cheaper choice for most images.

**What is the maximum resolution of Nano Banana 3?**
8K. Google describes native 1K and 2K output with upscaling to 4K and 8K; it can also upscale existing images.

**Can Nano Banana 3 make transparent PNGs and SVG?**
Yes. It generates transparent RGBA PNGs natively and can return a layered, editable SVG with live text.

**Can I use the Nano Banana 3 API without a Google Cloud account or from Russia?**
Yes, through Runblob: one API key, pay as you go, Russian bank cards, SBP and crypto accepted. Nano Banana 3 (`v3`) is live there from $0.0070 per image, alongside Nano Banana Pro and 2.

---

## Nano Banana 3 на русском

**Nano Banana 3** — новая модель Google для генерации и редактирования изображений (`gemini-nano-banana-3`), вышла **8 декабря 2026 года**.

**Что умеет:** 8K, прозрачный PNG, разбор картинки на 3–6 слоёв, слоёный SVG с редактируемым текстом, вырезание объектов, правка строго по маске, апскейл до 8K, перекраска по HEX и смена шрифта по названию, поиск Google при генерации, уровни «размышления».

**Где попробовать:** в приложении Gemini (всем с 18 лет, с лимитами), в Gemini API (только платно, бесплатного тарифа нет) и уже сейчас — в **[Runblob API](https://runblob.io/ru/models/nano-banana-3?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3&utm_content=ru-where&utm_term=nano-banana-3&rb_cl=gh-nano-banana-3)**.

**Цена у Google:** $0,0336 за картинку 1K, $0,0504 — 2K, $0,113 — 4K, $0,3402 — 8K.

**Nano Banana 3 в России:** модель уже доступна на Runblob — **от $0,0070 за картинку** в зависимости от тарифа, `"model": "v3"`, 1K/2K/4K. Без аккаунта Google Cloud и зарубежной карты: российские карты, СБП, криптовалюта, оплата по факту. Там же Nano Banana Pro (от $0,013) и Nano Banana 2 (от $0,010).

[Попробовать Nano Banana 3 на Runblob →](https://runblob.io/ru/models/nano-banana-3?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3&utm_content=ru-cta&utm_term=nano-banana-3&rb_cl=gh-nano-banana-3)

---

## Related

- [runblob/nano-banana-3-api](https://github.com/runblob/nano-banana-3-api) — Python, Node.js and cURL client for Nano Banana 3, Pro and 2
- [runblob/agent-skills](https://github.com/runblob/agent-skills) — Nano Banana in Claude Code, Cursor, Codex and 15+ agents
- [runblob/cli](https://github.com/runblob/cli) — `npx runblob`: image and video generation from the terminal

Sources: Google's Nano Banana 3 announcement, the Gemini API model card, changelog and pricing pages (December 2026). Nano Banana, Gemini and SynthID are trademarks of Google LLC. This guide is independent and is not affiliated with or endorsed by Google.

<!-- keywords: nano banana 3, nano banana 3 api, gemini nano banana 3, gemini-nano-banana-3, nano banana 3 price, nano banana 3 free, nano banana 3 release date, nano banana 3 examples, nano banana 3 prompts, nano banana 3 vs nano banana pro, nano banana 3 8k, nano banana 3 transparent png, nano banana 3 svg, nano banana 3 в россии, нано банана 3 -->
