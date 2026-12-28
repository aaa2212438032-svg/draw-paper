---
name: nature-figure-design
description: Design and generate publication-grade Nature, Science, Cell, and CAS Zone 1 academic paper figures across disciplines (modular STEM / Natural Sciences & Engineering pipeline + upcoming Humanities & Social Sciences module). Use whenever the user asks to draw, design, refine, or generate academic paper figures, Nature-style plots, 3D scientific schematics, zero-box architecture diagrams, or multi-panel publication composites.
---
# nature-figure-design

## Summary

Produce cross-disciplinary, publication-grade academic figures using a **pure-white de-blocked editorial visual system**, strict print typography, discipline-specific visual pipelines, and a mandatory pixel-level pre-delivery audit.

## Discipline Module Router

Before drawing, route the user's paper domain to the matching specification module:

| Domain | Status | Reference Module | Core Pipeline |
| :--- | :--- | :--- | :--- |
| **STEM / Natural Sciences & Engineering** (AI, CS, Physics, Materials, Bio, Medicine, Engineering) | **Active (`v0.1.0-stem`)** | [references/stem-natural-sciences.md](references/stem-natural-sciences.md) | 85/10/5 Nordic Slate & Terracotta + 3D Matte Ceramic / 2D Vector Hybrid + Zero-Box Anti-Flowchart Law |
| **Humanities & Social Sciences** (Economics, Sociology, Politics, Psychology, History, Communication) | **Planned (next)** | *Coming soon* | Dedicated HSS editorial typography, conceptual frameworks, causal/policy charts & qualitative visual synthesis |

> For any STEM / Natural Sciences & Engineering figure request, **always read and follow [references/stem-natural-sciences.md](references/stem-natural-sciences.md)** (and inspect `examples/stem_ai_paper/` for canonical code patterns).

## Universal Editorial Laws (All Disciplines)

1. **85 / 10 / 5 Pure-White Editorial Restraint**: Float visual elements directly on pure `#FFFFFF` negative space. Never wrap diagrams in SaaS/UI rounded cards, solid dark banner headers, or box-and-arrow text rectangles.
2. **Zero-Box / Anti-Flowchart Law**: Replace rectangular text boxes with domain-native geometric primitives floating on pure white, placing crisp borderless labels outside the geometry in aligned editorial columns.
3. **Strict Print Typography**: Arial / Helvetica sans-serif (or serif when specified by an HSS module), `5–7 pt` body/tick labels, `8–9 pt` bold upright lowercase panel tags (`a, b, c, d`), `0.50 pt` open L-axes, and italicized statistical variables (`\mathit{n}`, `\mathit{P}`, `\mathit{r}`, `\mathit{Q}`, `\mathit{N}`).
4. **Entity Color Lock**: Maintain identical entity-to-color mapping across all panels and figures within a paper.
5. **Mandatory Pre-Delivery Pixel Audit**: ALWAYS visually inspect every rendered PNG at high resolution before delivery. Verify exact 3D callout pointer contact, zero label/curve/inset overlaps, unclipped distributions, slim bar proportions (`height=0.34–0.40`), and unobstructed error bars. Fix and re-verify before presenting to the user.

## Gotchas

- Never put text inside image generation prompts for scientific figures; render pure zero-text 3D matte visuals and add razor-sharp vector labels in Python.
- Always snap near-white (`>= 250`) background pixels of embedded 3D renders to pure `255` so zero faint bounding rectangle appears against `#FFFFFF`.
- Never use chunky horizontal bars (`height > 0.50`) with tiny embedded text; keep ablation bars slim (`0.34–0.40`) with proportional `6.5–7.0 pt` labels and scatter dots floating above the top edge.
- End-of-line curve labels collide when curves converge; place direct labels cleanly near separated curve shoulders/peaks when tails converge.
