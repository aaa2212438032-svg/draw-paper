#!/usr/bin/env python3
"""Render high-resolution (400 DPI) visual previews for all 8 HSS TikZ mechanism templates."""

import os
import sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, Ellipse, FancyArrowPatch

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
ASSETS_DIR = os.path.join(REPO_ROOT, "skills", "draw-paper", "assets")
sys.path.insert(0, ASSETS_DIR)
from palettes import ACADEMIC_HSS as C

NAVY = C["deep_navy"]
SLATE = C["steel_slate"]
BURG = C["burgundy"]
INK = C["ink_primary"]
MUTED = C["ink_muted"]
HAIR = "#C7CDD6"
TINT_N = C["tint_navy"]
TINT_B = C["tint_burgundy"]
WHITE = C["pure_white"]


def triangle_arrow(ax, x0, y0, x1, y1, color=NAVY, lw=0.80, ls="-",
                   head_len=0.22, head_wid=0.14, rad=0.0, zorder=5):
    """Draw a unified crisp Triangle arrowhead matching assets/tikz_arrows.sty."""
    if abs(rad) > 1e-4:
        arr = FancyArrowPatch(
            (x0, y0), (x1, y1),
            connectionstyle=f"arc3,rad={rad}",
            arrowstyle=f"-|>,head_length={head_len * 18:.1f},head_width={head_wid * 15:.1f}",
            color=color, linewidth=lw, linestyle=ls, mutation_scale=1.0,
            shrinkA=0, shrinkB=0, zorder=zorder
        )
        ax.add_patch(arr)
        return

    dx, dy = x1 - x0, y1 - y0
    dist = np.hypot(dx, dy)
    if dist < 1e-6:
        return
    ux, uy = dx / dist, dy / dist
    px, py = -uy, ux
    ax.plot([x0, x1 - ux * head_len * 0.9], [y0, y1 - uy * head_len * 0.9],
            color=color, lw=lw, ls=ls, solid_capstyle="butt", zorder=zorder)
    poly = Polygon([
        (x1, y1),
        (x1 - ux * head_len + px * head_wid * 0.5, y1 - uy * head_len + py * head_wid * 0.5),
        (x1 - ux * head_len - px * head_wid * 0.5, y1 - uy * head_len - py * head_wid * 0.5),
    ], closed=True, facecolor=color, edgecolor="none", zorder=zorder + 1)
    ax.add_patch(poly)


def h_block_arrow(ax, x0, x1, cy, shaft_h=0.20, head_h=0.44, head_w=0.28,
                  facecolor=TINT_N, edgecolor=NAVY, lw=0.60, zorder=4):
    """Horizontal polygon block arrow matching \\hblockarrow macro."""
    xn = x1 - head_w
    pts = [
        (x0, cy + shaft_h / 2), (xn, cy + shaft_h / 2), (xn, cy + head_h / 2),
        (x1, cy), (xn, cy - head_h / 2), (xn, cy - shaft_h / 2), (x0, cy - shaft_h / 2),
    ]
    ax.add_patch(Polygon(pts, closed=True, facecolor=facecolor, edgecolor=edgecolor, lw=lw, zorder=zorder))


def draw_rule_box(ax, cx, cy, w, h, title, body, title_color=INK, top_color=NAVY):
    ax.plot([cx - w / 2, cx + w / 2], [cy + h / 2, cy + h / 2], color=top_color, lw=1.0, zorder=4)
    ax.plot([cx - w / 2, cx + w / 2], [cy - h / 2, cy - h / 2], color=HAIR, lw=0.65, zorder=4)
    ax.text(cx, cy + h * 0.17, title, fontsize=6.4, fontweight="bold", color=title_color,
            ha="center", va="center", zorder=5)
    ax.text(cx, cy - h * 0.18, body, fontsize=5.3, color=MUTED, ha="center", va="center",
            linespacing=1.22, zorder=5)


def build_en_suite(out_path: str) -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["STIXGeneral", "Times New Roman", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "figure.facecolor": WHITE,
        "axes.facecolor": WHITE,
    })

    fig, axes = plt.subplots(3, 2, figsize=(7.15, 6.20), dpi=400, facecolor=WHITE)
    fig.subplots_adjust(left=0.025, right=0.975, top=0.915, bottom=0.025, wspace=0.10, hspace=0.22)
    fig.suptitle("Track B-1  ·  English HSS Conceptual & Mechanism Templates (TikZ Preview)",
                 fontsize=9.2, fontweight="bold", color=INK, y=0.968)

    for ax in axes.flat:
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 5.2)
        ax.axis("off")

    # ------------------------------------------------------------------ (1) AER Pure Typeset
    ax = axes[0, 0]
    ax.text(0.15, 4.92, "a   AER Pure-Typeset Institutional Flow", fontsize=7.0, fontweight="bold", color=INK, va="top")
    ax.plot([0.15, 9.85], [4.56, 4.56], color=NAVY, lw=0.65)
    draw_rule_box(ax, 1.55, 3.15, 2.50, 1.45, "Policy Shock", "Exogenous tariff\nreform ($t = 0$)")
    draw_rule_box(ax, 5.00, 3.15, 2.50, 1.45, "Factor Reallocation", "Capital & labor\nacross sectors")
    draw_rule_box(ax, 8.45, 3.15, 2.50, 1.45, "Aggregate TFP", "Firm-level output\ndispersion ($\\sigma^2$)")
    draw_rule_box(ax, 5.00, 1.05, 2.65, 1.30, "Credit Frictions", "Collateral constraint\nwedge ($\\tau_i$)", top_color=SLATE)
    triangle_arrow(ax, 2.84, 3.15, 3.71, 3.15, color=BURG, lw=0.90)
    ax.text(3.27, 3.38, "$\\beta_1 > 0$", fontsize=5.6, color=BURG, ha="center")
    triangle_arrow(ax, 6.29, 3.15, 7.16, 3.15, color=NAVY, lw=0.80)
    ax.text(6.72, 3.38, "$\\beta_2 > 0$", fontsize=5.6, color=NAVY, ha="center")
    triangle_arrow(ax, 5.00, 1.72, 5.00, 2.40, color=SLATE, lw=0.70, ls="--")
    ax.text(5.16, 2.06, "Attenuates ($\\gamma < 0$)", fontsize=5.2, color=MUTED, va="center")
    ax.plot([1.55, 1.55, 3.63], [2.40, 1.05, 1.05], color=MUTED, lw=0.65, ls=":")
    triangle_arrow(ax, 3.30, 1.05, 3.65, 1.05, color=MUTED, lw=0.65, ls=":", head_len=0.18, head_wid=0.12)
    ax.text(2.50, 0.72, "Liquidity channel", fontsize=5.1, color=MUTED, ha="center")

    # ------------------------------------------------------------------ (2) JPART Nested Governance
    ax = axes[0, 1]
    ax.text(0.15, 4.92, "b   JPART Nested Governance Framework", fontsize=7.0, fontweight="bold", color=INK, va="top")
    ax.plot([0.15, 9.85], [4.56, 4.56], color=NAVY, lw=0.65)
    # Macro box
    ax.add_patch(Rectangle((0.25, 0.55), 6.55, 3.65, facecolor=WHITE, edgecolor=NAVY, lw=0.80, zorder=1))
    ax.text(0.45, 3.98, "Macro Layer: Fiscal Federalism & Regulatory Mandate", fontsize=5.5,
            fontweight="bold", color=NAVY, va="top")
    # Meso box
    ax.add_patch(Rectangle((0.62, 0.95), 5.80, 2.55, facecolor=TINT_N, edgecolor=SLATE, lw=0.65, ls="--", zorder=2))
    ax.text(0.80, 3.30, "Meso Layer: Municipal Agency Capacity", fontsize=5.3,
            fontweight="bold", color=SLATE, va="top")
    # Micro nodes
    for cx, title, sub in [(2.00, "Frontline\nDiscretion", "Street-level"), (4.95, "Citizen\nCo-Production", "Responsiveness")]:
        ax.add_patch(Rectangle((cx - 1.05, 1.40), 2.10, 1.35, facecolor=WHITE, edgecolor=NAVY, lw=0.60, zorder=3))
        ax.text(cx, 2.22, title, fontsize=5.5, fontweight="bold", color=INK, ha="center", va="center", zorder=4)
        ax.text(cx, 1.66, sub, fontsize=4.8, color=MUTED, ha="center", va="center", zorder=4)
    triangle_arrow(ax, 3.06, 2.08, 3.88, 2.08, color=NAVY, lw=0.75, head_len=0.18, head_wid=0.12)
    ax.text(3.47, 2.30, "Trust", fontsize=5.0, color=INK, ha="center")
    # Outcome
    ax.add_patch(Rectangle((7.78, 1.65), 1.98, 1.45, facecolor=TINT_B, edgecolor=BURG, lw=0.80, zorder=3))
    ax.text(8.77, 2.56, "Policy Equity", fontsize=5.8, fontweight="bold", color=BURG, ha="center", va="center", zorder=4)
    ax.text(8.77, 2.04, "Distributional\noutcome", fontsize=4.9, color=MUTED, ha="center", va="center", zorder=4)
    triangle_arrow(ax, 6.82, 2.38, 7.76, 2.38, color=BURG, lw=0.90)
    ax.text(7.29, 2.66, "Implem.", fontsize=4.9, color=BURG, ha="center")

    # ------------------------------------------------------------------ (3) APSR Causal DAG
    ax = axes[1, 0]
    ax.text(0.15, 4.92, "c   APSR Causal DAG (with Latent Confounder $U$)", fontsize=7.0, fontweight="bold", color=INK, va="top")
    ax.plot([0.15, 9.85], [4.56, 4.56], color=NAVY, lw=0.65)
    dag_nodes = [
        ("Z", 1.15, 1.95, SLATE, "-",  "IV"),
        ("D", 3.45, 1.95, BURG,  "-",  "Treat."),
        ("M", 6.00, 1.95, NAVY,  "-",  "Med."),
        ("Y", 8.55, 1.95, NAVY,  "-",  "Out."),
        ("X", 4.70, 3.65, NAVY,  "-",  "Obs."),
        ("U", 7.25, 3.65, SLATE, "--", "Latent"),
    ]
    r = 0.56
    for lbl, cx, cy, ec, ls, sub in dag_nodes:
        ax.add_patch(Circle((cx, cy), r, facecolor=WHITE, edgecolor=ec, lw=0.80, ls=ls, zorder=4))
        ax.text(cx, cy + 0.08, f"${lbl}$", fontsize=7.0, fontweight="bold", color=ec, ha="center", va="center", zorder=5)
        ax.text(cx, cy - 0.22, sub, fontsize=4.6, color=MUTED, ha="center", va="center", zorder=5)
    triangle_arrow(ax, 1.73, 1.95, 2.87, 1.95, color=BURG, lw=0.88)
    ax.text(2.30, 2.22, "1st stage", fontsize=4.9, color=BURG, ha="center")
    triangle_arrow(ax, 4.03, 1.95, 5.42, 1.95, color=BURG, lw=0.88)
    triangle_arrow(ax, 6.58, 1.95, 7.97, 1.95, color=BURG, lw=0.88)
    triangle_arrow(ax, 3.85, 1.50, 8.15, 1.50, color=NAVY, lw=0.72, rad=0.22)
    ax.text(6.00, 0.52, "Direct effect ($c'$)", fontsize=5.1, color=INK, ha="center",
            bbox=dict(facecolor=WHITE, edgecolor="none", pad=0.8))
    triangle_arrow(ax, 4.35, 3.18, 3.78, 2.43, color=NAVY, lw=0.68)
    triangle_arrow(ax, 5.20, 3.30, 8.05, 2.26, color=NAVY, lw=0.68)
    triangle_arrow(ax, 6.90, 3.18, 6.32, 2.43, color=SLATE, lw=0.65, ls="--")
    triangle_arrow(ax, 7.60, 3.18, 8.20, 2.43, color=SLATE, lw=0.65, ls="--")

    # ------------------------------------------------------------------ (4) Psych Methods MSEM
    ax = axes[1, 1]
    ax.text(0.15, 4.92, "d   Psych Methods Multilevel SEM (MSEM)", fontsize=7.0, fontweight="bold", color=INK, va="top")
    ax.plot([0.15, 9.85], [4.56, 4.56], color=NAVY, lw=0.65)
    ax.plot([0.30, 9.70], [2.42, 2.42], color=HAIR, lw=0.85, ls="--")
    ax.text(0.35, 2.58, "Between (Level 2: Organization)", fontsize=5.0, fontweight="bold", color=SLATE, va="bottom")
    ax.text(0.35, 2.24, "Within (Level 1: Individual)", fontsize=5.0, fontweight="bold", color=SLATE, va="top")
    # Between level
    ax.add_patch(Rectangle((0.55, 3.05), 2.05, 0.85, facecolor=WHITE, edgecolor=NAVY, lw=0.65, zorder=3))
    ax.text(1.57, 3.47, "Climate ($W_j$)", fontsize=5.4, ha="center", va="center", zorder=4)
    ax.add_patch(Ellipse((5.00, 3.47), 2.25, 0.90, facecolor=WHITE, edgecolor=NAVY, lw=0.65, zorder=3))
    ax.text(5.00, 3.47, "Norms ($M_j$)", fontsize=5.4, ha="center", va="center", zorder=4)
    ax.add_patch(Ellipse((8.40, 3.47), 2.25, 0.90, facecolor=TINT_B, edgecolor=BURG, lw=0.75, zorder=3))
    ax.text(8.40, 3.47, "Outcome ($Y_j$)", fontsize=5.4, fontweight="bold", color=BURG, ha="center", va="center", zorder=4)
    triangle_arrow(ax, 2.62, 3.47, 3.85, 3.47, color=NAVY, lw=0.72)
    ax.text(3.24, 3.70, "$a_B$", fontsize=5.5, ha="center")
    triangle_arrow(ax, 6.14, 3.47, 7.25, 3.47, color=BURG, lw=0.85)
    ax.text(6.70, 3.70, "$b_B$", fontsize=5.5, color=BURG, ha="center")
    # Within level
    ax.add_patch(Rectangle((0.55, 0.90), 2.05, 0.85, facecolor=WHITE, edgecolor=NAVY, lw=0.65, zorder=3))
    ax.text(1.57, 1.32, "Autonomy ($X_{ij}$)", fontsize=5.3, ha="center", va="center", zorder=4)
    ax.add_patch(Rectangle((3.92, 0.90), 2.15, 0.85, facecolor=WHITE, edgecolor=NAVY, lw=0.65, zorder=3))
    ax.text(5.00, 1.32, "Affect ($M_{ij}$)", fontsize=5.3, ha="center", va="center", zorder=4)
    ax.add_patch(Rectangle((7.32, 0.90), 2.15, 0.85, facecolor=TINT_B, edgecolor=BURG, lw=0.75, zorder=3))
    ax.text(8.40, 1.32, "Outcome ($Y_{ij}$)", fontsize=5.3, fontweight="bold", color=BURG, ha="center", va="center", zorder=4)
    triangle_arrow(ax, 2.62, 1.32, 3.90, 1.32, color=NAVY, lw=0.72)
    ax.text(3.26, 1.54, "$a_W$", fontsize=5.5, ha="center")
    triangle_arrow(ax, 6.09, 1.32, 7.30, 1.32, color=BURG, lw=0.85)
    ax.text(6.70, 1.54, "$b_W$", fontsize=5.5, color=BURG, ha="center")
    triangle_arrow(ax, 5.00, 3.00, 5.00, 1.78, color=MUTED, lw=0.60, ls=":", head_len=0.16, head_wid=0.11)
    triangle_arrow(ax, 8.40, 3.00, 8.40, 1.78, color=MUTED, lw=0.60, ls=":", head_len=0.16, head_wid=0.11)

    # ------------------------------------------------------------------ (5) CLD Feedback Loop
    ax = axes[2, 0]
    ax.text(0.15, 4.92, "e   Causal Loop Diagram (CLD: R1 / B1 Feedback)", fontsize=7.0, fontweight="bold", color=INK, va="top")
    ax.plot([0.15, 9.85], [4.56, 4.56], color=NAVY, lw=0.65)
    ax.text(1.50, 2.38, "Platform\nAdoption", fontsize=6.4, fontweight="bold", color=INK, ha="center", va="center")
    ax.text(5.00, 3.95, "Data\nDensity", fontsize=6.4, fontweight="bold", color=INK, ha="center", va="center")
    ax.text(8.50, 2.38, "Match\nQuality", fontsize=6.4, fontweight="bold", color=INK, ha="center", va="center")
    ax.text(5.00, 0.78, "Congestion &\nPrivacy Risk", fontsize=6.2, fontweight="bold", color=BURG, ha="center", va="center")
    triangle_arrow(ax, 2.15, 2.75, 4.25, 3.85, color=NAVY, lw=0.82, rad=-0.18)
    ax.text(2.95, 3.55, "$+$", fontsize=7.0, color=NAVY, fontweight="bold")
    triangle_arrow(ax, 5.75, 3.85, 7.85, 2.75, color=NAVY, lw=0.82, rad=-0.18)
    ax.text(6.95, 3.55, "$+$", fontsize=7.0, color=NAVY, fontweight="bold")
    triangle_arrow(ax, 7.65, 2.38, 2.35, 2.38, color=NAVY, lw=0.82)
    ax.text(5.00, 2.58, "$+$", fontsize=7.0, color=NAVY, fontweight="bold", ha="center")
    triangle_arrow(ax, 2.15, 1.98, 4.00, 0.85, color=BURG, lw=0.82, rad=0.18)
    ax.text(2.92, 1.05, "$+$", fontsize=7.0, color=BURG, fontweight="bold")
    triangle_arrow(ax, 6.00, 0.85, 7.85, 1.98, color=BURG, lw=0.82, rad=0.18)
    ax.text(6.98, 1.05, "$-$", fontsize=7.0, color=BURG, fontweight="bold")
    ax.text(5.00, 3.10, "R1 (Reinforcing)", fontsize=5.6, fontweight="bold", color=NAVY, ha="center")
    ax.text(5.00, 1.62, "B1 (Balancing)", fontsize=5.6, fontweight="bold", color=BURG, ha="center")

    # ------------------------------------------------------------------ (6) Process Tracing
    ax = axes[2, 1]
    ax.text(0.15, 4.92, "f   Process Tracing Causal Sequence", fontsize=7.0, fontweight="bold", color=INK, va="top")
    ax.plot([0.15, 9.85], [4.56, 4.56], color=NAVY, lw=0.65)
    pt_nodes = [
        (1.25, "Antecedent $X$", "Fiscal stress\n($t_0$)", NAVY, WHITE, "Baseline"),
        (3.75, "Entity 1", "Coalition\nmobilizes ($t_1$)", NAVY, WHITE, "Hoop test:\nMinutes"),
        (6.25, "Entity 2", "Agenda rule\nreform ($t_2$)", BURG, TINT_B, "Smoking gun:\nVeto pivot"),
        (8.75, "Outcome $Y$", "Policy\nenacted ($t_3$)", NAVY, WHITE, "Statutory:\nFY2019"),
    ]
    for cx, title, body, ec, fc, test_note in pt_nodes:
        ax.add_patch(Rectangle((cx - 0.96, 2.15), 1.92, 1.45, facecolor=fc, edgecolor=ec, lw=0.72, zorder=3))
        ax.text(cx, 3.22, title, fontsize=5.4, fontweight="bold", color=ec, ha="center", va="center", zorder=4)
        ax.text(cx, 2.60, body, fontsize=4.9, color=MUTED, ha="center", va="center", linespacing=1.22, zorder=4)
        ax.text(cx, 1.56, test_note, fontsize=4.7, color=BURG if ec == BURG else MUTED,
                ha="center", va="center", linespacing=1.2)
    h_block_arrow(ax, 2.26, 2.74, 2.87, shaft_h=0.22, head_h=0.46, head_w=0.24)
    h_block_arrow(ax, 4.76, 5.24, 2.87, shaft_h=0.22, head_h=0.46, head_w=0.24, facecolor=TINT_B, edgecolor=BURG)
    h_block_arrow(ax, 7.26, 7.74, 2.87, shaft_h=0.22, head_h=0.46, head_w=0.24)
    ax.plot([0.35, 9.65], [0.85, 0.85], color=HAIR, lw=0.75)
    for cx, t_lbl in [(1.25, "$t_0$"), (3.75, "$t_1$"), (6.25, "$t_2$"), (8.75, "$t_3$")]:
        ax.plot([cx, cx], [0.76, 0.94], color=NAVY, lw=0.65)
        ax.text(cx, 0.62, t_lbl, fontsize=5.3, color=INK, ha="center", va="top")

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    fig.savefig(out_path, dpi=400, facecolor=WHITE)
    plt.close(fig)
    print(f"Saved {out_path}")


def build_zh_suite(out_path: str) -> None:
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["SimHei", "Microsoft YaHei", "DejaVu Sans"],
        "mathtext.fontset": "stix",
        "axes.unicode_minus": False,
        "figure.facecolor": WHITE,
        "axes.facecolor": WHITE,
    })

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.30, 5.35), dpi=400, facecolor=WHITE)
    fig.subplots_adjust(left=0.03, right=0.97, top=0.92, bottom=0.03, hspace=0.24)
    fig.suptitle("Track B-1  ·  中文 CSSCI 顶刊黑宋混排机理框架图预览（16.0 cm 满栏宽）",
                 fontsize=9.4, fontweight="bold", color=INK, fontfamily="SimHei", y=0.968)

    # ------------------------------------------------------------------ (1) 《管理世界》16cm 机制图
    ax1.set_xlim(0, 16.0)
    ax1.set_ylim(0, 5.2)
    ax1.axis("off")
    ax1.text(0.2, 4.92, "a   《管理世界》16 cm 黑宋混排理论机制框架图", fontsize=7.6,
             fontfamily="SimHei", fontweight="bold", color=INK, va="top")
    ax1.plot([0.2, 15.8], [4.48, 4.48], color=NAVY, lw=0.75)

    # Stage 1
    ax1.add_patch(Rectangle((0.35, 1.35), 3.35, 2.35, facecolor=WHITE, edgecolor=NAVY, lw=0.75, zorder=3))
    ax1.text(2.02, 3.22, "制度驱动层", fontsize=7.5, fontfamily="SimHei", fontweight="bold", color=NAVY, ha="center")
    ax1.text(2.02, 2.18, "数据要素交易平台建设\n产权登记与合规治理\n公共数据授权开放",
             fontsize=6.2, fontfamily="SimSun", color=INK, ha="center", va="center", linespacing=1.45)

    # Stage 2 dual mediators
    ax1.add_patch(Rectangle((5.75, 2.75), 4.45, 1.38, facecolor=TINT_B, edgecolor=BURG, lw=0.80, zorder=3))
    ax1.text(7.97, 3.78, "信息摩擦缓解机制", fontsize=7.3, fontfamily="SimHei", fontweight="bold", color=BURG, ha="center")
    ax1.text(7.97, 3.16, "降低银企信息不对称\n提升外部融资可得性 ($H_1$)",
             fontsize=6.0, fontfamily="SimSun", color=INK, ha="center", va="center", linespacing=1.35)

    ax1.add_patch(Rectangle((5.75, 0.92), 4.45, 1.38, facecolor=WHITE, edgecolor=NAVY, lw=0.70, zorder=3))
    ax1.text(7.97, 1.95, "协同创新溢出机制", fontsize=7.3, fontfamily="SimHei", fontweight="bold", color=NAVY, ha="center")
    ax1.text(7.97, 1.33, "跨链知识共享与算法复用\n加速绿色与数字专利转化 ($H_2$)",
             fontsize=6.0, fontfamily="SimSun", color=INK, ha="center", va="center", linespacing=1.35)

    # Stage 3
    ax1.add_patch(Rectangle((12.30, 1.35), 3.35, 2.35, facecolor=WHITE, edgecolor=NAVY, lw=0.75, zorder=3))
    ax1.text(13.97, 3.22, "绩效结果层", fontsize=7.5, fontfamily="SimHei", fontweight="bold", color=NAVY, ha="center")
    ax1.text(13.97, 2.18, "企业全要素生产率\n(TFP_LP / TFP_OP)\n高质量发展水平",
             fontsize=6.2, fontfamily="SimSun", color=INK, ha="center", va="center", linespacing=1.45)

    # Polygon block arrows + orthogonal branching
    h_block_arrow(ax1, 3.88, 4.95, 2.52, shaft_h=0.22, head_h=0.46, head_w=0.30)
    ax1.plot([4.98, 5.28, 5.28], [2.52, 2.52, 3.44], color=BURG, lw=0.80)
    triangle_arrow(ax1, 5.28, 3.44, 5.73, 3.44, color=BURG, lw=0.80, head_len=0.22, head_wid=0.15)
    ax1.plot([4.98, 5.28, 5.28], [2.52, 2.52, 1.61], color=NAVY, lw=0.75)
    triangle_arrow(ax1, 5.28, 1.61, 5.73, 1.61, color=NAVY, lw=0.75, head_len=0.22, head_wid=0.15)

    ax1.plot([10.22, 10.72, 10.72], [3.44, 3.44, 2.52], color=BURG, lw=0.80)
    ax1.plot([10.22, 10.72, 10.72], [1.61, 1.61, 2.52], color=NAVY, lw=0.75)
    h_block_arrow(ax1, 10.90, 12.12, 2.52, shaft_h=0.22, head_h=0.46, head_w=0.30, facecolor=TINT_B, edgecolor=BURG)

    ax1.plot([0.2, 15.8], [0.48, 0.48], color=HAIR, lw=0.60)
    ax1.text(0.25, 0.24, "注：结构标题采用黑体 (SimHei)，正文描述采用宋体 (SimSun)，变量参数采用 STIX 斜体；对应源码：templates/hss-tikz-zh/management_world_16cm.tex",
             fontsize=5.3, fontfamily="SimSun", color=MUTED, va="center")

    # ------------------------------------------------------------------ (2) 复杂长文本有调节的中介效应图
    ax2.set_xlim(0, 16.0)
    ax2.set_ylim(0, 5.4)
    ax2.axis("off")
    ax2.text(0.2, 5.12, "b   复杂长文本有调节的中介效应图（Moderated Mediation）", fontsize=7.6,
             fontfamily="SimHei", fontweight="bold", color=INK, va="top")
    ax2.plot([0.2, 15.8], [4.68, 4.68], color=NAVY, lw=0.75)

    # X, M, Y, W
    ax2.add_patch(Rectangle((0.40, 1.72), 3.70, 1.38, facecolor=WHITE, edgecolor=NAVY, lw=0.75, zorder=3))
    ax2.text(2.25, 2.72, "数字化转型强度 ($X$)", fontsize=6.9, fontfamily="SimHei", fontweight="bold", color=NAVY, ha="center")
    ax2.text(2.25, 2.12, "底层架构升级、业务流程\n在线化与数据中台投入", fontsize=5.8, fontfamily="SimSun", color=INK, ha="center", va="center", linespacing=1.35)

    ax2.add_patch(Rectangle((5.75, 3.05), 4.50, 1.35, facecolor=TINT_B, edgecolor=BURG, lw=0.80, zorder=3))
    ax2.text(8.00, 4.02, "供应链韧性 ($M$)", fontsize=7.0, fontfamily="SimHei", fontweight="bold", color=BURG, ha="center")
    ax2.text(8.00, 3.44, "断链预警响应速度、替代供应商\n切换与关键物料库存弹性", fontsize=5.8, fontfamily="SimSun", color=INK, ha="center", va="center", linespacing=1.35)

    ax2.add_patch(Rectangle((11.90, 1.72), 3.70, 1.38, facecolor=WHITE, edgecolor=NAVY, lw=0.75, zorder=3))
    ax2.text(13.75, 2.72, "企业市场价值 ($Y$)", fontsize=6.9, fontfamily="SimHei", fontweight="bold", color=NAVY, ha="center")
    ax2.text(13.75, 2.12, "托宾 $Q$ 值、长期超额回报\n与行业竞争护城河", fontsize=5.8, fontfamily="SimSun", color=INK, ha="center", va="center", linespacing=1.35)

    ax2.add_patch(Rectangle((5.75, 0.38), 4.50, 1.25, facecolor=TINT_N, edgecolor=SLATE, lw=0.70, ls="--", zorder=3))
    ax2.text(8.00, 1.26, "制度环境与产权保护 ($W$)", fontsize=6.9, fontfamily="SimHei", fontweight="bold", color=SLATE, ha="center")
    ax2.text(8.00, 0.72, "知识产权执法强度、营商环境\n指数及行业竞争激烈程度", fontsize=5.8, fontfamily="SimSun", color=INK, ha="center", va="center", linespacing=1.35)

    # Arrows enforcing 7 Iron Laws
    ax2.plot([2.25, 2.25], [3.12, 3.72], color=BURG, lw=0.85)
    triangle_arrow(ax2, 2.25, 3.72, 5.73, 3.72, color=BURG, lw=0.85, head_len=0.22, head_wid=0.15)
    ax2.text(3.98, 3.92, "$H_1\\ (+)$", fontsize=6.1, color=BURG, ha="center",
             bbox=dict(facecolor=WHITE, edgecolor="none", pad=0.8))

    ax2.plot([10.27, 13.75], [3.72, 3.72], color=BURG, lw=0.85)
    triangle_arrow(ax2, 13.75, 3.72, 13.75, 3.12, color=BURG, lw=0.85, head_len=0.22, head_wid=0.15)
    ax2.text(12.02, 3.92, "$H_2\\ (+)$", fontsize=6.1, color=BURG, ha="center",
             bbox=dict(facecolor=WHITE, edgecolor="none", pad=0.8))

    triangle_arrow(ax2, 4.12, 2.41, 11.88, 2.41, color=NAVY, lw=0.78, head_len=0.22, head_wid=0.15)
    ax2.text(8.00, 2.60, "直接效应 $c'$", fontsize=5.9, fontfamily="SimSun", color=INK, ha="center",
             bbox=dict(facecolor=WHITE, edgecolor="none", pad=0.8))

    triangle_arrow(ax2, 8.00, 1.65, 8.00, 2.38, color=SLATE, lw=0.72, ls="--", head_len=0.20, head_wid=0.14)
    ax2.text(8.22, 1.98, "调节 $H_3$", fontsize=5.6, fontfamily="SimSun", color=SLATE, va="center")

    ax2.plot([5.75, 4.82, 4.82], [1.00, 1.00, 3.72], color=MUTED, lw=0.65, ls=":")
    triangle_arrow(ax2, 4.82, 3.35, 4.82, 3.70, color=MUTED, lw=0.65, ls=":", head_len=0.18, head_wid=0.12)
    ax2.text(4.62, 1.25, "第一阶段\n调节 $H_4$", fontsize=5.3, fontfamily="SimSun", color=MUTED,
             ha="right", va="center", linespacing=1.22,
             bbox=dict(facecolor=WHITE, edgecolor="none", pad=0.6))

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    fig.savefig(out_path, dpi=400, facecolor=WHITE)
    plt.close(fig)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    out_dir = os.path.join(REPO_ROOT, "gallery", "hss")
    build_en_suite(os.path.join(out_dir, "hss_mechanisms_en_suite.png"))
    build_zh_suite(os.path.join(out_dir, "hss_mechanisms_zh_suite.png"))
