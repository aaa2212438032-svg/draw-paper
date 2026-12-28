import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Polygon, Rectangle, Circle, Wedge, Arc, PathPatch
from matplotlib.path import Path

# =============================================================================
# Nature / Science / Cell Editorial Style Configuration (85/10/5 Nordic Slate & Terracotta)
# =============================================================================
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial', 'Helvetica', 'DejaVu Sans'],
    'font.size': 6.5,
    'axes.linewidth': 0.50,
    'axes.edgecolor': '#243B53',
    'xtick.major.width': 0.50,
    'ytick.major.width': 0.50,
    'xtick.major.size': 2.5,
    'ytick.major.size': 2.5,
    'xtick.color': '#1F2933',
    'ytick.color': '#1F2933',
    'text.color': '#1F2933',
    'svg.fonttype': 'none',
    'pdf.fonttype': 42,
    'figure.facecolor': '#FFFFFF',
    'axes.facecolor': '#FFFFFF',
})

# Locked Palette
DEEP_SLATE   = '#243B53'
MID_SLATE    = '#486581'
SOFT_SLATE   = '#8FA3B5'
TERRACOTTA   = '#C85A3F'
SOFT_TERRA   = '#DFA08E'
SAGE         = '#5F8D8B'
DARK_SAGE    = '#446E6C'
SOFT_SAGE    = '#9AB7B5'
COOL_MIST    = '#9FB3C8'
HATCH_GRAY   = '#CBD5E1'
HAIRLINE     = '#D2CDC4'
PURE_WHITE   = '#FFFFFF'
ALABASTER    = '#F5F4F0'
INK_PRIMARY  = '#1F2933'
INK_MUTED    = '#616E7C'


def draw_stealth_arrow(ax, x0, y0, x1, y1, color=DEEP_SLATE, lw=0.68,
                       head_len=0.20, head_wid=0.115, ls='-', zorder=5):
    """Draw a precision line with a custom concave stealth arrowhead at (x1, y1) with 0-gap contact."""
    dx, dy = x1 - x0, y1 - y0
    dist = np.hypot(dx, dy)
    if dist < 1e-6:
        return
    ux, uy = dx / dist, dy / dist
    px, py = -uy, ux

    notch_depth = head_len * 0.72
    sx_end = x1 - ux * notch_depth
    sy_end = y1 - uy * notch_depth
    ax.plot([x0, sx_end], [y0, sy_end], color=color, lw=lw, ls=ls,
            solid_capstyle='butt', zorder=zorder)

    tip = (x1, y1)
    left_wing = (x1 - ux * head_len + px * head_wid * 0.5,
                 y1 - uy * head_len + py * head_wid * 0.5)
    notch = (x1 - ux * notch_depth, y1 - uy * notch_depth)
    right_wing = (x1 - ux * head_len - px * head_wid * 0.5,
                  y1 - uy * head_len - py * head_wid * 0.5)
    poly = Polygon([tip, left_wing, notch, right_wing], closed=True,
                   facecolor=color, edgecolor='none', zorder=zorder + 1)
    ax.add_patch(poly)


def draw_poly_stealth(ax, pts, color=DEEP_SLATE, lw=0.60, head_len=0.18,
                      head_wid=0.105, ls='-', zorder=4):
    """Draw an orthogonal polyline path ending with a concave stealth arrowhead."""
    if len(pts) < 2:
        return
    if len(pts) > 2:
        xs = [p[0] for p in pts[:-1]]
        ys = [p[1] for p in pts[:-1]]
        ax.plot(xs, ys, color=color, lw=lw, ls=ls, solid_joinstyle='miter',
                solid_capstyle='butt', zorder=zorder)
    x0, y0 = pts[-2]
    x1, y1 = pts[-1]
    draw_stealth_arrow(ax, x0, y0, x1, y1, color=color, lw=lw,
                       head_len=head_len, head_wid=head_wid, ls=ls, zorder=zorder)


def draw_bezier(ax, p0, p1, p2, color=TERRACOTTA, lw=0.90, ls='-', zorder=5):
    """Draw a smooth quadratic Bezier curve."""
    verts = [p0, p1, p2]
    codes = [Path.MOVETO, Path.CURVE3, Path.CURVE3]
    patch = PathPatch(Path(verts, codes), facecolor='none', edgecolor=color,
                      lw=lw, ls=ls, zorder=zorder)
    ax.add_patch(patch)


def draw_ffn_hourglass(ax, cx, y0, h, w_base, w_mid, active=False, label=''):
    """Draw a bottleneck MLP / SwiGLU FFN hourglass silhouette (zero card/box)."""
    y_mid = y0 + h * 0.50
    pts = [
        (cx - w_base / 2, y0),
        (cx + w_base / 2, y0),
        (cx + w_mid / 2,  y_mid),
        (cx + w_base / 2, y0 + h),
        (cx - w_base / 2, y0 + h),
        (cx - w_mid / 2,  y_mid),
    ]
    if active:
        poly = Polygon(pts, closed=True, facecolor='#FDF3F0', edgecolor=TERRACOTTA,
                       lw=0.95, zorder=4)
        ax.add_patch(poly)
        # Subtle internal vertical neural-channel striations
        for dx in [-0.14, 0.0, 0.14]:
            ax.plot([cx + dx, cx + dx], [y0 + 0.14, y0 + h - 0.14],
                    color=SOFT_TERRA, lw=0.45, zorder=4.2)
        # Central activation node dot
        ax.scatter([cx], [y_mid], s=8, facecolor=TERRACOTTA, edgecolor=PURE_WHITE,
                   linewidth=0.45, zorder=5)
        ax.text(cx, y_mid - 0.36, label, fontsize=5.2, fontweight='bold',
                color=TERRACOTTA, ha='center', va='center', zorder=5,
                bbox=dict(facecolor='#FDF3F0', edgecolor='none', pad=0.4))
    else:
        poly = Polygon(pts, closed=True, facecolor=PURE_WHITE, edgecolor=COOL_MIST,
                       lw=0.58, ls='-', zorder=3)
        ax.add_patch(poly)
        # Ghosted midline tick
        ax.plot([cx - w_mid * 0.38, cx + w_mid * 0.38], [y_mid, y_mid],
                color='#E2E8F0', lw=0.45, zorder=3.2)
        ax.text(cx, y_mid, label, fontsize=5.0, color=SOFT_SLATE,
                ha='center', va='center', zorder=4)


def build_figure2(out_dir):
    fig = plt.figure(figsize=(7.55, 4.95), dpi=350, facecolor=PURE_WHITE)

    # =========================================================================
    # PANEL A: ZERO-BOX Nature / DeepMind Visual-Primitive Architecture
    # =========================================================================
    ax_a = fig.add_axes([0.020, 0.05, 0.465, 0.88])
    ax_a.set_xlim(0, 10.4)
    ax_a.set_ylim(-0.35, 11.2)
    ax_a.set_aspect('equal')
    ax_a.axis('off')

    # Panel label & thin-underline editorial header (aligned horizontally with Panel b)
    fig.text(0.015, 0.955, 'a', fontsize=9.0, fontweight='bold', color=INK_PRIMARY, va='top')
    ax_a.text(0.15, 10.95, 'Aether-MoE topology-aware sparse routing architecture',
              fontsize=7.1, fontweight='bold', color=INK_PRIMARY, va='center')
    ax_a.plot([0.15, 10.15], [10.62, 10.62], color=DEEP_SLATE, lw=0.65)
    ax_a.plot([0.15, 2.40], [10.62, 10.62], color=TERRACOTTA, lw=1.45)

    # Geometry column centered at trunk_x = 3.75; borderless editorial labels aligned at lbl_x = 6.95
    trunk_x = 3.75
    lbl_x   = 6.90

    # -------------------------------------------------------------------------
    # 1. INPUT TOKEN STREAM — Discrete vector-cell matrix strip (NO text box)
    # -------------------------------------------------------------------------
    tok_y = 0.52
    n_tok = 9
    cell_w, cell_h, gap_c = 0.28, 0.44, 0.08
    tot_w = n_tok * cell_w + (n_tok - 1) * gap_c
    x_start = trunk_x - tot_w / 2
    shades = ['#E6EEF5', '#C3D3E2', '#8FA3B5', '#486581', '#243B53',
              '#8FA3B5', '#C3D3E2', '#486581', '#E6EEF5']
    for k in range(n_tok):
        bx = x_start + k * (cell_w + gap_c)
        # Subtle multi-row vector striation inside each token strip
        ax_a.add_patch(Rectangle((bx, tok_y), cell_w, cell_h,
                                 facecolor=shades[k], edgecolor=DEEP_SLATE,
                                 lw=0.45, alpha=0.85, zorder=3))
        ax_a.plot([bx, bx + cell_w], [tok_y + cell_h * 0.5, tok_y + cell_h * 0.5],
                  color=PURE_WHITE, lw=0.45, zorder=3.5)
    # Delicate dimension bracket underneath
    ax_a.plot([x_start, x_start + tot_w], [tok_y - 0.14, tok_y - 0.14], color=SOFT_SLATE, lw=0.45)
    ax_a.text(trunk_x, tok_y - 0.30, r'$x_1, x_2, \dots, x_L \in \mathbb{R}^{d}$',
              fontsize=5.2, color=INK_MUTED, ha='center', va='center')

    # Borderless right-margin editorial label + hairline tick
    ax_a.plot([x_start + tot_w + 0.20, lbl_x - 0.18], [tok_y + cell_h / 2, tok_y + cell_h / 2],
              color=HAIRLINE, lw=0.45, ls=':')
    ax_a.text(lbl_x, tok_y + 0.30, 'Input token stream', fontsize=6.0, fontweight='bold',
              color=INK_PRIMARY, va='center')
    ax_a.text(lbl_x, tok_y + 0.02, 'Long-context embeddings', fontsize=5.2,
              color=INK_MUTED, va='center')

    # Vertical stem -> Encoder
    tap_y = 1.38
    draw_stealth_arrow(ax_a, trunk_x, tok_y + cell_h + 0.04, trunk_x, 1.88,
                       color=DEEP_SLATE, lw=0.72)
    ax_a.scatter([trunk_x], [tap_y], s=7, color=DEEP_SLATE, zorder=6)

    # -------------------------------------------------------------------------
    # 2. TOPOLOGICAL CONTEXT ENCODER — 3 offset translucent attention slices + chords
    # -------------------------------------------------------------------------
    enc_y0 = 1.92
    # Three offset isometric-like multi-head attention planes (parallelograms)
    slice_offsets = [(-0.26, 0.24, '#F4F7FA', SOFT_SLATE, 0.50),
                     ( 0.00, 0.12, '#FAFBFD', MID_SLATE,  0.58),
                     ( 0.26, 0.00, PURE_WHITE, DEEP_SLATE, 0.72)]
    for ox, oy, fc, ec, lw_s in slice_offsets:
        cx_s = trunk_x + ox
        y_s  = enc_y0 + oy
        poly_s = Polygon([
            (cx_s - 1.55, y_s),
            (cx_s + 1.25, y_s),
            (cx_s + 1.55, y_s + 0.72),
            (cx_s - 1.25, y_s + 0.72),
        ], closed=True, facecolor=fc, edgecolor=ec, lw=lw_s, zorder=3)
        ax_a.add_patch(poly_s)

    # Draw subtle self-attention token chords on the front slice
    front_x = trunk_x + 0.26
    node_xs = np.linspace(front_x - 0.95, front_x + 0.95, 6)
    node_y_bot = enc_y0 + 0.12
    node_y_top = enc_y0 + 0.58
    for i_n, nx0 in enumerate(node_xs):
        for j_n, nx1 in enumerate(node_xs):
            if abs(i_n - j_n) <= 2:
                alpha_c = 0.55 if i_n == j_n else 0.22
                ax_a.plot([nx0, nx1 + 0.14], [node_y_bot, node_y_top],
                          color=DEEP_SLATE, lw=0.45, alpha=alpha_c, zorder=3.8)
    ax_a.scatter(node_xs, np.full_like(node_xs, node_y_bot), s=5, color=DEEP_SLATE, zorder=4)
    ax_a.scatter(node_xs + 0.14, np.full_like(node_xs, node_y_top), s=5, color=MID_SLATE, zorder=4)

    # Borderless right-margin label for Encoder
    ax_a.plot([front_x + 1.65, lbl_x - 0.18], [enc_y0 + 0.44, enc_y0 + 0.44],
              color=HAIRLINE, lw=0.45, ls=':')
    ax_a.text(lbl_x, enc_y0 + 0.62, 'Topological encoder', fontsize=6.0, fontweight='bold',
              color=INK_PRIMARY, va='center')
    ax_a.text(lbl_x, enc_y0 + 0.34, 'RoPE multi-head attention', fontsize=5.2,
              color=INK_MUTED, va='center')
    ax_a.text(lbl_x, enc_y0 + 0.08, '+ local curvature projection', fontsize=5.2,
              color=INK_MUTED, va='center')

    # Vertical stem -> Poincaré Disk Router
    disk_cy = 4.35
    disk_r  = 0.96
    draw_stealth_arrow(ax_a, trunk_x, enc_y0 + 0.98, trunk_x, disk_cy - disk_r - 0.04,
                       color=DEEP_SLATE, lw=0.72)

    # -------------------------------------------------------------------------
    # 3. FOCAL HERO: POINCARÉ DISK HYPERBOLIC ROUTER (Actual geometric manifold!)
    # -------------------------------------------------------------------------
    # Outer Poincaré boundary circle
    ax_a.add_patch(Circle((trunk_x, disk_cy), disk_r, facecolor='#FDF9F8',
                          edgecolor=DEEP_SLATE, lw=0.80, zorder=3))
    # Subtle concentric hyperbolic distance contours (horocycles)
    for r_frac in [0.35, 0.66]:
        ax_a.add_patch(Circle((trunk_x, disk_cy), disk_r * r_frac, facecolor='none',
                              edgecolor=COOL_MIST, lw=0.42, ls=':', zorder=3.2))
    # Orthogonal geodesic crosshairs
    ax_a.plot([trunk_x - disk_r, trunk_x + disk_r], [disk_cy, disk_cy],
              color='#E2E8F0', lw=0.42, zorder=3.1)
    ax_a.plot([trunk_x, trunk_x], [disk_cy - disk_r, disk_cy + disk_r],
              color='#E2E8F0', lw=0.42, zorder=3.1)

    # 6 expert prototypes arranged along upper hemisphere of Poincaré disk
    proto_angles = np.linspace(155, 25, 6)
    active_idx = {2, 4}  # E3* and E5*
    p_origin = (trunk_x, disk_cy - 0.42)  # incoming token latent state z_t
    ax_a.scatter([p_origin[0]], [p_origin[1]], s=14, facecolor=DEEP_SLATE,
                 edgecolor=PURE_WHITE, lw=0.5, zorder=6)

    proto_coords = []
    for idx, ang in enumerate(proto_angles):
        rad = np.deg2rad(ang)
        px = trunk_x + disk_r * 0.78 * np.cos(rad)
        py = disk_cy + disk_r * 0.78 * np.sin(rad)
        proto_coords.append((px, py))
        # Curved hyperbolic geodesic from z_t to prototype c_i
        ctrl_x = trunk_x + 0.16 * (px - trunk_x)
        ctrl_y = disk_cy + 0.12
        if idx in active_idx:
            draw_bezier(ax_a, p_origin, (ctrl_x, ctrl_y), (px, py),
                        color=TERRACOTTA, lw=1.15, zorder=5)
            ax_a.scatter([px], [py], s=18, facecolor=TERRACOTTA,
                         edgecolor=PURE_WHITE, lw=0.55, zorder=6)
        else:
            draw_bezier(ax_a, p_origin, (ctrl_x, ctrl_y), (px, py),
                        color=COOL_MIST, lw=0.48, ls='--', zorder=3.8)
            ax_a.scatter([px], [py], s=11, facecolor=PURE_WHITE,
                         edgecolor=SOFT_SLATE, lw=0.55, zorder=5)

    # Borderless right-margin focal typography + sage regulariser branch (NO box!)
    ax_a.plot([trunk_x + disk_r + 0.12, lbl_x - 0.18], [disk_cy + 0.22, disk_cy + 0.22],
              color=TERRACOTTA, lw=0.55)
    ax_a.text(lbl_x, disk_cy + 0.44, 'Hyperbolic sparse router', fontsize=6.1,
              fontweight='bold', color=TERRACOTTA, va='center')
    ax_a.text(lbl_x, disk_cy + 0.14, r'$g_i = \mathrm{softmax}(-d_{\mathbb{H}}(z_t, c_i)/\tau)$',
              fontsize=5.2, color=INK_PRIMARY, va='center')
    ax_a.text(lbl_x, disk_cy - 0.14, r'Poincaré geodesic top-$\mathit{k}$ ($\mathit{k}=2$)',
              fontsize=5.1, color=INK_MUTED, va='center')

    # Delicate Sage auxiliary loss tap directly off the disk (borderless!)
    draw_stealth_arrow(ax_a, trunk_x + disk_r * 0.88, disk_cy - 0.48,
                       lbl_x - 0.14, disk_cy - 0.56,
                       color=SAGE, lw=0.58, head_len=0.15, head_wid=0.09, ls='--')
    ax_a.text(lbl_x, disk_cy - 0.56, r'Curvature loss  $\mathcal{L}_{\mathrm{topo}} + \mathcal{L}_{\mathrm{bal}}$',
              fontsize=5.2, fontweight='bold', color=DARK_SAGE, va='center')

    # -------------------------------------------------------------------------
    # 4. SPARSE EXPERT BANK — Bottleneck FFN Hourglass Silhouettes (NO boxes!)
    # -------------------------------------------------------------------------
    ex_y0 = 6.28
    ex_h  = 1.28
    ex_xs = np.linspace(1.38, 6.12, 6)
    ex_labels = ['E1', 'E2', 'E3*', 'E4', 'E5*', 'E6']
    merge_y = 8.04

    # Route smooth Bezier filaments directly from Poincaré disk prototypes to each FFN hourglass!
    for idx, (cx, lbl) in enumerate(zip(ex_xs, ex_labels)):
        is_act = idx in active_idx
        px, py = proto_coords[idx]
        mid_y = (py + ex_y0) * 0.50
        if is_act:
            # Smooth vertical-entry curve into active FFN hourglass
            draw_bezier(ax_a, (px, py), (cx, mid_y - 0.15), (cx, ex_y0 - 0.18),
                        color=TERRACOTTA, lw=0.95, zorder=4.5)
            draw_stealth_arrow(ax_a, cx, ex_y0 - 0.24, cx, ex_y0,
                               color=TERRACOTTA, lw=0.95, head_len=0.16, head_wid=0.095, zorder=5)
            ax_a.plot([cx, cx], [ex_y0 + ex_h, merge_y], color=TERRACOTTA, lw=0.90, zorder=4)
        else:
            draw_bezier(ax_a, (px, py), (cx, mid_y - 0.12), (cx, ex_y0 - 0.04),
                        color=COOL_MIST, lw=0.45, ls=':', zorder=3)
            ax_a.plot([cx, cx], [ex_y0 + ex_h, merge_y], color=COOL_MIST, lw=0.42, ls=':', zorder=3)

        draw_ffn_hourglass(ax_a, cx, ex_y0, ex_h, w_base=0.66, w_mid=0.40,
                           active=is_act, label=lbl)

    # Merge bus bar above experts
    ax_a.plot([ex_xs[0], ex_xs[-1]], [merge_y, merge_y], color=COOL_MIST, lw=0.45, ls=':', zorder=3)
    ax_a.plot([ex_xs[2], ex_xs[4]], [merge_y, merge_y], color=TERRACOTTA, lw=0.95, zorder=4)

    # Borderless right-margin label for Sparse Expert Bank
    ax_a.plot([ex_xs[-1] + 0.42, lbl_x - 0.18], [ex_y0 + ex_h * 0.5, ex_y0 + ex_h * 0.5],
              color=HAIRLINE, lw=0.45, ls=':')
    ax_a.text(lbl_x, ex_y0 + 0.88, 'Sparse FFN bank', fontsize=6.0, fontweight='bold',
              color=INK_PRIMARY, va='center')
    ax_a.text(lbl_x, ex_y0 + 0.58, 'Bottleneck SwiGLU experts', fontsize=5.2,
              color=INK_MUTED, va='center')
    ax_a.text(lbl_x, ex_y0 + 0.30, '75% inactive FLOPs masked', fontsize=5.1,
              color=TERRACOTTA, va='center')

    # -------------------------------------------------------------------------
    # 5. RESIDUAL SUM JUNCTION + SKIP SPINE
    # -------------------------------------------------------------------------
    sum_y = 8.68
    draw_stealth_arrow(ax_a, trunk_x, merge_y, trunk_x, sum_y - 0.22,
                       color=TERRACOTTA, lw=0.88, head_len=0.17, head_wid=0.10)
    ax_a.add_patch(Circle((trunk_x, sum_y), 0.22, facecolor=PURE_WHITE,
                          edgecolor=DEEP_SLATE, lw=0.72, zorder=5))
    ax_a.text(trunk_x, sum_y, '+', fontsize=7.2, fontweight='bold',
              color=DEEP_SLATE, ha='center', va='center', zorder=6)

    skip_x = 0.58
    draw_poly_stealth(ax_a, [(trunk_x, tap_y), (skip_x, tap_y), (skip_x, sum_y), (trunk_x - 0.22, sum_y)],
                      color=SOFT_SLATE, lw=0.60, head_len=0.17, head_wid=0.095, ls='--')
    ax_a.text(skip_x - 0.16, 5.05, 'Residual skip connection', fontsize=5.2,
              color=INK_MUTED, rotation=90, ha='right', va='center')

    # -------------------------------------------------------------------------
    # 6. OUTPUT REASONING HEAD — Slim RMSNorm bar + Logit Probability Spectrum (NO card!)
    # -------------------------------------------------------------------------
    norm_y = 9.35
    draw_stealth_arrow(ax_a, trunk_x, sum_y + 0.22, trunk_x, norm_y - 0.03,
                       color=DEEP_SLATE, lw=0.72, head_len=0.17, head_wid=0.10)
    # Slim horizontal RMSNorm baseline bar
    ax_a.plot([trunk_x - 1.65, trunk_x + 1.65], [norm_y, norm_y], color=DEEP_SLATE, lw=1.10, zorder=4)

    # Calibrated token probability spectrum bars rising from RMSNorm baseline
    bar_heights = [0.14, 0.22, 0.18, 0.34, 0.78, 0.28, 0.15, 0.20, 0.11, 0.17, 0.12]
    bar_xs = np.linspace(trunk_x - 1.38, trunk_x + 1.38, len(bar_heights))
    bw = 0.16
    for i_b, (bx, bh) in enumerate(zip(bar_xs, bar_heights)):
        is_peak = (i_b == 4)
        ax_a.add_patch(Rectangle((bx - bw / 2, norm_y + 0.03), bw, bh,
                                 facecolor=TERRACOTTA if is_peak else '#C3D3E2',
                                 edgecolor=TERRACOTTA if is_peak else DEEP_SLATE,
                                 lw=0.45, zorder=4))
    ax_a.text(bar_xs[4], norm_y + 0.90, r'$\hat{y}_t$', fontsize=5.4, fontweight='bold',
              color=TERRACOTTA, ha='center', va='bottom')

    # Borderless right-margin label for Output Head
    ax_a.plot([trunk_x + 1.75, lbl_x - 0.18], [norm_y + 0.35, norm_y + 0.35],
              color=HAIRLINE, lw=0.45, ls=':')
    ax_a.text(lbl_x, norm_y + 0.56, 'Fused reasoning head', fontsize=6.0, fontweight='bold',
              color=INK_PRIMARY, va='center')
    ax_a.text(lbl_x, norm_y + 0.28, 'RMSNorm + linear projection', fontsize=5.2,
              color=INK_MUTED, va='center')
    ax_a.text(lbl_x, norm_y + 0.01, r'Calibrated logits  $\hat{Y} \in \mathbb{R}^{L \times V}$',
              fontsize=5.2, color=INK_MUTED, va='center')

    # =========================================================================
    # PANEL B: Nature Reviews-style Paradigm Taxonomy & Calibrated 0-100 Lollipops
    # =========================================================================
    fig.text(0.495, 0.955, 'b', fontsize=9.0, fontweight='bold', color=INK_PRIMARY, va='top')

    ax_b_tbl = fig.add_axes([0.505, 0.12, 0.475, 0.81])
    ax_b_tbl.set_xlim(0, 10.0)
    ax_b_tbl.set_ylim(-0.6, 7.2)
    ax_b_tbl.axis('off')

    ax_b_tbl.text(0.0, 6.80, 'Paradigm taxonomy & calibrated benchmark profile',
                  fontsize=7.1, fontweight='bold', color=INK_PRIMARY, va='center')
    ax_b_tbl.plot([0.0, 9.95], [6.56, 6.56], color=DEEP_SLATE, lw=0.65)
    ax_b_tbl.plot([0.0, 2.55], [6.56, 6.56], color=TERRACOTTA, lw=1.45)

    # Column headers
    col_y = 6.18
    ax_b_tbl.text(0.05, col_y, 'Paradigm / model', fontsize=5.8, fontweight='bold', color=INK_PRIMARY, va='center')
    ax_b_tbl.text(3.08, col_y, 'Complexity', fontsize=5.8, fontweight='bold', color=INK_PRIMARY, ha='center', va='center')
    ax_b_tbl.text(4.55, col_y, 'Routing bias', fontsize=5.8, fontweight='bold', color=INK_PRIMARY, ha='center', va='center')
    ax_b_tbl.text(6.62, col_y, 'Reasoning\n(0–100)', fontsize=5.6, fontweight='bold', color=INK_PRIMARY, ha='center', va='center')
    ax_b_tbl.text(8.98, col_y, 'Efficiency\n(0–100)', fontsize=5.6, fontweight='bold', color=INK_PRIMARY, ha='center', va='center')
    ax_b_tbl.plot([0.0, 9.95], [5.80, 5.80], color=DEEP_SLATE, lw=0.55)

    rows = [
        ('Dense-120B',         'Dense',     r'$O(L^2 d)$',        'Global uniform',   84.2, 31.5, DEEP_SLATE, False),
        ('TopK-MoE',           'Sparse',    r'$O(L^2 d/k)$',      'Token-wise top-k', 81.6, 68.0, SAGE,       False),
        ('Mamba-2 Hybrid',     'SSM',       r'$O(L d)$',          'Recurrent state',  74.8, 86.4, MID_SLATE,  False),
        ('RAG-70B',            'Retrieval', r'$O(L d + \log N)$', 'External k-NN',    79.5, 58.2, SOFT_SLATE, False),
        ('CoT-MCTS',           'Search',    r'$O(B \cdot L^2 d)$','Test-time tree',   87.9, 24.0, COOL_MIST,  False),
        ('Aether-MoE (Ours)',  'Geometric', r'$O(L d/k)$',        'Hyperbolic gate',  91.4, 88.5, TERRACOTTA, True),
    ]

    r_x0, r_x1 = 5.78, 7.46
    e_x0, e_x1 = 8.14, 9.82

    def map_r(v): return r_x0 + (v / 100.0) * (r_x1 - r_x0)
    def map_e(v): return e_x0 + (v / 100.0) * (e_x1 - e_x0)

    for tick in [0, 50, 100]:
        xr = map_r(tick)
        xe = map_e(tick)
        ls_v = '-' if tick == 0 else ':'
        col_v = DEEP_SLATE if tick == 0 else '#E2E8F0'
        ax_b_tbl.plot([xr, xr], [0.22, 5.78], color=col_v, lw=0.45, ls=ls_v, zorder=1)
        ax_b_tbl.plot([xe, xe], [0.22, 5.78], color=col_v, lw=0.45, ls=ls_v, zorder=1)

    ys = np.linspace(5.22, 0.72, len(rows))
    for i, (name, ptag, comp, bias, r_val, e_val, col, is_ours) in enumerate(rows):
        y = ys[i]

        if is_ours:
            ax_b_tbl.add_patch(Rectangle((0.0, y - 0.40), 9.95, 0.80,
                                         facecolor='#FDF6F4', edgecolor='none', zorder=0))
            ax_b_tbl.plot([0.0, 9.95], [y + 0.40, y + 0.40], color=TERRACOTTA, lw=0.55, zorder=2)
            ax_b_tbl.plot([0.0, 9.95], [y - 0.40, y - 0.40], color=TERRACOTTA, lw=0.55, zorder=2)
        else:
            ax_b_tbl.plot([0.0, 9.95], [y - 0.45, y - 0.45], color='#E8ECEF', lw=0.40, zorder=1)

        fw = 'bold' if is_ours else 'normal'
        txt_col = TERRACOTTA if is_ours else INK_PRIMARY
        ax_b_tbl.text(0.08, y + 0.11, name, fontsize=6.0, fontweight=fw, color=txt_col, va='center')
        ax_b_tbl.text(0.08, y - 0.19, ptag, fontsize=5.1, color=INK_MUTED, va='center', style='italic')

        ax_b_tbl.text(3.08, y, comp, fontsize=5.3, color=INK_PRIMARY if is_ours else INK_MUTED,
                      ha='center', va='center')
        ax_b_tbl.text(4.55, y, bias, fontsize=5.2, color=INK_PRIMARY if is_ours else INK_MUTED,
                      ha='center', va='center')

        xr_val = map_r(r_val)
        ax_b_tbl.plot([r_x0, xr_val], [y, y], color=col, lw=1.15 if is_ours else 0.85, zorder=3)
        ax_b_tbl.scatter([xr_val], [y], s=22 if is_ours else 16,
                         facecolor=col if is_ours else PURE_WHITE,
                         edgecolor=col, linewidth=1.0, zorder=4)
        ax_b_tbl.text(xr_val, y + 0.24, f'{r_val:.1f}', fontsize=5.0,
                      fontweight='bold' if is_ours else 'normal',
                      color=col if is_ours else INK_MUTED, ha='center', va='center')

        xe_val = map_e(e_val)
        ax_b_tbl.plot([e_x0, xe_val], [y, y], color=col, lw=1.15 if is_ours else 0.85, zorder=3)
        ax_b_tbl.scatter([xe_val], [y], s=22 if is_ours else 16, marker='D',
                         facecolor=col if is_ours else PURE_WHITE,
                         edgecolor=col, linewidth=0.95, zorder=4)
        e_ha = 'left' if e_val < 35 else 'center'
        e_tx = xe_val + 0.08 if e_val < 35 else xe_val
        ax_b_tbl.text(e_tx, y + 0.24, f'{e_val:.1f}', fontsize=5.0,
                      fontweight='bold' if is_ours else 'normal',
                      color=col if is_ours else INK_MUTED, ha=e_ha, va='center')

    for x0, x1, mapper in [(r_x0, r_x1, map_r), (e_x0, e_x1, map_e)]:
        ax_b_tbl.plot([x0, x1], [0.22, 0.22], color=DEEP_SLATE, lw=0.55)
        for tick in [0, 50, 100]:
            tx = mapper(tick)
            ax_b_tbl.plot([tx, tx], [0.22, 0.10], color=DEEP_SLATE, lw=0.50)
            ax_b_tbl.text(tx, -0.08, str(tick), fontsize=5.2, color=INK_PRIMARY, ha='center', va='top')

    ax_b_tbl.text(0.0, -0.48,
                  r'Scores calibrated on 0–100 scale across $\mathit{n}=32$ tasks; efficiency = normalised tokens s$^{-1}$ per active FLOP.',
                  fontsize=5.1, color=INK_MUTED, va='top')

    os.makedirs(out_dir, exist_ok=True)
    for ext in ['png', 'svg', 'pdf']:
        path = os.path.join(out_dir, f'fig2_architecture_taxonomy.{ext}')
        fig.savefig(path, dpi=350, facecolor=PURE_WHITE)
    plt.close(fig)
    print('Saved upgraded zero-box Figure 2 successfully.')


if __name__ == '__main__':
    build_figure2(os.path.dirname(os.path.abspath(__file__)))
