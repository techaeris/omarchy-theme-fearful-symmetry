#!/usr/bin/env python3
"""Generate all 11 native 2880x1800 (16:10) museum-framed WebP wallpapers for
"Fearful Symmetry" (`fearful-symmetry`) Omarchy 4.6+ theme.

Architecture:
  - Strict aspect-ratio containment: zero cropping, stretching, or distortion of
    any source artwork (all 11 pieces rendered at exact native 16:9 ratio).
  - Obsidian Midnight (#0f1117) gallery wall with subtle radial silver/slate-blue
    gallery lighting and fine archival grain, settling cleanly to 100% pure
    #0f1117 along the outer 48px perimeter on all four sides for seamless
    multi-monitor edge extension via scripts/adapt-wallpapers.sh.
  - Fine-art museum framing: thin brushed-silver (#c8cdd8) and muted slate-blue
    (#6e95c9) double hairline borders, delicate gallery corner brackets, subtle
    vertical side-margin branding, and archival Gallery Shadow (#0b0d12) matting.
  - Exact plate titling inside the bottom frame margin (never overlapping art):
      * MAIN Fearful Symmetry -> 00-fearful-symmetry.webp ("Fearful Symmetry")
      * Numbered pieces 1..10 -> 01-<slug>.webp .. 10-<slug>.webp
        ("PLATE 01 // <Exact Title>", ..., "PLATE 10 // <Exact Title>")
  - Output: crisp WebP (-quality 82, stripped EXIF/ICC metadata) plus README
    preview thumbnails and hero banner in assets/.

Usage:
  uv run --with pillow --with numpy python3 scripts/generate-wallpapers.py \
      --source-dir "$HOME/Pictures/Fearful Symmetry" \
      --output-dir backgrounds \
      --assets-dir assets
"""

from __future__ import annotations

import argparse
import concurrent.futures
import io
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

WIDTH = 2880
HEIGHT = 1800
WEBP_QUALITY = 82

# Fearful Symmetry — Cool Silver & Slate-Blue Gallery Palette
OBSIDIAN_MIDNIGHT = (15, 17, 23)     # #0f1117 — Primary background & outer 48px margin
GALLERY_SHADOW = (11, 13, 18)        # #0b0d12 — Dark / secondary surface & archival mat
SELECTION_SLATE = (31, 38, 51)       # #1f2633 — Selection / subtle rail
COOL_SLATE = (43, 49, 62)            # #2b313e — Raised surface / structural frame
BRUSHED_SILVER = (200, 205, 216)     # #c8cdd8 — Primary foreground & hairline silver
MOONLIT_PLATINUM = (226, 231, 240)   # #e2e7f0 — Bright foreground & display titles
MUTED_SLATE = (100, 112, 132)        # #647084 — Muted metadata
SLATE_BLUE = (110, 149, 201)         # #6e95c9 — Primary accent / slate-blue hairline
STARRY_BLUE = (137, 180, 232)        # #89b4e8 — Bright slate-blue accent
COOL_MIST = (122, 168, 184)          # #7aa8b8 — Secondary cool mist
BRIGHT_MIST = (156, 196, 212)        # #9cc4d4 — Bright mist
DUSK_VIOLET = (152, 139, 184)        # #988bb8 — Subtle dusk violet

HEX_BG = "#0f1117"
HEX_SHADOW = "#0b0d12"
HEX_SEL = "#1f2633"
HEX_SLATE = "#2b313e"
HEX_SILVER = "#c8cdd8"
HEX_PLATINUM = "#e2e7f0"
HEX_MUTED = "#647084"
HEX_BLUE = "#6e95c9"
HEX_STARRY = "#89b4e8"
HEX_MIST = "#7aa8b8"
HEX_BMIST = "#9cc4d4"

BUILT_BY_TEXT = "built by TECHAERIS"
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp"}


@dataclass(frozen=True)
class PlateJob:
    plate_num: int          # 0 for MAIN hero, 1..10 for numbered plates
    is_hero: bool
    src_path: Path
    out_filename: str
    piece_title: str        # e.g. "Fearful Symmetry" or "Sleep Silent Child"
    full_label: str         # e.g. "Fearful Symmetry" or "PLATE 03 // Sleep Silent Child"


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "plate"


def parse_source_files(source_dir: Path) -> list[PlateJob]:
    """Parse MAIN hero image and numbered pieces (1..10) preserving exact filename titles."""
    files = [p for p in source_dir.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTS]
    jobs: list[PlateJob] = []

    for path in files:
        stem = path.stem.strip()
        if stem.upper().startswith("MAIN"):
            title = re.sub(r"^MAIN\s+", "", stem, flags=re.IGNORECASE).strip() or "Fearful Symmetry"
            jobs.append(
                PlateJob(
                    plate_num=0,
                    is_hero=True,
                    src_path=path,
                    out_filename=f"00-{slugify(title)}.webp",
                    piece_title=title,
                    full_label=title,
                )
            )
            continue

        m = re.match(r"^(\d+)\s+(.+)$", stem)
        if m:
            num = int(m.group(1))
            title = m.group(2).strip()
            jobs.append(
                PlateJob(
                    plate_num=num,
                    is_hero=False,
                    src_path=path,
                    out_filename=f"{num:02d}-{slugify(title)}.webp",
                    piece_title=title,
                    full_label=f"PLATE {num:02d} // {title}",
                )
            )
        else:
            idx = 99
            jobs.append(
                PlateJob(
                    plate_num=idx,
                    is_hero=False,
                    src_path=path,
                    out_filename=f"{idx:02d}-{slugify(stem)}.webp",
                    piece_title=stem,
                    full_label=stem,
                )
            )

    jobs.sort(key=lambda j: (0 if j.is_hero else 1, j.plate_num, j.piece_title.lower()))
    return jobs


def resolve_font_path(candidates: list[str], fallback_pattern: str) -> str:
    for name in candidates:
        try:
            out = subprocess.check_output(
                ["fc-match", "-f", "%{file}\n%{family}", name],
                text=True,
                stderr=subprocess.DEVNULL,
            ).strip().splitlines()
            if len(out) >= 2 and Path(out[0]).is_file():
                base = name.split(":")[0].lower()
                if base in out[1].lower():
                    return out[0]
        except Exception:
            continue
    return subprocess.check_output(
        ["fc-match", "-f", "%{file}", fallback_pattern],
        text=True,
        stderr=subprocess.DEVNULL,
    ).strip()


class FontBank:
    def __init__(self) -> None:
        self.serif_reg = resolve_font_path(
            ["Garamond:style=Regular", "Baskerville Old Face:style=Regular", "Georgia:style=Regular", "Liberation Serif:style=Regular"],
            "serif",
        )
        self.serif_bold = resolve_font_path(
            ["Garamond:style=Bold", "Georgia:style=Bold", "Liberation Serif:style=Bold"],
            "serif:bold",
        )
        self.serif_italic = resolve_font_path(
            ["Garamond:style=Italic", "Georgia:style=Italic", "Liberation Serif:style=Italic"],
            "serif:italic",
        )
        self.sans_reg = resolve_font_path(
            ["Adwaita Sans:style=Regular", "Liberation Sans:style=Regular"],
            "sans",
        )
        self.sans_med = resolve_font_path(
            ["Adwaita Sans:style=Medium", "Adwaita Sans:style=SemiBold", "Liberation Sans:style=Bold"],
            "sans:medium",
        )
        self.sans_light = resolve_font_path(
            ["Adwaita Sans:style=Light", "Adwaita Sans:style=Regular"],
            "sans",
        )
        self.mono_reg = resolve_font_path(
            ["JetBrainsMono Nerd Font:style=Regular", "Adwaita Mono:style=Regular"],
            "monospace",
        )
        self.mono_bold = resolve_font_path(
            ["JetBrainsMono Nerd Font:style=Bold", "Adwaita Mono:style=Bold"],
            "monospace:bold",
        )
        self._cache: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}

    def get(self, kind: str, size: int) -> ImageFont.FreeTypeFont:
        key = (kind, size)
        if key not in self._cache:
            self._cache[key] = ImageFont.truetype(getattr(self, kind), size)
        return self._cache[key]


def measure_tracked(font: ImageFont.FreeTypeFont, text: str, tracking: float) -> float:
    if not text:
        return 0.0
    return sum(font.getlength(ch) + (tracking if i < len(text) - 1 else 0.0) for i, ch in enumerate(text))


def draw_tracked_text(
    draw: ImageDraw.ImageDraw,
    pos: tuple[float, float],
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, ...],
    tracking: float = 0.0,
    align: str = "left",
    anchor_y: str = "top",
) -> None:
    total_w = measure_tracked(font, text, tracking)
    x, y = pos
    if align == "center":
        x -= total_w / 2.0
    elif align == "right":
        x -= total_w
    cur_x = x
    if anchor_y == "baseline":
        baseline_y = y
    else:
        ascent, _ = font.getmetrics()
        baseline_y = y + ascent
    for i, ch in enumerate(text):
        draw.text((cur_x, baseline_y), ch, font=font, fill=fill, anchor="ls")
        cur_x += font.getlength(ch) + (tracking if i < len(text) - 1 else 0.0)


def render_svg_image(svg_markup: str, width: int, height: int) -> Image.Image:
    proc = subprocess.run(
        ["rsvg-convert", "-w", str(width), "-h", str(height)],
        input=svg_markup.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    return Image.open(io.BytesIO(proc.stdout)).convert("RGBA")


# ---------------------------------------------------------------------------
# 1. Obsidian Midnight (#0f1117) Museum Gallery Canvas
# ---------------------------------------------------------------------------

def make_gallery_canvas(seed: int, width: int = WIDTH, height: int = HEIGHT) -> Image.Image:
    """Create a refined Obsidian Midnight (#0f1117) gallery wall with subtle
    overhead museum gallery wash and fine archival linen grain, settling to
    100% pure #0f1117 across the outer 48px perimeter on all four sides.
    """
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:height, 0:width].astype(np.float32)

    edge_x = np.minimum(xx, width - 1 - xx)
    edge_y = np.minimum(yy, height - 1 - yy)
    edge_mask = np.clip((np.minimum(edge_x, edge_y) - 48.0) / 72.0, 0.0, 1.0)

    # Soft museum gallery spotlight centered gently behind the framed artwork
    nx = (xx / width) - 0.50
    ny = (yy / height) - 0.43
    dist = np.sqrt((nx * 1.15) ** 2 + (ny * 1.35) ** 2)
    spot = (np.clip(1.0 - dist / 0.78, 0.0, 1.0) ** 2.4) * edge_mask

    # Very subtle cool mist reflection near the bottom exhibition plaque
    pdist = np.sqrt(((xx / width) - 0.50) ** 2 + ((yy / height) - 0.87) ** 2)
    plaque_glow = (np.clip(1.0 - pdist / 0.44, 0.0, 1.0) ** 2.8) * edge_mask

    # Fine archival canvas grain (delicate, never noisy)
    grain = rng.normal(0.0, 0.75, size=(height, width)).astype(np.float32) * edge_mask

    r = OBSIDIAN_MIDNIGHT[0] + spot * 5.2 + plaque_glow * 2.5 + grain
    g = OBSIDIAN_MIDNIGHT[1] + spot * 6.4 + plaque_glow * 3.4 + grain
    b = OBSIDIAN_MIDNIGHT[2] + spot * 10.5 + plaque_glow * 5.8 + grain

    arr = np.stack([np.clip(r, 0, 255), np.clip(g, 0, 255), np.clip(b, 0, 255)], axis=-1).astype(np.uint8)
    # Guarantee exact #0f1117 on outer 48px perimeter for multi-monitor adapter
    arr[:48, :, :] = OBSIDIAN_MIDNIGHT
    arr[-48:, :, :] = OBSIDIAN_MIDNIGHT
    arr[:, :48, :] = OBSIDIAN_MIDNIGHT
    arr[:, -48:, :] = OBSIDIAN_MIDNIGHT
    return Image.fromarray(arr, mode="RGB").convert("RGBA")


# ---------------------------------------------------------------------------
# 2. Vector Fine-Art Crescent & Star Gallery Medallion + Hairline Divider
# ---------------------------------------------------------------------------

def build_gallery_divider_svg(width: int = 920, height: int = 38) -> str:
    """Thin brushed-silver & muted slate-blue museum hairline divider with a
    minimalist crescent & four-point star emblem at center.
    """
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 920 38">
  <defs>
    <linearGradient id="leftLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{HEX_BLUE}" stop-opacity="0.0"/>
      <stop offset="30%" stop-color="{HEX_BLUE}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="{HEX_SILVER}" stop-opacity="0.88"/>
    </linearGradient>
    <linearGradient id="rightLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{HEX_SILVER}" stop-opacity="0.88"/>
      <stop offset="70%" stop-color="{HEX_BLUE}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="{HEX_BLUE}" stop-opacity="0.0"/>
    </linearGradient>
  </defs>
  <!-- Double hairline rules -->
  <line x1="10" y1="17" x2="418" y2="17" stroke="url(#leftLine)" stroke-width="1.15"/>
  <line x1="80" y1="21" x2="418" y2="21" stroke="{HEX_BLUE}" stroke-opacity="0.35" stroke-width="0.75"/>
  <line x1="502" y1="17" x2="910" y2="17" stroke="url(#rightLine)" stroke-width="1.15"/>
  <line x1="502" y1="21" x2="840" y2="21" stroke="{HEX_BLUE}" stroke-opacity="0.35" stroke-width="0.75"/>
  <!-- Small gallery end-diamonds -->
  <polygon points="424,19 428,15 432,19 428,23" fill="none" stroke="{HEX_BLUE}" stroke-width="1.0" stroke-opacity="0.85"/>
  <polygon points="488,19 492,15 496,19 492,23" fill="none" stroke="{HEX_BLUE}" stroke-width="1.0" stroke-opacity="0.85"/>
  <!-- Central fine-art celestial ring + crescent + 4-point star -->
  <circle cx="460" cy="19" r="14.5" fill="{HEX_SHADOW}" stroke="{HEX_SILVER}" stroke-width="1.0" stroke-opacity="0.82"/>
  <circle cx="460" cy="19" r="11.2" fill="none" stroke="{HEX_BLUE}" stroke-width="0.75" stroke-opacity="0.65"/>
  <path d="M 463.2 12.2 A 7.2 7.2 0 1 0 463.2 25.8 A 5.4 5.4 0 1 1 463.2 12.2 Z" fill="{HEX_PLATINUM}" fill-opacity="0.92"/>
  <path d="M 465.2 14.2 L 466.0 17.5 L 469.2 18.3 L 466.0 19.1 L 465.2 22.4 L 464.4 19.1 L 461.2 18.3 L 464.4 17.5 Z" fill="{HEX_STARRY}"/>
</svg>"""


def build_gallery_crest_svg(size: int = 260) -> str:
    """Minimalist museum gallery emblem (celestial crescent, symmetric horizon
    arcs, fine silver & slate-blue concentric hairlines) for the README hero banner.
    """
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 260 260">
  <defs>
    <linearGradient id="silverArc" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{HEX_PLATINUM}"/>
      <stop offset="50%" stop-color="{HEX_SILVER}"/>
      <stop offset="100%" stop-color="{HEX_BLUE}"/>
    </linearGradient>
    <radialGradient id="halo" cx="50%" cy="46%" r="48%">
      <stop offset="0%" stop-color="{HEX_STARRY}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{HEX_BG}" stop-opacity="0.0"/>
    </radialGradient>
  </defs>
  <circle cx="130" cy="130" r="118" fill="url(#halo)"/>
  <circle cx="130" cy="130" r="108" fill="{HEX_SHADOW}" fill-opacity="0.86" stroke="{HEX_SILVER}" stroke-width="1.35" stroke-opacity="0.78"/>
  <circle cx="130" cy="130" r="100" fill="none" stroke="{HEX_BLUE}" stroke-width="0.95" stroke-opacity="0.72"/>
  <circle cx="130" cy="130" r="76" fill="none" stroke="{HEX_SLATE}" stroke-width="1.0" stroke-dasharray="3 5"/>
  <!-- Cardinal gallery hairline ticks -->
  <line x1="130" y1="10" x2="130" y2="28" stroke="{HEX_SILVER}" stroke-width="1.2"/>
  <line x1="130" y1="232" x2="130" y2="250" stroke="{HEX_SILVER}" stroke-width="1.2"/>
  <line x1="10" y1="130" x2="28" y2="130" stroke="{HEX_BLUE}" stroke-width="1.2"/>
  <line x1="232" y1="130" x2="250" y2="130" stroke="{HEX_BLUE}" stroke-width="1.2"/>
  <!-- Symmetrical gallery diamond frame -->
  <polygon points="130,38 222,130 130,222 38,130" fill="none" stroke="{HEX_BLUE}" stroke-width="0.85" stroke-opacity="0.52"/>
  <!-- Crescent moon & mirrored symmetry rays -->
  <path d="M 136 74 A 42 42 0 1 0 136 154 A 31 31 0 1 1 136 74 Z" fill="url(#silverArc)"/>
  <!-- Crisp four-point star -->
  <path d="M 152 88 L 155 103 L 170 106 L 155 109 L 152 124 L 149 109 L 134 106 L 149 103 Z" fill="{HEX_PLATINUM}"/>
  <!-- Starry horizon water reflection hairlines -->
  <line x1="68" y1="170" x2="192" y2="170" stroke="{HEX_SILVER}" stroke-width="1.15" stroke-opacity="0.85"/>
  <line x1="84" y1="178" x2="176" y2="178" stroke="{HEX_BLUE}" stroke-width="1.0" stroke-opacity="0.75"/>
  <line x1="102" y1="186" x2="158" y2="186" stroke="{HEX_MIST}" stroke-width="0.9" stroke-opacity="0.65"/>
  <circle cx="130" cy="198" r="2.2" fill="{HEX_STARRY}"/>
</svg>"""


# ---------------------------------------------------------------------------
# 3. Fine-Art Museum Double-Hairline Outer Frame & Side Branding
# ---------------------------------------------------------------------------

def draw_museum_outer_frame(canvas: Image.Image, fonts: FontBank, job: PlateJob, total_plates: int) -> None:
    """Draw thin brushed-silver (#c8cdd8) and muted slate-blue (#6e95c9) double
    hairline gallery frame (>= 56px from canvas edge so outer 48px stays 100%
    pure #0f1117), subtle corner brackets, top exhibition caption, vertical
    side-margin branding, and bottom colophon.
    """
    draw = ImageDraw.Draw(canvas)

    # Outer double hairline frame
    ox0, oy0, ox1, oy1 = 58, 58, WIDTH - 58, HEIGHT - 58
    ix0, iy0, ix1, iy1 = 68, 68, WIDTH - 68, HEIGHT - 68

    draw.rectangle([ox0, oy0, ox1, oy1], outline=(*BRUSHED_SILVER, 118), width=1)
    draw.rectangle([ix0, iy0, ix1, iy1], outline=(*SLATE_BLUE, 130), width=1)

    # Subtle gallery corner brackets (brushed silver outer, slate-blue inner ticks)
    arm = 44
    draw.line([(ox0, oy0 + arm), (ox0, oy0), (ox0 + arm, oy0)], fill=(*BRUSHED_SILVER, 225), width=2)
    draw.line([(ox1 - arm, oy0), (ox1, oy0), (ox1, oy0 + arm)], fill=(*BRUSHED_SILVER, 225), width=2)
    draw.line([(ox0, oy1 - arm), (ox0, oy1), (ox0 + arm, oy1)], fill=(*BRUSHED_SILVER, 225), width=2)
    draw.line([(ox1 - arm, oy1), (ox1, oy1), (ox1, oy1 - arm)], fill=(*BRUSHED_SILVER, 225), width=2)

    iarm = 22
    draw.line([(ix0, iy0 + iarm), (ix0, iy0), (ix0 + iarm, iy0)], fill=(*SLATE_BLUE, 210), width=1)
    draw.line([(ix1 - iarm, iy0), (ix1, iy0), (ix1, iy0 + iarm)], fill=(*SLATE_BLUE, 210), width=1)
    draw.line([(ix0, iy1 - iarm), (ix0, iy1), (ix0 + iarm, iy1)], fill=(*SLATE_BLUE, 210), width=1)
    draw.line([(ix1 - iarm, iy1), (ix1, iy1), (ix1, iy1 - iarm)], fill=(*SLATE_BLUE, 210), width=1)

    # Minimalist silver registration dots at inner corner joints
    for px, py in [(ix0 + 7, iy0 + 7), (ix1 - 7, iy0 + 7), (ix0 + 7, iy1 - 7), (ix1 - 7, iy1 - 7)]:
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(*STARRY_BLUE, 195))

    # Top gallery header strip (strictly inside top margin, far above artwork)
    f_hdr = fonts.get("sans_med", 17)
    f_hdr_mono = fonts.get("mono_reg", 16)
    draw_tracked_text(
        draw,
        (ix0 + 36, iy0 + 24),
        "FEARFUL SYMMETRY  //  GALLERY EDITION",
        f_hdr,
        (*BRUSHED_SILVER, 190),
        tracking=3.2,
        align="left",
    )

    right_tag = "HERO PLATE  //  00" if job.is_hero else f"PLATE {job.plate_num:02d} OF {total_plates:02d}"
    draw_tracked_text(
        draw,
        (ix1 - 36, iy0 + 24),
        right_tag,
        f_hdr_mono,
        (*STARRY_BLUE, 200),
        tracking=2.8,
        align="right",
    )

    # Vertical side-margin gallery branding (centered in left & right gallery margins)
    f_vert = fonts.get("sans_med", 14)

    def paste_vertical_branding(text: str, color: tuple[int, int, int], x_center: int, rotate_deg: int) -> None:
        tw = int(measure_tracked(f_vert, text, 4.2)) + 20
        th = 28
        strip = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        sdraw = ImageDraw.Draw(strip)
        draw_tracked_text(sdraw, (10, 5), text, f_vert, (*color, 165), tracking=4.2, align="left")
        rot = strip.rotate(rotate_deg, expand=True)
        y_top = 795 - rot.height // 2
        canvas.alpha_composite(rot, (x_center - rot.width // 2, y_top))

        # Delicate thin silver/slate hairline leads above and below the side label
        draw.line([(x_center, y_top - 110), (x_center, y_top - 18)], fill=(*SLATE_BLUE, 95), width=1)
        draw.line([(x_center, y_top + rot.height + 18), (x_center, y_top + rot.height + 110)], fill=(*SLATE_BLUE, 95), width=1)

    left_side_label = "FEARFUL SYMMETRY  •  HERO EXHIBITION" if job.is_hero else f"FEARFUL SYMMETRY  •  PLATE {job.plate_num:02d}"
    right_side_label = "OBSIDIAN MIDNIGHT  •  COOL SILVER  •  SLATE-BLUE"
    paste_vertical_branding(left_side_label, BRUSHED_SILVER, 168, 90)
    paste_vertical_branding(right_side_label, SLATE_BLUE, WIDTH - 168, -90)

    # Bottom corner subtle gallery metadata + palette swatches + colophon
    f_foot = fonts.get("mono_reg", 15)
    sw_y = iy1 - 36
    sw_x = ix0 + 36
    for i, col in enumerate([COOL_SLATE, SLATE_BLUE, COOL_MIST, BRUSHED_SILVER, MOONLIT_PLATINUM]):
        sx = sw_x + i * 16
        draw.rectangle([sx, sw_y + 2, sx + 9, sw_y + 11], fill=(*col, 225), outline=(*COOL_SLATE, 180), width=1)

    draw_tracked_text(
        draw,
        (sw_x + 96, sw_y),
        "#0F1117  •  #6E95C9  •  #C8CDD8",
        f_foot,
        (*MUTED_SLATE, 215),
        tracking=2.0,
        align="left",
    )

    draw_tracked_text(
        draw,
        (ix1 - 36, sw_y),
        BUILT_BY_TEXT,
        f_foot,
        (*MUTED_SLATE, 220),
        tracking=2.4,
        align="right",
    )


# ---------------------------------------------------------------------------
# 4. Artwork Preparation & Fine-Art Archival Matting
# ---------------------------------------------------------------------------

def prepare_artwork(src_path: Path, max_w: int, max_h: int) -> tuple[Image.Image, float, float]:
    """Scale artwork strictly preserving native aspect ratio (zero cropping/stretching)."""
    with Image.open(src_path) as raw:
        rgb = raw.convert("RGB")
        src_w, src_h = rgb.size

    native_ar = src_w / src_h
    scale = min(max_w / src_w, max_h / src_h)
    new_w = max(1, int(round(src_w * scale)))
    new_h = max(1, int(round(src_h * scale)))
    resized = rgb.resize((new_w, new_h), Image.Resampling.LANCZOS)
    return resized, native_ar, new_w / new_h


def paste_museum_framed_artwork(canvas: Image.Image, art: Image.Image, cx: int, cy: int) -> tuple[int, int, int, int]:
    """Mount artwork inside an archival Gallery Shadow (#0b0d12) mat with thin
    brushed-silver (#c8cdd8) & slate-blue (#6e95c9) double hairline borders and
    delicate gallery corner brackets strictly outside the artwork aperture.
    """
    aw, ah = art.size
    ax = int(round(cx - aw / 2))
    ay = int(round(cy - ah / 2))

    mat = 22
    fx0, fy0 = ax - mat, ay - mat
    fx1, fy1 = ax + aw + mat, ay + ah + mat

    # Soft museum gallery wall shadow
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(shadow)
    sdraw.rectangle([fx0 + 4, fy0 + 10, fx1 + 4, fy1 + 18], fill=(4, 5, 9, 175))
    sdraw.rectangle([fx0 - 2, fy0 - 2, fx1 + 2, fy1 + 2], outline=(*SLATE_BLUE, 34), width=6)
    shadow = shadow.filter(ImageFilter.GaussianBlur(radius=22))
    canvas.alpha_composite(shadow)

    draw = ImageDraw.Draw(canvas)
    # Archival Gallery Shadow mat
    draw.rectangle([fx0, fy0, fx1, fy1], fill=(*GALLERY_SHADOW, 255))
    # Subtle 2px inner recessed bevel around artwork
    draw.rectangle([ax - 2, ay - 2, ax + aw + 1, ay + ah + 1], outline=(*COOL_SLATE, 230), width=1)
    # Paste completely unobstructed artwork
    canvas.paste(art.convert("RGBA"), (ax, ay))

    # Double hairline museum frame on mat edge (brushed silver outer, slate-blue inner)
    draw.rectangle([fx0, fy0, fx1, fy1], outline=(*BRUSHED_SILVER, 185), width=1)
    draw.rectangle([fx0 + 7, fy0 + 7, fx1 - 7, fy1 - 7], outline=(*SLATE_BLUE, 150), width=1)

    # Subtle museum corner brackets outside the mat
    gap = 12
    bl = 32
    bx0, by0, bx1, by1 = fx0 - gap, fy0 - gap, fx1 + gap, fy1 + gap
    draw.line([(bx0, by0 + bl), (bx0, by0), (bx0 + bl, by0)], fill=(*BRUSHED_SILVER, 210), width=1)
    draw.line([(bx1 - bl, by0), (bx1, by0), (bx1, by0 + bl)], fill=(*BRUSHED_SILVER, 210), width=1)
    draw.line([(bx0, by1 - bl), (bx0, by1), (bx0 + bl, by1)], fill=(*SLATE_BLUE, 210), width=1)
    draw.line([(bx1 - bl, by1), (bx1, by1), (bx1, by1 - bl)], fill=(*SLATE_BLUE, 210), width=1)

    return (fx0, fy0, fx1, fy1)


# ---------------------------------------------------------------------------
# 5. Plate Renderer (Hero & Numbered Gallery Plates)
# ---------------------------------------------------------------------------

def render_plate(
    job: PlateJob,
    total_plates: int,
    fonts: FontBank,
    divider_img: Image.Image,
) -> tuple[Image.Image, float, float]:
    canvas = make_gallery_canvas(seed=46000 + job.plate_num)
    draw_museum_outer_frame(canvas, fonts, job, total_plates)
    draw = ImageDraw.Draw(canvas)

    # Exact 16:9 aperture (2144 x 1206) centered cleanly inside gallery margins
    max_w, max_h = 2144, 1206
    art, native_ar, rendered_ar = prepare_artwork(job.src_path, max_w, max_h)
    _, _, _, mat_bottom = paste_museum_framed_artwork(canvas, art, WIDTH // 2, 792)

    # Gallery divider centered in the bottom exhibition plaque margin
    div_y = mat_bottom + 42
    canvas.alpha_composite(divider_img, (WIDTH // 2 - divider_img.width // 2, div_y))

    title_baseline = div_y + divider_img.height + 70

    if job.is_hero:
        # Hero piece: titled "Fearful Symmetry" in luminous Moonlit Platinum Garamond serif
        f_hero = fonts.get("serif_reg", 68)
        draw_tracked_text(
            draw,
            (WIDTH // 2, title_baseline),
            job.piece_title,
            f_hero,
            (*MOONLIT_PLATINUM, 255),
            tracking=5.0,
            align="center",
            anchor_y="baseline",
        )
        f_sub = fonts.get("sans_med", 17)
        draw_tracked_text(
            draw,
            (WIDTH // 2, title_baseline + 40),
            "DANIEL AMOS  •  FEARFUL SYMMETRY  •  FINE-ART GALLERY COLLECTION",
            f_sub,
            (*SLATE_BLUE, 220),
            tracking=4.0,
            align="center",
            anchor_y="baseline",
        )
    else:
        # Numbered plates 1..10: "PLATE 01 // <Exact Title>" on one refined museum plaque baseline
        prefix = f"PLATE {job.plate_num:02d}  //  "
        f_prefix = fonts.get("sans_med", 26)
        f_title = fonts.get("serif_reg", 56)

        prefix_w = measure_tracked(f_prefix, prefix, 3.6)
        title_w = measure_tracked(f_title, job.piece_title, 2.2)
        total_w = prefix_w + title_w
        start_x = (WIDTH - total_w) / 2.0

        # Draw prefix vertically centered against the serif title cap-height
        draw_tracked_text(
            draw,
            (start_x, title_baseline - 6),
            prefix,
            f_prefix,
            (*STARRY_BLUE, 240),
            tracking=3.6,
            align="left",
            anchor_y="baseline",
        )
        draw_tracked_text(
            draw,
            (start_x + prefix_w, title_baseline),
            job.piece_title,
            f_title,
            (*MOONLIT_PLATINUM, 255),
            tracking=2.2,
            align="left",
            anchor_y="baseline",
        )

        f_sub = fonts.get("sans_med", 16)
        draw_tracked_text(
            draw,
            (WIDTH // 2, title_baseline + 38),
            "FEARFUL SYMMETRY  •  ORIGINAL POST-IMPRESSIONISTIC SERIES",
            f_sub,
            (*BRUSHED_SILVER, 165),
            tracking=3.8,
            align="center",
            anchor_y="baseline",
        )

    return canvas.convert("RGB"), native_ar, rendered_ar


# ---------------------------------------------------------------------------
# 6. README Hero Banner (2688x1512 WebP)
# ---------------------------------------------------------------------------

def render_hero_banner(
    hero_job: PlateJob,
    left_job: PlateJob,
    right_job: PlateJob,
    total_count: int,
    fonts: FontBank,
    out_path: Path,
) -> None:
    bw, bh = 2688, 1512
    canvas = make_gallery_canvas(seed=46999, width=bw, height=bh)
    draw = ImageDraw.Draw(canvas)

    ox0, oy0, ox1, oy1 = 36, 36, bw - 36, bh - 36
    ix0, iy0, ix1, iy1 = 46, 46, bw - 46, bh - 46
    draw.rectangle([ox0, oy0, ox1, oy1], outline=(*BRUSHED_SILVER, 130), width=1)
    draw.rectangle([ix0, iy0, ix1, iy1], outline=(*SLATE_BLUE, 135), width=1)

    arm = 44
    draw.line([(ox0, oy0 + arm), (ox0, oy0), (ox0 + arm, oy0)], fill=(*BRUSHED_SILVER, 230), width=2)
    draw.line([(ox1 - arm, oy0), (ox1, oy0), (ox1, oy0 + arm)], fill=(*BRUSHED_SILVER, 230), width=2)
    draw.line([(ox0, oy1 - arm), (ox0, oy1), (ox0 + arm, oy1)], fill=(*BRUSHED_SILVER, 230), width=2)
    draw.line([(ox1 - arm, oy1), (ox1, oy1), (ox1, oy1 - arm)], fill=(*BRUSHED_SILVER, 230), width=2)

    f_hdr = fonts.get("sans_med", 18)
    f_mono = fonts.get("mono_reg", 16)
    draw_tracked_text(draw, (ix0 + 34, iy0 + 22), "FEARFUL SYMMETRY  //  OMARCHY 4.6+ GALLERY THEME", f_hdr, (*BRUSHED_SILVER, 195), tracking=3.0, align="left")
    draw_tracked_text(draw, (ix1 - 34, iy0 + 22), f"{total_count} EXHIBITION PLATES  •  2880×1800", f_mono, (*STARRY_BLUE, 210), tracking=2.4, align="right")
    draw_tracked_text(draw, (ix0 + 34, iy1 - 40), "OBSIDIAN MIDNIGHT #0F1117  •  BRUSHED SILVER #C8CDD8  •  SLATE-BLUE #6E95C9", f_mono, (*MUTED_SLATE, 215), tracking=2.0, align="left")
    draw_tracked_text(draw, (ix1 - 34, iy1 - 40), BUILT_BY_TEXT, f_mono, (*MUTED_SLATE, 225), tracking=2.4, align="right")

    # Left & Right triptych side panels (cropped cleanly for editorial banner composition)
    def fit_panel(p: Path, pw: int, ph: int) -> Image.Image:
        with Image.open(p) as raw:
            im = raw.convert("RGB")
            iw, ih = im.size
            scale = max(pw / iw, ph / ih)
            nw, nh = int(round(iw * scale)), int(round(ih * scale))
            im = im.resize((nw, nh), Image.Resampling.LANCZOS)
            lx = (nw - pw) // 2
            ly = (nh - ph) // 2
            return im.crop((lx, ly, lx + pw, ly + ph))

    pw, ph = 640, 920
    py = (bh - ph) // 2 + 12
    f_cap = fonts.get("sans_med", 16)
    for px, job, cap_col in [
        (132, left_job, STARRY_BLUE),
        (bw - 132 - pw, right_job, BRIGHT_MIST),
    ]:
        panel = fit_panel(job.src_path, pw, ph)
        draw_tracked_text(draw, (px + pw // 2, py - 38), job.full_label.upper(), f_cap, (*cap_col, 225), tracking=2.4, align="center")
        draw.rectangle([px - 16, py - 16, px + pw + 16, py + ph + 16], fill=(*GALLERY_SHADOW, 255), outline=(*BRUSHED_SILVER, 165), width=1)
        draw.rectangle([px - 10, py - 10, px + pw + 10, py + ph + 10], outline=(*SLATE_BLUE, 140), width=1)
        canvas.paste(panel.convert("RGBA"), (px, py))

    # Center column: Hero Fearful Symmetry inset + Gallery Crest + Display Title
    ccx = bw // 2
    crest = render_svg_image(build_gallery_crest_svg(230), 230, 230)
    canvas.alpha_composite(crest, (ccx - 115, 162))

    # Framed hero artwork thumbnail centerpiece
    hw, hh = 760, 428
    hero_art, _, _ = prepare_artwork(hero_job.src_path, hw, hh)
    hx = ccx - hero_art.width // 2
    hy = 434
    draw.rectangle([hx - 14, hy - 14, hx + hero_art.width + 14, hy + hero_art.height + 14], fill=(*GALLERY_SHADOW, 255), outline=(*BRUSHED_SILVER, 195), width=1)
    draw.rectangle([hx - 8, hy - 8, hx + hero_art.width + 8, hy + hero_art.height + 8], outline=(*SLATE_BLUE, 155), width=1)
    canvas.paste(hero_art.convert("RGBA"), (hx, hy))

    # Title block beneath hero centerpiece
    div_sm = render_svg_image(build_gallery_divider_svg(720, 34), 720, 34)
    canvas.alpha_composite(div_sm, (ccx - 360, 916))

    draw_tracked_text(draw, (ccx, 1026), "Fearful Symmetry", fonts.get("serif_reg", 84), (*MOONLIT_PLATINUM, 255), tracking=5.0, align="center", anchor_y="baseline")
    draw_tracked_text(draw, (ccx, 1084), "COOL SILVER & SLATE-BLUE GALLERY EDITION", fonts.get("sans_med", 22), (*STARRY_BLUE, 235), tracking=5.2, align="center", anchor_y="baseline")
    draw_tracked_text(draw, (ccx, 1134), "OMARCHY 4.6+ NATIVE ENGINE  •  SILVER-GALLERY CURSORS  •  QML LOCKSCREENS", fonts.get("mono_reg", 16), (*BRUSHED_SILVER, 200), tracking=2.0, align="center", anchor_y="baseline")

    # Palette swatch bar
    sw_colors = [
        ("#0F1117", OBSIDIAN_MIDNIGHT),
        ("#1F2633", SELECTION_SLATE),
        ("#6E95C9", SLATE_BLUE),
        ("#89B4E8", STARRY_BLUE),
        ("#7AA8B8", COOL_MIST),
        ("#988BB8", DUSK_VIOLET),
        ("#C8CDD8", BRUSHED_SILVER),
        ("#E2E7F0", MOONLIT_PLATINUM),
    ]
    bar_w = 560
    seg_w = bar_w // len(sw_colors)
    bx0 = ccx - bar_w // 2
    by0 = 1184
    for i, (_, col) in enumerate(sw_colors):
        draw.rectangle([bx0 + i * seg_w, by0, bx0 + (i + 1) * seg_w - 4, by0 + 16], fill=(*col, 255), outline=(*COOL_SLATE, 210), width=1)

    draw_tracked_text(
        draw,
        (ccx, 1252),
        "HERO ARTWORK CREDITED TO DANIEL AMOS (FEARFUL SYMMETRY)  •  PLATES 01–10 ORIGINAL POST-IMPRESSIONISM",
        fonts.get("mono_reg", 14),
        (*MUTED_SLATE, 215),
        tracking=1.6,
        align="center",
        anchor_y="baseline",
    )

    save_clean_webp(canvas.convert("RGB"), out_path, quality=85)


def save_clean_webp(img: Image.Image, out_path: Path, quality: int = WEBP_QUALITY) -> None:
    """Save crisp WebP with stripped EXIF/ICC metadata."""
    img.save(out_path, format="WEBP", quality=quality, method=6)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate museum-framed Fearful Symmetry wallpapers.")
    parser.add_argument("--source-dir", type=Path, required=True, help="Directory of source Fearful Symmetry images")
    parser.add_argument("--output-dir", type=Path, required=True, help="Output directory for 2880x1800 WebP wallpapers")
    parser.add_argument("--assets-dir", type=Path, default=None, help="Optional assets directory for README previews & hero banner")
    parser.add_argument("--workers", type=int, default=6, help="Parallel worker count")
    args = parser.parse_args()

    jobs = parse_source_files(args.source_dir)
    if not jobs:
        raise SystemExit(f"No source images found in {args.source_dir}")

    numbered_count = sum(1 for j in jobs if not j.is_hero)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    if args.assets_dir:
        args.assets_dir.mkdir(parents=True, exist_ok=True)

    fonts = FontBank()
    divider_img = render_svg_image(build_gallery_divider_svg(920, 38), 920, 38)

    # Preview thumbnails for README grid (all 11 plates: Hero + Plates 01–10)
    preview_nums = set(range(0, 11))

    def process_one(job: PlateJob) -> str:
        out_path = args.output_dir / job.out_filename
        img, native_ar, rendered_ar = render_plate(job, numbered_count, fonts, divider_img)
        save_clean_webp(img, out_path, WEBP_QUALITY)

        if args.assets_dir and job.plate_num in preview_nums:
            thumb = img.resize((1200, 750), Image.Resampling.LANCZOS)
            save_clean_webp(thumb, args.assets_dir / f"preview-{job.out_filename}", 80)

        ar_delta = abs(native_ar - rendered_ar)
        return f"OK {job.out_filename:34s} title='{job.full_label}' ({out_path.stat().st_size // 1024} KB, ar_delta={ar_delta:.5f})"

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(process_one, jobs))

    for line in results:
        print(line)

    if args.assets_dir:
        by_num = {j.plate_num: j for j in jobs}
        hero_job = by_num.get(0, jobs[0])
        left_job = by_num.get(3, jobs[min(1, len(jobs) - 1)])
        right_job = by_num.get(7, jobs[min(2, len(jobs) - 1)])
        hero_out = args.assets_dir / "hero.webp"
        render_hero_banner(hero_job, left_job, right_job, len(jobs), fonts, hero_out)
        print(f"OK hero.webp ({hero_out.stat().st_size // 1024} KB)")

    print(f"Generated {len(jobs)} framed wallpapers in {args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
