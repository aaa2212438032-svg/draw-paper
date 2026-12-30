# Engine 1: PyCairo Native SVG / PDF / PNG (`svg-cs-architecture`)

Use for CS/AI zero-box system & model architectures needing crisp vector geometry, tensor slices, geometric routers, 2.5D FFN blocks, or downstream Figma/Illustrator editing. Zero browser runtime required.

## 1. Core Pipeline
- Load all dimensions, colors, line widths, and font families strictly from `references/themes.py` (`load_theme("cs-conf")` or `load_theme("stem-nature")`). Never hardcode hex colors inside scripts.
- Render directly via `cairo.SVGSurface` (vector master), `cairo.PDFSurface` (print vector), and `cairo.ImageSurface` scaled to exact `width_mm / 25.4 * dpi` pixels (`>= 350 DPI`, recommended `400 DPI`), stamped with PIL DPI metadata.

## 2. Zero-Box / Domain-Native Primitive Laws
- Replace every text rectangle with a domain primitive floating on `#FFFFFF`:
  - Inputs: discrete token vector cell strips (`x_1 ... x_L`).
  - Attention / Encoders: offset translucent parallelogram slices with token chords.
  - Routers: geometric Poincare disk / sparse fan with focal accent arcs.
  - Experts / MLPs: 2.5D stacked FFN blocks or bottleneck SwiGLU hourglass silhouettes.
  - Outputs: slim normalization hairline + calibrated logit probability spectrum bars.
- Place borderless 1-2 line editorial typography in an aligned outer margin column connected by hairline dotted ticks.
- Draw custom concave stealth arrowheads with `0` gap at node contact and straight entry stems `>= 2.5x` head length.

## 3. Reference Script
- `references/svg/cs_moe_arch_primitives.py`
