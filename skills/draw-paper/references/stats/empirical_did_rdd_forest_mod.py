#!/usr/bin/env python3
"""Engine 3 Reference: Unified 4-Panel HSS Empirical Suite (DID + RDD + Forest + Interflex).

Loads all styling and colors strictly from references/themes.py (zero hardcoded hex colors).
"""

import os
import sys
import numpy as np
import matplotlib.pyplot as plt

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REF_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
sys.path.insert(0, REF_DIR)
from themes import apply_matplotlib_theme


def build_empirical_suite(out_path: str, theme_name: str = "hss-en") -> None:
    theme = apply_matplotlib_theme(theme_name)
    pal = theme["palette"]
    dpi = theme["dpi"]
    w_in = theme["width_mm"]["double"] / 25.4
    h_in = w_in * 0.72

    rng = np.random.default_rng(2026)
    fig, axes = plt.subplots(2, 2, figsize=(w_in, h_in), dpi=dpi)
    fig.patch.set_facecolor(pal["bg"])

    # (a) Staggered DID Event Study
    ax = axes[0, 0]
    rel_t = np.arange(-5, 7)
    coefs = np.array([-0.012, 0.008, -0.005, 0.010, 0.0, 0.048, 0.092, 0.135, 0.168, 0.184, 0.191, 0.189])
    ses = np.array([0.028, 0.025, 0.022, 0.019, 0.0, 0.021, 0.024, 0.027, 0.029, 0.031, 0.033, 0.035])
    ax.axhline(0, color=pal["hairline"], lw=0.6)
    ax.axvline(-0.5, color=pal["focal"], lw=0.7, ls="--")
    ax.plot(rel_t, coefs, color=pal["secondary"], lw=0.65, alpha=0.5)
    for m, col in [(rel_t < -1, pal["primary"]), (rel_t >= 0, pal["focal"])]:
        ax.vlines(rel_t[m], coefs[m] - 1.96 * ses[m], coefs[m] + 1.96 * ses[m], color=col, lw=0.8)
        ax.scatter(rel_t[m], coefs[m], s=16, facecolor=col, edgecolor=pal["bg"], lw=0.45, zorder=4)
    ax.scatter([-1], [0], s=18, facecolor=pal["bg"], edgecolor=pal["primary"], lw=0.9, zorder=5)
    ax.set_title("(a) Staggered DID Event Study", loc="left", fontsize=7.6)
    ax.set_xlabel("Relative period ($k$)", fontsize=6.8)
    ax.set_ylabel("Effect ($\\hat{\\beta}_k$)", fontsize=6.8)
    ax.set_ylim(-0.10, 0.27)

    # (b) Sharp RDD Binscatter
    ax = axes[0, 1]
    x = rng.uniform(-10, 10, 1200)
    y = 0.22 + 0.03 * x + (x >= 0) * (0.45 + 0.01 * x) + rng.normal(0, 0.38, 1200)
    ax.axvline(0, color=pal["hairline"], lw=0.7, ls="--")
    for side, col, hollow in [(x < 0, pal["primary"], True), (x >= 0, pal["focal"], False)]:
        xs, ys = x[side], y[side]
        edges = np.linspace(xs.min(), xs.max(), 11)
        bx = [xs[(xs >= edges[i]) & (xs < edges[i + 1])].mean() for i in range(10)]
        by = [ys[(xs >= edges[i]) & (xs < edges[i + 1])].mean() for i in range(10)]
        xg = np.linspace(xs.min(), xs.max(), 80)
        p = np.polyfit(xs, ys, 2)
        ax.plot(xg, np.polyval(p, xg), color=col, lw=1.15)
        ax.scatter(bx, by, s=14, facecolor=pal["bg"] if hollow else col, edgecolor=col, lw=0.75, zorder=4)
    ax.set_title("(b) Sharp RDD at Cutoff ($c = 0$)", loc="left", fontsize=7.6)
    ax.set_xlabel("Running variable ($X_i - c$)", fontsize=6.8)
    ax.set_ylabel("Outcome ($Y_i$)", fontsize=6.8)

    # (c) Heterogeneity Forest Plot
    ax = axes[1, 0]
    subgroups = ["East", "Central", "West", "Non-SOE", "SOE", "Pooled"]
    ests = np.array([0.194, 0.118, 0.062, 0.181, 0.074, 0.142])
    err = 1.96 * np.array([0.032, 0.036, 0.041, 0.029, 0.038, 0.024])
    yp = np.arange(len(subgroups))[::-1]
    ax.axvline(0, color=pal["hairline"], lw=0.65, ls="--")
    ax.axvline(0.142, color=pal["focal"], lw=0.55, ls=":")
    for i, (y0, e, ci) in enumerate(zip(yp, ests, err)):
        is_p = (i == len(subgroups) - 1)
        col = pal["focal"] if is_p else pal["primary"]
        ax.plot([e - ci, e + ci], [y0, y0], color=col, lw=1.0 if is_p else 0.8)
        ax.scatter([e], [y0], s=20 if is_p else 15, marker="D" if is_p else "o",
                   facecolor=col, edgecolor=pal["bg"], lw=0.45, zorder=4)
    ax.set_yticks(yp)
    ax.set_yticklabels(subgroups, fontsize=6.6)
    ax.set_title("(c) Subgroup Heterogeneity Forest", loc="left", fontsize=7.6)
    ax.set_xlabel("Treatment effect (95% CI)", fontsize=6.8)

    # (d) Interflex Marginal-Effect Moderation + Support Histogram
    ax = axes[1, 1]
    mod_x = np.clip(rng.normal(0, 1.0, 1000), -2.5, 2.5)
    xg = np.linspace(-2.4, 2.4, 100)
    me = 0.14 + 0.11 * np.tanh(0.85 * xg) + 0.025 * xg
    se = 0.025 + 0.01 * (xg / 2.2) ** 2
    ax.axhline(0, color=pal["hairline"], lw=0.6, ls=":")
    ax_h = ax.twinx()
    ax_h.hist(mod_x, bins=20, range=(-2.5, 2.5), color=pal["tint"], edgecolor=pal["bg"], lw=0.4)
    ax_h.set_ylim(0, 480)
    ax_h.axis("off")
    ax.set_zorder(ax_h.get_zorder() + 1)
    ax.patch.set_visible(False)
    ax.fill_between(xg, me - 1.96 * se, me + 1.96 * se, color=pal["primary"], alpha=0.14, edgecolor="none")
    ax.plot(xg, me, color=pal["primary"], lw=1.2)
    ax.plot(xg, 0.15 + 0.09 * xg, color=pal["secondary"], lw=0.85, ls="--")
    ax.set_title("(d) Interflex Moderation & Support", loc="left", fontsize=7.6)
    ax.set_xlabel("Moderator ($X$, std.)", fontsize=6.8)
    ax.set_ylabel("Marginal effect", fontsize=6.8)
    ax.set_ylim(-0.14, 0.40)

    fig.tight_layout(pad=0.9)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    fig.savefig(out_path, dpi=dpi, facecolor=pal["bg"])
    plt.close(fig)
    print(f"OK [Matplotlib/{theme_name}] -> {out_path}")


if __name__ == "__main__":
    out_target = os.path.abspath(os.path.join(REF_DIR, "..", "..", "..", "gallery", "hss", "empirical_4panel_suite.png"))
    build_empirical_suite(out_target, theme_name="hss-en")
