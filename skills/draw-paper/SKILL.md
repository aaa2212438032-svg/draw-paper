---
name: draw-paper
description: Unified all-discipline publication-grade paper figure skill (STEM Natural Sciences/Engineering + Humanities & Social Sciences). Routes requests to Track A (Nature/Science/Cell 85/10/5 pure-white + 3D/2D hybrid + Zero-Box schematics) or Track B (HSS TikZ mechanisms, Chinese/English editorial typography, and DID/RDD/Forest/Interflex empirical plots).
---
# draw-paper

Unified Agent Skill for publication-grade figures across **STEM** and **Humanities & Social Sciences (HSS)**.

## 1. Track Router

Select the track before writing any code or LaTeX:

| Domain / Figure Type | Track | Reference File | Default Assets |
| :--- | :--- | :--- | :--- |
| STEM: Nature/Science/Cell/NMI/IEEE composites, 3D matte ceramic mechanisms, zero-box architectures, heatmaps, spatial fields, rainclouds, slim ablations | **Track A (STEM)** | [references/track-a-stem-nature.md](references/track-a-stem-nature.md) | `assets/nature_stem.mplstyle`, `assets/palettes.py` (`NORDIC_STEM`) |
| HSS Conceptual / Theoretical: AER, JPART, APSR DAG, MSEM, CLD, process tracing, Chinese CSSCI mechanisms (管理世界/经济研究/社会学研究) | **Track B-1 (HSS TikZ)** | [references/track-b-hss-tikz.md](references/track-b-hss-tikz.md) | `assets/tikz_arrows.sty`, `assets/journal_profiles.json` |
| HSS Empirical: DID event study, RDD binscatter, heterogeneity forest plot, Interflex moderation, coefficient plots | **Track B-2 (HSS Empirical)** | [references/track-b-hss-empirical.md](references/track-b-hss-empirical.md) | `assets/hss_print.mplstyle`, `assets/palettes.py` (`ACADEMIC_HSS`) |

Always load `assets/journal_profiles.json` to lock exact physical column width and minimum print font size before laying out a figure.

## 2. Universal Iron Laws (All Tracks)

1. **Zero UI / Zero Card Chrome**: Float elements directly on pure `#FFFFFF`. Never draw SaaS cards, rounded outer containers, solid dark banner headers, or box-and-arrow text rectangles.
2. **Physical 1:1 Column Width**: Set figure width in inches/cm directly to the target journal's column width (`journal_profiles.json`). Never shrink an oversized figure to fit.
3. **Typography Discipline**:
   - STEM: Arial / Helvetica sans-serif, `5-7 pt` body/tick text, `8-9 pt` bold lowercase panel labels (`a, b, c, d`), italicized statistical variables (`\mathit{n}`, `\mathit{P}`, `\mathit{r}`).
   - HSS English: `STIXGeneral` / Times-compatible serif, `0.55 pt` open L-axes, no top/right spines.
   - HSS Chinese: Sans-serif (黑体/Noto Sans CJK) for structural node titles, serif (宋体/Noto Serif CJK) for body descriptions and math context.
4. **Restrained Editorial Color**: Lock entity-to-color mapping across all panels. Never use rainbow/jet, neon, or red-green pairs.
5. **High-DPI & Vector First**: Export `400 dpi` PNG for review/galleries (STEM minimum `350 dpi`), plus editable vector SVG/PDF.
6. **Zero Text in AI Image Generation**: When rendering 3D matte ceramic mechanisms (Track A), prompt strictly zero-text on solid `#FFFFFF`, snap near-white (`>= 250`) pixels to `255`, then add crisp vector labels in Python.
7. **Mandatory Pre-Delivery Audit**:
   - Run `python scripts/audit_figure.py <image.png> --journal <key> --mode <single|double>` to verify DPI, physical width (cm), near-white margins, and grayscale contrast.
   - Visually inspect every rendered PNG at high resolution for overlaps, clipped distributions, pointer contact, and unobstructed error bars. Fix and re-verify before delivery.

## 3. Core Tooling

- `scripts/compile_tikz.py`: Compile `.tex` via `xelatex` / `lualatex` / `pdflatex`, rasterize with `pdftocairo -png -r 400`, trim cleanly with PIL, and report physical dimensions in cm.
- `scripts/audit_figure.py`: Verify PNG DPI, physical column width against `journal_profiles.json`, edge whiteness, and grayscale luminance contrast.
- `assets/palettes.py`: Centralized locked palettes (`NORDIC_STEM`, `ACADEMIC_HSS`) and colormaps.
- `assets/tikz_arrows.sty`: Standardized `Triangle` arrowheads plus `\vblockarrow` and `\hblockarrow` polygon macros.

## 4. Quick Checklist Before Delivery

- [ ] Target journal physical width matches `journal_profiles.json` within tolerance.
- [ ] Zero overlapping text, clipped curves, or floating SaaS legend boxes.
- [ ] Slim ablation bars (`height=0.34-0.40`) with unobstructed centerline error bars.
- [ ] Statistical test, sample size (`n`), error definition (`s.d.`, `s.e.m.`, `95% CI`), and reference baseline clearly noted.
- [ ] `audit_figure.py` passes with zero errors and PNG inspected visually.
