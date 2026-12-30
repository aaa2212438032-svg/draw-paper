# AUTO-GENERATED FROM themes.json — DO NOT EDIT MANUALLY
# Regenerate with: python skills/draw-paper/scripts/sync_themes.py
"""Shared PyCairo & Matplotlib theme loader generated from references/themes.json."""

from __future__ import annotations
import json
from matplotlib.colors import LinearSegmentedColormap

_RAW = json.loads(r"""{
  "version": "2.1.0",
  "font_chains": {
    "en_sans": [
      "Liberation Sans",
      "Nimbus Sans",
      "Arial"
    ],
    "en_serif": [
      "STIXGeneral",
      "TeX Gyre Termes",
      "Times New Roman"
    ],
    "zh_serif": [
      "Noto Serif CJK SC",
      "Noto Serif SC",
      "SimSun"
    ],
    "zh_sans": [
      "Noto Sans CJK SC",
      "Noto Sans SC",
      "SimHei"
    ]
  },
  "themes": {
    "stem-nature": {
      "label": "Nature / Science / Cell / NMI",
      "allowed_engines": [
        1,
        2,
        3,
        4
      ],
      "width_mm": {
        "single": 89.0,
        "double": 183.0
      },
      "width_range_cm": [
        8.6,
        18.6
      ],
      "dpi": 400,
      "min_dpi": 350,
      "grayscale_only": false,
      "tick_direction": "out",
      "subpanel_style": "lowercase_bold",
      "font_family": "sans-serif",
      "font_sans": [
        "Liberation Sans",
        "Nimbus Sans",
        "Arial"
      ],
      "font_serif": [
        "STIXGeneral",
        "TeX Gyre Termes",
        "Times New Roman"
      ],
      "font_cjk_serif": [
        "Noto Serif SC",
        "SimSun"
      ],
      "font_cjk_sans": [
        "Noto Sans SC",
        "SimHei"
      ],
      "font_pt": {
        "title": 7.2,
        "body": 6.5,
        "tick": 6.0,
        "panel": 9.0,
        "footnote": 5.2
      },
      "line_pt": {
        "axis": 0.5,
        "data": 1.15,
        "focal": 1.4,
        "hairline": 0.45
      },
      "palette": {
        "bg": "#FFFFFF",
        "primary": "#243B53",
        "secondary": "#486581",
        "muted": "#8FA3B5",
        "focal": "#C85A3F",
        "focal_soft": "#DFA08E",
        "accent2": "#5F8D8B",
        "neutral": "#9FB3C8",
        "hairline": "#D2CDC4",
        "tint": "#F5F4F0",
        "ink": "#1F2933",
        "ink_muted": "#616E7C"
      }
    },
    "cs-conf": {
      "label": "NeurIPS / ICLR / ICML / CVPR / SOSP / OSDI",
      "allowed_engines": [
        1,
        2,
        3
      ],
      "width_mm": {
        "single": 85.0,
        "double": 175.0
      },
      "width_range_cm": [
        8.2,
        18.0
      ],
      "dpi": 400,
      "min_dpi": 350,
      "grayscale_only": false,
      "tick_direction": "out",
      "subpanel_style": "paren_lower",
      "font_family": "sans-serif",
      "font_sans": [
        "Liberation Sans",
        "Nimbus Sans",
        "Arial"
      ],
      "font_serif": [
        "STIXGeneral",
        "TeX Gyre Termes",
        "Times New Roman"
      ],
      "font_cjk_serif": [
        "Noto Serif SC",
        "SimSun"
      ],
      "font_cjk_sans": [
        "Noto Sans SC",
        "SimHei"
      ],
      "font_pt": {
        "title": 8.0,
        "body": 7.2,
        "tick": 6.5,
        "panel": 9.0,
        "footnote": 5.8
      },
      "line_pt": {
        "axis": 0.55,
        "data": 1.15,
        "focal": 1.45,
        "hairline": 0.48
      },
      "palette": {
        "bg": "#FFFFFF",
        "primary": "#2B4C7E",
        "secondary": "#56749E",
        "muted": "#9BB0C9",
        "focal": "#D96B27",
        "focal_soft": "#F2B68D",
        "accent2": "#2F7D7A",
        "neutral": "#BCC9D9",
        "hairline": "#D4DCE6",
        "tint": "#F4F7FA",
        "ink": "#1D2430",
        "ink_muted": "#5A6577"
      }
    },
    "hss-en": {
      "label": "AER / QJE / AMJ / APSR / JPART / Psych Methods",
      "allowed_engines": [
        2,
        3
      ],
      "width_mm": {
        "single": 85.0,
        "double": 160.0
      },
      "width_range_cm": [
        7.0,
        16.5
      ],
      "dpi": 400,
      "min_dpi": 350,
      "grayscale_only": false,
      "tick_direction": "out",
      "subpanel_style": "paren_lower",
      "font_family": "serif",
      "font_sans": [
        "Liberation Sans",
        "Nimbus Sans",
        "Arial"
      ],
      "font_serif": [
        "STIXGeneral",
        "TeX Gyre Termes",
        "Times New Roman"
      ],
      "font_cjk_serif": [
        "Noto Serif SC",
        "SimSun"
      ],
      "font_cjk_sans": [
        "Noto Sans SC",
        "SimHei"
      ],
      "font_pt": {
        "title": 9.0,
        "body": 8.2,
        "tick": 7.5,
        "panel": 9.0,
        "footnote": 6.4
      },
      "line_pt": {
        "axis": 0.55,
        "data": 1.1,
        "focal": 1.35,
        "hairline": 0.5
      },
      "palette": {
        "bg": "#FFFFFF",
        "primary": "#1B365D",
        "secondary": "#4A6583",
        "muted": "#8FA6BF",
        "focal": "#8C2D2E",
        "focal_soft": "#C48A8B",
        "accent2": "#3B6E6C",
        "neutral": "#6C7A89",
        "hairline": "#C7CDD6",
        "tint": "#F2F5F8",
        "ink": "#22252A",
        "ink_muted": "#5C6670"
      }
    },
    "hss-zh": {
      "label": "社会学研究 / 管理世界 / 历史研究 / 法学研究 / 心理学报 / 政治学研究",
      "allowed_engines": [
        2,
        3
      ],
      "width_mm": {
        "single": 148.0,
        "double": 155.0
      },
      "width_range_cm": [
        13.5,
        16.0
      ],
      "dpi": 400,
      "min_dpi": 400,
      "strict_dpi": true,
      "grayscale_only": true,
      "tick_direction": "in",
      "subpanel_style": "cjk_paren",
      "font_family": "serif",
      "font_sans": [
        "Liberation Sans",
        "Nimbus Sans",
        "Arial"
      ],
      "font_serif": [
        "STIXGeneral",
        "TeX Gyre Termes",
        "Times New Roman"
      ],
      "font_cjk_serif": [
        "Noto Serif SC",
        "SimSun"
      ],
      "font_cjk_sans": [
        "Noto Sans SC",
        "SimHei"
      ],
      "font_pt": {
        "title": 7.5,
        "body": 6.5,
        "tick": 6.2,
        "panel": 7.8,
        "footnote": 5.4
      },
      "line_pt": {
        "axis": 0.6,
        "data": 1.05,
        "focal": 1.25,
        "hairline": 0.45
      },
      "palette": {
        "bg": "#FFFFFF",
        "primary": "#0D0D0D",
        "secondary": "#474747",
        "muted": "#7A7A7A",
        "focal": "#0D0D0D",
        "focal_soft": "#B5B5B5",
        "accent2": "#333333",
        "neutral": "#999999",
        "hairline": "#CCCCCC",
        "tint": "#F0F0F0",
        "ink": "#0D0D0D",
        "ink_muted": "#555555"
      }
    }
  }
}""")
THEMES: dict = _RAW["themes"]
FONT_CHAINS: dict = _RAW["font_chains"]


def load_theme(name: str) -> dict:
    if name not in THEMES:
        raise KeyError(f"Unknown theme '{name}'. Available: {', '.join(THEMES.keys())}")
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

    plt.rcParams.update({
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
    })
    return t


def get_diverging_cmap(name: str = "stem-nature") -> LinearSegmentedColormap:
    pal = load_theme(name)["palette"]
    return LinearSegmentedColormap.from_list(
        f"dp_div_{name}",
        [pal["primary"], pal["muted"], pal["tint"], pal["focal_soft"], pal["focal"]],
    )
