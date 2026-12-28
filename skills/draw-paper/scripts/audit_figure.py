#!/usr/bin/env python3
"""Automated publication audit: DPI, physical cm width vs journal profile, white edge & grayscale contrast."""

import argparse
import json
import os
import sys
import numpy as np
from PIL import Image


def load_profiles() -> dict:
    path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "assets", "journal_profiles.json"))
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def audit_png(png_path: str, journal: str | None = None, mode: str = "double", tol_cm: float = 1.2) -> int:
    if not os.path.exists(png_path):
        print(f"FAIL: File not found: {png_path}", file=sys.stderr)
        return 1

    img = Image.open(png_path).convert("RGB")
    w_px, h_px = img.size
    dpi_info = img.info.get("dpi", (None, None))
    dpi_x = float(dpi_info[0]) if dpi_info and dpi_info[0] else 0.0
    dpi_y = float(dpi_info[1]) if dpi_info and dpi_info[1] else 0.0

    arr = np.array(img, dtype=np.uint8)
    # 1. Edge whiteness check (pure white editorial margin)
    edge_pixels = np.concatenate([arr[0, :, :], arr[-1, :, :], arr[:, 0, :], arr[:, -1, :]], axis=0)
    near_white_ratio = float(np.mean(np.all(edge_pixels >= 248, axis=1)))

    # 2. Grayscale luminance contrast check (foreground vs white)
    gray = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
    fg = gray[gray < 245]
    contrast_span = float(255.0 - np.percentile(fg, 5)) if fg.size > 0 else 0.0

    issues = []
    warnings = []

    if dpi_x < 299.0:
        issues.append(f"DPI too low ({dpi_x:.0f} dpi); expected >= 300 dpi (recommended 400 dpi).")
    elif dpi_x < 349.0:
        warnings.append(f"DPI is {dpi_x:.0f}; recommended >= 350-400 dpi for crisp print.")

    w_cm = (w_px / dpi_x * 2.54) if dpi_x > 0 else 0.0
    h_cm = (h_px / dpi_y * 2.54) if dpi_y > 0 else 0.0

    target_desc = "unspecified"
    if journal:
        profiles = load_profiles()
        if journal not in profiles:
            issues.append(f"Unknown journal key '{journal}'. Available: {', '.join(profiles.keys())}")
        else:
            prof = profiles[journal]
            target_w = prof["single_col_cm"] if mode == "single" else prof["double_col_cm"]
            target_desc = f"{journal} ({mode}: {target_w:.1f} cm)"
            if w_cm > target_w + tol_cm:
                issues.append(f"Physical width {w_cm:.2f} cm exceeds {journal} {mode} limit ({target_w:.1f} + {tol_cm:.1f} cm).")
            if h_cm > prof["max_height_cm"]:
                issues.append(f"Physical height {h_cm:.2f} cm exceeds {journal} max height ({prof['max_height_cm']:.1f} cm).")

    if near_white_ratio < 0.90:
        warnings.append(f"Outer border near-white ratio is {near_white_ratio*100:.1f}% (< 90%); check for outer box/clip.")
    if contrast_span < 90.0:
        warnings.append(f"Grayscale contrast span is {contrast_span:.1f} (< 90); figure may appear faint in print.")

    status = "PASS" if not issues else "FAIL"
    print(f"[{status}] {os.path.basename(png_path)}")
    print(f"  Pixels     : {w_px} x {h_px} px")
    print(f"  DPI        : {dpi_x:.0f} x {dpi_y:.0f}")
    print(f"  Print size : {w_cm:.2f} x {h_cm:.2f} cm (target: {target_desc})")
    print(f"  White edge : {near_white_ratio*100:.1f}%")
    print(f"  GS contrast: {contrast_span:.1f} / 255")

    for w in warnings:
        print(f"  WARN: {w}")
    for e in issues:
        print(f"  ERROR: {e}")

    return 0 if not issues else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit publication figure PNG.")
    parser.add_argument("png_file", help="Path to PNG image")
    parser.add_argument("--journal", default=None, help="Journal profile key from journal_profiles.json")
    parser.add_argument("--mode", default="double", choices=["single", "double"])
    parser.add_argument("--tol", type=float, default=1.2, help="Width tolerance in cm")
    args = parser.parse_args()
    return audit_png(args.png_file, journal=args.journal, mode=args.mode, tol_cm=args.tol)


if __name__ == "__main__":
    raise SystemExit(main())
