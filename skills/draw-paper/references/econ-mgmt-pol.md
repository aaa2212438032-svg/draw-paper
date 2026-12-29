# Discipline Overlay: Econ / Mgmt / Pol / CSSCI

Incremental rules for *AER*, *QJE*, *AMJ*, *APSR*, *JPART*, *Psych Methods*, and Chinese CSSCI (*管理世界*, *经济研究*, *社会学研究*). Read after `SKILL.md`.

## 1. Palette (Academic Navy & Muted Burgundy)
- Primary / baseline: Deep Navy `#1B365D`, Steel Slate `#4A6583`, Soft Blue `#8FA6BF`.
- Focal policy shock / post-treatment / `Ours`: Muted Burgundy `#8C2D2E`, soft tint `#FAF2F2`.
- Neutral / histogram support: Slate Gray `#6C7A89`, Ash `#AEB6BF`, Hist Fill `#DCE3EA`.
- Ink: `#22252A` primary, `#5C6670` muted on pure `#FFFFFF`.

## 2. Track B-1: TikZ Conceptual & Mechanism Diagrams
Compile via `scripts/compile_tikz.py` (`xelatex` for CJK, `pdflatex` for EN) with `assets/tikz_arrows.sty`:
1. **7 Arrow Iron Laws**: (1) Unified `Triangle[length=2.4mm,width=1.6mm]`; (2) zero-gap anchor contact; (3) orthogonal routing (`|-`, `-|`), curve only for feedback loops; (4) no diagonal crossings over text; (5) label white mask (`dpPathLabel`); (6) semantic line styles (solid=direct, dashed=latent/mod, dotted=feedback); (7) macro stage transitions via `\vblockarrow` / `\hblockarrow` polygons.
2. **Chinese 黑宋混排 (`16.0 cm` *管理世界*)**: `ctex` + `xelatex`; sans-serif (`SimHei`/黑体) bold headers, serif (`SimSun`/宋体) body, `STIX`/Times italic math. Fix explicit `text width`, wrap verbose constructs onto 2-3 balanced lines, min `6.5 pt`.
3. **Paradigms (`templates/hss-tikz-en/`, `templates/hss-tikz-zh/`)**: AER pure-typeset (top/bottom rules only), JPART nested governance, APSR causal DAG, Psych MSEM, CLD feedback (`R1`/`B1`), process tracing, *管理世界* 16cm mechanism, complex moderated mediation.

## 3. Track B-2: Empirical Plots (`assets/hss_print.mplstyle`)
- `STIXGeneral` serif, `0.55 pt` open L-axes, no top/right spines, exact 1:1 width from `journal_profiles.json`.
- **DID Event Study**: Omitted `k = -1` hollow dot at 0; dashed onset at `x = -0.5`; outer 95% + inner 90% CI bars; borderless pre-trend `F`-test & `N` note placed in an open pocket.
- **RDD Binscatter**: Binned means + separate local quadratic fits strictly on each side of `c = 0` (never smooth across cutoff); jump bracket with `\hat{\tau}` and s.e. cleanly offset from bins.
- **Heterogeneity Forest Plot**: 3-column aligned layout (Subgroup | Effect 95% CI | Est. & `p`); zero dashed + pooled burgundy dotted line.
- **Interflex Moderation**: Kernel marginal effect + 95% CI ribbon vs. dashed linear fit + tercile binning markers + low-profile bottom moderator histogram for common support.
