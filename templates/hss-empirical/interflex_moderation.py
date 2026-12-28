"""Interflex Marginal-Effect Moderation Template with Moderator Histogram (APSR / AMJ style, 400 DPI)."""

import os
import sys
import numpy as np
import matplotlib.pyplot as plt

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ASSETS_DIR = os.path.join(REPO_ROOT, "skills", "draw-paper", "assets")
sys.path.insert(0, ASSETS_DIR)
from palettes import ACADEMIC_HSS as C

plt.style.use(os.path.join(ASSETS_DIR, "hss_print.mplstyle"))


def build_interflex_moderation(out_path: str) -> None:
    rng = np.random.default_rng(123)
    mod_samples = np.clip(rng.normal(0.0, 1.05, 1600), -2.8, 2.8)
    x_grid = np.linspace(-2.6, 2.6, 120)

    # Nonlinear kernel marginal effect vs linear interaction benchmark
    me_linear = 0.16 + 0.095 * x_grid
    me_kernel = 0.14 + 0.115 * np.tanh(0.85 * x_grid) + 0.028 * x_grid
    se_kernel = 0.026 + 0.011 * (x_grid / 2.2) ** 2

    # Tercile binning diagnostic points (L, M, H)
    bin_x = np.array([-1.25, 0.0, 1.25])
    bin_y = np.array([0.025, 0.138, 0.275])
    bin_se = np.array([0.032, 0.024, 0.031])

    fig, ax = plt.subplots(figsize=(5.43, 3.35), dpi=400)
    fig.patch.set_facecolor(C["pure_white"])

    # Horizontal zero effect line
    ax.axhline(0.0, color=C["ash_line"], lw=0.60, ls=":", zorder=1)

    # Low-profile moderator distribution histogram inside bottom margin (common support check)
    ax_h = ax.twinx()
    ax_h.hist(mod_samples, bins=24, range=(-2.8, 2.8),
              color=C["hist_fill"], edgecolor=C["pure_white"], linewidth=0.45, zorder=0)
    ax_h.set_ylim(0, 720)  # keeps bars cleanly within bottom ~22% of plot height
    ax_h.axis("off")

    # Bring main axis above histogram
    ax.set_zorder(ax_h.get_zorder() + 1)
    ax.patch.set_visible(False)

    # Kernel marginal effect + 95% CI ribbon
    ax.fill_between(x_grid, me_kernel - 1.96 * se_kernel, me_kernel + 1.96 * se_kernel,
                    color=C["deep_navy"], alpha=0.14, edgecolor="none", zorder=2)
    ax.plot(x_grid, me_kernel, color=C["deep_navy"], lw=1.35, label="Kernel estimate (95% CI)", zorder=3)

    # Linear interaction comparison line
    ax.plot(x_grid, me_linear, color=C["steel_slate"], lw=0.90, ls="--", label="Linear interaction fit", zorder=3)

    # Tercile binning diagnostic markers
    ax.vlines(bin_x, bin_y - 1.96 * bin_se, bin_y + 1.96 * bin_se, color=C["burgundy"], lw=0.95, zorder=4)
    ax.scatter(bin_x, bin_y, s=22, facecolor=C["burgundy"], edgecolor=C["pure_white"],
               linewidth=0.55, label="Binning (L / M / H terciles)", zorder=5)

    ax.legend(loc="upper left", fontsize=6.6, frameon=False, handlelength=1.8)
    ax.set_xlim(-2.8, 2.8)
    ax.set_ylim(-0.14, 0.42)
    ax.set_xticks([-2, -1, 0, 1, 2])
    ax.set_yticks([-0.1, 0.0, 0.1, 0.2, 0.3, 0.4])
    ax.set_xlabel("Institutional quality moderator ($X$, standardized)", labelpad=5)
    ax.set_ylabel("Marginal effect ($\\partial Y / \\partial D$)", labelpad=5)
    ax.set_title("Conditional Marginal Effect Across Moderator Support", loc="left", pad=9)

    fig.tight_layout(pad=0.65)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    fig.savefig(out_path, dpi=400, facecolor=C["pure_white"])
    plt.close(fig)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    out_file = os.path.join(REPO_ROOT, "gallery", "hss", "interflex_moderation.png")
    build_interflex_moderation(out_file)
