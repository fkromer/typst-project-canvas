# typst-project-canvas
A Typst template for a Project Canvas.

## Development

The repository is a Typst package (see `typst.toml`). The example document
`template/project-canvas.typ` imports the template through the local package namespace,
so install the repository once before compiling:

```sh
mkdir -p ~/.local/share/typst/packages/local/project-canvas
ln -sfn "$PWD" ~/.local/share/typst/packages/local/project-canvas/0.1.0
```

Then:

```sh
# Make the bundled handwriting font (fonts/, Kalam, SIL OFL) available
cp fonts/*.ttf ~/.local/share/fonts/   # or pass --font-path fonts to typst

# Compile the example document
typst compile --root . template/project-canvas.typ

# Create a new project from the template (like end users would)
typst init @local/project-canvas:0.1.0 my-canvas
```

After a version bump in `typst.toml`, update the symlink accordingly.

## Design

The layout follows the OTF Project Canvas (see `SPEC.md` RS-3, RL-4):
header band with canvas title (orange), project title and metadata;
four-column grid (two wide outer, two narrow inner columns) with region
accent colors (yellow left, blue center, green right). The hand-drawn look
uses the bundled [Kalam](https://fonts.google.com/specimen/Kalam) typeface
(SIL Open Font License, see `fonts/LICENSE-Kalam.txt`) as a freely licensed
stand-in for the "Instant" family used in the original PDFs.
