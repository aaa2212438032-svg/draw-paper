#!/usr/bin/env python3
"""Automated hard-gate auditor for Draw Paper PNGs and TeX compile logs."""

import argparse
import glob
import json
import os
import re
import sys
import numpy as np
from PIL import Image, ImageFilter

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
THEMES_JSON = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "references", "themes.json"))


def load_themes() -> dict:
    with open(THEMES_JSON, "r", encoding="utf-8") as f:
        return json.load(f)["themes"]


def audit_log(log_path: str) -> list[str]:
    errs = []
    if not os.path.exists(log_path):
        return [f"Log file not found: {log_path}"]
    with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    for pat, msg in [
        (r"Missing character", "Log contains 'Missing character'"),
        (r"Glyph missing", "Log contains 'Glyph missing'"),
    ]:
        if re.search(pat, text, re.IGNORECASE):
            errs.append(msg)
    for m in re.finditer(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", text):
        pt = float(m.group(1))
        if pt > 10.0:
            errs.append(f"Severe Overfull \\hbox ({pt:.1f}pt > 10pt)")
    return errs


def audit_one_png(png_path: str, theme_name: str, expected_cm: float | None = None,
                  tol_cm: float = 0.30, check_hybrid_vignette: bool = False,
                  emit_squint: bool = False) -> tuple[bool, list[str], str]:
    themes = load_themes()
    if theme_name not in themes:
        return False, [f"Unknown theme '{theme_name}'"], ""
    t = themes[theme_name]

    img = Image.open(png_path).convert("RGB")
    w_px, h_px = img.size
    dpi_info = img.info.get("dpi", (0, 0))
    dpi_x = round(float(dpi_info[0])) if dpi_info and dpi_info[0] else 0
    dpi_y = round(float(dpi_info[1])) if dpi_info and dpi_info[1] else 0

    arr = np.array(img, dtype=np.int16)
    errs = []

    # 1. DPI check
    if t.get("strict_dpi", False):
        if dpi_x != t["dpi"] or dpi_y != t["dpi"]:
            errs.append(f"DPI={dpi_x}x{dpi_y} (hss-zh requires strictly {t['dpi']} DPI)")
    else:
        if dpi_x < t["min_dpi"] or dpi_y < t["min_dpi"]:
            errs.append(f"DPI={dpi_x}x{dpi_y} (< min {t['min_dpi']} DPI)")

    # 2. Physical width check
    w_cm = (w_px / dpi_x * 2.54) if dpi_x > 0 else 0.0
    h_cm = (h_px / dpi_y * 2.54) if dpi_y > 0 else 0.0
    if expected_cm is not None:
        if abs(w_cm - expected_cm) > tol_cm:
            errs.append(f"Physical width {w_cm:.2f} cm deviates > +/-{tol_cm:.2f} cm from {expected_cm:.2f} cm")
    else:
        lo_cm, hi_cm = t["width_range_cm"]
        if not (lo_cm - tol_cm <= w_cm <= hi_cm + tol_cm):
            errs.append(f"Physical width {w_cm:.2f} cm outside [{lo_cm:.1f}, {hi_cm:.1f}] (+/-{tol_cm:.1f}) cm")

    # 3. Grayscale purity check for hss-zh
    max_chroma = int(np.max(np.maximum(np.abs(arr[:, :, 0] - arr[:, :, 1]),
                                       np.maximum(np.abs(arr[:, :, 1] - arr[:, :, 2]),
                                                  np.abs(arr[:, :, 0] - arr[:, :, 2])))))
    if t.get("grayscale_only", False) and max_chroma > 3:
        errs.append(f"Non-grayscale pixels detected (max channel diff={max_chroma} > 3; zero color/AI blue allowed)")

    # 4. Outer 2px edge clipping check + 4px pure-white border check
    outer2 = np.concatenate([
        arr[:2, :, :].reshape(-1, 3),
        arr[-2:, :, :].reshape(-1, 3),
        arr[:, :2, :].reshape(-1, 3),
        arr[:, -2:, :].reshape(-1, 3),
    ], axis=0)
    clipped_px = int(np.sum(np.any(outer2 < 240, axis=1)))
    if clipped_px > 0:
        errs.append(f"Edge clipping: {clipped_px} non-white foreground pixel(s) in outermost 2px")

    if check_hybrid_vignette:
        outer4 = np.concatenate([
            arr[:4, :, :].reshape(-1, 3),
            arr[-4:, :, :].reshape(-1, 3),
            arr[:, :4, :].reshape(-1, 3),
            arr[:, -4:, :].reshape(-1, 3),
        ], axis=0)
        vignette_px = int(np.sum(np.any(outer4 < 252, axis=1)))
        if vignette_px > 0:
            errs.append(f"Gray vignette residue: {vignette_px} pixel(s) < 252 in outer 4px")

    if emit_squint:
        radius = max(8, round(w_px * 0.0055))
        squint_img = img.filter(ImageFilter.GaussianBlur(radius=radius))
        stem, _ = os.path.splitext(png_path)
        squint_path = f"{stem}_squint.png"
        squint_img.save(squint_path, dpi=(dpi_x or 400, dpi_y or 400))
        print(f"  [SQUINT] Saved {os.path.basename(squint_path)} (GaussianBlur radius={radius}px)")

    summary = (f"{os.path.basename(png_path):<38} | {w_cm:5.2f}x{h_cm:5.2f} cm | "
               f"{dpi_x:3d} DPI | chroma={max_chroma:3d} | clip2px={clipped_px}")
    return (len(errs) == 0), errs, summary


def main() -> int:
    parser = argparse.ArgumentParser(description="Hard-gate audit for Draw Paper outputs.")
    parser.add_argument("target", help="PNG file or directory of PNGs")
    parser.add_argument("--theme", required=True, choices=["stem-nature", "cs-conf", "hss-en", "hss-zh"])
    parser.add_argument("--expected-cm", type=float, default=None, help="Exact expected width in cm (+/- tol)")
    parser.add_argument("--tol", type=float, default=0.30, help="Width tolerance in cm (default: 0.30)")
    parser.add_argument("--log", default=None, help="Optional TeX compile .log file to inspect")
    parser.add_argument("--hybrid-vignette", action="store_true", help="Enforce strict outer 4px #FFFFFF check")
    parser.add_argument("--squint", action="store_true", help="Export *_squint.png Gaussian blur for 3-second hierarchy test")
    args = parser.parse_args()

    pngs = [args.target] if os.path.isfile(args.target) else sorted(glob.glob(os.path.join(args.target, "*.png")))
    pngs = [p for p in pngs if not p.endswith("_squint.png")]
    if not pngs:
        print(f"FAIL: No PNG files found at {args.target}", file=sys.stderr)
        return 1

    all_ok = True
    for p in pngs:
        ok, errs, summary = audit_one_png(p, args.theme, args.expected_cm, args.tol,
                                          args.hybrid_vignette, args.squint)
        tag = "PASS" if ok else "FAIL"
        print(f"[{tag}] {summary}")
        for e in errs:
            print(f"       -> {e}")
        all_ok = all_ok and ok

    if args.log:
        log_errs = audit_log(args.log)
        if log_errs:
            all_ok = False
            print(f"[FAIL] Log audit: {args.log}")
            for e in log_errs:
                print(f"       -> {e}")
        else:
            print(f"[PASS] Log audit: {os.path.basename(args.log)} (0 warnings/missing glyphs)")

    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
