# Track B-2: HSS Empirical & Econometric Plots (`matplotlib` + `hss_print.mplstyle`)

Specification for publication-grade empirical plots in economics, management, political science, sociology, and psychology (`AER`, `QJE`, `AMJ`, `APSR`, `管理世界`, `经济研究`).

## 1. Visual Style & Typography

- Load `assets/hss_print.mplstyle`: `STIXGeneral` serif font (native LaTeX-like math rendering), `0.55 pt` axes and tick width, open L-axes (`top` and `right` spines hidden), crisp pure-white `#FFFFFF` canvas.
- Palette (`assets/palettes.py` -> `ACADEMIC_HSS`):
  - Primary estimate / treatment: Deep Navy `#1B365D`
  - Post-treatment / focal highlight: Muted Burgundy `#8C2D2E`
  - Secondary / comparison spec: Steel Slate `#4A6583`
  - Control / pre-trend / reference: Slate Gray `#6C7A89`
  - Hairline reference / zero line: Ash `#AEB6BF`
  - Confidence band wash: very light (`alpha=0.12-0.18`), zero harsh borders.

## 2. Four Canonical Empirical Templates (`templates/hss-empirical/`)

### 2.1 Staggered DID Event Study (`did_event_study.py`)
- Exact relative-time x-axis ($k = -5, \dots, +6$) with omitted baseline period ($k = -1$) marked cleanly at `0` with a hollow anchor circle.
- Vertical dashed policy-onset line placed between $k = -1$ and $k = 0$ (`x = -0.5`), annotated cleanly at the top edge.
- Horizontal zero reference line (`0.55 pt`, solid muted gray).
- Plot both `95% CI` (thin whisker capless or light bar) and `90% CI` (slightly thicker inner segment) or light shaded ribbon for clean readability.
- Include compact bottom-left annotation box (borderless) reporting joint pre-trend *F*-test $p$-value, sample size ($N$), and clustering level.

### 2.2 Regression Discontinuity Design (`rdd_binscatter.py`)
- Equal-spaced or quantile binned scatter means (muted circles, size proportional to bin count or uniform crisp hollow/solid markers).
- Separate local polynomial fits (linear or quadratic) estimated strictly on each side of the cutoff ($c = 0$), with `95% CI` shaded bands stopping cleanly at $x = 0$ (never smoothing across the discontinuity!).
- Vertical dashed cutoff line at $x = 0$ with a crisp jump annotation bracket displaying the local average treatment effect ($\hat{\tau}$) and robust standard error.

### 2.3 Heterogeneity Forest Plot (`heterogeneity_forest.py`)
- Clean 3-column aligned editorial layout: subgroup label (left), horizontal coefficient + `95% CI` track (center), exact formatted estimate `[lo, hi]` and *p*-value (right).
- Separate subgroup blocks with subtle hairline rules and bold indented category headers (no heavy card fills).
- Vertical dashed zero reference line + subtle pooled overall-effect vertical dotted line (Burgundy).
- Use `height` spacing generously so confidence whiskers never crowd text.

### 2.4 Interflex Marginal-Effect Moderation (`interflex_moderation.py`)
- Plot marginal effect $\partial Y / \partial D$ across the moderator $X$ with `95% CI` ribbon (solid Navy line for kernel/nonlinear estimate vs. dashed Slate line for linear interaction fit to diagnose L-I-E assumption violations).
- Overlay a clean, low-profile histogram of the moderator $X$ distribution directly along the bottom inner edge (light `#DCE3EA` bars, thin `#FFFFFF` edge) so readers immediately verify common support!
- Optional low/medium/high tercile group markers along the curve showing kernel agreement with binning estimates.

## 3. Export & Audit

Export `400 dpi` PNG plus editable SVG/PDF. Run:
```bash
python skills/draw-paper/scripts/audit_figure.py gallery/hss/did_event_study.png --journal AER --mode single
```
