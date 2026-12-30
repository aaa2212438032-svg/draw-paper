#!/usr/bin/env python3
"""Environment doctor probe for Draw Paper (4 Engines x 4 Themes)."""

import importlib
import os
import shutil
import subprocess
import sys


def check_py_pkg(mod: str) -> tuple[bool, str]:
    try:
        m = importlib.import_module(mod)
        ver = getattr(m, "__version__", getattr(m, "version", "installed"))
        return True, str(ver)
    except Exception:
        return False, "missing"


def check_bin(name: str) -> tuple[bool, str]:
    extra_dirs = [
        os.path.join(os.environ.get("APPDATA", ""), "TinyTeX", "bin", "windows"),
        os.path.join(os.environ.get("USERPROFILE", ""), "scoop", "shims"),
    ]
    search_path = os.pathsep.join([d for d in extra_dirs if os.path.isdir(d)] + [os.environ.get("PATH", "")])
    found = shutil.which(name, path=search_path)
    return (True, found) if found else (False, "not on PATH")


def get_installed_fonts() -> set[str]:
    fonts = set()
    try:
        import matplotlib.font_manager as fm
        fonts.update(f.name for f in fm.fontManager.ttflist)
    except Exception:
        pass
    ok_fc, fc_bin = check_bin("fc-list")
    if ok_fc:
        try:
            out = subprocess.check_output([fc_bin, ":", "family"], text=True, stderr=subprocess.DEVNULL, timeout=10)
            for line in out.splitlines():
                for part in line.split(","):
                    if part.strip():
                        fonts.add(part.strip())
        except Exception:
            pass
    return fonts


def main() -> int:
    print("=== Draw Paper Environment Doctor (v2.1.0-engine-theme) ===")
    missing_fixes = []

    py_checks = [
        ("cairo", "pip install pycairo"),
        ("matplotlib", "pip install matplotlib"),
        ("scipy", "pip install scipy"),
        ("PIL", "pip install pillow"),
        ("numpy", "pip install numpy"),
    ]
    print("\n[Python Packages]")
    for mod, fix in py_checks:
        ok, info = check_py_pkg(mod)
        status = "READY  " if ok else "MISSING"
        print(f"  {status} | {mod:<12} | {info}")
        if not ok:
            missing_fixes.append(fix)

    bin_checks = [
        ("pdflatex", "Install TinyTeX / TeX Live"),
        ("lualatex", "Install TinyTeX / TeX Live"),
        ("pdftocairo", "scoop install poppler  (or apt install poppler-utils)"),
    ]
    print("\n[TeX & Rasterizer Toolchain]")
    for b, fix in bin_checks:
        ok, info = check_bin(b)
        status = "READY  " if ok else "MISSING"
        print(f"  {status} | {b:<12} | {info}")
        if not ok:
            missing_fixes.append(fix)

    fonts = get_installed_fonts()
    font_groups = [
        ("Noto Serif CJK", ["Noto Serif CJK SC", "Noto Serif SC", "SimSun"], "Install Noto Serif SC"),
        ("Noto Sans CJK", ["Noto Sans CJK SC", "Noto Sans SC", "SimHei"], "Install Noto Sans SC"),
        ("En Sans", ["Liberation Sans", "Nimbus Sans", "Arial"], "Install Liberation Sans / Arial"),
        ("En Serif/Math", ["TeX Gyre Termes", "STIXGeneral", "Times New Roman"], "tlmgr install tex-gyre"),
    ]
    print("\n[Homologous Font Families]")
    for label, candidates, fix in font_groups:
        matched = [c for c in candidates if c in fonts]
        ok = len(matched) > 0
        status = "READY  " if ok else "MISSING"
        print(f"  {status} | {label:<14} | {', '.join(matched) if matched else 'none matched'}")
        if not ok:
            missing_fixes.append(fix)

    print("\n[Summary]")
    if not missing_fixes:
        print("  ALL 4 ENGINES READY (0 missing components).")
        return 0
    print(f"  {len(missing_fixes)} missing component(s). Quick fixes:")
    for fx in dict.fromkeys(missing_fixes):
        print(f"    -> {fx}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
