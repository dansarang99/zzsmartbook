#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ SmartNotebook v3.4 — High-DPI Clean-Room Vector Pictogram & Beautiful.ai Unit Array Pack
===========================================================================================
Renders 4x supersampled (512->128) razor-sharp transparent RGBA PNG pictograms &
Beautiful.ai signature 10-unit pictogram arrays for native PowerPoint (.pptx) and Web Decks.
Zero external fonts, zero tofu, 100% Permissive Pillow.
"""
from __future__ import annotations

import io
import math
from typing import Tuple

from PIL import Image, ImageDraw

PALETTE = {
    "cyan": ((34, 211, 238), (14, 52, 74)),
    "gold": ((245, 158, 11), (62, 42, 14)),
    "emerald": ((16, 185, 129), (12, 54, 45)),
    "cobalt": ((59, 130, 246), (20, 38, 82)),
    "rose": ((251, 113, 133), (66, 22, 38)),
    "violet": ((167, 139, 250), (42, 28, 78)),
}


def render_pictogram_png(name: str, tone: str = "cyan", size: int = 128) -> io.BytesIO:
    """Render a crisp glowing circular/squircle studio pictogram badge as RGBA PNG BytesIO."""
    S = 512
    fg, bg = PALETTE.get(tone, PALETTE["cyan"])
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # Outer glossy squircle badge
    d.rounded_rectangle([24, 24, S - 24, S - 24], radius=128, fill=(*bg, 240), outline=(*fg, 245), width=14)
    # Subtle inner highlight ring
    d.rounded_rectangle([46, 46, S - 46, S - 46], radius=108, outline=(255, 255, 255, 45), width=4)

    w = 22
    c_hi = (*fg, 255)
    c_wh = (248, 250, 252, 255)

    if name == "chart":
        d.rounded_rectangle([120, 270, 178, 382], radius=16, fill=c_hi)
        d.rounded_rectangle([226, 200, 284, 382], radius=16, fill=c_wh)
        d.rounded_rectangle([332, 134, 390, 382], radius=16, fill=c_hi)
        d.line([(106, 386), (406, 386)], fill=c_wh, width=14)
    elif name == "coin":
        d.ellipse([126, 126, 386, 386], outline=c_hi, width=22)
        d.ellipse([168, 168, 344, 344], outline=c_wh, width=10)
        d.line([(256, 185), (256, 327)], fill=c_hi, width=18)
        d.line([(204, 224), (308, 224)], fill=c_wh, width=16)
        d.line([(204, 288), (308, 288)], fill=c_wh, width=16)
    elif name == "layers":
        for dy, col in ((130, c_hi), (218, c_wh), (306, c_hi)):
            d.polygon([(256, dy - 38), (394, dy + 16), (256, dy + 68), (118, dy + 16)], outline=col, fill=(*fg, 55))
            d.line([(118, dy + 16), (256, dy + 68), (394, dy + 16)], fill=col, width=14)
    elif name == "hanok":
        # Sweeping Korean Giwa roof curve + pillars
        d.polygon([(92, 232), (256, 122), (420, 232), (378, 250), (256, 174), (134, 250)], fill=c_hi)
        d.rectangle([152, 248, 360, 376], outline=c_wh, width=16)
        d.rectangle([222, 286, 290, 376], fill=c_hi)
        d.line([(118, 378), (394, 378)], fill=c_wh, width=16)
    elif name == "craft":
        # Precision diamond gem / artisan emblem
        d.polygon([(256, 114), (382, 224), (256, 398), (130, 224)], outline=c_hi, fill=(*fg, 55))
        d.line([(130, 224), (382, 224)], fill=c_wh, width=14)
        d.line([(256, 114), (212, 224), (256, 398), (300, 224), (256, 114)], fill=c_wh, width=12)
    elif name == "lantern":
        d.line([(256, 98), (256, 146)], fill=c_wh, width=16)
        d.rounded_rectangle([168, 146, 344, 340], radius=76, fill=(*fg, 90), outline=c_hi, width=20)
        d.line([(178, 214), (334, 214)], fill=c_wh, width=10)
        d.line([(178, 274), (334, 274)], fill=c_wh, width=10)
        d.line([(256, 342), (256, 404)], fill=c_hi, width=16)
    elif name == "globe":
        d.ellipse([118, 118, 394, 394], outline=c_hi, width=18)
        d.ellipse([186, 118, 326, 394], outline=c_wh, width=12)
        d.line([(122, 256), (390, 256)], fill=c_wh, width=12)
        d.arc([136, 152, 376, 232], 20, 160, fill=c_hi, width=12)
        d.arc([136, 280, 376, 360], 200, 340, fill=c_hi, width=12)
    elif name == "shield":
        d.polygon([(256, 108), (382, 164), (362, 314), (256, 404), (150, 314), (130, 164)], fill=(*fg, 65), outline=c_hi)
        d.line([(256, 108), (382, 164), (362, 314), (256, 404), (150, 314), (130, 164), (256, 108)], fill=c_hi, width=16)
        d.line([(204, 258), (242, 296), (316, 206)], fill=c_wh, width=22)
    elif name == "brain":
        d.ellipse([134, 150, 254, 350], outline=c_hi, width=18)
        d.ellipse([258, 150, 378, 350], outline=c_wh, width=18)
        d.line([(256, 144), (256, 366)], fill=c_hi, width=14)
        for cx, cy in ((194, 215), (194, 285), (318, 215), (318, 285)):
            d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=c_hi)
    elif name == "timeline":
        d.line([(108, 256), (404, 256)], fill=c_wh, width=14)
        for i, cx in enumerate((136, 256, 376)):
            col = c_hi if i != 1 else c_wh
            d.ellipse([cx - 32, 224, cx + 32, 288], fill=col, outline=bg, width=8)
    elif name == "compass":
        d.ellipse([118, 118, 394, 394], outline=c_wh, width=16)
        d.polygon([(256, 146), (294, 256), (256, 366), (218, 256)], fill=c_hi)
        d.ellipse([236, 236, 276, 276], fill=c_wh)
    elif name == "rocket":
        d.polygon([(256, 108), (330, 228), (312, 336), (200, 336), (182, 228)], fill=(*fg, 80), outline=c_hi)
        d.line([(256, 108), (330, 228), (312, 336), (200, 336), (182, 228), (256, 108)], fill=c_hi, width=16)
        d.ellipse([226, 200, 286, 260], fill=c_wh)
        d.polygon([(224, 344), (256, 408), (288, 344)], fill=c_hi)
    elif name == "bulb":
        d.ellipse([162, 114, 350, 302], fill=(*fg, 80), outline=c_hi, width=18)
        d.rounded_rectangle([206, 314, 306, 356], radius=12, fill=c_wh)
        d.rounded_rectangle([222, 368, 290, 394], radius=10, fill=c_hi)
    else:  # spark / star
        pts = []
        for i in range(8):
            ang = math.radians(i * 45 - 90)
            r = 148 if i % 2 == 0 else 56
            pts.append((256 + r * math.cos(ang), 256 + r * math.sin(ang)))
        d.polygon(pts, fill=c_hi, outline=c_wh)

    out = img.resize((size, size), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    out.save(buf, format="PNG")
    buf.seek(0)
    return buf


def render_unit_pictogram_strip_png(pct: float, tone: str = "cyan", total_units: int = 10) -> io.BytesIO:
    """
    Beautiful.ai Signature 10-Unit Pictogram Array Strip (person/circle silhouette icons lit proportionally).
    Returns transparent high-DPI RGBA PNG ready to embed into any PPTX slide!
    """
    fg, _ = PALETTE.get(tone, PALETTE["cyan"])
    lit_units = max(1, min(total_units, int(round((pct / 100.0) * total_units))))
    uw, uh = 76, 92
    W, H = uw * total_units + 16, uh + 16
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    for i in range(total_units):
        x0 = 8 + i * uw
        is_on = (i < lit_units)
        col = (*fg, 255) if is_on else (71, 85, 105, 130)
        cx = x0 + uw // 2
        # Clean geometric person/visitor pictogram silhouette
        d.ellipse([cx - 14, 14, cx + 14, 42], fill=col)
        d.rounded_rectangle([cx - 21, 46, cx + 21, 86], radius=16, fill=col)

    out = img.resize((W // 2, H // 2), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    out.save(buf, format="PNG")
    buf.seek(0)
    return buf
