# Track B-1: HSS Conceptual, Theoretical & Mechanism Diagrams (TikZ / LaTeX)

Specification for Humanities & Social Sciences conceptual frameworks, causal DAGs, multilevel structural equation models (MSEM), causal loop diagrams (CLD), process tracing, and Chinese CSSCI mechanism figures.

## 1. De-Carded Editorial Philosophy

Academic social-science figures must read like typeset journal pages, never like web dashboards or PPT slides:
- Pure white `#FFFFFF` background, hairline strokes (`0.50-0.80 pt`), minimal fills (`<= 6%` tint or crisp white).
- Locked **Academic Navy** palette (`assets/palettes.py`): Deep Navy `#1B365D`, Steel Slate `#4A6583`, Muted Burgundy `#8C2D2E` (focal policy shock or primary causal path), Warm Charcoal `#22252A`, Ash Hairline `#C7CDD6`.
- Strict 1:1 physical width matching `assets/journal_profiles.json` (e.g., `AER` `14.0 cm` / `5.5 in`, `JPART`/`APSR` `15.5 cm`, `管理世界` / `经济研究` `16.0 cm`).

## 2. Seven Arrow Iron Laws (Mandatory for All TikZ Figures)

Use `assets/tikz_arrows.sty` (`\tikzset{dpArrow}` and polygon macros `\vblockarrow`, `\hblockarrow`). Enforce all seven rules:

1. **Unified Arrowhead Geometry**: Use crisp `Triangle[length=2.4mm, width=1.6mm]` everywhere in a figure; never mix `stealth`, `>`, and `latex` tips.
2. **Zero-Gap Anchor Contact**: Every shaft starts and ends strictly on node borders or named anchors (`.east`, `.west`, `.north`, `.south`); never float arrows in mid-air.
3. **Orthogonal Routing & Clean Clearance**: Prefer straight horizontal/vertical or rounded orthogonal paths (`|-`, `-|`). Curve only for true feedback loops (CLD / dynamic iteration) with explicit `bend left/right`.
4. **No Diagonal Crossings Over Text**: Route mediating/moderating arrows above or below intermediate boxes with sufficient vertical buffer (`>= 5 mm`).
5. **No Label Collision**: Place path labels (`+`, `-`, `H1`, `β₁`) with `fill=white, inner sep=1.2pt` or offset cleanly via `above=2pt` / `below=2pt` so strokes never slice through characters.
6. **Semantic Line-Style Lock**: Solid (`-`) = direct causal / structural path; dashed (`--`) = latent, institutional, or moderating path; dotted (`:`) = feedback or hypothesized boundary condition.
7. **Block Arrows as Polygons**: For macro phase transitions or stacked Chinese mechanism layers, use `\vblockarrow` / `\hblockarrow` vector polygons from `tikz_arrows.sty`, never thick ugly stretched strokes.

## 3. Chinese-English Mixed Typography (黑宋混排)

For CSSCI journals (`管理世界`, `经济研究`, `社会学研究`, `政治学研究`):
- **Engine**: Always compile with `xelatex` (or `lualatex`) using `ctex`.
- **Structural Headers / Layer Labels**: Sans-serif (黑体: `SimHei` / `Microsoft YaHei` / `Noto Sans CJK SC`, bold or medium).
- **Body Descriptions / Variable Lists / Footnotes**: Serif (宋体: `SimSun` / `Noto Serif CJK SC`).
- **Latin & Math Variables**: `Times New Roman` / `STIXGeneral` italic for parameters ($\beta$, $\alpha$, $H_1$, $t$).
- **Long Dirty-Text Handling**: For complex moderating/mediating diagrams with verbose Chinese constructs, fix explicit `text width`, set `align=center` or `align=left`, use `\linespread{1.15}\selectfont`, and enforce minimum `6.5 pt` text at 1:1 `16.0 cm` print width.

## 4. Six Core HSS TikZ Paradigms (`templates/hss-tikz-en/` & `templates/hss-tikz-zh/`)

- **AER Pure-Typeset Flow**: Clean typographic boxes with thin top/bottom rules only (zero heavy side borders) for institutional mechanisms.
- **JPART Nested Governance Framework**: Concentric dashed macro-institutional boundary containing meso-organization and micro-actor layers.
- **APSR Causal DAG**: Minimal circular/borderless nodes with solid causal paths and dashed unobserved confounder $U$.
- **Psych Methods MSEM**: Distinct between-level (Level 2) and within-level (Level 1) horizontal split with random-intercept/slope notation.
- **Causal Loop Diagram (CLD)**: Curved feedback arcs with clear polarity (`+`, `-`) and loop identifiers (`R1` reinforcing, `B1` balancing).
- **Process Tracing**: Horizontal chronological sequence linking antecedent conditions, causal mechanisms, and outcome with empirical test markers.
- **Chinese CSSCI 16 cm Mechanism & Dirty-Text Moderated Mediation**: Exact `16.0 cm` width, 黑宋混排, crisp `\hblockarrow` / `\vblockarrow` stage transitions.

## 5. Compilation Pipeline

```bash
python skills/draw-paper/scripts/compile_tikz.py templates/hss-tikz-en/apsr_dag.tex --dpi 400 --out gallery/hss/apsr_dag.png
```
