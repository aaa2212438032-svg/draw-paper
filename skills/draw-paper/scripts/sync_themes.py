#!/usr/bin/env python3
"""Sync references/themes.json -> references/themes.py and references/tikz/draw_paper_themes.tex."""

import argparse
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REF_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "references"))
JSON_PATH = os.path.join(REF_DIR, "themes.json")
PY_OUT = os.path.join(REF_DIR, "themes.py")
TEX_OUT = os.path.join(REF_DIR, "tikz", "draw_paper_themes.tex")


def hex_no_hash(h: str) -> str:
    return h.lstrip("#").upper()


def render_themes_py(data: dict) -> str:
    payload = json.dumps(data, indent=2, ensure_ascii=False)
    return f'''# AUTO-GENERATED FROM themes.json — DO NOT EDIT MANUALLY
# Regenerate with: python skills/draw-paper/scripts/sync_themes.py
"""Shared PyCairo & Matplotlib theme loader generated from references/themes.json."""

from __future__ import annotations
import json
from matplotlib.colors import LinearSegmentedColormap

_RAW = json.loads(r"""{payload}""")
THEMES: dict = _RAW["themes"]
FONT_CHAINS: dict = _RAW["font_chains"]


def load_theme(name: str) -> dict:
    if name not in THEMES:
        raise KeyError(f"Unknown theme '{{name}}'. Available: {{', '.join(THEMES.keys())}}")
    return THEMES[name]


def hex_to_rgb01(hex_color: str) -> tuple[float, float, float]:
    h = hex_color.lstrip("#")
    return (int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0)


def apply_matplotlib_theme(name: str) -> dict:
    import matplotlib.pyplot as plt

    t = load_theme(name)
    pal = t["palette"]
    fp = t["font_pt"]
    lp = t["line_pt"]

    if name == "hss-zh":
        fam = t["font_serif"] + t["font_cjk_serif"]
    elif t["font_family"] == "serif":
        fam = t["font_serif"]
    else:
        fam = t["font_sans"]

    plt.rcParams.update({{
        "font.family": fam,
        "font.sans-serif": t["font_sans"] + t["font_cjk_sans"],
        "font.serif": t["font_serif"] + t["font_cjk_serif"],
        "mathtext.fontset": "stix",
        "axes.unicode_minus": False,
        "font.size": fp["body"],
        "axes.labelsize": fp["body"],
        "axes.titlesize": fp["title"],
        "axes.titleweight": "bold",
        "axes.facecolor": pal["bg"],
        "axes.edgecolor": pal["ink"],
        "axes.linewidth": lp["axis"],
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.direction": t["tick_direction"],
        "ytick.direction": t["tick_direction"],
        "xtick.color": pal["ink"],
        "ytick.color": pal["ink"],
        "xtick.major.width": lp["axis"],
        "ytick.major.width": lp["axis"],
        "xtick.labelsize": fp["tick"],
        "ytick.labelsize": fp["tick"],
        "text.color": pal["ink"],
        "figure.facecolor": pal["bg"],
        "savefig.facecolor": pal["bg"],
        "savefig.dpi": t["dpi"],
        "svg.fonttype": "none",
        "pdf.fonttype": 42,
        "legend.frameon": False,
    }})
    return t


def get_diverging_cmap(name: str = "stem-nature") -> LinearSegmentedColormap:
    pal = load_theme(name)["palette"]
    return LinearSegmentedColormap.from_list(
        f"dp_div_{{name}}",
        [pal["primary"], pal["muted"], pal["tint"], pal["focal_soft"], pal["focal"]],
    )
'''


def render_themes_tex(data: dict) -> str:
    lines = [
        "% AUTO-GENERATED FROM themes.json — DO NOT EDIT MANUALLY",
        "% Regenerate with: python skills/draw-paper/scripts/sync_themes.py",
        r"\RequirePackage{xcolor}",
        "",
    ]
    for tname, t in data["themes"].items():
        prefix = tname.replace("-", "")
        lines.append(f"% --- Theme: {tname} ({t['label']}) ---")
        for k, v in t["palette"].items():
            cname = f"dp{prefix}{k.replace('_', '')}"
            lines.append(f"\\definecolor{{{cname}}}{{HTML}}{{{hex_no_hash(v)}}}")
        lines.append(f"\\newcommand{{\\dpWidthSingle{prefix}}}{{{t['width_mm']['single']:.1f}mm}}")
        lines.append(f"\\newcommand{{\\dpWidthDouble{prefix}}}{{{t['width_mm']['double']:.1f}mm}}")
        lines.append(f"\\newcommand{{\\dpAxisLw{prefix}}}{{{t['line_pt']['axis']:.2f}pt}}")
        lines.append("")

    lines.extend([
        "% Canonical monochrome grayscale aliases for hss-zh (4-tier print hierarchy)",
        r"\colorlet{dpZhInk}{black!95}",
        r"\colorlet{dpZhMid}{black!72}",
        r"\colorlet{dpZhLight}{black!52}",
        r"\colorlet{dpZhFill}{black!6}",
        r"\newcommand{\dpFontEnSerif}{TeX Gyre Termes}",
        r"\newcommand{\dpFontEnSans}{Liberation Sans}",
        r"\newcommand{\dpFontZhSerif}{Noto Serif SC}",
        r"\newcommand{\dpFontZhSans}{Noto Sans SC}",
        "",
    ])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync themes.json to themes.py and draw_paper_themes.tex.")
    parser.add_argument("--check", action="store_true", help="Verify generated files match themes.json without writing.")
    args = parser.parse_args()

    with open(JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    py_content = render_themes_py(data)
    tex_content = render_themes_tex(data)

    if args.check:
        ok = True
        for path, expected in [(PY_OUT, py_content), (TEX_OUT, tex_content)]:
            if not os.path.exists(path):
                print(f"DRIFT: missing {path}", file=sys.stderr)
                ok = False
                continue
            with open(path, "r", encoding="utf-8") as f:
                actual = f.read()
            if actual.replace("\r\n", "\n") != expected.replace("\r\n", "\n"):
                print(f"DRIFT: {path} is out of sync with themes.json. Run sync_themes.py.", file=sys.stderr)
                ok = False
        if ok:
            print("SYNC CHECK PASS: themes.py and draw_paper_themes.tex match themes.json.")
            return 0
        return 1

    os.makedirs(os.path.dirname(TEX_OUT), exist_ok=True)
    with open(PY_OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(py_content)
    with open(TEX_OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(tex_content)
    print(f"Synced -> {PY_OUT}")
    print(f"Synced -> {TEX_OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
