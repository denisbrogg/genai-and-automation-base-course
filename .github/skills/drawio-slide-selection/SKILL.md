---
name: drawio-slide-selection
description: >-
  Create and include a draw.io visual from the current IDE selection, especially
  when it contains a course slide title and comments describing the desired
  visual. Activate when the user asks to diagram, visualize, or add an image
  based on the selected slide or selection.
---

# Draw.io Visual from Slide Selection

Turn the current IDE selection into an editable course diagram and include it
in the selected slide. Use draw.io's built-in themes and styling; do not define
a custom palette, font system, shape system, or graphic style unless the user
explicitly requests one.

## Read the selection

1. Use the IDE selection context supplied with the user's request. It commonly
   contains a Markdown slide heading followed by HTML comments describing the
   intended visual.
2. Treat the heading as the target slide title and the adjacent comments as
   the visual brief. Read the surrounding `slides.md` content when needed to
   understand the slide's lesson and where its next slide separator occurs.
3. Translate the comment into a faithful visual. Do not copy instructional
   comments into the diagram or add unsupported facts. Keep labels in the
   language of the slide.
4. If the IDE selection is missing or does not identify a slide and visual
   brief unambiguously, ask the user to select or provide the relevant heading
   and comments. Do not use draw.io's `get_selection` for this: that tool reads
   selected cells in a draw.io diagram, not selected source text.

## Create and include the visual

1. Use native mxGraph XML and let draw.io supply its built-in theme. If the XML
   reference has not already been obtained in this conversation, call
   `drawio-get_drawio_reference` with `format: "xml"`. Then call
   `drawio-create_diagram` with the complete XML in its `xml` argument.
2. Save the editable XML and a PNG export in the selected lesson's `imgs/`
   folder, using the slide heading as the shared lowercase, hyphenated
   basename: `<slide-title>.xml` and `<slide-title>.png`. Export through the
   available draw.io controls. Do not claim both files are saved unless they
   can be verified; report if PNG export is unavailable.
3. Add a Markdown image reference such as
   `![Brief description](imgs/<slide-title>.png)` to the selected slide in
   `slides.md`. Place it after the comment brief and before the next `---`
   slide separator. Use the path relative to `slides.md`.
4. Preserve all unrelated slide content and existing user edits. Avoid adding
   a duplicate image reference; update an existing reference only when
   replacing that slide's diagram.
5. Verify the XML, PNG, and Markdown reference share the same slide-title
   basename and that the image path resolves from `slides.md`. Report any
   export or write operation that could not be completed.
