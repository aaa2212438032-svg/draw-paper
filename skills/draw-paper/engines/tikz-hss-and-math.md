# Engine 2: Pure LaTeX + TikZ (`tikz-hss-and-math`)

Use for HSS conceptual/theoretical mechanisms, causal DAGs, MSEM, CLD, process tracing, Gioia coding, historical dual-track genealogies, social networks, cognitive dual-process models, and math-dense diagrams.

## 1. Theme Sync & Compilation
- Every `.tex` template imports `draw_paper_themes.tex` (auto-generated from `references/themes.json`) and `tikz_arrows.sty` (`Triangle` arrowheads + `\vblockarrow` / `\hblockarrow`).
- Compile English templates with `pdflatex`, Chinese (`ctex` + `fontspec`) templates with `lualatex` (fallback `xelatex`), then rasterize via `pdftocairo -png -r 400 -singlefile` and tight-trim with `>= 16-36 px` pure white padding.

## 2. Seven Arrow Iron Laws & Chinese Top-Journal Rules
1. Unified `Triangle[length=2.4mm,width=1.6mm]` arrowheads (use blunt `-{Bar}` for inhibition).
2. Zero-gap anchor contact (`.east`, `.west`, `.north`, `.south`).
3. Strict orthogonal routing (`|-`, `-|`); curve only for true feedback loops (CLD).
4. Zero diagonal crossings over text; zero `sloped` rotated Chinese characters (horizontal upright CJK only).
5. Wrap path labels in `fill=white, inner sep=1.4pt` so strokes never slice characters.
6. Semantic line styles: solid = direct causal/activation, dashed = latent/moderating/feedback, `double` = aggregate construct.
7. Use polygon `\vblockarrow` / `\hblockarrow` for macro stage transitions.
8. For `hss-zh`: pure 4-tier grayscale (`black!95/72/52/4-7`), `Noto Serif SC` (body) + `Noto Sans SC` (headers) + `TeX Gyre Termes` (all Latin/digits/math), exact `13.5-15.5 cm` print width.

## 3. Reference Templates
- `references/tikz/draw_paper_themes.tex` + 13 verified `.tex` templates in `references/tikz/`.
