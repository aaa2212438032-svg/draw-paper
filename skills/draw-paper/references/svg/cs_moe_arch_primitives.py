#!/usr/bin/env python3
"""Engine 1 Reference: Pure PyCairo Zero-Box CS MoE Architecture (SVG + PDF + 400 DPI PNG).

Loads all colors, dimensions, line widths, and font families strictly from references/themes.py.
"""

import math
import os
import sys
import cairo
from PIL import Image

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REF_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
sys.path.insert(0, REF_DIR)
from themes import load_theme, hex_to_rgb01


def set_hex(ctx: cairo.Context, hex_col: str, alpha: float = 1.0) -> None:
    r, g, b = hex_to_rgb01(hex_col)
    ctx.set_source_rgba(r, g, b, alpha)


def draw_stealth_arrow(ctx: cairo.Context, x0: float, y0: float, x1: float, y1: float,
                       color: str, lw: float = 0.85, hl: float = 6.5, hw: float = 3.8,
                       dashed: bool = False) -> None:
    dx, dy = x1 - x0, y1 - y0
    dist = math.hypot(dx, dy)
    if dist < 1e-3:
        return
    ux, uy = dx / dist, dy / dist
    px, py = -uy, ux
    notch = hl * 0.72

    ctx.save()
    set_hex(ctx, color)
    ctx.set_line_width(lw)
    if dashed:
        ctx.set_dash([3.0, 2.2])
    ctx.move_to(x0, y0)
    ctx.line_to(x1 - ux * notch, y1 - uy * notch)
    ctx.stroke()
    ctx.set_dash([])

    ctx.move_to(x1, y1)
    ctx.line_to(x1 - ux * hl + px * hw * 0.5, y1 - uy * hl + py * hw * 0.5)
    ctx.line_to(x1 - ux * notch, y1 - uy * notch)
    ctx.line_to(x1 - ux * hl - px * hw * 0.5, y1 - uy * hl - py * hw * 0.5)
    ctx.close_path()
    ctx.fill()
    ctx.restore()


def draw_text(ctx: cairo.Context, x: float, y: float, text: str, font_family: str,
              size_pt: float, color: str, bold: bool = False, align: str = "left") -> None:
    ctx.save()
    weight = cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL
    ctx.select_font_face(font_family, cairo.FONT_SLANT_NORMAL, weight)
    ctx.set_font_size(size_pt)
    ext = ctx.text_extents(text)
    tx = x - ext.width / 2.0 if align == "center" else (x - ext.width if align == "right" else x)
    set_hex(ctx, color)
    ctx.move_to(tx, y)
    ctx.show_text(text)
    ctx.restore()


def draw_architecture(ctx: cairo.Context, w_pt: float, h_pt: float, theme: dict) -> None:
    pal = theme["palette"]
    font_sans = theme["font_sans"][-1]  # Arial / Liberation Sans fallback
    fp = theme["font_pt"]

    # Pure white background
    set_hex(ctx, pal["bg"])
    ctx.rectangle(0, 0, w_pt, h_pt)
    ctx.fill()

    # Editorial top title rule (no dark banner, no card)
    draw_text(ctx, 18, 22, "Sparse Topology-Aware MoE Architecture (Zero-Box PyCairo Vector)",
              font_sans, fp["title"] + 1.0, pal["ink"], bold=True)
    set_hex(ctx, pal["primary"])
    ctx.set_line_width(0.75)
    ctx.move_to(18, 29)
    ctx.line_to(w_pt - 18, 29)
    ctx.stroke()
    set_hex(ctx, pal["focal"])
    ctx.set_line_width(1.6)
    ctx.move_to(18, 29)
    ctx.line_to(96, 29)
    ctx.stroke()

    cx = w_pt * 0.36
    lbl_x = w_pt * 0.67

    # 1. Bottom: Discrete Token Vector Strip
    y_tok = h_pt - 38
    n_tok, cw, ch, gap = 8, 12.0, 18.0, 3.0
    tot_w = n_tok * cw + (n_tok - 1) * gap
    x0 = cx - tot_w / 2.0
    shades = [pal["tint"], pal["neutral"], pal["muted"], pal["secondary"],
              pal["primary"], pal["muted"], pal["neutral"], pal["tint"]]
    for i in range(n_tok):
        bx = x0 + i * (cw + gap)
        set_hex(ctx, shades[i], 0.90)
        ctx.rectangle(bx, y_tok, cw, ch)
        ctx.fill()
        set_hex(ctx, pal["primary"])
        ctx.set_line_width(0.50)
        ctx.rectangle(bx, y_tok, cw, ch)
        ctx.stroke()
    draw_text(ctx, lbl_x, y_tok + 7, "Input token stream", font_sans, fp["body"], pal["ink"], bold=True)
    draw_text(ctx, lbl_x, y_tok + 17, "Long-context embeddings (L x d)", font_sans, fp["footnote"], pal["ink_muted"])

    # Stem -> Attention Slices
    draw_stealth_arrow(ctx, cx, y_tok - 2, cx, y_tok - 26, pal["primary"], lw=0.80)

    # 2. Offset Translucent Attention-Chord Slices
    y_enc = y_tok - 64
    for ox, oy, fc, ec in [(-10, -8, pal["tint"], pal["muted"]),
                           (0, -4, pal["bg"], pal["secondary"]),
                           (10, 0, pal["bg"], pal["primary"])]:
        ctx.save()
        set_hex(ctx, fc)
        ctx.move_to(cx - 58 + ox, y_enc + 34 + oy)
        ctx.line_to(cx + 46 + ox, y_enc + 34 + oy)
        ctx.line_to(cx + 58 + ox, y_enc + oy)
        ctx.line_to(cx - 46 + ox, y_enc + oy)
        ctx.close_path()
        ctx.fill_preserve()
        set_hex(ctx, ec)
        ctx.set_line_width(0.65)
        ctx.stroke()
        ctx.restore()
    draw_text(ctx, lbl_x, y_enc + 12, "Multi-head attention slices", font_sans, fp["body"], pal["ink"], bold=True)
    draw_text(ctx, lbl_x, y_enc + 23, "RoPE + local curvature projection", font_sans, fp["footnote"], pal["ink_muted"])

    # Stem -> Poincare Disk Router
    y_disk = y_enc - 56
    r_disk = 28.0
    draw_stealth_arrow(ctx, cx, y_enc - 10, cx, y_disk + r_disk + 2, pal["primary"], lw=0.80)

    # 3. Focal Hero: Poincare Disk Geometric Router
    set_hex(ctx, pal["focal_soft"], 0.16)
    ctx.arc(cx, y_disk, r_disk, 0, 2 * math.pi)
    ctx.fill()
    set_hex(ctx, pal["primary"])
    ctx.set_line_width(0.85)
    ctx.arc(cx, y_disk, r_disk, 0, 2 * math.pi)
    ctx.stroke()
    for rf in [0.42, 0.72]:
        set_hex(ctx, pal["muted"], 0.65)
        ctx.set_line_width(0.42)
        ctx.set_dash([1.8, 2.0])
        ctx.arc(cx, y_disk, r_disk * rf, 0, 2 * math.pi)
        ctx.stroke()
    ctx.set_dash([])

    # Active geodesic arcs inside disk
    orig = (cx, y_disk + 11)
    proto_angles = [150, 126, 102, 78, 54, 30]
    active_set = {2, 4}
    protos = []
    for idx, ang in enumerate(proto_angles):
        rad = math.radians(ang)
        px = cx + r_disk * 0.78 * math.cos(rad)
        py = y_disk - r_disk * 0.78 * math.sin(rad)
        protos.append((px, py))
        ctx.save()
        if idx in active_set:
            set_hex(ctx, pal["focal"])
            ctx.set_line_width(1.20)
        else:
            set_hex(ctx, pal["muted"], 0.65)
            ctx.set_line_width(0.48)
            ctx.set_dash([2.0, 1.8])
        ctx.move_to(*orig)
        ctx.curve_to(cx, y_disk - 4, px, y_disk - 6, px, py)
        ctx.stroke()
        ctx.restore()
        set_hex(ctx, pal["focal"] if idx in active_set else pal["bg"])
        ctx.arc(px, py, 2.6 if idx in active_set else 2.0, 0, 2 * math.pi)
        ctx.fill_preserve()
        set_hex(ctx, pal["focal"] if idx in active_set else pal["secondary"])
        ctx.set_line_width(0.55)
        ctx.stroke()

    draw_text(ctx, lbl_x, y_disk - 4, "Hyperbolic sparse router", font_sans, fp["body"], pal["focal"], bold=True)
    draw_text(ctx, lbl_x, y_disk + 7, "Poincare geodesic top-k (k = 2)", font_sans, fp["footnote"], pal["ink_muted"])

    # 4. Top-middle: 2.5D FFN Bottleneck Hourglass Silhouettes
    y_ex = y_disk - 82
    eh = 34.0
    xs_ex = [cx - 72 + i * 28.8 for i in range(6)]
    for idx, ex in enumerate(xs_ex):
        is_act = idx in active_set
        px, py = protos[idx]
        if is_act:
            draw_stealth_arrow(ctx, px, py - 3, ex, y_ex + eh + 1, pal["focal"], lw=1.00, hl=5.5, hw=3.2)
        else:
            draw_stealth_arrow(ctx, px, py - 3, ex, y_ex + eh + 1, pal["muted"], lw=0.45, hl=4.5, hw=2.6, dashed=True)

        # Hourglass polygon
        wb, wm = 19.0, 11.0
        ctx.save()
        ctx.move_to(ex - wb / 2, y_ex)
        ctx.line_to(ex + wb / 2, y_ex)
        ctx.line_to(ex + wm / 2, y_ex + eh / 2)
        ctx.line_to(ex + wb / 2, y_ex + eh)
        ctx.line_to(ex - wb / 2, y_ex + eh)
        ctx.line_to(ex - wm / 2, y_ex + eh / 2)
        ctx.close_path()
        set_hex(ctx, pal["focal_soft"] if is_act else pal["bg"], 0.22 if is_act else 1.0)
        ctx.fill_preserve()
        set_hex(ctx, pal["focal"] if is_act else pal["muted"])
        ctx.set_line_width(0.95 if is_act else 0.55)
        ctx.stroke()
        ctx.restore()
        draw_text(ctx, ex, y_ex + eh / 2 + 2.2, f"E{idx+1}" + ("*" if is_act else ""),
                  font_sans, fp["footnote"], pal["focal"] if is_act else pal["ink_muted"],
                  bold=is_act, align="center")

    draw_text(ctx, lbl_x, y_ex + 13, "Sparse FFN bank", font_sans, fp["body"], pal["ink"], bold=True)
    draw_text(ctx, lbl_x, y_ex + 24, "Bottleneck SwiGLU (75% masked)", font_sans, fp["footnote"], pal["focal"])

    # 5. Top: Logit Probability Spectrum Bar (generous clearance above FFN bank)
    y_out = 58.0
    draw_stealth_arrow(ctx, cx, y_ex - 3, cx, y_out + 22, pal["focal"], lw=0.90)
    set_hex(ctx, pal["primary"])
    ctx.set_line_width(1.0)
    ctx.move_to(cx - 52, y_out + 20)
    ctx.line_to(cx + 52, y_out + 20)
    ctx.stroke()
    heights = [4, 7, 5, 11, 22, 9, 5, 6, 4]
    for i, bh in enumerate(heights):
        bx = cx - 42 + i * 10.5
        is_pk = (i == 4)
        set_hex(ctx, pal["focal"] if is_pk else pal["neutral"])
        ctx.rectangle(bx, y_out + 20 - bh, 7.0, bh)
        ctx.fill()
    draw_text(ctx, lbl_x, y_out + 8, "Fused reasoning head", font_sans, fp["body"], pal["ink"], bold=True)
    draw_text(ctx, lbl_x, y_out + 19, "RMSNorm + calibrated token logits", font_sans, fp["footnote"], pal["ink_muted"])


def render_all(out_dir: str, theme_name: str = "cs-conf") -> None:
    theme = load_theme(theme_name)
    w_mm = theme["width_mm"]["double"]
    dpi = theme["dpi"]
    w_pt = w_mm / 25.4 * 72.0
    h_pt = w_pt * 0.72

    os.makedirs(out_dir, exist_ok=True)
    svg_path = os.path.join(out_dir, f"cs_moe_arch_{theme_name}.svg")
    pdf_path = os.path.join(out_dir, f"cs_moe_arch_{theme_name}.pdf")
    png_path = os.path.join(out_dir, f"cs_moe_arch_{theme_name}.png")

    with cairo.SVGSurface(svg_path, w_pt, h_pt) as surf:
        draw_architecture(cairo.Context(surf), w_pt, h_pt, theme)

    with cairo.PDFSurface(pdf_path, w_pt, h_pt) as surf:
        draw_architecture(cairo.Context(surf), w_pt, h_pt, theme)

    scale = dpi / 72.0
    w_px, h_px = int(round(w_pt * scale)), int(round(h_pt * scale))
    surf_img = cairo.ImageSurface(cairo.FORMAT_ARGB32, w_px, h_px)
    ctx_img = cairo.Context(surf_img)
    ctx_img.scale(scale, scale)
    draw_architecture(ctx_img, w_pt, h_pt, theme)
    surf_img.write_to_png(png_path)
    Image.open(png_path).convert("RGB").save(png_path, dpi=(dpi, dpi))
    print(f"OK [PyCairo/{theme_name}] -> {png_path} ({w_px}x{h_px} px @ {dpi} DPI, {w_px/dpi*2.54:.2f} cm)")


if __name__ == "__main__":
    out_target = os.path.abspath(os.path.join(REF_DIR, "..", "..", "..", "gallery", "stem"))
    render_all(out_target, theme_name="cs-conf")
