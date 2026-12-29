# Draw Paper

**Publication-grade academic figure library & unified AI Agent Skill (`draw-paper`) for STEM and Humanities & Social Sciences.**

面向全学科（理工科 / 自然科学 + 人文社科）的顶刊论文配图库与标准 AI Agent Skill：既方便**人类研究者逛画廊、直接复制模板改数据**，也支持 **AI Agent 一键安装调用**。

---

## Dual-Track Selection Matrix / 双轨选型矩阵

| Track | Discipline / Target Journals | Aesthetic & Typography | Core Spec | Templates |
| :--- | :--- | :--- | :--- | :--- |
| **Track A (AI / CS / Eng)** | *Nature*, *Science*, *NMI*, *NeurIPS*, *IEEE* | 85/10/5 pure-white Nordic Slate & Terracotta; Arial/Helvetica; 3D matte ceramic + 2D vector hybrid; Zero-Box schematics | [ai-cs-eng.md](skills/draw-paper/references/ai-cs-eng.md) | [templates/stem/](templates/stem/) |
| **Track B-1 (HSS Mechanisms & Non-Econ ZH)** | *AER*, *JPART*, *APSR*, *Psych Methods*, 《管理世界》, 《社会学研究》, 《历史研究》, 《法学研究》, 《心理学报》 | EN: Academic Navy; ZH: pure monochrome grayscale (`black!95/72/52/4-7`), Noto + TeX Gyre Termes, 7 Arrow Laws, exact 1:1 cm width | [hss-social-humanities.md](skills/draw-paper/references/hss-social-humanities.md) | [hss-tikz-en/](templates/hss-tikz-en/) · [hss-tikz-zh/](templates/hss-tikz-zh/) |
| **Track B-2 (HSS Empirical)** | *AER*, *QJE*, *AMJ*, *APSR*, 《政治学研究》, CSSCI empirical papers | `STIXGeneral` serif; `0.55 pt` open L-axes; DID, RDD, forest, Interflex, Conjoint AMCE & Cohort | [hss-social-humanities.md](skills/draw-paper/references/hss-social-humanities.md) | [templates/hss-empirical/](templates/hss-empirical/) |

---

## Visual Gallery / 成品视觉画廊

### Track A — STEM / Natural Sciences (`gallery/stem/`)

| Figure 1: 3D Matte + 2D Spatial + Scaling + Raincloud | Figure 2: Zero-Box Architecture + Calibrated Taxonomy |
| :---: | :---: |
| ![STEM Figure 1](gallery/stem/fig1_hybrid_mechanism_validation.png) | ![STEM Figure 2](gallery/stem/fig2_architecture_taxonomy.png) |

| Figure 3: Slim Ablation Bars + Zero-Redundancy Hybrid Correlation Matrix |
| :---: |
| ![STEM Figure 3](gallery/stem/fig3_ablation_correlation.png) |

### Track B-1 — HSS Conceptual & Mechanism Diagrams (`gallery/hss/`, 400 DPI)

| English HSS Mechanism Templates (6-in-1: AER, JPART, APSR DAG, MSEM, CLD, Process Tracing) |
| :---: |
| ![HSS English Mechanisms](gallery/hss/hss_mechanisms_en_suite.png) |

| 中文 CSSCI 顶刊黑宋混排机理图（《管理世界》16 cm 满栏宽 + 复杂长文本有调节中介图） |
| :---: |
| ![HSS Chinese Mechanisms](gallery/hss/hss_mechanisms_zh_suite.png) |

| 全人文社科覆盖：中文顶刊纯黑白灰印刷标准（5 类非经管真编译：Gioia 编码 / 双轨历史谱系 / 结构洞网络 / 双加工抑制 / 联合实验与世代信任） |
| :---: |
| ![HSS Chinese Non-Econ Monochrome Suite](gallery/hss/hss_zh_non_econ_suite.png) |

### Track B-2 — Humanities & Social Sciences Empirical (`gallery/hss/`, 400 DPI)

| Staggered DID Event Study (`AER`) | Sharp RDD Binscatter (`QJE`) |
| :---: | :---: |
| ![DID Event Study](gallery/hss/did_event_study.png) | ![RDD Binscatter](gallery/hss/rdd_binscatter.png) |

| Subgroup Heterogeneity Forest Plot (`AMJ`) | Interflex Marginal-Effect Moderation (`APSR`) |
| :---: | :---: |
| ![Heterogeneity Forest](gallery/hss/heterogeneity_forest.png) | ![Interflex Moderation](gallery/hss/interflex_moderation.png) |

> Full compilable LaTeX/TikZ sources: [`templates/hss-tikz-en/`](templates/hss-tikz-en/) (6 templates) and [`templates/hss-tikz-zh/`](templates/hss-tikz-zh/) (2 templates), compiled via [`scripts/compile_tikz.py`](skills/draw-paper/scripts/compile_tikz.py).

---

## 1-Minute Installation / 1 分钟安装指南

### Option 1: Install as an AI Agent Skill (`draw-paper`)
```bash
git clone https://github.com/aaa2212438032-svg/draw-paper.git /tmp/draw-paper
mkdir -p ~/.agents/skills
cp -r /tmp/draw-paper/skills/draw-paper ~/.agents/skills/draw-paper
```

### Option 2: Use Standalone Templates & CLI Tools (Human Researchers)
```bash
# Run an empirical HSS template (outputs 400 DPI PNG)
python templates/hss-empirical/did_event_study.py

# Compile a TikZ mechanism diagram to 400 DPI tight-trimmed PNG (requires TeX Live/MiKTeX + Poppler)
python skills/draw-paper/scripts/compile_tikz.py templates/hss-tikz-zh/management_world_16cm.tex --engine xelatex --dpi 400

# Audit PNG DPI, physical column width, edge whiteness, and grayscale contrast
python skills/draw-paper/scripts/audit_figure.py gallery/hss/did_event_study.png --journal AER --mode single
```

---

## Repository Structure / 仓库结构

```text
draw-paper/
├── README.md
├── LICENSE
├── .gitignore
├── skills/
│   └── draw-paper/
│       ├── SKILL.md
│       ├── references/
│       │   ├── ai-cs-eng.md
│       │   └── hss-social-humanities.md
│       ├── assets/
│       │   ├── tikz_arrows.sty
│       │   ├── palettes.py
│       │   ├── nature_stem.mplstyle
│       │   ├── hss_print.mplstyle
│       │   └── journal_profiles.json
│       └── scripts/
│           ├── compile_tikz.py
│           └── audit_figure.py
├── templates/
│   ├── stem/
│   ├── hss-tikz-en/
│   ├── hss-tikz-zh/
│   └── hss-empirical/
├── gallery/
│   ├── stem/
│   └── hss/
└── .github/
    └── workflows/
        └── validate-repo.yml
```

## License

Released under the [MIT License](LICENSE).
