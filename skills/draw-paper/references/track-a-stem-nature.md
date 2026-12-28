# Track A: STEM / Natural Sciences & Engineering (`Nature` / `Science` / `Cell`)

Specification for publication-grade *Nature*, *Science*, *Cell*, *Nature Machine Intelligence*, IEEE, and CAS Zone 1 scientific and engineering figures.

## 1. Visual Philosophy & Color System (85 / 10 / 5 Nordic Slate & Terracotta)

Eliminate "AI dashboard / SaaS card" color blocks. Float elements directly on an infinite pure-white (`#FFFFFF`) canvas with 85% pure-white negative space, 10% fine line-art / structural slate, and 5% surgical terracotta focal accent:

- **Primary structure (10%)**: Deep Slate `#243B53`, Mid Slate `#486581`, Soft Slate `#8FA3B5` (core structures, primary data curves, line-art outlines, dendrograms).
- **Focal accent (5%)**: Desaturated Terracotta `#C85A3F`, Soft Terracotta `#DFA08E` (single active interface, hero method `Ours`, key finding, focal underline accent).
- **Secondary transition**: Muted Sage `#5F8D8B`, Dark Sage `#446E6C`, Soft Sage `#9AB7B5` (comparison baselines, secondary branches, right marginal profiles).
- **Tertiary & neutral**: Cool Mist `#9FB3C8`, Hatch Gray `#CBD5E1`, Hairline Border `#D2CDC4` (control groups, architectural hatching, residual skip paths).
- **Pure-white base (85%)**: Pure White `#FFFFFF` (canvas, transparent zoomed insets, floating mechanism space), Warm Alabaster `#F5F4F0` (subtle heatmap zero midpoint only).
- **Typography ink**: Primary Ink `#1F2933`, Muted Ink `#616E7C`.
- **Diverging colormap**: `#243B53` -> `#829AB1` -> `#F5F4F0` -> `#DFA08E` -> `#C85A3F`.
- **Airy pure-white sequential colormap**: `#FFFFFF` -> `#EDF2F7` -> `#C3D3E2` -> `#7B96B0` -> `#3E5C76` -> `#243B53`.
- **Forbidden**: Rounded outer container cards, solid dark banner headers, box-and-arrow text rectangles with left/bottom accent stripes, beige-filled inset boxes, neon colors, red-green pairs, rainbow/jet colormaps, and 3D statistical charts.

## 2. The 3D Matte + 2D Vector Hybrid Pipeline

1. **Cross-panel narrative closure & entity color lock**:
   - Design double-column composites (183 mm / `7.20-7.55 in`, `350-400 dpi` PNG + editable SVG/PDF) around a unified story (Panel `a` mechanism -> Panels `b-d` spatial, kinetic, and statistical validation).
   - Lock the exact same entity-to-color mapping across every panel (`Ours` = Terracotta, primary baseline = Deep Slate, secondary baseline = Sage, control = Cool Mist).
2. **Panel a: 3D Matte Ceramic Pipeline**:
   - Generate (`aspect_ratio: "16:9"`) with Blender / Cinema 4D matte porcelain and frosted glass PBR lighting, pure solid `#FFFFFF` background, locked `#243B53` / `#C85A3F` / `#C8D4E0` tones, and **strictly NO text, NO letters, NO numbers, NO arrows, NO frames**.
   - Load with `PIL`, crop tightly, snap near-white pixels (`>= 250`) to exact `255`, embed via `ax.imshow(..., interpolation='lanczos')` preserving exact aspect ratio, and overlay crisp vector Arial labels with `0.45-0.48 pt` hairline leader lines hitting exact 3D features.
3. **Precision 2D Vector Panels (`matplotlib` / `seaborn`)**:
   - Load `assets/nature_stem.mplstyle`: Arial/Helvetica sans-serif, `5-7 pt` body/tick text, `8-9 pt` bold upright lowercase panel tags (`a, b, c, d`), `0.50 pt` open L-axes, italicized statistical variables (`\mathit{n}`, `\mathit{P}`, `\mathit{r}`, `\mathit{Q}`, `\mathit{N}`).
   - **Trajectories & Rainclouds**: Multi-seed trajectories with light 95% CI washes (`alpha=0.06-0.10`), direct end-of-line or shoulder labels, pure-white transparent zoomed insets (`facecolor='#FFFFFF'`, open L-axes). Rainclouds use `alpha=0.14` half-violins with `0.75 pt` outlines, hollow circles for baselines vs. solid terracotta for `Ours`, slim IQR bars, white-ringed medians, and multi-level brackets with italic *P*.
   - **Slim Ablation Bars**: Use slim proportions (`height=0.34-0.40`, never `> 0.50` slabs) so embedded left-aligned category labels (`6.5-7.0 pt`) sit harmoniously; float individual run scatter dots cleanly above the bar's top edge so centerline `mean ± s.d.` error bars stay 100% unobstructed; wrap right-side delta labels (`6.2-6.5 pt`) in opaque white `bbox` masks where crossing reference lines.
   - **Hybrid Correlation Matrices & 2D Spatial Fields**: Upper-triangle proportional bubbles + lower-triangle exact values/stars, dual hierarchical dendrograms, module annotation strips, white interior-only seams, centered 2-line diagonal feature names. For 2D spatial fields, use airy pure-white sequential cmap + fine contours, 45-degree elbow callouts, crisp scale bar, and light top/right marginal profiles.
   - **Zero-Box Architecture Schematics (Anti-Flowchart Law)**: Never stack rectangular text cards. Replace every box with a domain-native geometric primitive (discrete token vector strips, offset attention-chord planes, Poincaré disks, SwiGLU hourglass silhouettes, logit probability spectra) + borderless aligned margin typography, joined by custom concave stealth arrowheads with 0-gap contact and straight entry stems (`>= 2.5x` arrowhead length).
   - **Taxonomies**: Full-width horizontal row guides, complexity/paradigm columns, and calibrated 0-100 lollipop plots.

## 3. Canonical Templates

See `templates/stem/` and `gallery/stem/`:
- `fig1_hybrid_mechanism_validation.py`
- `fig2_architecture_taxonomy.py`
- `fig3_ablation_correlation.py`
