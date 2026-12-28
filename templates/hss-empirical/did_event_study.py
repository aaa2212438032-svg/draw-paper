"""Staggered DID Event Study Template (AER / QJE style, 400 DPI)."""

import os
import sys
import numpy as np
import matplotlib.pyplot as plt

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ASSETS_DIR = os.path.join(REPO_ROOT, "skills", "draw-paper", "assets")
sys.path.insert(0, ASSETS_DIR)
from palettes import ACADEMIC_HSS as C

plt.style.use(os.path.join(ASSETS_DIR, "hss_print.mplstyle"))


def build_did_event_study(out_path: str) -> None:
    rng = np.random.default_rng(2026)
    rel_t = np.array([-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6])
    # Realistic parallel pre-trends around 0, gradual dynamic post-treatment effect
    coefs = np.array([-0.012, 0.008, -0.005, 0.010, 0.0, 0.048, 0.092, 0.135, 0.168, 0.184, 0.191, 0.189])
    ses = np.array([0.028, 0.025, 0.022, 0.019, 0.0, 0.021, 0.024, 0.027, 0.029, 0.031, 0.033, 0.035])

    ci95 = 1.96 * ses
    ci90 = 1.645 * ses

    # 13.8 cm exact AER column width = 5.43 in
    fig, ax = plt.subplots(figsize=(5.43, 3.35), dpi=400)
    fig.patch.set_facecolor(C["pure_white"])

    # Horizontal zero baseline & vertical policy-onset line
    ax.axhline(0.0, color=C["ash_line"], lw=0.60, zorder=1)
    ax.axvline(-0.5, color=C["burgundy"], lw=0.75, ls="--", zorder=1)
    ax.text(-0.38, 0.255, "Policy onset\n($k = 0$)", fontsize=6.8, color=C["burgundy"],
            va="top", ha="left")

    # Pre-treatment (k < -1) and Post-treatment (k >= 0) estimates
    pre_mask = rel_t < -1
    post_mask = rel_t >= 0
    ref_mask = rel_t == -1

    # Connecting faint line
    ax.plot(rel_t, coefs, color=C["steel_slate"], lw=0.65, alpha=0.45, zorder=2)

    # 95% CI thin outer whiskers & 90% CI slightly thicker inner bars
    for mask, col in [(pre_mask, C["deep_navy"]), (post_mask, C["burgundy"])]:
        ax.vlines(rel_t[mask], coefs[mask] - ci95[mask], coefs[mask] + ci95[mask],
                  color=col, lw=0.75, alpha=0.80, zorder=3)
        ax.vlines(rel_t[mask], coefs[mask] - ci90[mask], coefs[mask] + ci90[mask],
                  color=col, lw=1.65, alpha=0.95, zorder=3.5)
        ax.scatter(rel_t[mask], coefs[mask], s=22, facecolor=col,
                   edgecolor=C["pure_white"], linewidth=0.55, zorder=4)

    # Omitted baseline period (k = -1)
    ax.scatter(rel_t[ref_mask], coefs[ref_mask], s=24, facecolor=C["pure_white"],
               edgecolor=C["deep_navy"], linewidth=0.95, zorder=5)

    # Minimal borderless empirical diagnostics block in open upper-left pocket
    ax.text(
        -5.2, 0.255,
        "Pre-trend joint $F$-test: $p = 0.74$\nObservations: $N = 48{,}620$ (city-year)\nSE clustered at city level; 90% & 95% CIs",
        fontsize=6.5, color=C["ink_muted"], va="top", ha="left", linespacing=1.35,
    )

    ax.set_xlim(-5.5, 6.5)
    ax.set_ylim(-0.125, 0.285)
    ax.set_xticks(rel_t)
    ax.set_xticklabels([str(t) if t >= 0 else f"−{abs(t)}" for t in rel_t])
    ax.set_yticks([-0.10, -0.05, 0.0, 0.05, 0.10, 0.15, 0.20, 0.25])
    ax.set_xlabel("Years relative to policy adoption ($k$)", labelpad=5)
    ax.set_ylabel("Estimated treatment effect ($\\hat{\\beta}_k$)", labelpad=5)
    ax.set_title("Dynamic Effects on Regional Green Patent Output", loc="left", pad=9)

    fig.tight_layout(pad=0.65)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    fig.savefig(out_path, dpi=400, facecolor=C["pure_white"])
    plt.close(fig)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    out_file = os.path.join(REPO_ROOT, "gallery", "hss", "did_event_study.png")
    build_did_event_study(out_file)
