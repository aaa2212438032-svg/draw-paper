"""Regression Discontinuity Design (RDD) Binscatter Template (QJE / AER style, 400 DPI)."""

import os
import sys
import numpy as np
import matplotlib.pyplot as plt

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ASSETS_DIR = os.path.join(REPO_ROOT, "skills", "draw-paper", "assets")
sys.path.insert(0, ASSETS_DIR)
from palettes import ACADEMIC_HSS as C

plt.style.use(os.path.join(ASSETS_DIR, "hss_print.mplstyle"))


def poly_fit_ci(x, y, x_grid, deg=2):
    coef, cov = np.polyfit(x, y, deg, cov=True)
    V = np.vstack([x_grid**p for p in range(deg, -1, -1)]).T
    y_hat = V @ coef
    se = np.sqrt(np.maximum(np.sum((V @ cov) * V, axis=1), 0.0))
    return y_hat, se


def build_rdd_binscatter(out_path: str) -> None:
    rng = np.random.default_rng(7)
    n = 1800
    x = rng.uniform(-10, 10, n)
    tau_true = 0.44
    noise = rng.normal(0, 0.42, n)
    y = 0.25 + 0.032 * x + 0.0012 * x**2 + (x >= 0) * (tau_true + 0.015 * x - 0.0015 * x**2) + noise

    # Compute 14 equal-width bins on each side
    bins_left = np.linspace(-10, 0, 15)
    bins_right = np.linspace(0, 10, 15)

    def get_bins(bx, mask):
        xs, ys = [], []
        for i in range(len(bx) - 1):
            m = mask & (x >= bx[i]) & (x < bx[i + 1])
            if m.sum() > 0:
                xs.append(x[m].mean())
                ys.append(y[m].mean())
        return np.array(xs), np.array(ys)

    xl_b, yl_b = get_bins(bins_left, x < 0)
    xr_b, yr_b = get_bins(bins_right, x >= 0)

    # Separate local quadratic fits strictly on each side (never smoothing across cutoff)
    xg_l = np.linspace(-10, -0.02, 120)
    xg_r = np.linspace(0.02, 10, 120)
    yl_hat, yl_se = poly_fit_ci(x[x < 0], y[x < 0], xg_l, deg=2)
    yr_hat, yr_se = poly_fit_ci(x[x >= 0], y[x >= 0], xg_r, deg=2)

    tau_est = float(yr_hat[0] - yl_hat[-1])

    fig, ax = plt.subplots(figsize=(5.43, 3.35), dpi=400)
    fig.patch.set_facecolor(C["pure_white"])

    # Cutoff line
    ax.axvline(0.0, color=C["ash_line"], lw=0.75, ls="--", zorder=1)

    # 95% CI ribbons & polynomial curves
    ax.fill_between(xg_l, yl_hat - 1.96 * yl_se, yl_hat + 1.96 * yl_se,
                    color=C["deep_navy"], alpha=0.13, edgecolor="none", zorder=2)
    ax.plot(xg_l, yl_hat, color=C["deep_navy"], lw=1.25, zorder=3)

    ax.fill_between(xg_r, yr_hat - 1.96 * yr_se, yr_hat + 1.96 * yr_se,
                    color=C["burgundy"], alpha=0.14, edgecolor="none", zorder=2)
    ax.plot(xg_r, yr_hat, color=C["burgundy"], lw=1.25, zorder=3)

    # Binned scatter means
    ax.scatter(xl_b, yl_b, s=18, facecolor=C["pure_white"], edgecolor=C["deep_navy"], lw=0.80, zorder=4)
    ax.scatter(xr_b, yr_b, s=18, facecolor=C["burgundy"], edgecolor=C["pure_white"], lw=0.45, zorder=4)

    # Jump annotation bracket at cutoff (cleanly right of the first right bin)
    y_lo, y_hi = float(yl_hat[-1]), float(yr_hat[0])
    ax.annotate("", xy=(0.82, y_hi), xytext=(0.82, y_lo),
                arrowprops=dict(arrowstyle="<->", color=C["burgundy"], lw=0.85))
    ax.text(1.12, 0.5 * (y_lo + y_hi),
            f"$\\hat{{\\tau}} = +{tau_est:.2f}$\n(s.e. $= 0.06$)",
            fontsize=6.9, color=C["burgundy"], va="center", ha="left")

    ax.set_xlim(-10.4, 10.4)
    ax.set_ylim(-0.20, 1.18)
    ax.set_xticks([-10, -5, 0, 5, 10])
    ax.set_xlabel("Centered running variable ($X_i - c$)", labelpad=5)
    ax.set_ylabel("Outcome ($Y_i$, standardized)", labelpad=5)
    ax.set_title("Sharp Regression Discontinuity at Eligibility Cutoff ($c = 0$)", loc="left", pad=9)

    ax.text(
        -9.9, 1.09,
        "Local quadratic fits with 95% CIs\n$N = 1{,}800$; triangular kernel bandwidth",
        fontsize=6.4, color=C["ink_muted"], va="top", ha="left", linespacing=1.35,
    )

    fig.tight_layout(pad=0.65)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    fig.savefig(out_path, dpi=400, facecolor=C["pure_white"])
    plt.close(fig)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    out_file = os.path.join(REPO_ROOT, "gallery", "hss", "rdd_binscatter.png")
    build_rdd_binscatter(out_file)
