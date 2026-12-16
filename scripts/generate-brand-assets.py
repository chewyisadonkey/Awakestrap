#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Awakestrap contributors
#
# SPDX-License-Identifier: MPL-2.0
"""Generate the Awakestrap icon, wordmark banners, and installer artwork.

Requires Pillow:  python -m pip install pillow
Run from anywhere: python scripts/generate-brand-assets.py
"""

import math
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W = 2048  # master canvas size

BG_TOP = (10, 16, 37)
BG_BOT = (22, 58, 102)
SUN_TOP = (255, 220, 128)
SUN_BOT = (255, 122, 61)
GROUND = (7, 20, 40)
GROUND_HI = (50, 104, 158)
RAY = (255, 183, 94)
BORDER = (255, 255, 255, 26)


def vgrad(size, top, bottom):
    img = Image.new("RGB", (size, size), top)
    d = ImageDraw.Draw(img)
    for y in range(size):
        t = y / (size - 1)
        c = tuple(int(round(a + (b - a) * t)) for a, b in zip(top, bottom))
        d.line([(0, y), (size, y)], fill=c)
    return img


def squircle_mask(size, inset, radius):
    m = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle(
        [inset, inset, size - inset - 1, size - inset - 1], radius=radius, fill=255
    )
    return m


def draw_logo(size=1024, with_shadow=False, full_bleed=True):
    """Render the Awakestrap sun icon at the given size."""
    inset = 40 if full_bleed else 150
    radius = int(W * 0.23) if full_bleed else int(W * 0.21)

    canvas = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    mask = squircle_mask(W, inset, radius)

    if with_shadow:
        shadow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
        sd = ImageDraw.Draw(shadow)
        sd.rounded_rectangle(
            [inset + 20, inset + 60, W - inset + 20, W - inset + 60],
            radius=radius,
            fill=(3, 8, 20, 150),
        )
        canvas.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(55)))

    canvas.paste(vgrad(W, BG_TOP, BG_BOT).convert("RGBA"), (0, 0), mask)
    d = ImageDraw.Draw(canvas, "RGBA")

    cx, cy = W // 2, int(W * 0.605)
    sun_r = int(W * 0.198)
    glow_r = int(sun_r * 1.55)

    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse(
        [cx - glow_r, cy - glow_r, cx + glow_r, cy + glow_r], fill=(255, 160, 70, 80)
    )
    canvas.alpha_composite(glow.filter(ImageFilter.GaussianBlur(90)))

    ray_inner = sun_r * 1.30
    ray_outer = sun_r * 1.72
    for i in range(9):
        a = math.radians(200 + i * (140 / 8))
        x1, y1 = cx + ray_inner * math.cos(a), cy + ray_inner * math.sin(a)
        x2, y2 = cx + ray_outer * math.cos(a), cy + ray_outer * math.sin(a)
        width = int(W * 0.019)
        d.line([(x1, y1), (x2, y2)], fill=RAY + (200,), width=width)
        r = width // 2
        d.ellipse([x2 - r, y2 - r, x2 + r, y2 + r], fill=RAY + (200,))
        d.ellipse([x1 - r, y1 - r, x1 + r, y1 + r], fill=RAY + (200,))

    sun_mask = Image.new("L", (W, W), 0)
    ImageDraw.Draw(sun_mask).ellipse(
        [cx - sun_r, cy - sun_r, cx + sun_r, cy + sun_r], fill=255
    )
    canvas.paste(vgrad(W, SUN_TOP, SUN_BOT).convert("RGBA"), (0, 0), sun_mask)

    d.arc(
        [cx - sun_r, cy - sun_r, cx + sun_r, cy + sun_r],
        start=195,
        end=345,
        fill=(255, 245, 215, 150),
        width=int(W * 0.012),
    )

    ground = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    ImageDraw.Draw(ground).ellipse(
        [-W * 0.22, W * 0.715, W * 1.22, W * 1.55], fill=GROUND + (255,)
    )
    canvas.alpha_composite(ground)

    d.arc(
        [-W * 0.22, W * 0.715, W * 1.22, W * 1.55],
        start=180,
        end=360,
        fill=GROUND_HI + (220,),
        width=int(W * 0.009),
    )

    d.rounded_rectangle(
        [inset, inset, W - inset - 1, W - inset - 1],
        radius=radius,
        outline=BORDER,
        width=6,
    )

    clipped = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    clipped.paste(canvas, (0, 0), mask)
    return clipped.resize((size, size), Image.LANCZOS)


def find_font(*names):
    for name in names:
        path = Path(r"C:\Windows\Fonts") / name
        if path.exists():
            return str(path)
    # Linux/macOS fallbacks used by CI or other contributors
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    ):
        if os.path.exists(path):
            return path
    raise FileNotFoundError("Could not find a suitable font; install Segoe UI, DejaVu, or Arial")


def banner(width=2048, height=443, dark=True, logo_size=330):
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    img.alpha_composite(draw_logo(logo_size), (42, (height - logo_size) // 2))

    text_color = (245, 248, 255, 255) if dark else (16, 30, 55, 255)
    sub_color = (255, 183, 94, 255) if dark else (196, 104, 32, 255)

    main_font = ImageFont.truetype(find_font("seguibl.ttf", "DejaVuSans-Bold.ttf"), 226)
    sub_font = ImageFont.truetype(find_font("seguisb.ttf", "DejaVuSans-Bold.ttf"), 74)

    d = ImageDraw.Draw(img)
    x0 = logo_size + 150
    d.text((x0, 68), "Awakestrap", font=main_font, fill=text_color)
    d.text((x0 + 6, 312), "A FROSTSTRAP FORK", font=sub_font, fill=sub_color)
    return img


def msi_dialog_background(width=493, height=312):
    """Sidebar artwork for the Windows MSI installer."""
    img = Image.new("RGB", (width, height), (255, 255, 255))

    art = Image.new("RGBA", (330, height), (0, 0, 0, 0))
    d = ImageDraw.Draw(art, "RGBA")

    for y in range(height):
        t = y / (height - 1)
        top, bottom = (9, 14, 33), (34, 78, 126)
        d.line(
            [(0, y), (330, y)],
            fill=tuple(int(round(a + (b - a) * t)) for a, b in zip(top, bottom)),
        )

    # Stars, denser towards the top
    stars = [
        (18, 22, 2), (44, 56, 1), (72, 17, 1), (95, 41, 2), (124, 26, 1),
        (150, 63, 1), (178, 15, 1), (205, 47, 2), (232, 30, 1), (258, 69, 1),
        (286, 21, 1), (310, 52, 2), (63, 96, 1), (136, 106, 1), (244, 108, 1),
        (300, 91, 1), (23, 116, 1), (202, 124, 1),
    ]
    for x, y, r in stars:
        alpha = 150 if y < 80 else 80
        d.ellipse([x - r, y - r, x + r, y + r], fill=(230, 240, 255, alpha))

    cx, cy, sun_r = 165, 208, 54

    glow = Image.new("RGBA", (330, height), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse(
        [cx - sun_r * 2.1, cy - sun_r * 2.1, cx + sun_r * 2.1, cy + sun_r * 2.1],
        fill=(255, 150, 60, 110),
    )
    art.alpha_composite(glow.filter(ImageFilter.GaussianBlur(38)))

    for i in range(9):
        ang = math.radians(200 + i * (140 / 8))
        x1, y1 = cx + sun_r * 1.38 * math.cos(ang), cy + sun_r * 1.38 * math.sin(ang)
        x2, y2 = cx + sun_r * 1.82 * math.cos(ang), cy + sun_r * 1.82 * math.sin(ang)
        d.line([(x1, y1), (x2, y2)], fill=RAY + (190,), width=7)
        d.ellipse([x2 - 3, y2 - 3, x2 + 3, y2 + 3], fill=RAY + (190,))

    sun_mask = Image.new("L", (330, height), 0)
    ImageDraw.Draw(sun_mask).ellipse(
        [cx - sun_r, cy - sun_r, cx + sun_r, cy + sun_r], fill=255
    )
    sun = Image.new("RGB", (330, height), SUN_TOP)
    sd = ImageDraw.Draw(sun)
    for y in range(cy - sun_r, cy + sun_r + 1):
        t = (y - (cy - sun_r)) / (sun_r * 2)
        sd.line(
            [(0, y), (330, y)],
            fill=tuple(int(round(a + (b - a) * t)) for a, b in zip(SUN_TOP, SUN_BOT)),
        )
    art.paste(sun.convert("RGBA"), (0, 0), sun_mask)

    ground = Image.new("RGBA", (330, height), (0, 0, 0, 0))
    ImageDraw.Draw(ground).ellipse(
        [-95, 250, 425, 470], fill=(6, 17, 35, 255)
    )
    art.alpha_composite(ground)
    d.arc(
        [-95, 250, 425, 470],
        start=180,
        end=360,
        fill=(64, 118, 170, 230),
        width=4,
    )

    img.paste(art.convert("RGB"), (0, 0))
    return img



def main():
    resources = ROOT / "Awakestrap" / "Resources"
    bootstrapper_icons = resources / "BootstrapperIcons"
    build = ROOT / "build"
    docs = ROOT / ".resources"

    # Settings / about logo (768, transparent, soft shadow)
    draw_logo(768, with_shadow=True).save(resources / "Awakestrap.png", optimize=True)

    # Bootstrapper icon (256)
    draw_logo(256).save(bootstrapper_icons / "Awakestrap.png", optimize=True)

    # Installer / OS icons
    icon512 = draw_logo(512)
    icon512.save(build / "icon512.png", optimize=True)
    icon512.save(build / "macicon512.png", optimize=True)

    ico_sizes = [
        (16, 16),
        (20, 20),
        (24, 24),
        (32, 32),
        (40, 40),
        (48, 48),
        (64, 64),
        (128, 128),
        (256, 256),
    ]
    draw_logo(256).save(build / "win.ico", sizes=ico_sizes)

    # README / docs images
    draw_logo(768).save(docs / "awakestrap.webp", quality=95, method=6)
    banner(dark=True).save(docs / "awakestrap-full-dark.webp", quality=95, method=6)
    banner(dark=False).save(docs / "awakestrap-full-light.webp", quality=95, method=6)

    # MSI banner strip (white, 493x58) and dialog sidebar artwork
    msi = Image.new("RGBA", (493, 58), (255, 255, 255, 255))
    msi.alpha_composite(draw_logo(46), (493 - 46 - 6, 6))
    md = ImageDraw.Draw(msi)
    md.text(
        (18, 12),
        "Awakestrap",
        font=ImageFont.truetype(find_font("seguisb.ttf", "DejaVuSans-Bold.ttf"), 24),
        fill=(14, 30, 58, 255),
    )
    msi_rgb = msi.convert("RGB")
    msi_rgb.save(build / "resource" / "msi-banner.png", optimize=True)
    msi_rgb.save(build / "resource" / "msi-banner.bmp", format="BMP")

    dialog = msi_dialog_background()
    dialog.save(build / "resource" / "msi-dialogbg.png", optimize=True)
    dialog.save(build / "resource" / "msi-dialogbg.bmp", format="BMP")


if __name__ == "__main__":
    main()
