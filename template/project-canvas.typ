// Example document for the project-canvas template.
// Compile with:
//   typst compile --root . template/project-canvas.typ
//
// The template is resolved through the local package namespace; install the
// repository first (see README.md > Development).

#import "@local/project-canvas:0.1.0": from-data

// JSON-based data loading (SPEC RC-3), validated against
// template/project-canvas-0.1.0-schema.json (SPEC RD-0).
#let data = json("project-canvas.json")

#from-data(data)
