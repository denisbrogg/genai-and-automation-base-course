---
name: marp-to-slidev
description: Convert a Marp markdown presentation into a polished, Apple-keynote-style Slidev deck. Not a mechanical port - every slide is re-thought and mapped to the most fitting Slidev layout, animation, transition or component. Use whenever the user mentions Marp, Slidev, porting/migrating/converting slides, "make my presentation slick/minimal/Apple style", or hands over a slides .md file, even if they only say "make this deck better".
---

# Marp to Slidev: redesign, don't port

Goal: a minimal, Apple-keynote-feeling deck. Few words per slide, big type, lots of whitespace, one idea per slide, purposeful motion. Content stays faithful; form is rebuilt.

## Workflow

1. **Read the whole Marp file first.** Note directives (`<!-- _class -->`, `paginate`, `header/footer`, `![bg ...]`, `![w:..]`), image paths, speaker notes, and the narrative arc.
2. **Build a slide map** (a short table: slide #, intent, chosen layout, motion). Show it to the user in 10 lines max, then proceed unless they object.
3. **Write `slides.md`** following the rules below.
4. **Verify**: run `npx slidev build` (or `slidev export --format png` if available) and fix errors. Check that every image path resolves and nothing overflows.
5. Report: what was restructured, what was cut/condensed, and any content you were unsure about.

## Project setup

Headmatter (first block of `slides.md`):

```yaml
---
theme: apple-basic        # fallback: seriph, then default
title: <deck title>
info: false
class: text-center
transition: slide-left    # global default; override per slide
mdc: true
drawings: { persist: false }
defaults:
  layout: center
fonts:
  sans: Inter
  mono: JetBrains Mono
colorSchema: light        # or dark for keynote-black look
---
```

Install the theme with `npm i slidev-theme-apple-basic`. If unavailable, use `seriph` and add a `style.css` mimicking Apple: system font stack, `letter-spacing: -0.02em` on headings, weights 600-700 for titles, 300-400 for body, generous line-height.

Create `style.css` for shared tokens (accent color, subtle gradient text for key words, muted gray for secondary text). Use UnoCSS utility classes inline instead of custom CSS wherever possible.

## Design rules (Apple style)

- **One idea per slide.** If a Marp slide has more than ~25 words or 4 bullets, split it, or turn it into a visual (cards, grid, diagram).
- **Hierarchy via size, not decoration.** Title `text-6xl`-`text-8xl` for statements; body `text-2xl`+. No bullets for statements - use big sentences.
- **Palette:** 1 neutral base (white or near-black), 1 accent color, grays for secondary text. Gradient only on a single highlighted word (`bg-gradient-to-r from-blue-500 to-purple-500 bg-clip-text text-transparent`).
- **Whitespace is a feature.** Never fill the slide.
- **No clip-art, no stock bullets, no emoji confetti.** Icons only via `<carbon:...>` / `<mdi:...>` (unplugin-icons), thin and consistent.
- **Consistency:** reuse the same 5-6 layouts across the deck.

## Mapping: Marp pattern to Slidev feature

| Marp content | Slidev treatment |
|---|---|
| Title slide | `layout: cover` (or `intro`) with big title, one-line subtitle, optional full-bleed background image |
| Section divider / `# Title` alone | `layout: section` or `center` with huge text, `transition: fade` |
| A single powerful sentence or claim | `layout: statement`; highlight 1-2 words with `<span v-mark.underline.orange>` or `v-mark.highlight` |
| A number / metric | `layout: fact` (huge number + caption) |
| Quote | `layout: quote` |
| Bullets (3-5 items) | `<v-clicks>` for progressive reveal, or convert to a 3-card grid (`grid grid-cols-3 gap-6`) with icon + title + 1 line |
| Bullets with comparison | `layout: two-cols-header`, or two cards with `<-> vs` styling |
| Text + image (`![bg right:40%]`) | `layout: image-right` / `image-left` with `image:` and `backgroundSize: contain` if the image must not be cropped |
| Full-bleed image (`![bg]`) | `layout: image` + overlay text via `<div class="absolute bottom-10 left-10 text-white">` |
| Several images | CSS grid with `object-contain`, or `<v-click>` to reveal one at a time |
| Process / steps / flow | Mermaid diagram, or numbered cards revealed with `v-click` |
| Architecture / relationships | Mermaid or `<Arrow>` + `<v-drag>`; keep to <= 8 nodes |
| Timeline / evolution | Horizontal flex of dots + labels revealed with `v-click`, or Mermaid `timeline` |
| Code | Shiki block; use **Magic Move** when the same code evolves across steps (see below); line highlighting `{2,4|all}` for walkthroughs |
| Terminal commands | ` ```bash ` with `{monaco}` only if interactive editing is useful |
| Tables | Slim, borderless table via UnoCSS, or convert to cards if <= 4 rows |
| Math | KaTeX `$...$` |
| Embedded video / demo | `<Youtube id="..."/>` or `<iframe>` with `layout: iframe` |
| Closing slide | `layout: end` or `center` with a single sentence + contact, `transition: fade` |
| Speaker notes (HTML comments) | Keep as the **last** `<!-- -->` comment on the slide (Slidev notes) |
| `paginate`, header, footer | Drop, or move to a small global footer in `global-bottom.vue` only if truly needed (Apple decks are clean) |

## Image handling (must be flawless)

1. Place assets in `public/` (or `public/img/`) and reference as `/img/name.png`. Fix any relative Marp paths.
2. Never let an image stretch or crop unintentionally:
   - Layout images: `layout: image-right` with `image: /img/x.png` and `backgroundSize: contain` (use `cover` only for decorative photos where crop is fine).
   - Inline images: `<img src="/img/x.png" class="max-h-96 mx-auto object-contain rounded-2xl shadow-xl" />`
   - Image in a column: wrap in `<div class="h-full flex items-center justify-center">` and use `class="max-h-full max-w-full object-contain"`.
3. Translate Marp sizing (`![w:500]`) to `style="width:500px"` or utility classes (`w-96`), but prefer max-height constraints so nothing overflows the 16:9 canvas.
4. Rounded corners (`rounded-2xl`) + soft shadow (`shadow-2xl`) on screenshots to get the Apple look. Add a thin border for white-on-white screenshots.
5. After building, check each image slide visually (export to PNG) for overflow or clipping. Fix, don't ignore.

## Motion and transitions

- **Global transition:** `slide-left` is fine; use `fade` or `fade-out` for section changes and the closing slide; `view-transition` where the same element persists between slides (give it `style="view-transition-name: hero"` on both slides) for a magic "morph" effect.
- **In-slide animation:** prefer `v-click` / `<v-clicks>` for reveals, `v-after` for simultaneous ones, `v-motion` for entrance effects:
  ```html
  <div v-motion :initial="{ y: 40, opacity: 0 }" :enter="{ y: 0, opacity: 1, transition: { delay: 150 } }">
  ```
- **Magic Move** for evolving code (killer feature, use it whenever code changes over steps):
  ````md
  ````md magic-move
  ```ts
  const a = 1
  ```
  ```ts
  const a = 1
  const b = await call(a)
  ```
  ````
  ````
- **Emphasis:** `v-mark` (rough-notation) for underline/circle/highlight on key terms; use at most once or twice per slide.
- Keep motion subtle: 200-400 ms, no bouncing, no spinning. Motion should clarify order, never decorate.
- Do not animate every slide differently. Pick a vocabulary (slide-left for flow, fade for breaks, v-motion for hero entrances) and stick to it.

## Slide frontmatter syntax reminder

Each slide's config goes in a frontmatter block directly after the `---` separator:

```md
---
layout: image-right
image: /img/diagram.png
backgroundSize: contain
transition: fade
class: px-20
---

# Title

Short text
<!-- speaker notes here -->
```

Do not leave a stray `---` pair that creates empty slides.

## Content editing rules

- Preserve meaning and order of the original; condense wording aggressively. Titles become short claims, not topics ("RAG is not magic", not "About RAG").
- Never invent facts, figures or sources. If a slide lacks content for a visual, keep it text-only and flag it.
- Keep the original language of the deck (do not translate unless asked).
- Keep speaker notes; move long explanations from slide body into notes.

## Quality checklist before delivering

- [ ] `slidev build` passes with no warnings about missing images or layouts
- [ ] No slide has more than ~25 words of body text (excluding code)
- [ ] Every image fits inside the canvas, is not distorted, and has rounded corners/shadow where it is a screenshot
- [ ] Layout variety is deliberate: <= 6 distinct layouts across the deck
- [ ] At least one Magic Move, one `v-mark`, and one diagram *if* the content supports them (never forced)
- [ ] Transitions are consistent and subtle
- [ ] Section dividers exist and use the same style
- [ ] Notes preserved
- [ ] Final slide is clean and intentional

## Output

Deliver: `slides.md`, `style.css` (if needed), `package.json` snippet with dependencies, the `public/` asset list, and a 5-line summary of design decisions plus anything needing the user's review.