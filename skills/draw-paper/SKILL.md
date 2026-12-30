---
name: draw-paper
description: Orthogonal 4-Engine x 4-Theme publication figure system for STEM, CS conferences, and English/Chinese HSS top journals. Zero-card editorial design, JSON single-source themes, environment doctor, and automated hard-gate auditing.
---
# draw-paper (`v2.1.0-engine-theme`)

Orthogonal **Engine (how to draw) x Theme (journal visual skin)** publication figure system.

## 1. Reading Budget & Scope
- Per task, read **at most 3 spec files**: `SKILL.md` + **1** `engines/*.md` + `themes/presets.md`.
- Machine-readable truth lives strictly in `references/themes.json` (synced via `scripts/sync_themes.py` into `references/themes.py` and `references/tikz/draw_paper_themes.tex`).

## 2. Six Global Anti-AI Iron Laws
1. **No Title+Subtitle SaaS Cards**: Float geometry directly on pure `#FFFFFF`. Never draw rounded UI cards, colored callout banners, text-in-a-box flowcharts with left/bottom accent stripes, rounded pill/capsule badges, or `> 3`-row floating legend boxes (use direct inline labeling instead).
2. **No Redundant Badges or Subtitles**: Omit decorative corner tags, redundant figure subtitles, and floating legend boxes when direct curve/node labeling works.
3. **No `1./2./3.` Underlined Stage Banners**: Use spatial flow, hairline alignment, or subtle grayscale hierarchy instead of numbered PowerPoint stage headers.
4. **Strict 1:1 Physical Print Width**: Create every figure at the target journal's exact mm/cm width (`themes.json`). Never shrink oversized canvases to fit.
5. **Visual Operators Over Raw Code**: Visualize core mathematical verbs as geometric/tensor operations (slices, projections, geodesic fans, hourglasses). Strictly forbid raw code variables and unformatted underscores (`f_res`, `U_L`, `softmax(...)`) inside figures; typeset proper math notation (`$f_{\mathrm{res}}$`, `$U_L$`) only where needed.
6. **Physical & Structural Fidelity**: Never draw physically meaningless decorative wavy lines. For multi-particle, electrode, or lattice structures, generate coordinates programmatically in Python (e.g., dense packing or Bravais lattices) instead of copy-pasting identical textures.

## 3. Redesigning Existing AI-Like Figures (5-Step Red-Pen Protocol)
When upgrading an existing draft or AI-looking figure, strictly execute in order:
1. **Critique (挑毛病)**: Red-pen every card box, pill badge, raw code string, color clutter, and hierarchy failure.
2. **Lock Rules (定规矩)**: Select exact `Engine x Theme`, print width, and entity color lock from `themes.json`.
3. **Build Geometry / 3D (搭结构/3D)**: Construct zero-box geometric primitives (Engine 1/2) or lock a zero-text 3D matte base (Engine 4).
4. **Apply Restrained Color (上克制色)**: Enforce 85/10/5 or monochrome grayscale with a single focal accent.
5. **Overlay Vector Labels (写矢量标注)**: Add crisp aligned margin typography, hairline pointers, and unified panel tags.

## 4. Engine x Theme Routing & Legal Whitelist

| Theme | Print Width | Visual Skin & Subpanels | Allowed Engines |
| :--- | :--- | :--- | :--- |
| `stem-nature` | 183 / 89 mm | 85/10/5 Nordic Slate & Terracotta, bold lowercase `a, b` | **Engine 1, 2, 3, 4** |
| `cs-conf` | 175 / 85 mm | Cool slate-blue + warm orange/teal accent, `(a), (b)` | **Engine 1, 2, 3** (no Engine 4 unless Nature/Science subjournal) |
| `hss-en` | 16.0 / 8.5 cm | Termes/Times serif, academic navy/grayscale + single accent | **Engine 2, 3** (no Engine 4) |
| `hss-zh` | 13.5-15.5 cm | Noto Serif/Sans CJK SC + Termes, **pure monochrome grayscale**, `（a）,（b）` | **Engine 2, 3 ONLY** (strictly NO Engine 4, NO color/AI blue) |

**Engines (`engines/*.md`)**:
- **Engine 1** (`engines/svg-cs-architecture.md`): Pure PyCairo native SVG/PDF/PNG for CS/AI zero-box architectures.
- **Engine 2** (`engines/tikz-hss-and-math.md`): Pure LaTeX + TikZ for HSS mechanisms, DAGs, MSEM, Gioia, genealogy, networks, and math-heavy schematics.
- **Engine 3** (`engines/py-statistical-plots.md`): Python Matplotlib/Seaborn for all numerical/statistical plots (strictly forbidden for conceptual architectures).
- **Engine 4** (`engines/hybrid-3d-matte.md`): 100% zero-text 3D matte base + Python vector callout overlay.

## 5. Tie-Breaker Arbitration (4 Rules for Borderline Figures)
1. **Numerical axes, error bars, CIs, or regression coefficients** -> MUST use **Engine 3** (never hand-draw data axes in SVG/TikZ).
2. **Dense math notation, strict orthogonal routing, or Chinese academic typography** -> MUST use **Engine 2** (TikZ).
3. **Tensor slices, routers, 2.5D FFN blocks, or Figma/Illustrator-editable CS/AI schematics** -> MUST use **Engine 1** (PyCairo SVG).
4. **Mixed architecture + empirical composite** -> NEVER force into one engine. Split panels (`a` in Engine 1/2, `b` in Engine 3), assemble at exact physical width in one outer Python compositor, and stamp ALL panel labels (`a, b` / `（a）,（b）`) in that compositor to eliminate baseline/size drift.

## 6. Environment Doctor & Graceful Degradation
Run `python skills/draw-paper/scripts/doctor.py` before large builds:
- Missing `lualatex`: English TikZ degrades cleanly to `pdflatex`; Chinese statistical plots route directly to **Engine 3** (Matplotlib with `Noto Serif/Sans CJK SC` + `STIXGeneral`). Never emit tofu glyphs (`□`).
- Missing `pycairo`: Degrade Engine 1 pure-vector CS architectures to Matplotlib `PathPatch` SVG export using `references/themes.py` (preserving exact theme tokens).
- Missing `pdftocairo`: Emit vector PDF and report Poppler install command from `doctor.py`.

## 7. Hard Audit Gate & Mandatory Visual Review
Before delivery:
1. **3-Second Squint Test (Gate #1)**: Run `audit_figures.py --squint` (or blur/step back for 3 s) to confirm the primary flow and single focal hero read immediately without visual clutter.
2. **Automated Hard Gate**: Run `python skills/draw-paper/scripts/audit_figures.py <dir_or_png> --theme <theme> [--log <compile.log>] [--squint]` and ensure **100% PASS** (physical width `<= +/-0.3 cm`, DPI `>= 350` or `== 400` for `hss-zh`, grayscale purity `<= 3` for `hss-zh`, zero `2px` edge clipping, clean `#FFFFFF` border, zero `Missing character`/`Glyph missing`/`Overfull \hbox >10pt`).
3. **High-Res Visual Inspection**: Inspect every output PNG for zero overlapping text, exact pointer contact, unobstructed error bars, and clean whitespace.
