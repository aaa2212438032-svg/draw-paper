"""Heterogeneity Forest Plot Template (AMJ / AER / APSR style, 400 DPI)."""

import os
import sys
import numpy as np
import matplotlib.pyplot as plt

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ASSETS_DIR = os.path.join(REPO_ROOT, "skills", "draw-paper", "assets")
sys.path.insert(0, ASSETS_DIR)
from palettes import ACADEMIC_HSS as C

plt.style.use(os.path.join(ASSETS_DIR, "hss_print.mplstyle"))


def build_heterogeneity_forest(out_path: str) -> None:
    # (label, estimate, se, p_str, is_header, is_pooled)
    rows = [
        ("Region",                   None,   None,  "",        True,  False),
        ("  Eastern provinces",      0.194,  0.032, "< 0.001", False, False),
        ("  Central provinces",      0.118,  0.036, "0.001",   False, False),
        ("  Western provinces",      0.062,  0.041, "0.131",   False, False),
        ("Firm Ownership",           None,   None,  "",        True,  False),
        ("  Non-SOE (private)",      0.181,  0.029, "< 0.001", False, False),
        ("  State-owned (SOE)",      0.074,  0.038, "0.052",   False, False),
        ("Digital Maturity",         None,   None,  "",        True,  False),
        ("  High (top tercile)",     0.215,  0.034, "< 0.001", False, False),
        ("  Low (bottom tercile)",   0.048,  0.039, "0.219",   False, False),
        ("Pooled Baseline Estimate", 0.142,  0.024, "< 0.001", False, True),
    ]

    fig, ax = plt.subplots(figsize=(5.70, 3.65), dpi=400)
    fig.patch.set_facecolor(C["pure_white"])

    # Virtual 3-column coordinate system: labels [-0.30..-0.02], forest track [-0.02..0.34], stats [0.37..0.58]
    y_positions = np.arange(len(rows))[::-1]
    pooled_est = 0.142

    # Reference lines strictly inside data range
    ax.plot([0.0, 0.0], [-0.65, len(rows) - 0.35], color=C["ash_line"], lw=0.65, ls="--", zorder=1)
    ax.plot([pooled_est, pooled_est], [-0.65, len(rows) - 0.35], color=C["burgundy"], lw=0.60, ls=":", alpha=0.8, zorder=1)

    for i, (lbl, est, se, p_str, is_hdr, is_pool) in enumerate(rows):
        y = y_positions[i]
        if is_hdr:
            ax.text(-0.295, y, lbl, fontsize=7.6, fontweight="bold", color=C["ink_primary"], va="center", ha="left")
            if i > 0:
                ax.plot([-0.295, 0.565], [y + 0.50, y + 0.50], color="#E5E9EF", lw=0.50)
            continue

        if is_pool:
            ax.plot([-0.295, 0.565], [y + 0.50, y + 0.50], color=C["deep_navy"], lw=0.60)
            col = C["burgundy"]
            fw = "bold"
            marker = "D"
            ms = 26
        else:
            col = C["deep_navy"]
            fw = "normal"
            marker = "o"
            ms = 20

        lo, hi = est - 1.96 * se, est + 1.96 * se
        ax.plot([lo, hi], [y, y], color=col, lw=1.05 if is_pool else 0.85, zorder=3)
        ax.scatter([est], [y], s=ms, marker=marker, facecolor=col, edgecolor=C["pure_white"], lw=0.5, zorder=4)

        ax.text(-0.295, y, lbl, fontsize=7.3, fontweight=fw, color=col if is_pool else C["ink_primary"], va="center", ha="left")
        ax.text(0.355, y, f"{est:.3f} [{lo:.3f}, {hi:.3f}]", fontsize=6.7, fontweight=fw,
                color=col if is_pool else C["ink_primary"], va="center", ha="left")
        ax.text(0.565, y, p_str, fontsize=6.7, fontweight=fw,
                color=col if is_pool else C["ink_muted"], va="center", ha="right")

    # Column headers
    top_y = len(rows) - 0.15
    ax.text(-0.295, top_y, "Subgroup", fontsize=7.4, fontweight="bold", color=C["ink_primary"], va="bottom", ha="left")
    ax.text(0.145, top_y, "Effect (95% CI)", fontsize=7.4, fontweight="bold", color=C["ink_primary"], va="bottom", ha="center")
    ax.text(0.355, top_y, "Est. [95% CI]", fontsize=7.4, fontweight="bold", color=C["ink_primary"], va="bottom", ha="left")
    ax.text(0.565, top_y, "$p$-value", fontsize=7.4, fontweight="bold", color=C["ink_primary"], va="bottom", ha="right")
    ax.plot([-0.295, 0.565], [top_y - 0.18, top_y - 0.18], color=C["deep_navy"], lw=0.70)

    # Bottom x-axis strictly spanning forest track
    ax.set_xlim(-0.305, 0.575)
    ax.set_ylim(-0.85, len(rows) + 0.45)
    ax.set_xticks([0.0, 0.1, 0.2, 0.3])
    ax.set_xticklabels(["0.00", "0.10", "0.20", "0.30"], fontsize=7.0)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_bounds(-0.04, 0.32)
    ax.set_xlabel("Treatment effect on log(TFP)", fontsize=7.5, labelpad=4, x=0.50)
    ax.set_title("Subgroup Heterogeneity in Policy Impact", loc="left", pad=10, fontsize=8.8)

    fig.tight_layout(pad=0.60)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    fig.savefig(out_path, dpi=400, facecolor=C["pure_white"])
    plt.close(fig)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    out_file = os.path.join(REPO_ROOT, "gallery", "hss", "heterogeneity_forest.png")
    build_heterogeneity_forest(out_file)
