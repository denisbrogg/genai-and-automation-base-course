---
name: drawio-ai-course-style
description: >-
  Create draw.io diagrams, schemas, architectures, flows, workflows, and
  comparisons for generative AI, agents, and automation course slides or
  materials. Activate for requests mentioning diagram, schema, draw.io,
  architecture, flow, agent, or workflow.
---

# Draw.io Course Diagrams

Create editable diagrams for the course using the configured draw.io MCP
integration. Let draw.io's built-in themes and styling provide the visual
design. Do not prescribe a palette, font system, shape system, or custom
graphic style, and do not override the tool's theme without an explicit user
request.

## Workflow

1. Determine the concept, intended message, and target slide or lesson from the
   request and available course context. If the intended message or destination
   is unclear, ask one focused question.
2. Keep the diagram accurate to the course content and the user's requested
   language. Use concise labels and include only concepts needed to communicate
   the message.
3. Use native mxGraph XML. If the XML reference has not already been obtained
   in this conversation, call `drawio-get_drawio_reference` with
   `format: "xml"`. Then call `drawio-create_diagram` with the complete XML in
   its `xml` argument. Do not substitute another diagram format or invent
   draw.io tool names.
4. Save the editable XML and a PNG export in the current lesson's `imgs/`
   folder. Name both files with the same lowercase, hyphenated target-slide
   title: `<slide-title>.xml` and `<slide-title>.png`. Export the PNG from the
   created diagram using the available draw.io export controls. Verify both
   files exist; if PNG export is unavailable, state that clearly rather than
   claiming the image was saved.
5. If the user asks to include the diagram in the presentation, add a Markdown
   image reference to the target slide, using a path relative to its
   `slides.md`. Place it with the slide content before the next slide
   separator, and avoid duplicating an existing reference.
6. Confirm the XML, image, and any presentation reference use matching
   slide-title basenames and paths.
