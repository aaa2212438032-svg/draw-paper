#!/usr/bin/env python3
"""Compile a TikZ/LaTeX file to PDF + tight-trimmed 400 DPI PNG and report physical cm size."""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import numpy as np
from PIL import Image


def detect_engine(preferred: str | None = None, tex_content: str = "") -> str:
    if preferred:
        if shutil.which(preferred):
            return preferred
        raise RuntimeError(f"Requested LaTeX engine '{preferred}' is not installed on PATH.")

    needs_cjk = any(tok in tex_content for tok in ("ctex", "xeCJK", "CJKutf8", "SimSun", "SimHei"))
    candidates = ["xelatex", "lualatex", "pdflatex"] if needs_cjk else ["pdflatex", "lualatex", "xelatex"]
    for eng in candidates:
        if shutil.which(eng):
            return eng
    raise RuntimeError(
        "No LaTeX engine (xelatex / lualatex / pdflatex) found on PATH. "
        "Install TeX Live or MiKTeX to compile TikZ templates."
    )


def trim_white_margins(png_path: str, pad_px: int = 14, near_white: int = 250) -> tuple[int, int]:
    img = Image.open(png_path).convert("RGB")
    arr = np.array(img, dtype=np.uint8)
    mask_white = (arr[:, :, 0] >= near_white) & (arr[:, :, 1] >= near_white) & (arr[:, :, 2] >= near_white)
    arr[mask_white] = 255

    non_white = np.any(arr < 245, axis=2)
    ys, xs = np.where(non_white)
    if len(ys) == 0 or len(xs) == 0:
        img.save(png_path, dpi=img.info.get("dpi", (400, 400)))
        return img.size

    h, w = arr.shape[:2]
    y0, y1 = max(0, int(ys.min()) - pad_px), min(h, int(ys.max()) + pad_px)
    x0, x1 = max(0, int(xs.min()) - pad_px), min(w, int(xs.max()) + pad_px)
    cropped = Image.fromarray(arr[y0:y1, x0:x1])
    dpi = img.info.get("dpi", (400, 400))
    cropped.save(png_path, dpi=dpi)
    return cropped.size


def main() -> int:
    parser = argparse.ArgumentParser(description="Compile TikZ to 400 DPI trimmed PNG.")
    parser.add_argument("tex_file", help="Path to input .tex file")
    parser.add_argument("--out", default=None, help="Output PNG path")
    parser.add_argument("--engine", default=None, choices=["pdflatex", "xelatex", "lualatex"])
    parser.add_argument("--dpi", type=int, default=400, help="Rasterization DPI (default: 400)")
    parser.add_argument("--pad", type=int, default=14, help="White padding in pixels after tight trim")
    args = parser.parse_args()

    tex_path = os.path.abspath(args.tex_file)
    if not os.path.exists(tex_path):
        print(f"ERROR: File not found: {tex_path}", file=sys.stderr)
        return 1

    with open(tex_path, "r", encoding="utf-8") as f:
        tex_content = f.read()

    engine = detect_engine(args.engine, tex_content)
    if not shutil.which("pdftocairo"):
        print("ERROR: 'pdftocairo' (Poppler) is required for 400 DPI rasterization.", file=sys.stderr)
        return 1

    tex_dir = os.path.dirname(tex_path)
    stem = os.path.splitext(os.path.basename(tex_path))[0]
    out_png = os.path.abspath(args.out or os.path.join(tex_dir, f"{stem}.png"))
    os.makedirs(os.path.dirname(out_png), exist_ok=True)

    env = os.environ.copy()
    sty_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "assets"))
    env["TEXINPUTS"] = f"{sty_dir}{os.pathsep}{tex_dir}{os.pathsep}{env.get('TEXINPUTS', '')}"

    with tempfile.TemporaryDirectory() as tmpdir:
        cmd_tex = [engine, "-interaction=nonstopmode", "-halt-on-error", f"-output-directory={tmpdir}", tex_path]
        res = subprocess.run(cmd_tex, env=env, capture_output=True, text=True)
        if res.returncode != 0:
            print(res.stdout[-2000:], file=sys.stderr)
            print(res.stderr[-2000:], file=sys.stderr)
            return res.returncode

        pdf_path = os.path.join(tmpdir, f"{stem}.pdf")
        out_prefix = os.path.join(tmpdir, stem)
        cmd_cairo = ["pdftocairo", "-png", "-r", str(args.dpi), "-singlefile", pdf_path, out_prefix]
        res_c = subprocess.run(cmd_cairo, capture_output=True, text=True)
        if res_c.returncode != 0:
            print(res_c.stderr, file=sys.stderr)
            return res_c.returncode

        tmp_png = f"{out_prefix}.png"
        shutil.copy2(tmp_png, out_png)

    # Stamp explicit DPI metadata and tightly trim
    img = Image.open(out_png)
    img.save(out_png, dpi=(args.dpi, args.dpi))
    w_px, h_px = trim_white_margins(out_png, pad_px=args.pad)
    w_cm = w_px / args.dpi * 2.54
    h_cm = h_px / args.dpi * 2.54
    print(f"OK [{engine}] -> {out_png}")
    print(f"Dimensions: {w_px} x {h_px} px @ {args.dpi} DPI ({w_cm:.2f} x {h_cm:.2f} cm)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
