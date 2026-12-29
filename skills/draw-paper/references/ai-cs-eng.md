# Discipline Overlay: AI / CS / Engineering

Incremental rules for *Nature*, *Science*, *Nature Machine Intelligence*, *NeurIPS*, *ICLR*, *IEEE*, and CAS Zone 1. Read after `SKILL.md`.

## 1. Palette (85 / 10 / 5 Nordic Slate & Terracotta)
- **85% pure white**: `#FFFFFF` canvas & transparent zoomed insets (`#F5F4F0` heatmap zero midpoint only).
- **10% structure**: Deep Slate `#243B53`, Mid Slate `#486581`, Soft Slate `#8FA3B5`.
- **5% focal accent**: Terracotta `#C85A3F` (single active path / hero method `Ours`), Soft Terracotta `#DFA08E`.
- **Secondary / neutral**: Muted Sage `#5F8D8B`, Cool Mist `#9FB3C8`, Hairline `#D2CDC4`.
- **Cmaps**: Diverging `#243B53 -> #829AB1 -> #F5F4F0 -> #DFA08E -> #C85A3F`; Airy seq `#FFFFFF -> #EDF2F7 -> #C3D3E2 -> #7B96B0 -> #3E5C76 -> #243B53`.

## 2. Typography & Hybrid Pipeline
- Load `assets/nature_stem.mplstyle`: Arial/Helvetica, `5-7 pt` body/ticks, `8-9 pt` bold lowercase panel tags (`a, b, c, d`), `0.50 pt` open L-axes, italicized stats (`\mathit{n}`, `\mathit{P}`, `\mathit{r}`).
- **Panel a (3D Matte Ceramic)**: Gemini prompt `16:9` Blender/C4D matte porcelain + frosted glass, solid `#FFFFFF` background, locked `#243B53` / `#C85A3F` / `#C8D4E0`, **zero text/letters/numbers/arrows/frames**. In Python, snap near-white (`>= 250`) to `255`, crop tightly, embed via `imshow(..., interpolation='lanczos')`, add `0.45-0.48 pt` hairline vector callouts.

## 3. Chart-Specific Laws
- **Zero-Box Architectures (Anti-Flowchart)**: NEVER stack rectangular text cards. Use domain-native geometric primitives on `#FFFFFF` (token vector strips, offset attention-chord planes, Poincare disks, SwiGLU hourglasses, logit probability spectra) with borderless aligned margin labels and concave stealth arrowheads (`0` gap, entry stem `>= 2.5x` head length).
- **Slim Ablation Bars**: Keep `height=0.34-0.40` (never `> 0.50` slabs) so embedded `6.5-7.0 pt` labels fit harmoniously. Float seed dots above the slim bar's top edge so centerline `mean +/- s.d.` error bars stay 100% unobstructed. Mask delta labels with white `bbox` when crossing dashed reference lines.
- **Trajectories & Rainclouds**: Direct curve labels (no floating legend boxes), pure-white zoomed insets in open pockets, `alpha=0.14` half-violins (`0.75 pt` outline), hollow baseline dots vs. solid terracotta `Ours`, white-ringed medians, italic *P* brackets.
- **Hybrid Heatmaps & Spatial Fields**: Upper-triangle bubbles + lower-triangle exact values/stars, dual dendrograms, module strips, white interior seams, 2-line diagonal names (no redundant y-labels). Spatial fields use airy white-base seq cmap, fine contours, 45-deg callouts, scale bar, and light line-art marginals.

## 4. Reference Templates
`templates/stem/`: `fig1_hybrid_mechanism_validation.py`, `fig2_architecture_taxonomy.py`, `fig3_ablation_correlation.py`.
