---
name: nature-figure-design
description: Design and generate publication-grade Nature, Science, Cell, and CAS Zone 1 academic paper figures across all disciplines (3D/2D hybrid multi-panel composites, statistical plots, model/system architectures, conceptual taxonomies, 3D matte mechanism cutaways, heatmaps, and spatial fields). Use whenever the user asks to draw, design, refine, or generate academic paper figures, Nature-style plots, 3D scientific schematics, architecture diagrams, or multi-panel publication composites.
---
# nature-figure-design

## Summary

Produce cross-disciplinary, 98-point *Nature* / *Science* / *Cell* / CAS Zone 1 main-journal scientific figures using an **85/10/5 pure-white de-blocked editorial visual system** (Nordic Slate & Terracotta), a **3D Matte + 2D Vector Hybrid Pipeline** for multi-panel composites, strict print typography, and mandatory pixel-level pre-delivery inspection.

## When to Use

- The user asks to draw, generate, or refine academic paper figures, *Nature*-style charts, 3D mechanism cutaways, or top-tier journal multi-panel composites.
- The user needs statistical plots, system/model architectures, structured *Nature Reviews* taxonomies, 3D exploded/cutaway schematics, hybrid correlation matrices, or 2D spatial fields.
- The user wants to turn real paper data, method descriptions, or rough drafts into publication-ready 350 dpi PNG + editable SVG/PDF figures.

## Locked Visual Philosophy & Color System (85 / 10 / 5 Nordic Slate & Terracotta)

Eliminate "AI dashboard / SaaS card" color blocks. Float elements directly on an infinite pure-white (`#FFFFFF`) canvas with 85% pure-white negative space, 10% fine line-art / structural slate, and 5% surgical terracotta focal accent:

- **Primary structure (10%)**: Deep Slate `#243B53`, Mid Slate `#486581`, Soft Slate `#8FA3B5` (core structures, primary data curves, line-art outlines, dendrograms).
- **Focal accent (5%)**: Desaturated Terracotta `#C85A3F`, Soft Terracotta `#DFA08E` (the single active interface, hero method `Ours`, key finding, focal underline accent).
- **Secondary transition**: Muted Sage `#5F8D8B`, Dark Sage `#446E6C`, Soft Sage `#9AB7B5` (comparison baselines, secondary branches, right marginal profiles).
- **Tertiary & metallic neutral**: Cool Mist `#9FB3C8`, Hatch Gray `#CBD5E1`, Hairline Border `#D2CDC4` (control groups, architectural hatching, residual skip paths).
- **Pure-white base (85%)**: Pure White `#FFFFFF` (canvas, transparent zoomed insets, floating mechanism space), Warm Alabaster `#F5F4F0` (only as subtle heatmap zero midpoint or light backing when needed).
- **Typography ink**: Primary Ink `#1F2933`, Muted Ink `#616E7C`.
- **Diverging colormap**: `#243B53` -> `#829AB1` -> `#F5F4F0` -> `#DFA08E` -> `#C85A3F`.
- **Airy pure-white sequential colormap**: `#FFFFFF` -> `#EDF2F7` -> `#C3D3E2` -> `#7B96B0` -> `#3E5C76` -> `#243B53` (prevents heavy dark square blocks in 2D spatial fields).
- **Forbidden**: Rounded outer container cards, solid dark banner headers on top of diagrams, **box-and-arrow / text-in-rectangle flowcharts (e.g., stacking rectangular cards with left accent stripes, thick top/bottom bars, or multi-line prose inside boxes)**, beige-filled inset boxes, neon/fluorescent colors, direct red-green pairs, rainbow/jet colormaps, and 3D statistical charts.

## Core Workflow: The 3D Matte + 2D Vector Hybrid Pipeline

1. **Plan cross-panel narrative closure & entity color lock**:
   - Design multi-panel composites (183 mm double-column, e.g., `7.55 × 5.30 in`, 350 dpi PNG + editable SVG/PDF) around a unified scientific story (Panel **a** 3D mechanism/architecture -> Panels **b–d** spatial, kinetic, and statistical validation).
   - Lock the exact same entity-to-color mapping across every panel (`Ours` = Terracotta, primary baseline = Deep Slate, secondary baseline = Sage, control = Cool Mist).

2. **Render Panel a via 3D Matte Ceramic Pipeline (for physical/bio/materials/hardware mechanisms)**:
   - Call image generation (`aspect_ratio: "16:9"`) with explicit **Blender / Cinema 4D matte ceramic / frosted glass PBR lighting**, **pure solid `#FFFFFF` background**, locked `#243B53` / `#C85A3F` / `#C8D4E0` tones, and **strictly NO text, NO letters, NO numbers, NO arrows, NO frames**.
   - Load the generated image in Python (`PIL`), crop tightly to remove outer margins/corner marks, snap near-white pixels (`>= 250`) to exact `255` for seamless pure-white canvas blending, embed via `ax.imshow(..., interpolation='lanczos')` preserving exact aspect ratio, and overlay crisp vector Arial labels with `0.45-0.48 pt` hairline leader lines pointing precisely to each 3D feature.
   - For pure 2D vector mechanisms or architectures (when 3D is not appropriate), draw directly on pure white using fine outlines + architectural diagonal/cross hatching (`hatch='////'` or `'xxxx'`) rather than heavy solid color slabs.

3. **Render Panels b–d via Precision 2D Vector Python (`matplotlib` / `seaborn`)**:
   - **Print Typography**: Global Arial/Helvetica sans-serif, 5–7 pt body/tick text, 8–9 pt bold upright lowercase panel labels (`a, b, c, d`), `0.50 pt` open L-axes, and **strictly italicized statistical variables** (`\mathit{n}`, `\mathit{P}`, `\mathit{r}`, `\mathit{Q}`, `\mathit{N}`) with upright numbers and units.
   - **Statistical Trajectories & Rainclouds**: Realistic multi-seed trajectories with light 95% CI washes (`alpha=0.06-0.10`), direct end-of-line or curve-shoulder labels (zero floating legend boxes), and **pure-white transparent zoomed insets** (`facecolor='#FFFFFF'`, open L-axes). For rainclouds, use airy `alpha=0.14` half-violin washes with crisp `0.75 pt` outlines, hollow circles for controls/baselines vs. solid terracotta for `Ours`, slim IQR bars, white-ringed medians, multi-level brackets with italic *P*, and statistical test footnotes.
   - **Ablation Bars**: Use **slim, airy bar proportions (`height=0.34–0.40`, never chunky `> 0.50` slabs)** so left-aligned category labels (`6.5–7.0 pt`) embedded inside bars fill ~50–60% of the bar height harmoniously without looking tiny inside oversized rectangles; float individual run scatter dots cleanly **above the slim bar's top edge** so `mean ± s.d.` centerline error bars are 100% unobstructed; add a dashed full-model vertical baseline, and wrap proportional right-side delta labels (`6.2–6.5 pt`) in opaque white masks (`bbox`) where crossing reference lines.
   - **Hybrid Heatmaps & 2D Spatial Fields**: Use zero-redundancy upper-triangle proportional bubbles + lower-triangle exact values/stars, dual hierarchical dendrograms, module annotation strips, white interior-only seams, and diagonal feature names (omitting redundant y-axis labels). For 2D spatial fields, use the airy pure-white-base sequential colormap + fine slate contour lines, 45-degree elbow callouts into open corners, a crisp scale bar (`10 μm` / `2 nm`), and light line-art top/right marginal profiles.
   - **Architectures & Schematics (Zero-Box / Anti-Flowchart Law)**: NEVER draw system or model architectures as stacked rectangular text cards connected by arrows (that reads like PowerPoint / Mermaid / SaaS UI). Instead, follow *Nature* / DeepMind visual-primitive rules:
     - **Replace every text box with a domain-native geometric primitive** floating directly on `#FFFFFF`: e.g., discrete token vector strips/matrices for inputs; stacked translucent/offset slices or attention-chord grids for encoders; an actual Poincaré disk / geodesic fan / manifold mesh for geometric routers; bottleneck hourglass/trapezoid silhouettes for FFN/MLP experts; mini logit probability spectrum bars for output heads; delicate borderless equation callouts for auxiliary losses.
     - **Typography outside, geometry inside**: Keep geometric primitives clean and free of multi-line prose. Place concise 1–2 line borderless editorial titles + math formulas in an aligned left/right margin column (or beside each primitive with `0.45 pt` hairline ticks), never wrapped in rectangular frames or left-bar callout cards.
     - **Precision connectors**: Use custom concave stealth arrowheads anchored with 0-gap contact and generous straight entry stems (`>= 2.5x` arrowhead length), shared vertical trunk spines, and hairline dashed skip paths.
   - **Taxonomies**: Use full-width horizontal row guides, complexity/paradigm tag columns, and calibrated 0–100 lollipop plots instead of unscaled progress bars.

4. **Mandatory Pre-Delivery Pixel Audit**:
   - ALWAYS inspect every rendered PNG visually before delivery. Check that every 3D callout pointer hits the exact 3D surface/layer, zero labels overlap curves/insets/borders, no distributions are clipped at axis limits, and scatter dots do not obscure error bars. Fix and re-verify before presenting to the user.

## Gotchas

- Wrapping mechanisms in rounded UI cards, rectangular text boxes with left/bottom accent bars, or solid dark banner headers immediately makes figures look AI-generated; replace every text box with a domain-native geometric primitive (vector strips, chord slices, Poincaré disks, FFN hourglasses, logit spectra) floating on pure white `#FFFFFF` with borderless margin typography.
- Never put text inside image generation prompts for scientific figures; always render pure zero-text 3D matte visuals and add razor-sharp vector Arial labels in Python.
- End-of-line curve labels collide when curves decay toward zero together; place direct labels cleanly near separated curve shoulders/peaks when tails converge.
- Always snap near-white (`>= 250`) background pixels of embedded 3D renders to pure `255` so zero faint bounding rectangle appears against the pure-white figure canvas.
