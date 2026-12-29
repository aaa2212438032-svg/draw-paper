---
name: draw-paper
description: Lean all-discipline publication-grade paper figure skill (< 30 KB). Routes by discipline (AI/CS/Eng or Econ/Mgmt/Pol/CSSCI) and optimal tool (Gemini zero-text 3D + Python vectors, matplotlib/seaborn, or real LaTeX/TikZ).
---
# draw-paper

Unified, lightweight Agent Skill for top-journal publication figures.

## 1. Discipline & Tool Router

Load **only one** matching discipline overlay before drawing:

| Discipline | Overlay (read 1 only) | Optimal Tool by Figure Type | Default Style & Palette |
| :--- | :--- | :--- | :--- |
| **AI / CS / Engineering** (`Nature`, `Science`, `NMI`, `NeurIPS`, `IEEE`) | [references/ai-cs-eng.md](references/ai-cs-eng.md) | 3D mechanism: Gemini zero-text 3D + Python vector labels. Architecture/plots: `matplotlib`/`seaborn`. | `assets/nature_stem.mplstyle`, `NORDIC_STEM` |
| **Econ / Mgmt / Pol / CSSCI** (`AER`, `QJE`, `AMJ`, `APSR`, `管理世界`, `经济研究`) | [references/econ-mgmt-pol.md](references/econ-mgmt-pol.md) | Empirical (`DID`/`RDD`/Forest/`Interflex`): Python `matplotlib`. Conceptual/DAG/MSEM/CLD/中文机制: LaTeX/TikZ (`xelatex`/`pdflatex`). | `assets/hss_print.mplstyle`, `ACADEMIC_HSS`, `assets/tikz_arrows.sty` |

Always check `assets/journal_profiles.json` for exact 1:1 physical column width and minimum print font size.

## 2. Universal Iron Laws

1. **Zero Card / Zero UI Chrome**: Float visuals directly on pure `#FFFFFF`. Never wrap figures in rounded SaaS cards, dark banner headers, or box-and-arrow text rectangles.
2. **Physical 1:1 Column Width**: Create canvas at the exact journal column width (cm/in). Never shrink oversized figures to fit.
3. **Color Restraint & Lock**: Lock entity-to-color mapping across all panels. Never use rainbow/jet, neon, or direct red-green pairs.
4. **Gemini Role Boundary**: Use Gemini strictly as (a) **art director** (critique code-rendered PNGs and feed refinements back into code) and (b) **zero-text 3D base generator** on solid `#FFFFFF`. Never let image generation render data plots or text labels.
5. **High-DPI & Vector First**: Export `400 dpi` PNG (minimum `350 dpi` for STEM) plus editable SVG/PDF.
6. **Mandatory Pre-Delivery Audit**:
   - Run `python scripts/audit_figure.py <img.png> --journal <key> --mode <single|double>`.
   - Visually inspect every rendered PNG at high resolution for overlaps, clipped data, pointer accuracy, and unobstructed error bars. Fix before delivery.

## 3. Scripts & Assets

- `scripts/compile_tikz.py`: Compile `.tex` (`xelatex`/`lualatex`/`pdflatex`) -> `pdftocairo -png -r 400` -> PIL tight trim -> print cm readout.
- `scripts/audit_figure.py`: Verify DPI, physical column width, edge whiteness, and grayscale contrast.
- `assets/palettes.py`: `NORDIC_STEM`, `ACADEMIC_HSS`, and curated colormaps.
- `assets/tikz_arrows.sty`: Unified `Triangle` arrows + `\vblockarrow` / `\hblockarrow` polygons.
- `assets/journal_profiles.json`: Machine-readable widths and font minimums.
