# Discipline Overlay: Humanities & Social Sciences (EN & ZH Top Journals)

Incremental rules covering **Econ / Mgmt / Pol**, **Sociology / Communication**, **Qualitative Grounded Theory**, **History / Law**, **Psychology / Cognitive Science**, and **Demography** (*AER*, *QJE*, *AMJ*, *APSR*, *JPART*, *Psych Methods*, *管理世界*, *经济研究*, *社会学研究*, *历史研究*, *法学研究*, *心理学报*, *政治学研究*). Read after `SKILL.md`.

## 1. Six Iron Laws for Chinese HSS Top-Journal Figures (纯黑白灰排版铁律)

1. **纯黑白灰阶禁 AI 蓝 (Strict Monochrome Grayscale)**: Concept, mechanism, genealogy, network, and coding diagrams MUST NOT use blue text or light-blue boxes. Differentiate hierarchy solely via 4 grayscale tiers (`black!95` / `black!72` / `black!52` / `black!4-7`), line style (`double`, thick/thin solid, dashed), and Hei/Song weight. Empirical multi-group plots use grayscale + distinct line styles + marker shapes so black-and-white print is 100% distinguishable.
2. **高信息密度与紧致排版 (High Density, Zero Hollow Boxes)**: Never place tiny text inside oversized empty boxes. In Gioia coding, cluster first-order concepts by second-order theme inside compact group boxes with tightly packed codes (`a1`-`a12`) and frequencies (`n=xx`). Separate bold Hei second-order titles from smaller charcoal Song glosses. In social networks, label empirical roles and encode centrality via node diameter.
3. **中英/数字字体严格统一 (Unified CJK + Termes/STIX)**: Chinese uses `Noto Serif CJK SC` / `SimSun` (body) + `Noto Sans CJK SC` / `SimHei` (headers). All Latin letters, digits, years, and statistical symbols MUST use **`TeX Gyre Termes`** (Times serif) in LaTeX or **`STIXGeneral`** in Matplotlib. Never mix Computer Modern default math italics with Chinese Song.
4. **中文路径图禁斜排汉字 (Horizontal CJK Only, Orthogonal Paths)**: Route branching and merging paths with TikZ orthogonal segments (`|-` / `-|`) and upright horizontal Chinese labels; never use `sloped` rotated Chinese. Represent inhibition with a blunt T-bar arrowhead (`-{Bar}`).
5. **历史谱系严格区分年份分界点与区间 (Year Dividers vs. Eras)**: Use key years as vertical divider rules, centering phase names and dual-track institutional boxes strictly inside each era span. Place vertical cross-track interaction labels with `fill=white` over the line to prevent boundary clipping.
6. **中文实证图规范与 1:1 版心 (Print-Ready Empirical Layout)**: Center Chinese subpanel tags `（a）/（b）` at top, point ticks inward (`direction="in"`), embed AMCE reference-category labels beside the hollow zero dot, and replace occluding legend boxes with end-of-curve Direct Labeling. Lock final physical width to **13.5-15.5 cm** (`400 dpi` + `36 px` tight white trim).

## 2. English HSS Palette & Track B-1 TikZ Rules
- **EN Palette (Academic Navy & Burgundy)**: Deep Navy `#1B365D`, Steel Slate `#4A6583`, Soft Blue `#8FA6BF`, Muted Burgundy `#8C2D2E` (focal shock / post-treatment), Slate Gray `#6C7A89`, Ash `#AEB6BF`, Hist Fill `#DCE3EA`, Ink `#22252A` on `#FFFFFF`.
- **7 Arrow Iron Laws** (`assets/tikz_arrows.sty`): Unified `Triangle[length=2.4mm,width=1.6mm]`; zero-gap anchor contact; orthogonal routing (`|-`, `-|`), curves only for feedback; no diagonal crossings over text; white-masked labels (`dpPathLabel`); semantic styles (solid=direct, dashed=latent/mod, dotted=feedback); polygon stage arrows (`\vblockarrow` / `\hblockarrow`).
- **Templates**:
  - `templates/hss-tikz-en/`: `aer_pure_typeset`, `jpart_nested_governance`, `apsr_dag`, `psych_msem`, `cld_feedback`, `process_tracing`.
  - `templates/hss-tikz-zh/`: `management_world_16cm`, `complex_moderated_mediation`, `hss_gioia_coding_zh`, `hss_hist_genealogy_zh`, `hss_soc_network_zh`, `hss_psych_dualproc_zh`.

## 3. Track B-2: Empirical Plots (`assets/hss_print.mplstyle`)
- `STIXGeneral` serif, `0.55 pt` open L-axes, no top/right spines, exact 1:1 width from `journal_profiles.json`.
- **DID Event Study**: Omitted `k=-1` hollow dot at 0; dashed onset at `x=-0.5`; outer 95% + inner 90% CI bars; borderless pre-trend `F`-test & `N` note in an open pocket.
- **RDD Binscatter**: Binned means + separate local quadratic fits strictly on each side of `c=0`; jump bracket (`\hat{\tau}`, s.e.) clear of bins.
- **Heterogeneity Forest Plot**: 3-column layout (Subgroup | Effect 95% CI | Est. & `p`); zero dashed + pooled burgundy dotted line.
- **Interflex Moderation**: Kernel marginal effect + 95% CI ribbon vs. dashed linear fit + tercile markers + bottom moderator histogram.
- **Conjoint AMCE + Cohort Trust (`plot_pol_conjoint_cohort_zh.py`)**: Pure grayscale `（a）/（b）` dual-panel, inward ticks, reference group inline at 0, direct end-of-curve labels.
