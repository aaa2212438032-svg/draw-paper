# Theme Presets (`themes/presets.md`)

All numeric tokens are sourced from `references/themes.json` (synced via `scripts/sync_themes.py`). Never override colors or fonts ad hoc.

## 1. `stem-nature` (Nature / Science / Cell / NMI)
- **Width**: `183 mm` double / `89 mm` single | **DPI**: `400` (min `350`)
- **Typography**: `Liberation Sans` / `Nimbus Sans` / `Arial`, `5.5-7.0 pt` body/ticks, bold lowercase `a, b, c, d` (`9 pt`), italicized stats (`\mathit{n}`, `\mathit{P}`, `\mathit{r}`).
- **Palette (85/10/5 Nordic Slate & Terracotta)**: `#FFFFFF` canvas (85%), Deep Slate `#243B53` / Mid `#486581` / Soft `#8FA3B5` (10%), Terracotta `#C85A3F` focal (5%), Muted Sage `#5F8D8B`, Cool Mist `#9FB3C8`.
- **Axes**: `0.50 pt` open L-axes, outward ticks.

## 2. `cs-conf` (NeurIPS / ICLR / ICML / CVPR / SOSP / OSDI)
- **Width**: `175 mm` double / `85 mm` single | **DPI**: `400` (min `350`)
- **Typography**: `Liberation Sans` / `Nimbus Sans` / `Arial`, `6.5-8.0 pt` body, `(a), (b)` upright bold sublabels.
- **Palette**: Pure `#FFFFFF` canvas, Slate Blue `#2B4C7E` primary, Warm Orange `#D96B27` focal (`Ours`), Teal `#2F7D7A` secondary, Mist `#9BB0C9` neutral.
- **Axes**: `0.55 pt` open L-axes; zero 3D renders unless targeting Nature/Science subjournals.

## 3. `hss-en` (AER / QJE / AMJ / APSR / JPART / Psych Methods)
- **Width**: `160 mm` (16.0 cm) double / `138 mm` (AER) / `85 mm` single | **DPI**: `400`
- **Typography**: `STIXGeneral` / `TeX Gyre Termes` / `Times New Roman`, `7.5-8.5 pt` body, `(a), (b)` serif sublabels.
- **Palette (Academic Navy & Burgundy)**: Deep Navy `#1B365D`, Steel Slate `#4A6583`, Muted Burgundy `#8C2D2E` (single focal accent), Slate Gray `#6C7A89`, Hist Fill `#DCE3EA`.
- **Axes**: `0.55 pt` open L-axes, outward ticks.

## 4. `hss-zh` (社会学研究 / 管理世界 / 历史研究 / 法学研究 / 心理学报 / 政治学研究)
- **Width**: `135-155 mm` (`13.5-15.5 cm`, default `148 mm`) | **DPI**: strictly `400`
- **Typography**: `Noto Serif SC` (body) + `Noto Sans SC` (headers) + `TeX Gyre Termes` / `STIXGeneral` (all Latin, digits, years, math). Centered `（a）,（b）` sublabels.
- **Palette (Strict Monochrome Grayscale)**: `black!95` (`#0D0D0D`), `black!72` (`#474747`), `black!52` (`#7A7A7A`), `black!6` (`#F0F0F0`) light fill, `#FFFFFF` base. **Zero blue or color pixels (`max|R-G,G-B,R-B| <= 3`).**
- **Axes**: `0.60 pt` open L-axes, **inward ticks** (`direction="in"`), direct end-of-curve labels.
