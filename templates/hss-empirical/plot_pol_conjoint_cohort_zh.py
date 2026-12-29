"""政治学/人口学/社会调查：纯黑白灰双面板实证图（400 DPI，14.8 cm 宽）.

（a）联合实验（Conjoint Experiment）AMCE 效应与参照组内嵌 0 线标注
（b）出生世代制度信任分化曲线（曲线末端 Direct Labeling，无遮挡图例框）
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# 严格统一中文宋体/黑体 + STIXGeneral 西文/数字衬线
plt.rcParams.update({
    "font.family": ["STIXGeneral", "Noto Serif SC", "SimSun", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "axes.unicode_minus": False,
    "axes.edgecolor": "#1A1A1A",
    "axes.linewidth": 0.60,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.color": "#1A1A1A",
    "ytick.color": "#1A1A1A",
    "xtick.major.width": 0.55,
    "ytick.major.width": 0.55,
    "xtick.major.size": 2.8,
    "ytick.major.size": 2.8,
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
})


def tight_trim_png(path: str, pad_px: int = 36, dpi: int = 400) -> tuple[int, int]:
    img = Image.open(path).convert("RGB")
    arr = np.array(img, dtype=np.uint8)
    arr[(arr[:, :, 0] >= 250) & (arr[:, :, 1] >= 250) & (arr[:, :, 2] >= 250)] = 255
    ys, xs = np.where(np.any(arr < 245, axis=2))
    h, w = arr.shape[:2]
    crop = arr[max(0, ys.min() - pad_px):min(h, ys.max() + pad_px),
               max(0, xs.min() - pad_px):min(w, xs.max() + pad_px)]
    out = Image.fromarray(crop)
    out.save(path, dpi=(dpi, dpi))
    return out.size


def build_conjoint_cohort_zh(out_path: str) -> None:
    # 14.8 cm exact width = 5.83 in
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(5.83, 3.30), dpi=400,
                                   gridspec_kw={"width_ratios": [1.06, 1.0], "wspace": 0.28})
    fig.patch.set_facecolor("#FFFFFF")

    # ------------------------------------------------------------------ (a) Conjoint AMCE
    # (label, est, se, is_header, is_ref)
    rows = [
        ("公共服务供给",     None,   None,  True,  False),
        ("  基础医疗（参照）", 0.000, 0.000, False, True),
        ("  普惠托育",       0.052,  0.013, False, False),
        ("  社区养老",       0.074,  0.014, False, False),
        ("财政透明度",       None,   None,  True,  False),
        ("  仅结果公告（参照）", 0.000, 0.000, False, True),
        ("  明细公开+听证",  0.088,  0.015, False, False),
        ("回应时效",         None,   None,  True,  False),
        ("  超 15 日（参照）", 0.000, 0.000, False, True),
        ("  7 日内办结",     0.041,  0.012, False, False),
        ("  48 小时反馈",    0.065,  0.014, False, False),
    ]
    ys = np.arange(len(rows))[::-1]
    ax1.axvline(0.0, color="#666666", lw=0.60, ls="--", zorder=1)

    for lbl, est, se, is_hdr, is_ref in zip([r[0] for r in rows],
                                             [r[1] for r in rows],
                                             [r[2] for r in rows],
                                             [r[3] for r in rows],
                                             [r[4] for r in rows]):
        pass

    for y, (lbl, est, se, is_hdr, is_ref) in zip(ys, rows):
        if is_hdr:
            ax1.text(-0.046, y, lbl, fontsize=6.6, fontweight="bold",
                     fontfamily="Noto Sans SC", color="#111111", va="center", ha="left")
            continue
        if is_ref:
            ax1.scatter([0.0], [y], s=18, facecolor="#FFFFFF", edgecolor="#222222", lw=0.80, zorder=4)
            ax1.text(0.008, y, "参照", fontsize=5.6, fontfamily="Noto Serif SC",
                     color="#555555", va="center", ha="left")
        else:
            ci = 1.96 * se
            ax1.plot([est - ci, est + ci], [y, y], color="#222222", lw=0.90, zorder=3)
            ax1.scatter([est], [y], s=20, facecolor="#111111", edgecolor="#FFFFFF", lw=0.4, zorder=4)

    non_hdr_ys = [y for y, r in zip(ys, rows) if not r[3]]
    non_hdr_lbls = [r[0].strip() for r in rows if not r[3]]
    ax1.set_yticks(non_hdr_ys)
    ax1.set_yticklabels(non_hdr_lbls,
                        fontsize=5.9, fontfamily="Noto Serif SC", color="#222222")
    ax1.set_xlim(-0.050, 0.132)
    ax1.set_ylim(-0.65, len(rows) - 0.15)
    ax1.set_xticks([-0.04, 0.00, 0.04, 0.08, 0.12])
    ax1.set_xticklabels(["−0.04", "0.00", "0.04", "0.08", "0.12"], fontsize=6.3)
    ax1.set_xlabel("平均边际成分效应 (AMCE)", fontsize=6.6, fontfamily="Noto Serif SC", labelpad=4)
    ax1.set_title("（a）政策属性联合实验效应", fontsize=7.5, fontweight="bold",
                  fontfamily="Noto Sans SC", loc="center", pad=8)

    # ------------------------------------------------------------------ (b) Cohort Trust Divergence
    years = np.array([2005, 2008, 2011, 2014, 2017, 2020, 2023])
    c_1960 = np.array([3.68, 3.74, 3.81, 3.85, 3.89, 3.94, 3.98])
    c_1970 = np.array([3.52, 3.56, 3.60, 3.62, 3.64, 3.68, 3.71])
    c_1980 = np.array([3.38, 3.35, 3.31, 3.29, 3.34, 3.38, 3.41])
    c_1990 = np.array([3.24, 3.16, 3.08, 3.02, 2.98, 2.96, 2.95])

    series = [
        ("60 后", c_1960, "#111111", "-",  "o", 1.15),
        ("70 后", c_1970, "#444444", "--", "s", 1.00),
        ("80 后", c_1980, "#6E6E6E", "-.", "^", 0.95),
        ("90 后", c_1990, "#222222", ":",  "D", 1.05),
    ]
    for name, vals, col, ls, mk, lw in series:
        ax2.plot(years, vals, color=col, ls=ls, lw=lw, zorder=3)
        ax2.scatter(years, vals, s=16, marker=mk,
                    facecolor="#111111" if name == "60 后" else "#FFFFFF",
                    edgecolor=col, linewidth=0.75, zorder=4)
        # Direct end-of-curve label (zero occluding legend box)
        ax2.text(years[-1] + 0.55, vals[-1], name, fontsize=6.2,
                 fontweight="bold" if name in ("60 后", "90 后") else "normal",
                 fontfamily="Noto Sans SC", color=col, va="center", ha="left")

    ax2.set_xlim(2004.0, 2027.2)
    ax2.set_ylim(2.78, 4.16)
    ax2.set_xticks([2005, 2010, 2015, 2020, 2023])
    ax2.set_xticklabels(["2005", "2010", "2015", "2020", "2023"], fontsize=6.3)
    ax2.set_yticks([2.8, 3.1, 3.4, 3.7, 4.0])
    ax2.set_yticklabels(["2.8", "3.1", "3.4", "3.7", "4.0"], fontsize=6.3)
    ax2.set_xlabel("调查年份", fontsize=6.6, fontfamily="Noto Serif SC", labelpad=4)
    ax2.set_ylabel("制度信任均值（1–5 量表）", fontsize=6.5, fontfamily="Noto Serif SC", labelpad=3)
    ax2.set_title("（b）出生世代制度信任分化趋势", fontsize=7.5, fontweight="bold",
                  fontfamily="Noto Sans SC", loc="center", pad=8)

    # Clean bottom note
    fig.text(0.015, 0.015,
             "注：（a）误差棒示 95% 置信区间，空心点示参照基准；（b）纯黑白灰阶叠加线型与点型编码，黑白印刷 100% 可辨。",
             fontsize=5.3, fontfamily="Noto Serif SC", color="#555555")

    fig.subplots_adjust(left=0.20, right=0.96, top=0.87, bottom=0.19)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    fig.savefig(out_path, dpi=400, facecolor="#FFFFFF")
    plt.close(fig)
    w_px, h_px = tight_trim_png(out_path, pad_px=36, dpi=400)
    print(f"OK [matplotlib] -> {out_path} ({w_px} x {h_px} px, {w_px/400*2.54:.2f} x {h_px/400*2.54:.2f} cm)")


if __name__ == "__main__":
    out_file = os.path.join(REPO_ROOT, "gallery", "hss", "tikz", "plot_pol_conjoint_cohort_zh.png")
    build_conjoint_cohort_zh(out_file)
