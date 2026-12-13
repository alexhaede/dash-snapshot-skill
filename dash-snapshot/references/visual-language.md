# Visual language: reference for the skill

*Sources: `~/_dash/docs/visual-design-manual.md` (founder direction, 8 Nov
2026), ADR 0018 and its amendment, and the Visual Intelligence spec §5–6.
Adapted for a Claude skill on 22 Nov 2026. Values marked **[tune]** are
starting points to refine with the owner by eye. Change only with the
owner's OK.*

The visual language is fixed. Layouts are not. It gives every page and deck
the same recognisable quality while the structure follows the case.
`assets/kit.html` shows each building block; it is a parts box, **not a
page to copy**.

## 1. Three qualities that define "premium"
- **Orientation by collections.** Material that is genuinely
  parallel sits in named rows. The row heading is the only explanation, and
  items are image-first. Scale differs between rows to signal what matters.
- **Focal hierarchy, low noise.** One idea per panel: a short
  headline, one short line, at most two actions. The subject dominates on a
  calm ground. Panels change ground and scale from one to the next, and
  nothing competes within a panel.
- **Premium imagery with substantial text.** The image fades into
  the reading surface, so picture and text become one piece. A small label,
  a large light headline, then a real paragraph. Longer reasoning is welcome
  when it reads as one calm column.

They are qualities, never layouts to copy, and combine differently per
case. Premium means clarity, craftsmanship and
visual intelligence. Simple is not an excuse for a text-heavy page.

**Premium is not gloss.** Gradients, glow, spotless illustrations and big
unsupported claims read as AI-made or as sales material, and a careful
reader then looks harder for what is left out. Real and specific beats
polished and generic. For bank and investor presentations, use the plain
register (§2c).

## 2. Imagery
**Integrated imagery is the default for significant surfaces** (the
opening, and the start of each major conclusion). Text placed *beside* an
image needs a reason, such as an image that must stay whole. Never lay out a
Word-style block of text next to a picture.

Three forms, chosen by meaning:
1. **Text on the image, with a fade.** For short, strong ideas: the opening,
   a key conclusion.
2. **Text on a calm area of the image**, needing no overlay.
3. **The image fades into a reading column.** For substantial reasoning.

### Text over images: the fade
1. If the image has a calm area, put the text there with no overlay.
2. Otherwise a **dark neutral, semi-transparent layer** is strongest behind
   the text and **fades smoothly into the picture** from that side. The
   whole text block stays inside the strong part.
3. Composition marks the focal subject, and the text goes on the opposite
   side. The fade must never cover the subject.
4. **Contrast:** at least 4.5:1 for normal text and 3:1 for large text,
   measured against what sits behind the text. If it falls short, strengthen
   the layer up to a ceiling. If the ceiling is reached, or the layer would
   cover the subject, move the text beside the image.
5. Never put an overlay on charts, diagrams, or images that contain text or
   figures.
6. The image fills its frame and is never enlarged much beyond its real
   resolution.

**Approved values (owner OK, 23 Nov 2026, on a busy test photo):**
- Strength: 90% at the edge, 84% across the text block (to about 36% of
  the width).
- Fade: eased falloff to 60% at 52%, 30% at 64%, 8% at 76%, and clear by 86%
  of the width.
- One shared fade for pages and slides (`--fade-side` in `assets/kit.html`).
- Colour: a deep neutral with a faint cool tint (about `#0d1417`), never
  pure black.
- Text: white at 100%, with secondary text at about 80%.
- **On a phone**, text usually sits at the bottom, so the fade runs from the
  bottom upwards instead of from the side.

### Where images come from (skill constraints)
1. **First choice: the user's own files.** Extract photos from their decks
   and PDFs with code, downscale to about 1600 px wide, and embed them in
   the page.
2. **Never present an invented or stock image as theirs.** The skill
   cannot generate images, and claude.ai pages may block outside image
   links.
3. **No suitable photo?** Look for a real screenshot or scan of the
   business in their files (product, app, website, shop, price list, order
   sheet). Show it as it is, in a plain frame. Real and imperfect reads as
   more honest than polished and invented.
4. **Still nothing?** Use a typographic surface: a large headline on a
   flat, solid ground. No gradients: soft gradients are one of the most
   common tells of an AI-made page. Never leave an empty image slot.
5. Diagrams and charts are drawn in code (SVG). They are never images with
   text baked in.
6. **AI-generated images in the user's files:** they come last. Ask once
   before using them, and offer a real screenshot as the alternative. If
   used, each carries a small "Illustration" tag on the image itself.
7. **Photos the user sends in the chat:** never drop one without asking. If
   it may not show their business, ask before building (SKILL.md step 2).
   A photo of their customers' world is fine when its caption says so.

## 2a. The page frame
- **Scroll with a storyline sidebar** (`assets/shell.html`). On Mac and
  iPad, a quiet sidebar on the left lists the chapters under four headings:
  Why we exist, What we found, Your choices, Open questions. The current
  chapter is highlighted, with a thin progress line.
- **On iPhone**, a slim top bar shows where the reader is ("3 of 8 · The
  margins are falling"), and **Contents** opens the same list as a sheet from the
  bottom.
- **Chapters open short** (headline, 2–3 lines, one key visual). The depth
  sits behind "Show reasoning and evidence".
- **Print and PDF** unfold everything and hide the navigation. A quiet
  "Present or save" button sits at the foot of the sidebar ("Share" in the
  iPhone bar). It offers "Make a presentation…" (which starts the guided
  presentation via the chat) and "Save this page as PDF".

## 2b. Their own character
Every page uses the same rules, but it should look like *their* business,
not like one house style.
- **Accent from their brand.** When the files show a logo or a clear brand
  colour, use it as `--accent` (light mode), with a lighter variant for
  dark mode. Check it: at least 3:1 against the ground for labels and
  lines, and 4.5:1 wherever it colours body-size text; darken or lighten
  it until it passes. It must not clash with the four label colours (a
  brand red, for example, moves away from the *unknown* red). No brand
  colour in the files: keep the default.
- **Their photos as they are.** Uneven light, a cluttered workshop, a
  phone snapshot: that is what makes it theirs. Crop and downscale; never
  filter, retouch or tint.
- **Never inherit template gloss.** A deck's gradients, glow effects,
  illustrations and stock icons are its template, not their character.
  Take the colour and the real pictures; leave the rest.

## 2c. The plain register (bank and investor presentations)
A bank or an investor reads the deck to find what could go wrong. A deck
that looks like a working document earns more trust than one that looks
like a brochure. The plain register keeps every rule above and changes
only the surface:
- **Light ground** on every slide without a photo, in light and dark mode
  (it will often be printed or forwarded).
- **Real photos sit on one side with the fade** (owner's choice, 9 Dec
  2026): the photo takes the right part of the slide (about 60%), its edge
  fades into the grey, and the text sits on the grey side. The text may
  touch the faded edge, never the clear part of the photo, and the photo
  never fills the whole slide (`.slide.img.side` in the kit). On a phone
  the photo sits on top and fades into the text below. Add a small caption
  on the photo: what it is, when if known.
  Only real photos; never AI images in these decks.
- **Screenshots and scans** (a price list, an order screen) sit in a plain
  frame beside the text instead, because they must stay whole to be read
  (`.slide.evidence` in the kit).
- **No typographic hero surfaces.** Titles on light slides are slightly
  smaller and set in the ink colour; the accent is kept for figures and
  lines.
- **Figures and gaps carry the weight:** tables and the "what we still
  need to prove" slide get full slides, not footnotes.
- Labels, gap notes and the evidence layer are unchanged.

Set it with `data-register="plain"` on the deck's `<html>` element. Team
and partner decks keep the standard register unless the user asks.

## 3. Type, colour, space [tune]
- **Type:** the system sans (SF Pro on iPhone and Mac; Inter where
  available).
  - Headlines are large, light to regular in weight, with tight letter
    spacing.
  - Small uppercase labels with wide tracking introduce each idea.
  - Body text is 17–19 px, in a single column of at most about 68
    characters.
- **Colour:** calm neutral grounds (warm off-white, deep near-black), one
  accent, and the four label colours. Nothing else competes.
- **Space:** generous whitespace. Scale varies on purpose: one dominant
  element per surface.
- **Light and dark** both work. The page follows the device setting.
- **Phones:** content reads well at iPhone width, with no sideways scroll
  and a 16 px minimum side margin.

## 4. Representation: an open repertoire
Pick the form from what the information *is*: its purpose, structure,
number of things, time, comparison, uncertainty and narrative role. Never
pick it from the source format or a fixed mapping ("metric → card").

The repertoire:
- editorial typography and prose;
- a single figure or a small cluster of figures;
- tables, comparisons and time series;
- waterfalls and bridges;
- scatter and positioning maps;
- the whale curve;
- value flows, process and dependency diagrams;
- timelines;
- photographic stories;
- or no visual at all, when prose alone is just as clear.

Diagrams follow these rules:
- **Open with what it shows** and why it matters here, in business language.
- **Never explain how to operate the graphic.**
- **Readable without clicking.** Clicking is only for evidence.
- **One quiet surface:** hairlines and one accent.

## 5. Fixed integrity elements (always present, always the same look)
- **Labels on every material claim:** known / estimated / assumed /
  unknown, with one label per claim.
  - In running prose: a light coloured dot after the claim (the shell's
    style), so sentences stay calm.
  - Full pill: on headline figures, table cells and every row of a
    comparison.
  - One small colour key on the page.
- **Gap note:** where something is missing, said in business language,
  with the question that would close it.
- **Evidence layer:** source and reasoning sit one tap away, never in the
  prose. Page prose never says "your files" or "slide 4 says".

## 6. Anti-patterns (fail the founder test)
- Reads like a document with a picture next to it.
- Equal-weight card grids as the page's grammar.
- Category headings ("Customers", "Performance") instead of conclusions.
- Long sentences pasted into a headline. Headlines run about 5–10 words;
  the full wording goes below.
- The user's words pasted as a block quote ("in our own words"). Reflect
  their meaning instead; the exact wording lives in the world file.
- Captions that cite files or slides.
- The same structure for different businesses.
- Decoration that carries no meaning.
- Text over a busy area of an image without the fade.
- A pill after nearly every sentence (label noise).
- Dotted underlines under very large figures (the dots scale up; use the
  pill only).
- Mixed number formats in one chart or table ("−€37" next to "−€13k").
- Mixed time grains on one axis (a half-year bar among quarters).
- On a phone, slide titles smaller than the body text.
- Mixed voice ("our volume" next to "the venture").
- One endless scroll with no way to see the page's logic.
- A deck's template gloss carried over (gradients, glow, illustrations).
- Glossy claims from the sources stated as fact ("market-leading") without
  a figure behind them.
- Wording that fails the check in `plain-language.md` §2.
- A bank or investor deck in the standard register without a reason.

## 7. Still to define with the owner
- Exact type sizes and weights.
- The default accent colour (used when the files show no brand colour).
- How the overlay tint relates to the accent.
- Image treatment (crop, consistency, minimum quality).
- Motion.
- Whether a light _dash mark appears on the page.
