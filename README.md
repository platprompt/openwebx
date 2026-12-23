# OpenWebX

**Build a complete website, a working app or an interactive 3D story from a single request.** Start with a business idea. Choose the concept, choose your pages and follow the finished journey in a browser.

[**Explore 23 live demos**](https://platprompt.github.io/openwebx/) · [Install](#install) · [Web Studio](plugins/openwebx/skills/web-studio/SKILL.md) · [Create](plugins/openwebx/skills/create/SKILL.md) · [Prompt template](plugins/openwebx/skills/web-studio/references/prompt-template.md)

## Start with one sentence

```text
/openwebx:web-studio Build a flower shop with same-day delivery. --full
```

In Codex use `$web-studio` with the same request. These are agent instructions. A host with the plugin installed builds the site. The optional Python helpers prepare the scope and draft offline.

| Your request | Delivery |
| --- | --- |
| “เว็บขายดอกไม้” | Resolve the concept in Thai, generate the brief and build the agreed journey. |
| `--full` | Propose the complete sitemap, including completion and recovery. |
| `--pages 5` | Agree on five page templates. Keep secondary states within them. |
| `--pages "Home, Flowers, Delivery"` | Use those three pages and reconcile other actions before building. |
| `--prompt-only` | Return one editable prompt without changing files. |

Web Studio asks about unresolved trade-offs, offers a recommended direction and reuses existing answers. For mixed projects it owns navigation, data and forms. [Create](#interactive-3d-pipeline) handles scene-led storytelling or an isolated 3D component. Both use the [concept interview](plugins/openwebx/skills/web-studio/references/concept.md) and [SEO checklist](plugins/openwebx/skills/web-studio/references/seo.md).

## Project gallery

Each example links to a runnable site, its original English prompt and the complete HTML with local assets. Bookings, transactions and records are simulations. Do not enter personal data.

### Creative, 3D & motion

| [![Zestpop Fruit soda shop](docs/covers/zestpop.webp)](https://platprompt.github.io/openwebx/demos/zestpop/)<br>**Zestpop** · Fruit soda shop<br>Switch flavors, build a mixed six-pack and check out in a motion-led soda shop.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/zestpop/) · [Prompt](docs/prompts/zestpop.txt) · [Source](docs/demos/zestpop/index.html) | [![Knotroom Interactive 3D gallery](docs/covers/knotroom.webp)](https://platprompt.github.io/openwebx/demos/knotroom/)<br>**Knotroom** · Interactive 3D gallery<br>Explore a gallery of kinetic sculptures. Drag to turn each piece and experiment with changes in its form.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/knotroom/) · [Prompt](docs/prompts/knotroom.txt) · [Source](docs/demos/knotroom/index.html) |
| --- | --- |

### Storefronts & agriculture

| [![Posy Flower delivery](docs/covers/posy.webp)](https://platprompt.github.io/openwebx/demos/posy/)<br>**Posy** · Flower delivery<br>Choose a bouquet, select a size and follow a sample order from basket to collection.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/posy/) · [Prompt](docs/prompts/posy.txt) · [Source](docs/demos/posy/index.html) | [![Nestwood Furniture shop](docs/covers/nestwood.webp)](https://platprompt.github.io/openwebx/demos/nestwood/)<br>**Nestwood** · Furniture shop<br>Browse a modern furniture collection and explore individual pieces in an editorial storefront.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/nestwood/) · [Prompt](docs/prompts/nestwood.txt) · [Source](docs/demos/nestwood/index.html) |
| --- | --- |
| [![Furrow Farm shop](docs/covers/furrow.webp)](https://platprompt.github.io/openwebx/demos/furrow/)<br>**Furrow** · Farm shop<br>Browse weekly farm boxes, edit quantities and arrange a farm gate pickup.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/furrow/) · [Prompt](docs/prompts/furrow.txt) · [Source](docs/demos/furrow/index.html) | [![Sprig Plant finder](docs/covers/sprig.webp)](https://platprompt.github.io/openwebx/demos/sprig/)<br>**Sprig** · Plant finder<br>Find plants that suit the light and space you have, then explore the options before choosing.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/sprig/) · [Prompt](docs/prompts/sprig.txt) · [Source](docs/demos/sprig/index.html) |

### SaaS, dashboards & web apps

| [![Trestle Project management SaaS](docs/covers/trestle.webp)](https://platprompt.github.io/openwebx/demos/trestle/)<br>**Trestle** · Project management SaaS<br>Compare plans and open a creative studio workspace to assign and move tasks.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/trestle/) · [Prompt](docs/prompts/trestle.txt) · [Source](docs/demos/trestle/index.html) | [![Bayline Order operations](docs/covers/bayline.webp)](https://platprompt.github.io/openwebx/demos/bayline/)<br>**Bayline** · Order operations<br>Inspect order status, receive inventory and export filtered fulfillment records.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/bayline/) · [Prompt](docs/prompts/bayline.txt) · [Source](docs/demos/bayline/index.html) |
| --- | --- |
| [![Pulse Energy dashboard](docs/covers/pulse.webp)](https://platprompt.github.io/openwebx/demos/pulse/)<br>**Pulse** · Energy dashboard<br>Track and compare energy use across multiple rooms in a studio.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/pulse/) · [Prompt](docs/prompts/pulse.txt) · [Source](docs/demos/pulse/index.html) | [![Daymark Daylight calculator](docs/covers/daymark.webp)](https://platprompt.github.io/openwebx/demos/daymark/)<br>**Daymark** · Daylight calculator<br>Calculate daylight times for a date and city in Thailand, in a warm cream and orange interface.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/daymark/) · [Prompt](docs/prompts/daymark.txt) · [Source](docs/demos/daymark/index.html) |

### Finance & service websites

| [![Claro Personal loan simulator](docs/covers/claro.webp)](https://platprompt.github.io/openwebx/demos/claro/)<br>**Claro** · Personal loan simulator<br>Compare example payments, explore a repayment schedule and save a fictional borrowing scenario.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/claro/) · [Prompt](docs/prompts/claro.txt) · [Source](docs/demos/claro/index.html) | [![Relay Home repairs](docs/covers/relay.webp)](https://platprompt.github.io/openwebx/demos/relay/)<br>**Relay** · Home repairs<br>Describe a home repair, get an estimate, and choose a service time.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/relay/) · [Prompt](docs/prompts/relay.txt) · [Source](docs/demos/relay/index.html) |
| --- | --- |

### Healthcare & aesthetics

| [![Northbank Hospital directory](docs/covers/northbank.webp)](https://platprompt.github.io/openwebx/demos/northbank/)<br>**Northbank** · Hospital directory<br>Find a department or physician, plan a hospital visit and manage a fictional appointment.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/northbank/) · [Prompt](docs/prompts/northbank.txt) · [Source](docs/demos/northbank/index.html) | [![Veil Aesthetic clinic](docs/covers/veil.webp)](https://platprompt.github.io/openwebx/demos/veil/)<br>**Veil** · Aesthetic clinic<br>Explore a fictional aesthetic clinic, meet its providers and change an introductory visit.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/veil/) · [Prompt](docs/prompts/veil.txt) · [Source](docs/demos/veil/index.html) |
| --- | --- |
| [![Kindred Dental clinic](docs/covers/kindred.webp)](https://platprompt.github.io/openwebx/demos/kindred/)<br>**Kindred** · Dental clinic<br>Find a dental service, choose a clinician, and try the appointment flow.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/kindred/) · [Prompt](docs/prompts/kindred.txt) · [Source](docs/demos/kindred/index.html) | **Try a variation**<br>Change the audience, content and visual direction. [Start a new brief](plugins/openwebx/skills/web-studio/references/prompt-template.md). |

### Directories & travel

| [![Commonplace Coworking directory](docs/covers/commonplace.webp)](https://platprompt.github.io/openwebx/demos/commonplace/)<br>**Commonplace** · Coworking directory<br>Search and compare coworking spaces, save favorites and manage a day pass.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/commonplace/) · [Prompt](docs/prompts/commonplace.txt) · [Source](docs/demos/commonplace/index.html) | [![Haven Real estate search](docs/covers/haven.webp)](https://platprompt.github.io/openwebx/demos/haven/)<br>**Haven** · Real estate search<br>Search for homes, see property details, and try booking a viewing.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/haven/) · [Prompt](docs/prompts/haven.txt) · [Source](docs/demos/haven/index.html) |
| --- | --- |
| [![Ridgeline Trail planner](docs/covers/ridgeline.webp)](https://platprompt.github.io/openwebx/demos/ridgeline/)<br>**Ridgeline** · Trail planner<br>Compare trails, reorder a weekend itinerary and save a packing checklist.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/ridgeline/) · [Prompt](docs/prompts/ridgeline.txt) · [Source](docs/demos/ridgeline/index.html) | [![Tide Coastal stays](docs/covers/tide.webp)](https://platprompt.github.io/openwebx/demos/tide/)<br>**Tide** · Coastal stays<br>Explore seaside stays, pick travel dates, and try the reservation flow.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/tide/) · [Prompt](docs/prompts/tide.txt) · [Source](docs/demos/tide/index.html) |

### Learning, fitness & dining

| [![Lilt English school](docs/covers/lilt.webp)](https://platprompt.github.io/openwebx/demos/lilt/)<br>**Lilt** · English school<br>Take a short placement quiz, compare English courses and book a sample trial class.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/lilt/) · [Prompt](docs/prompts/lilt.txt) · [Source](docs/demos/lilt/index.html) | [![Fieldwork Design school](docs/covers/fieldwork.webp)](https://platprompt.github.io/openwebx/demos/fieldwork/)<br>**Fieldwork** · Design school<br>Explore the design curriculum and try the first lesson.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/fieldwork/) · [Prompt](docs/prompts/fieldwork.txt) · [Source](docs/demos/fieldwork/index.html) |
| --- | --- |
| [![Tempo Group fitness](docs/covers/tempo.webp)](https://platprompt.github.io/openwebx/demos/tempo/)<br>**Tempo** · Group fitness<br>Browse group fitness classes, find a time on the schedule, and try making a booking.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/tempo/) · [Prompt](docs/prompts/tempo.txt) · [Source](docs/demos/tempo/index.html) | [![Ember Grill restaurant](docs/covers/ember.webp)](https://platprompt.github.io/openwebx/demos/ember/)<br>**Ember** · Grill restaurant<br>Explore the grill menu and reserve a table for a meal at Ember.<br>[Live demo →](https://platprompt.github.io/openwebx/demos/ember/) · [Prompt](docs/prompts/ember.txt) · [Source](docs/demos/ember/index.html) |

## Use the examples

Serve `docs` locally with `python -m http.server 8000 --bind 127.0.0.1 --directory docs`. Browse [the gallery](http://127.0.0.1:8000/) or open an individual demo's index.html. No hosted API or payment credentials are required. Photo sources are recorded in each relevant demo's CREDITS.md. Their original licenses apply.

For portable delivery see the [Thai Daymark example](examples/daymark/) and [export guide](plugins/openwebx/skills/web-studio/references/export.md). Static bundles can be prepared for WordPress, Elementor, Avada and Shopify. Test the actual theme and CMS integration separately. A static example does not process live orders.

### Run a scope check

```bash
python plugins/openwebx/skills/web-studio/scripts/scope.py "Flower shop" --kind shop --pages 5
python plugins/openwebx/skills/web-studio/scripts/export.py examples/daymark dist/daymark-new --title "Daymark แผนที่แสง"
```

The first command returns a draft page list. The second produces a complete offline sample and a delivery ZIP in a new directory. See the [brief schema](plugins/openwebx/skills/web-studio/references/handoff.md) for a structured planning handoff.

## Interactive 3D pipeline

![An openwebx page: a mechanical watch in a night studio beside its text column](docs/images/hing-hoi-hero.jpg)
<sub>The bundled example, rendered live in the browser. More below under [Example](#example).</sub>

```
/openwebx:create "Lord of the Rings" ./content/my-seo-article.md
/openwebx:create "minimal luxury" ./portfolio/projects.json --ask   # pop-up choices first
/openwebx:create ./openwebx-out/<slug> --deep          # deep art-direction interview
```

## What you get
- **Two inputs, nothing else.** Facts (language, structure, FAQ, images) are read
  from your content and never asked. Taste decisions are made for you unless you
  ask to choose.
- **Forms, not genres.** The director reads the content's shape (sequence,
  collection, argument, single subject, reference) and chooses how the world
  carries it: a path, a stage, an assembly, a map, or an arc of hours.
- **A runtime kit, not a blank canvas:**
  - content readable at first paint; the world joins when ready
  - contents list and per-chapter running heads inside the page
  - labels anchored to scene objects; the system cursor is left alone
  - inertial scroll story coordinate
  - synthesized sound, offered in the page and always off at first
  - adaptive DPR/quality
  - prefers-reduced-motion, no-WebGL and no-JS fallbacks
  - a self-reporting probe for QA
- **Content stays sacred.** Your text is rendered verbatim as semantic HTML in
  source order: crawlable, printable, readable without JavaScript. The build
  adds meta, Open Graph and JSON-LD (Article, FAQPage, CollectionPage…).
- **Any content:** SEO articles, portfolios, product pages, docs, reports and
  stories, in `.md` `.txt` `.html` `.json` `.csv`, as a single file or a folder.
- **Thai-first typography:** script-aware word reveal (`Intl.Segmenter`),
  Thai font pairing, and no tracking or clipped tone marks.
- **Inspired-by themes only.** Franchise names, logos, fonts and quotes are
  blocked from authored copy, so the sites are safe to publish.
- **Cinematic realism by default.** A realism toolkit (physical sky, HDRI
  image-based lighting, PBR materials, fbm terrain, layered mist, soft
  shadows, and a camera finish with bloom, depth of field, grading, grain and
  vignette), plus free **CC0** HDRIs, textures and models fetched from
  Poly Haven at build time.
- **Share first.** Every site is also packed into one `present.html`. On
  Claude it is published as a shareable Artifact; on ChatGPT or Gemini it
  opens in Canvas.
- **Quality gates:** static QA (verbatim content, SEO head, pinned CDN, import
  graph, JS syntax, scene contract, IP terms) plus a browser critic (console,
  FPS, every chapter screenshotted, mobile, reduced motion, fallback).

## Install

```bash
claude plugin marketplace add platprompt/openwebx
claude plugin install openwebx@openwebx
```

Requirements: Python 3.9+ (standard library only). Node.js is optional and
enables JS syntax checks. Pillow is optional and converts images to WebP. For
browser QA, the session needs a browser tool (the Claude desktop browser pane,
Playwright MCP or Claude in Chrome). Generated sites load three.js and GSAP
from jsDelivr with pinned versions.

## How it works

```
theme + content ─► ingest.py ─► content.json (sections, lang, FAQ, images)
                        │
             director (auto) ─► 3 concepts, picks the best ─► brief.json + brief.md
                        │        (with --ask: pop-up choices first, recommended first)
                        │
                  scaffold.py ─► openwebx-out/<slug>/  (runtime kit + verbatim content + SEO)
                        │
                     builder ─► src/scene/** + css/theme.css   (qa.py must pass)
                        │
                     critic  ─► browser gates + rubric ─► fix loop (≤ 2) ─► delivery
```

View a site with `python openwebx-out/<slug>/serve.py`. Deploy by uploading the
folder to any static host.

## Repository layout

The gallery lives in `docs/demos`, `docs/prompts` and `docs/covers`. The portfolio consumes the published URLs.

```
.claude-plugin/marketplace.json
plugins/openwebx/
  .claude-plugin/plugin.json   .codex-plugin/plugin.json   VERSION   LICENSE
  agents/        openwebx-director.md  openwebx-builder.md  openwebx-critic.md
  skills/create/ SKILL.md  references/  scripts/  runtime/  agents/openai.yaml
  skills/web-studio/ SKILL.md  references/  scripts/  agents/openai.yaml
  examples/      content/ (sample inputs)  sites/ (acceptance demos)
scripts/validate.py            bundle validator (versions, manifests, frontmatter, paths, syntax)
tests/test_pipeline.py         python -m unittest discover -s tests
```

## Example

**Hing Hoi** ([open `present.html`](plugins/openwebx/examples/sites/lamphu-hing-hoi-one-light/present.html)):
a product page for a fictional mechanical watch, staged as one night in a small
product studio. The page text is Thai (the source content was Thai; any
language works). Reading model `beside`, a procedural watch, and one light the
reader holds: hold to charge the lume, release and the room goes dark.

| Dial close-up | After the hold: the lume glows | Phone |
| --- | --- | --- |
| ![Dial close-up beside its chapter text](docs/images/hing-hoi-dial.jpg) | ![The twelve lume dots glowing after the light is released](docs/images/hing-hoi-lume.jpg) | ![The same page on a phone, world on top, text below](docs/images/hing-hoi-mobile.jpg) |

Every frame is rendered live in the browser (Three.js); nothing is a
pre-rendered image.

The folder also contains `artifact.html` for Claude Artifacts and `serve.py`
for local viewing. When this host does not expose Canvas, paste the complete
`present.html` into a ChatGPT or Gemini HTML Canvas and select Preview.
CDN access is still required for Three.js, GSAP and fonts.


## Develop

```bash
python scripts/validate.py
python -m unittest discover -s tests -v
```

Keep `VERSION`, both plugin manifests, the marketplace entry and the runtime
`RUNTIME_VERSION` in lock-step. The validator enforces this.

## Third-party notices
- **Powered by Poly Haven:** CC0 asset search and downloads use the
  [Poly Haven API](https://polyhaven.com). The assets are CC0, and credit in
  your generated sites is optional.
- Simplex noise GLSL is by Ashima Arts / Stefan Gustavson (MIT).
- Generated sites load three.js (MIT) and GSAP (free license) from jsDelivr.

## License
MIT © BIQDADDY
