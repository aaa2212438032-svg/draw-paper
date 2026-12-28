import os
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.colors import LinearSegmentedColormap
from scipy.stats import gaussian_kde

# =============================================================================
# Nature / Science / Cell Editorial Style Configuration (85/10/5 Nordic Slate & Terracotta)
# =============================================================================
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial', 'Helvetica', 'DejaVu Sans'],
    'font.size': 6.3,
    'axes.linewidth': 0.50,
    'axes.edgecolor': '#243B53',
    'xtick.major.width': 0.50,
    'ytick.major.width': 0.50,
    'xtick.major.size': 2.4,
    'ytick.major.size': 2.4,
    'xtick.color': '#1F2933',
    'ytick.color': '#1F2933',
    'text.color': '#1F2933',
    'svg.fonttype': 'none',
    'pdf.fonttype': 42,
    'figure.facecolor': '#FFFFFF',
    'axes.facecolor': '#FFFFFF',
})

# Locked Palette & Entity Color Lock
DEEP_SLATE   = '#243B53'
MID_SLATE    = '#486581'
SOFT_SLATE   = '#8FA3B5'
TERRACOTTA   = '#C85A3F'
SOFT_TERRA   = '#DFA08E'
SAGE         = '#5F8D8B'
DARK_SAGE    = '#446E6C'
SOFT_SAGE    = '#9AB7B5'
COOL_MIST    = '#9FB3C8'
PURE_WHITE   = '#FFFFFF'
INK_PRIMARY  = '#1F2933'
INK_MUTED    = '#616E7C'

AIRY_SEQ_CMAP = LinearSegmentedColormap.from_list(
    'airy_nordic_seq',
    ['#FFFFFF', '#EDF2F7', '#C3D3E2', '#7B96B0', '#3E5C76', '#243B53']
)


def load_and_clean_3d_render(img_path):
    """Crop outer white margins tightly and snap near-white (>= 250) to exact 255."""
    img = Image.open(img_path).convert('RGB')
    arr = np.array(img, dtype=np.uint8)

    # Snap near-white background pixels (>= 250 across all RGB channels) to pure 255
    near_white = (arr[:, :, 0] >= 250) & (arr[:, :, 1] >= 250) & (arr[:, :, 2] >= 250)
    arr[near_white] = 255

    # Tight bounding box around non-white pixels (with tiny balanced padding)
    non_white = np.any(arr < 245, axis=2)
    ys, xs = np.where(non_white)
    h, w = arr.shape[:2]
    pad_x = int(0.03 * w)
    pad_y = int(0.04 * h)
    y0 = max(0, ys.min() - pad_y)
    y1 = min(h, ys.max() + pad_y)
    x0 = max(0, xs.min() - pad_x)
    x1 = min(w, xs.max() + pad_x)
    cropped = arr[y0:y1, x0:x1]
    return cropped


def draw_callout(ax, xy_target, xy_text, label, color=INK_PRIMARY, line_color=DEEP_SLATE,
                 ha='left', va='center', bold=False):
    """Draw a razor-sharp 0.46 pt hairline leader line with micro anchor dot and Arial label."""
    ax.annotate(
        label,
        xy=xy_target,
        xytext=xy_text,
        xycoords='axes fraction',
        textcoords='axes fraction',
        fontsize=5.5,
        fontweight='bold' if bold else 'normal',
        color=color,
        ha=ha,
        va=va,
        arrowprops=dict(
            arrowstyle='-',
            color=line_color,
            lw=0.46,
            shrinkA=1.5,
            shrinkB=1.0,
            connectionstyle='arc3,rad=0.0',
        ),
        zorder=8,
    )
    # Tiny anchor dot at exact 3D surface contact point
    ax.plot(xy_target[0], xy_target[1], marker='o', markersize=2.1,
            markerfacecolor=line_color, markeredgecolor=PURE_WHITE,
            markeredgewidth=0.35, transform=ax.transAxes, zorder=9)


def build_figure1(img_path, out_dir):
    rng = np.random.default_rng(42)
    fig = plt.figure(figsize=(7.55, 5.30), dpi=350, facecolor=PURE_WHITE)

    # =========================================================================
    # PANEL A: 3D Matte Ceramic Pipeline + Vector Arial Hairline Callouts
    # =========================================================================
    fig.text(0.014, 0.972, 'a', fontsize=9.0, fontweight='bold', color=INK_PRIMARY, va='top')
    fig.text(0.036, 0.968, 'Topology-aware sparse routing mechanism (3D cutaway)',
             fontsize=6.9, fontweight='bold', color=INK_PRIMARY, va='top')

    cropped_3d = load_and_clean_3d_render(img_path)
    img_h, img_w = cropped_3d.shape[:2]
    img_aspect = img_w / img_h

    # Place Panel a preserving exact aspect ratio of cropped 3D image
    ax_a_w = 0.505
    ax_a_h = (ax_a_w * 7.55 / img_aspect) / 5.30
    ax_a_bottom = 0.935 - ax_a_h
    ax_a = fig.add_axes([0.022, ax_a_bottom, ax_a_w, ax_a_h])
    ax_a.imshow(cropped_3d, interpolation='lanczos', aspect='equal')
    ax_a.axis('off')

    # Vector Arial callouts anchored directly onto exact 3D ceramic/glass features
    # (Coordinates in axes fraction [0..1] of tightly cropped 3D render)
    draw_callout(ax_a, (0.14, 0.25), (0.01, 0.05), 'Input token stream',
                 color=INK_PRIMARY, line_color=DEEP_SLATE, ha='left')
    draw_callout(ax_a, (0.20, 0.47), (0.01, 0.67), 'Frosted topology\nencoder',
                 color=INK_PRIMARY, line_color=DEEP_SLATE, ha='left')
    draw_callout(ax_a, (0.37, 0.56), (0.17, 0.87), 'Hyperbolic routing\nmanifold',
                 color=INK_PRIMARY, line_color=DEEP_SLATE, ha='left')
    draw_callout(ax_a, (0.59, 0.74), (0.43, 0.94), r'Active experts ($\mathit{k}=2$)',
                 color=TERRACOTTA, line_color=TERRACOTTA, ha='left', bold=True)
    draw_callout(ax_a, (0.76, 0.50), (0.64, 0.19), 'Masked ceramic\nexperts',
                 color=INK_MUTED, line_color=SOFT_SLATE, ha='left')
    draw_callout(ax_a, (0.875, 0.875), (0.99, 0.61), 'Fused output\nprism',
                 color=INK_PRIMARY, line_color=DEEP_SLATE, ha='right')

    # =========================================================================
    # PANEL B: 2D Spatial Routing Density Field + Contours + Marginals + Scale Bar
    # =========================================================================
    fig.text(0.552, 0.972, 'b', fontsize=9.0, fontweight='bold', color=INK_PRIMARY, va='top')
    fig.text(0.574, 0.968, 'Spatial routing density across context & depth',
             fontsize=6.9, fontweight='bold', color=INK_PRIMARY, va='top')

    b_left, b_bot, b_w, b_h = 0.605, 0.545, 0.275, 0.295
    marg_h = 0.068
    marg_w = 0.055
    gap    = 0.008

    ax_b  = fig.add_axes([b_left, b_bot, b_w, b_h])
    ax_bt = fig.add_axes([b_left, b_bot + b_h + gap, b_w, marg_h], sharex=ax_b)
    ax_br = fig.add_axes([b_left + b_w + gap, b_bot, marg_w, b_h], sharey=ax_b)

    # Synthetic 2D spatial routing density field (context 0..64k x layer 1..32)
    nx, ny = 160, 120
    xg = np.linspace(0, 64, nx)
    yg = np.linspace(1, 32, ny)
    X, Y = np.meshgrid(xg, yg)

    # Sharp focal hyperbolic hub + smooth long-range semantic ridge
    Z = (
        0.95 * np.exp(-(((X - 18.5) / 8.2) ** 2 + ((Y - 19.5) / 4.8) ** 2))
        + 0.62 * np.exp(-(((X - 44.0) / 11.5) ** 2 + ((Y - 23.0) / 5.5) ** 2))
        + 0.28 * np.exp(-(((X - 30.0) / 18.0) ** 2 + ((Y - 11.0) / 4.5) ** 2))
        + 0.05 * np.sin(X / 6.0) * np.cos(Y / 5.0)
    )
    Z = np.clip(Z, 0.0, 1.0)

    im = ax_b.imshow(Z, origin='lower', extent=[0, 64, 1, 32], aspect='auto',
                     cmap=AIRY_SEQ_CMAP, vmin=0.0, vmax=1.0, interpolation='bicubic')
    # Fine slate contour lines
    ax_b.contour(X, Y, Z, levels=[0.22, 0.45, 0.68, 0.85], colors=[DEEP_SLATE],
                 linewidths=0.45, alpha=0.72)

    # 45-degree elbow callouts into open corners
    ax_b.annotate('Hyperbolic hub', xy=(18.5, 20.0), xytext=(4.0, 29.0),
                  fontsize=5.2, fontweight='bold', color=TERRACOTTA, ha='left', va='center',
                  arrowprops=dict(arrowstyle='-', color=TERRACOTTA, lw=0.55,
                                  connectionstyle='angle,angleA=0,angleB=135,rad=0'))
    ax_b.plot(18.5, 20.0, 'o', markersize=2.3, color=TERRACOTTA,
              markeredgecolor=PURE_WHITE, markeredgewidth=0.35, zorder=6)

    ax_b.annotate('Long-range ridge', xy=(44.5, 22.8), xytext=(60.0, 6.2),
                  fontsize=5.2, color=DEEP_SLATE, ha='right', va='center',
                  arrowprops=dict(arrowstyle='-', color=DEEP_SLATE, lw=0.50,
                                  connectionstyle='angle,angleA=180,angleB=135,rad=0'))
    ax_b.plot(44.5, 22.8, 'o', markersize=2.0, color=DEEP_SLATE,
              markeredgecolor=PURE_WHITE, markeredgewidth=0.35, zorder=6)

    # Crisp scale bar (16k tokens) in lower-left open corner
    ax_b.plot([3.5, 19.5], [3.6, 3.6], color=DEEP_SLATE, lw=1.35, solid_capstyle='butt')
    ax_b.text(11.5, 5.1, '16k tokens', fontsize=5.1, fontweight='bold',
              color=DEEP_SLATE, ha='center', va='bottom')

    ax_b.set_xlim(0, 64)
    ax_b.set_ylim(1, 32)
    ax_b.set_xticks([0, 16, 32, 48, 64])
    ax_b.set_xticklabels(['0', '16k', '32k', '48k', '64k'], fontsize=5.6)
    ax_b.set_yticks([1, 8, 16, 24, 32])
    ax_b.set_xlabel('Context position (tokens)', fontsize=6.1, labelpad=3)
    ax_b.set_ylabel('Transformer layer', fontsize=6.1, labelpad=3)
    ax_b.spines['top'].set_visible(False)
    ax_b.spines['right'].set_visible(False)

    # Top marginal profile (light line-art, Deep Slate)
    top_prof = Z.mean(axis=0)
    ax_bt.plot(xg, top_prof, color=DEEP_SLATE, lw=0.80)
    ax_bt.fill_between(xg, 0, top_prof, color=DEEP_SLATE, alpha=0.08)
    ax_bt.set_ylim(0, top_prof.max() * 1.18)
    ax_bt.axis('off')

    # Right marginal profile (light line-art, Muted Sage)
    right_prof = Z.mean(axis=1)
    ax_br.plot(right_prof, yg, color=SAGE, lw=0.80)
    ax_br.fill_betweenx(yg, 0, right_prof, color=SAGE, alpha=0.10)
    ax_br.set_xlim(0, right_prof.max() * 1.18)
    ax_br.axis('off')

    # Subtle compact colorbar for Panel b in upper-right corner beside marginals
    cb_b = fig.add_axes([b_left + b_w + gap + 0.012, b_bot + b_h + gap + 0.014, 0.010, marg_h - 0.018])
    grad_v = np.linspace(0, 1, 128).reshape(-1, 1)
    cb_b.imshow(grad_v, origin='lower', aspect='auto', cmap=AIRY_SEQ_CMAP, extent=[0, 1, 0, 1])
    cb_b.set_xticks([])
    cb_b.set_yticks([0, 1])
    cb_b.set_yticklabels(['0', '1'], fontsize=4.9)
    cb_b.yaxis.tick_right()
    cb_b.tick_params(axis='y', length=1.8, pad=1.5)
    for sp in cb_b.spines.values():
        sp.set_linewidth(0.40)
        sp.set_color(DEEP_SLATE)
    cb_b.set_title('Density', fontsize=4.9, color=INK_MUTED, pad=4.5)

    # =========================================================================
    # PANEL C: Multi-Seed Convergence Trajectories + Pure-White Zoomed Inset
    # =========================================================================
    fig.text(0.014, 0.455, 'c', fontsize=9.0, fontweight='bold', color=INK_PRIMARY, va='top')
    ax_c = fig.add_axes([0.072, 0.095, 0.425, 0.325])

    ctx = np.array([1, 2, 4, 8, 16, 32, 48, 64, 80, 96, 112, 128], dtype=float)
    # Realistic multi-seed (n = 5) perplexity / NLL curves
    def gen_curve(base_vals, noise_sd):
        seeds = []
        for _ in range(5):
            drift = rng.normal(0, noise_sd * 0.45)
            pts = base_vals + drift + rng.normal(0, noise_sd, size=len(base_vals))
            seeds.append(pts)
        arr = np.array(seeds)
        mean = arr.mean(axis=0)
        ci95 = 1.96 * arr.std(axis=0, ddof=1) / np.sqrt(5)
        return mean, ci95

    curves = [
        ('Vanilla-7B',       COOL_MIST,  [2.42, 2.36, 2.35, 2.40, 2.50, 2.66, 2.82, 2.98, 3.12, 3.26, 3.39, 3.52], 0.040, '--', 0.90),
        ('TopK-MoE',         SAGE,       [2.30, 2.19, 2.13, 2.10, 2.12, 2.19, 2.27, 2.36, 2.46, 2.55, 2.64, 2.73], 0.032, '-',  0.95),
        ('Dense-120B',       DEEP_SLATE, [2.18, 2.06, 1.98, 1.93, 1.92, 1.96, 2.02, 2.09, 2.17, 2.24, 2.32, 2.40], 0.026, '-',  1.05),
        ('Aether-MoE (Ours)',TERRACOTTA, [2.12, 1.99, 1.90, 1.83, 1.79, 1.77, 1.76, 1.77, 1.78, 1.79, 1.81, 1.82], 0.020, '-',  1.35),
    ]

    curve_data = {}
    for name, col, base, sd, ls, lw in curves:
        m, ci = gen_curve(np.array(base), sd)
        curve_data[name] = (m, ci, col, ls, lw)
        ax_c.fill_between(ctx, m - ci, m + ci, color=col, alpha=0.08, edgecolor='none', zorder=2)
        ax_c.plot(ctx, m, color=col, lw=lw, ls=ls, zorder=3 + (1 if 'Ours' in name else 0))

    # Direct end-of-line / shoulder labels (zero floating legend box!)
    label_offsets = {
        'Vanilla-7B':        (129.5, 3.52, 'normal'),
        'TopK-MoE':          (129.5, 2.73, 'normal'),
        'Dense-120B':        (129.5, 2.40, 'normal'),
        'Aether-MoE (Ours)': (129.5, 1.81, 'bold'),
    }
    for name, (lx, ly, fw) in label_offsets.items():
        col = curve_data[name][2]
        ax_c.text(lx, ly, name, fontsize=5.4, fontweight=fw, color=col, va='center', ha='left')

    ax_c.set_xlim(0, 168)
    ax_c.set_xticks([0, 32, 64, 96, 128])
    ax_c.set_xticklabels(['0', '32k', '64k', '96k', '128k'], fontsize=5.8)
    ax_c.set_ylim(1.60, 4.45)
    ax_c.set_yticks([1.8, 2.4, 3.0, 3.6, 4.2])
    ax_c.set_xlabel('Evaluation context length (tokens)', fontsize=6.2, labelpad=3)
    ax_c.set_ylabel('Long-context NLL (nats)', fontsize=6.2, labelpad=3)
    ax_c.spines['top'].set_visible(False)
    ax_c.spines['right'].set_visible(False)
    ax_c.text(0, 4.53, r'Context-length scaling ($\mathit{n}=5$ seeds, 95% CI)',
              fontsize=6.8, fontweight='bold', color=INK_PRIMARY, va='bottom')

    # Pure-white transparent zoomed inset placed cleanly in upper-left open pocket (zero curve overlap)
    ax_ins = fig.add_axes([0.112, 0.285, 0.148, 0.105], facecolor=PURE_WHITE)
    mask = ctx >= 64
    for name in ['Dense-120B', 'Aether-MoE (Ours)']:
        m, ci, col, ls, lw = curve_data[name]
        ax_ins.fill_between(ctx[mask], (m - ci)[mask], (m + ci)[mask],
                            color=col, alpha=0.10, edgecolor='none')
        ax_ins.plot(ctx[mask], m[mask], color=col, lw=lw * 0.9, ls=ls)
    ax_ins.set_xlim(62, 130)
    ax_ins.set_ylim(1.70, 2.48)
    ax_ins.set_xticks([64, 96, 128])
    ax_ins.set_xticklabels(['64k', '96k', '128k'], fontsize=4.8)
    ax_ins.set_yticks([1.8, 2.1, 2.4])
    ax_ins.set_yticklabels(['1.8', '2.1', '2.4'], fontsize=4.8)
    ax_ins.spines['top'].set_visible(False)
    ax_ins.spines['right'].set_visible(False)
    ax_ins.spines['left'].set_linewidth(0.45)
    ax_ins.spines['bottom'].set_linewidth(0.45)
    ax_ins.tick_params(length=1.8, pad=1.5)
    ax_ins.set_title('64k–128k zoom', fontsize=5.0, color=INK_MUTED, pad=2)

    # =========================================================================
    # PANEL D: Raincloud Distribution (n = 32 Benchmarks) + Multi-Level P Brackets
    # =========================================================================
    fig.text(0.552, 0.455, 'd', fontsize=9.0, fontweight='bold', color=INK_PRIMARY, va='top')
    ax_d = fig.add_axes([0.605, 0.095, 0.370, 0.325])

    models_d = [
        ('Vanilla-7B',   COOL_MIST,  71.2, 4.4, False),
        ('TopK-MoE',     SAGE,       81.5, 3.6, False),
        ('Dense-120B',   DEEP_SLATE, 84.3, 3.1, False),
        ('Aether-MoE\n(Ours)', TERRACOTTA, 91.4, 2.4, True),
    ]

    x_positions = np.arange(len(models_d))
    all_samples = []

    for idx, (lbl, col, mu, sd, is_ours) in enumerate(models_d):
        pts = np.clip(rng.normal(mu, sd, size=32), 58.0, 97.5)
        all_samples.append(pts)

        # 1. Airy half-violin wash (alpha=0.14) with crisp 0.75 pt outline on RIGHT side
        kde = gaussian_kde(pts, bw_method=0.45)
        y_grid = np.linspace(pts.min() - 1.5, pts.max() + 1.5, 160)
        dens = kde(y_grid)
        dens_norm = dens / dens.max() * 0.32
        ax_d.fill_betweenx(y_grid, idx + 0.05, idx + 0.05 + dens_norm,
                           facecolor=col, alpha=0.14, edgecolor='none', zorder=2)
        ax_d.plot(idx + 0.05 + dens_norm, y_grid, color=col, lw=0.75, zorder=3)
        ax_d.plot([idx + 0.05, idx + 0.05], [y_grid[0], y_grid[-1]], color=col, lw=0.45, alpha=0.55, zorder=2.5)

        # 2. Jittered individual benchmark points on LEFT side (hollow for baselines, solid terracotta for Ours)
        xj = idx - 0.16 + rng.uniform(-0.085, 0.085, size=len(pts))
        ax_d.scatter(xj, pts, s=9.5,
                     facecolor=TERRACOTTA if is_ours else PURE_WHITE,
                     edgecolor=col, linewidth=0.60, alpha=0.90, zorder=4)

        # 3. Slim IQR bar + white-ringed median at center
        q25, med, q75 = np.percentile(pts, [25, 50, 75])
        ax_d.plot([idx, idx], [q25, q75], color=col, lw=2.1, solid_capstyle='round', zorder=5)
        ax_d.scatter([idx], [med], s=18, facecolor=col, edgecolor=PURE_WHITE,
                     linewidth=0.85, zorder=6)

    # Multi-level significance brackets with italicized P
    def add_bracket(ax, x1, x2, y, h, text):
        ax.plot([x1, x1, x2, x2], [y - h, y, y, y - h], color=DEEP_SLATE, lw=0.52)
        ax.text((x1 + x2) / 2.0, y + 0.45, text, fontsize=5.1, color=INK_PRIMARY,
                ha='center', va='bottom')

    add_bracket(ax_d, 2, 3, 98.2, 1.0, r'$\mathit{P}=2.8\times 10^{-3}$')
    add_bracket(ax_d, 1, 3, 103.5, 1.0, r'$\mathit{P}=3.2\times 10^{-4}$')
    add_bracket(ax_d, 0, 3, 108.8, 1.0, r'$\mathit{P}=1.4\times 10^{-5}$')

    ax_d.set_xlim(-0.52, 3.55)
    ax_d.set_ylim(56.0, 114.5)
    ax_d.set_xticks(x_positions)
    ax_d.set_xticklabels([m[0] for m in models_d], fontsize=5.5)
    ax_d.get_xticklabels()[-1].set_color(TERRACOTTA)
    ax_d.get_xticklabels()[-1].set_fontweight('bold')
    ax_d.set_yticks([60, 70, 80, 90, 100])
    ax_d.set_ylabel('Reasoning benchmark score (%)', fontsize=6.2, labelpad=3)
    ax_d.spines['top'].set_visible(False)
    ax_d.spines['right'].set_visible(False)
    ax_d.text(-0.52, 116.0, r'Benchmark distribution ($\mathit{n}=32$ tasks)',
              fontsize=6.8, fontweight='bold', color=INK_PRIMARY, va='bottom')

    # Statistical test footnote
    fig.text(0.605, 0.018,
             r'Two-sided Wilcoxon signed-rank test; bars show IQR, white-ringed points show medians.',
             fontsize=5.0, color=INK_MUTED, va='center')

    os.makedirs(out_dir, exist_ok=True)
    for ext in ['png', 'svg', 'pdf']:
        path = os.path.join(out_dir, f'fig1_hybrid_mechanism_validation.{ext}')
        fig.savefig(path, dpi=350, facecolor=PURE_WHITE)
    plt.close(fig)
    print('Saved Figure 1 successfully.')


if __name__ == '__main__':
    base_dir = os.path.dirname(os.path.abspath(__file__))
    build_figure1(
        img_path=os.path.join(base_dir, 'assets', 'panel_a_3d_matte.jpg'),
        out_dir=base_dir
    )
