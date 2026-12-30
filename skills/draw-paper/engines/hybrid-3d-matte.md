# Engine 4: Zero-Text 3D Matte + Vector Overlay (`hybrid-3d-matte`)

Allowed ONLY for `stem-nature` (or Nature/Science subjournal CS papers). Strictly forbidden for `hss-en`, `hss-zh`, and standard `cs-conf`.

## 1. Zero-Text Physical Isolation (Hard Rule)
- The 3D generation stage MUST be **100% text-free**: prompt explicitly for Blender Cycles / Cinema 4D matte porcelain/ceramic + frosted borosilicate glass PBR studio lighting on **pure solid `#FFFFFF`**, locked `#243B53` / `#C85A3F` / `#C8D4E0` palette, and **strictly NO text, NO letters, NO numbers, NO arrows, NO frames, NO watermarks**.

## 2. No Prompt-Gacha Lock (Zero Infinite Re-Rolls)
- Once a generated 3D matte base passes **composition, perspective, and lighting**, **lock the image file immediately**. Never burn turns repeatedly re-rolling prompts to chase tiny micro-details; deliver all precision callouts, zoom rings, and fine annotations exclusively in the 2D Python vector overlay layer.

## 3. White-Edge Calibration & Vector Overlay Pipeline
1. Load generated 3D image via `PIL`, convert to RGB, and snap near-white background pixels (`R,G,B >= 250`) to exact `255`.
2. Crop tightly around the 3D object with uniform pure-white padding so the outer `4 px` perimeter on all 4 sides is strictly `#FFFFFF` (zero gray vignette residue).
3. Embed in Python via `ax.imshow(..., interpolation="lanczos", aspect="equal")` preserving exact aspect ratio.
4. Overlay crisp vector sans-serif labels (`Liberation Sans` / `Arial`) with `0.45-0.48 pt` hairline leader lines and micro anchor dots pointing to exact 3D surfaces.
5. Pass final composite through `scripts/audit_figures.py` and visually verify every pointer target.
