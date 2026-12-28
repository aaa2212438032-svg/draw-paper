# STEM / Natural Sciences & Engineering Module (`v0.1.0-stem`)

Encapsulated specification for publication-grade *Nature*, *Science*, *Cell*, *Nature Machine Intelligence*, IEEE, and CAS Zone 1 scientific & engineering figures.

## 1. Locked Visual Philosophy & Color System (85 / 10 / 5 Nordic Slate & Terracotta)

Eliminate "AI dashboard / SaaS card" color blocks. Float elements directly on an infinite pure-white (`#FFFFFF`) canvas with 85% pure-white negative space, 10% fine line-art / structural slate, and 5% surgical terracotta focal accent:

- **Primary structure (10%)**: Deep Slate `#243B53`, Mid Slate `#486581`, Soft Slate `#8FA3B5` (core structures, primary data curves, line-art outlines, dendrograms).
- **Focal accent (5%)**: Desaturated Terracotta `#C85A3F`, Soft Terracotta `#DFA08E` (the single active interface, hero method `Ours`, key finding, focal underline accent).
- **Secondary transition**: Muted Sage `#5F8D8B`, Dark Sage `#446E6C`, Soft Sage `#9AB7B5` (comparison baselines, secondary branches, right marginal profiles).
- **Tertiary & metallic neutral**: Cool Mist `#9FB3C8`, Hatch Gray `#CBD5E1`, Hairline Border `#D2CDC4` (control groups, architectural hatching, residual skip paths).
- **Pure-white base (85%)**: Pure White `#FFFFFF` (canvas, transparent zoomed insets, floating mechanism space), Warm Alabaster `#F5F4F0` (only as subtle heatmap zero midpoint or light backing when needed).
- **Typography ink**: Primary Ink `#1F2933`, Muted Ink `#616E7C`.
- **Diverging colormap**: `#243B53` -> `#829AB1` -> `#F5F4F0` -> `#DFA08E` -> `#C85A3F`.
- **Airy pure-white sequential colormap**: `#FFFFFF` -> `#EDF2F7` -> `#C3D3E2` -> `#7B96B0` -> `#3E5C76` -> `#243B53` (prevents heavy dark square blocks in 2D spatial fields).
- **Forbidden**: Rounded outer container cards, solid dark banner headers on top of diagrams, box-and-arrow / text-in-rectangle flowcharts (e.g., stacking rectangular cards with left accent stripes, thick top/bottom bars, or multi-line prose inside boxes), beige-filled inset boxes, neon/fluorescent colors, direct red-green pairs, rainbow/jet colormaps, and 3D statistical charts.

## 2. The 3D Matte + 2D Vector Hybrid Pipeline

1. **Cross-panel narrative closure & entity color lock**:
   - Design double-column composites (183 mm, e.g., `7.55 × 5.30 in`, 350 dpi PNG + editable SVG/PDF) around a unified scientific story (Panel **a** 3D mechanism/architecture -> Panels **b–d** spatial, kinetic, and statistical validation).
   - Lock the exact same entity-to-color mapping across every panel (`Ours` = Terracotta, primary baseline = Deep Slate, secondary baseline = Sage, control = Cool Mist).

2. **Panel a — 3D Matte Ceramic Pipeline (for physical/bio/materials/hardware/AI mechanisms)**:
   - Call image generation (`aspect_ratio: "16:9"`) with explicit **Blender / Cinema 4D matte ceramic / frosted glass PBR lighting**, **pure solid `#FFFFFF` background**, locked `#243B53` / `#C85A3F` / `#C8D4E0` tones, and **strictly NO text, NO letters, NO numbers, NO arrows, NO frames**.
   - Load in Python (`PIL`), crop tightly, snap near-white pixels (`>= 250`) to exact `255` for seamless pure-white canvas blending, embed via `ax.imshow(..., interpolation='lanczos')` preserving exact aspect ratio, and overlay crisp vector Arial labels with `0.45–0.48 pt` hairline leader lines pointing precisely to each 3D feature.

3. **Precision 2D Vector Specifications (`matplotlib` / `seaborn`)**:
   - **Print Typography**: Global Arial/Helvetica sans-serif, 5–7 pt body/tick text, 8–9 pt bold upright lowercase panel labels (`a, b, c, d`), `0.50 pt` open L-axes, and **strictly italicized statistical variables** (`\mathit{n}`, `\mathit{P}`, `\mathit{r}`, `\mathit{Q}`, `\mathit{N}`) with upright numbers and units.
   - **Statistical Trajectories & Rainclouds**: Realistic multi-seed trajectories with light 95% CI washes (`alpha=0.06–0.10`), direct end-of-line or curve-shoulder labels (zero floating legend boxes), and **pure-white transparent zoomed insets** (`facecolor='#FFFFFF'`, open L-axes) placed in open curve-free pockets. For rainclouds, use airy `alpha=0.14` half-violin washes with crisp `0.75 pt` outlines, hollow circles for controls/baselines vs. solid terracotta for `Ours`, slim IQR bars, white-ringed medians, multi-level brackets with italic *P*, and statistical test footnotes.
   - **Slim Ablation Bars**: Use **slim, airy bar proportions (`height=0.34–0.40`, never chunky `> 0.50` slabs)** so left-aligned category labels (`6.5–7.0 pt`) embedded inside bars fill ~50–60% of bar height harmoniously; float individual run scatter dots cleanly **above the slim bar's top edge** so centerline `mean ± s.d.` error bars are 100% unobstructed; add a dashed full-model vertical baseline and wrap proportional right-side delta labels (`6.2–6.5 pt`) in opaque white masks (`bbox`) where crossing reference lines.
   - **Zero-Redundancy Hybrid Correlation Matrices & 2D Spatial Fields**: Upper-triangle proportional bubbles + lower-triangle exact values/stars, dual hierarchical dendrograms, module annotation strips, white interior-only seams, and centered 2-line diagonal feature names (omitting redundant y-axis labels). For 2D spatial fields, use the airy pure-white-base sequential colormap + fine slate contour lines, 45° elbow callouts into open corners, a crisp scale bar, and light line-art top/right marginal profiles.
   - **Zero-Box Architecture Schematics (Anti-Flowchart Law)**: NEVER draw system/model architectures as stacked rectangular text cards. Replace every box with a **domain-native geometric primitive** floating on `#FFFFFF` (discrete token vector strips, offset attention-chord slices, Poincaré disks / geodesic fans, SwiGLU bottleneck hourglass silhouettes, logit probability spectra) + **borderless aligned margin typography** outside the geometry, connected via custom concave stealth arrowheads with 0-gap contact and straight entry stems (`>= 2.5×` arrowhead length).
   - **Taxonomies**: Full-width horizontal row guides, complexity/paradigm tag columns, and calibrated 0–100 lollipop plots instead of unscaled progress bars.

## 3. Reference Examples

See `examples/stem_ai_paper/` for reproducible scripts and 350 dpi reference renders:
- `fig1_hybrid_mechanism_validation.py` — 3D Matte Ceramic + 2D Vector 4-Panel Composite
- `fig2_architecture_taxonomy.py` — Zero-Box Geometric Architecture + *Nature Reviews* Taxonomy & Lollipops
- `fig3_ablation_correlation.py` — Slim Ablation Bars + Zero-Redundancy Hybrid Correlation Matrix
