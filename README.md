# nature-figure-design

A modular Agent Skill for designing and generating publication-grade academic paper figures (*Nature*, *Science*, *Cell*, *Nature Machine Intelligence*, and CAS Zone 1 journals).

## Discipline Modules

| Module | Status | Specification | Examples |
| :--- | :--- | :--- | :--- |
| **STEM / Natural Sciences & Engineering** | ✅ Encapsulated (`v0.1.0-stem`) | [references/stem-natural-sciences.md](references/stem-natural-sciences.md) | [examples/stem_ai_paper/](examples/stem_ai_paper/) |
| **Humanities & Social Sciences (HSS)** | 🚧 Next milestone | *In design* | *Coming soon* |

## Core Principles (`v0.1.0-stem`)

- **85 / 10 / 5 Pure-White Editorial System (Nordic Slate & Terracotta)** — 85% pure-white negative space (`#FFFFFF`), 10% structural slate (`#243B53` / `#486581` / `#8FA3B5`), and 5% surgical terracotta focal accent (`#C85A3F`).
- **3D Matte Ceramic + 2D Vector Hybrid Pipeline** — Zero-text Blender / Cinema 4D matte ceramic 3D renders seamlessly blended onto `#FFFFFF` with `0.46 pt` vector Arial callouts, paired with precision `matplotlib` / `seaborn` statistical panels.
- **Zero-Box / Anti-Flowchart Law** — Replaces "text-in-a-box" AI flowcharts with domain-native geometric primitives (token vector strips, attention-chord planes, Poincaré disks, SwiGLU hourglass silhouettes, logit spectra) and borderless aligned margin typography.
- **Slim Proportions & Mandatory Pixel Audit** — Slim ablation bars (`height=0.34–0.40`) with unobstructed error bars, zero-redundancy upper/lower correlation matrices, and a mandatory high-resolution visual audit before delivery.

## Visual Showcase (`v0.1.0-stem` — AI Paper Reference Suite)

### Figure 1 — 3D Matte Ceramic Cutaway + 2D Spatial Field + Scaling + Raincloud
![Figure 1](examples/stem_ai_paper/fig1_hybrid_mechanism_validation.png)

### Figure 2 — Zero-Box Geometric Architecture + *Nature Reviews* Paradigm Taxonomy
![Figure 2](examples/stem_ai_paper/fig2_architecture_taxonomy.png)

### Figure 3 — Slim Component Ablation + Zero-Redundancy Hybrid Correlation Matrix
![Figure 3](examples/stem_ai_paper/fig3_ablation_correlation.png)

## Repository Structure

```text
nature-figure-design/
├── SKILL.md                                  # Core skill entry & discipline router
├── README.md                                 # Documentation & visual showcase
├── LICENSE                                   # MIT License
├── references/
│   └── stem-natural-sciences.md              # Encapsulated STEM v0.1.0 specification
└── examples/
    └── stem_ai_paper/                        # Reproducible AI paper figure suite
        ├── assets/panel_a_3d_matte.jpg
        ├── fig1_hybrid_mechanism_validation.py / .png
        ├── fig2_architecture_taxonomy.py / .png
        └── fig3_ablation_correlation.py / .png
```

## Installation

Clone this repository into your agent's skills directory (for example, `~/.agents/skills/nature-figure-design/`):

```bash
git clone https://github.com/aaa2212438032-svg/nature-figure-design.git ~/.agents/skills/nature-figure-design
```

## License

This project is licensed under the [MIT License](LICENSE).
