# Engine 3: Python Matplotlib / Seaborn (`py-statistical-plots`)

Mandatory engine for ALL numerical plots (scaling curves, rainclouds, slim ablations, correlation matrices, spatial fields, DID event studies, RDD binscatters, heterogeneity forest plots, Interflex moderation, Conjoint AMCE, and cohort trends). Strictly forbidden for conceptual or system architecture diagrams.

## 1. Theme Loading & Physical Width
- Import `apply_theme` from `references/themes.py` (`theme = apply_theme("<theme_id>", col="single|double")`).
- Set `figsize=(width_mm / 25.4, height_in)` and export `400 DPI` PNG (`>= 350 DPI` for STEM) plus editable SVG/PDF.
- Lock entity-to-color mapping across all panels; omit top/right spines (`0.50-0.55 pt` open L-axes).

## 2. Chart-Specific Hard Rules
- **Scaling & Trajectories**: Multi-seed 95% CI wash (`alpha=0.06-0.10`), direct end-of-line/shoulder labels (zero floating legend boxes), pure-white zoomed insets in curve-free pockets.
- **Rainclouds**: `alpha=0.14` half-violins (`0.75 pt` outline), hollow baseline dots vs. solid focal dots, slim IQR bars, white-ringed medians, italic *P* brackets.
- **Slim Ablation Bars**: `height=0.34-0.40` (never `> 0.50`), embedded `6.5-7.0 pt` left labels, run dots floating above bar top edge so centerline `mean +/- s.d.` error bars stay 100% unobstructed, white `bbox` on deltas crossing reference lines.
- **DID / RDD / Forest / Interflex**: Omitted `k=-1` hollow anchor; strictly separate local polynomial fits on each side of `c=0`; 3-column aligned forest layout; bottom moderator histogram for common support.
- **Chinese Empirical (`hss-zh`)**: Pure grayscale + line style + marker shape, centered `（a）/（b）` headers, inward ticks (`direction="in"`), `STIXGeneral` digits/math + `Noto Serif/Sans SC`, direct curve labeling.

## 3. Reference Script
- `references/stats/empirical_did_rdd_forest_mod.py`
