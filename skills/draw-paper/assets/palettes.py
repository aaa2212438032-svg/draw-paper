"""Centralized locked color palettes for Draw Paper (Track A STEM & Track B HSS)."""

from matplotlib.colors import LinearSegmentedColormap

# Track A: STEM / Natural Sciences & Engineering (85/10/5 Nordic Slate & Terracotta)
NORDIC_STEM = {
    "deep_slate": "#243B53",
    "mid_slate": "#486581",
    "soft_slate": "#8FA3B5",
    "terracotta": "#C85A3F",
    "soft_terracotta": "#DFA08E",
    "sage": "#5F8D8B",
    "dark_sage": "#446E6C",
    "soft_sage": "#9AB7B5",
    "cool_mist": "#9FB3C8",
    "hatch_gray": "#CBD5E1",
    "hairline": "#D2CDC4",
    "pure_white": "#FFFFFF",
    "warm_alabaster": "#F5F4F0",
    "ink_primary": "#1F2933",
    "ink_muted": "#616E7C",
}

# Track B: Humanities & Social Sciences (Academic Navy & Muted Burgundy)
ACADEMIC_HSS = {
    "deep_navy": "#1B365D",
    "steel_slate": "#4A6583",
    "soft_blue": "#8FA6BF",
    "burgundy": "#8C2D2E",
    "soft_burgundy": "#C48A8B",
    "slate_gray": "#6C7A89",
    "muted_teal": "#3B6E6C",
    "ash_line": "#AEB6BF",
    "hist_fill": "#DCE3EA",
    "tint_navy": "#F2F5F8",
    "tint_burgundy": "#FAF2F2",
    "pure_white": "#FFFFFF",
    "ink_primary": "#22252A",
    "ink_muted": "#5C6670",
}


def get_stem_diverging_cmap():
    return LinearSegmentedColormap.from_list(
        "nordic_diverging",
        ["#243B53", "#829AB1", "#F5F4F0", "#DFA08E", "#C85A3F"],
    )


def get_stem_airy_seq_cmap():
    return LinearSegmentedColormap.from_list(
        "airy_nordic_seq",
        ["#FFFFFF", "#EDF2F7", "#C3D3E2", "#7B96B0", "#3E5C76", "#243B53"],
    )


def get_hss_diverging_cmap():
    return LinearSegmentedColormap.from_list(
        "academic_navy_diverging",
        ["#1B365D", "#7A94B0", "#F7F8FA", "#C48A8B", "#8C2D2E"],
    )
