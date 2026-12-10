# SPEC input material

Reference material used as input for the requirements in `../SPEC.md`.

## `otf-project-canvas-en-reference.png`

- **What**: screenshot of page 2 of the English OTF Project Canvas PDF
  (the reference layout described in RS-3 and measured in RL-4).
- **Source**: <https://overthefence.com.de/project-canvas>
  (direct link: `https://overthefence.com.de/wp-content/download-canvas/OTF-ProjectCanvas_EN.pdf`,
  page 2, rendered at 60 dpi).
- **Used for**: RS-3 (informal reference), RL-4 (layout: six-column grid,
  header zones, purpose band, field placement, accent colors).
- **Rights**: © Over the Fence (overthefence.com.de). Stored solely as
  design reference input for this template's specification; the template
  does not copy its artwork or typefaces.

To re-generate: `pdftoppm -png -r 60 -f 2 -l 2 -singlefile OTF-ProjectCanvas_EN.pdf otf-project-canvas-en-reference`
