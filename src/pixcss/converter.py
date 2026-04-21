"""Core pixel-to-box-shadow conversion engine."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from PIL import Image


@dataclass(frozen=True)
class Pixel:
    """Single pixel with position and color."""

    x: int
    y: int
    r: int
    g: int
    b: int
    a: int


@dataclass(frozen=True)
class ConversionResult:
    """Output of a pixel-art-to-CSS conversion."""

    box_shadow_css: str
    html_snippet: str
    width: int
    height: int
    pixel_count: int
    color_count: int


def extract_pixels(image_path: str | Path, threshold: int = 128) -> list[Pixel]:
    """Load image and extract non-transparent pixels."""
    img = Image.open(image_path).convert("RGBA")
    pixels: list[Pixel] = []
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = img.getpixel((x, y))
            if a >= threshold:
                pixels.append(Pixel(x=x, y=y, r=r, g=g, b=b, a=a))
    return pixels


def reduce_palette(pixels: list[Pixel], max_colors: int) -> list[Pixel]:
    """Reduce unique colors to max_colors using median quantization."""
    if max_colors <= 0 or not pixels:
        return pixels

    unique_colors = {(p.r, p.g, p.b, p.a) for p in pixels}
    if len(unique_colors) <= max_colors:
        return pixels

    sorted_colors = sorted(unique_colors)
    step = len(sorted_colors) / max_colors
    centroids = [sorted_colors[int(i * step)] for i in range(max_colors)]

    color_map: dict[tuple[int, int, int, int], tuple[int, int, int, int]] = {}
    for color in unique_colors:
        nearest = min(
            centroids,
            key=lambda c: sum(abs(a - b) for a, b in zip(color, c)),
        )
        color_map[color] = nearest

    return [
        Pixel(
            x=p.x,
            y=p.y,
            r=color_map[(p.r, p.g, p.b, p.a)][0],
            g=color_map[(p.r, p.g, p.b, p.a)][1],
            b=color_map[(p.r, p.g, p.b, p.a)][2],
            a=color_map[(p.r, p.g, p.b, p.a)][3],
        )
        for p in pixels
    ]


def apply_scale(pixels: list[Pixel], scale: int) -> list[Pixel]:
    """Scale pixel positions by a factor."""
    if scale < 2:
        return pixels
    return [
        Pixel(x=p.x * scale, y=p.y * scale, r=p.r, g=p.g, b=p.b, a=p.a)
        for p in pixels
    ]


def _rgba_str(r: int, g: int, b: int, a: int) -> str:
    """Format RGBA as CSS color string."""
    if a >= 255:
        return f"rgb({r}, {g}, {b})"
    alpha = round(a / 255, 2)
    return f"rgba({r}, {g}, {b}, {alpha})"


def generate_box_shadow(pixels: list[Pixel], unit: str = "px") -> str:
    """Generate CSS box-shadow declaration from pixel list."""
    if not pixels:
        return ""
    suffix = unit
    shadows = [
        f"{p.x}{suffix} {p.y}{suffix} 0{suffix} 0{suffix} {_rgba_str(p.r, p.g, p.b, p.a)}"
        for p in pixels
    ]
    return ",\n    ".join(shadows)


def generate_html(
    box_shadow: str,
    width: int,
    height: int,
    scale: int = 1,
    background: str = "transparent",
) -> str:
    """Wrap box-shadow CSS into a complete HTML snippet."""
    w = width * scale
    h = height * scale
    return f"""<div style="
  width: {w}px;
  height: {h}px;
  box-shadow:
    {box_shadow};
  background: {background};
"></div>"""


def convert(
    image_path: str | Path,
    scale: int = 1,
    max_colors: int = 0,
    unit: str = "px",
    background: str = "transparent",
    threshold: int = 128,
) -> ConversionResult:
    """Full pipeline: image -> CSS box-shadow conversion result."""
    raw_pixels = extract_pixels(image_path, threshold=threshold)

    if not raw_pixels:
        return ConversionResult(
            box_shadow_css="",
            html_snippet="",
            width=0,
            height=0,
            pixel_count=0,
            color_count=0,
        )

    reduced = reduce_palette(raw_pixels, max_colors) if max_colors > 0 else raw_pixels
    scaled = apply_scale(reduced, scale)

    max_x = max(p.x for p in scaled)
    max_y = max(p.y for p in scaled)
    orig_w = max(p.x // max(scale, 1) for p in scaled) + 1 if scaled else 0
    orig_h = max(p.y // max(scale, 1) for p in scaled) + 1 if scaled else 0

    box_shadow = generate_box_shadow(scaled, unit=unit)
    html = generate_html(box_shadow, orig_w, orig_h, scale, background)
    unique_colors = {(p.r, p.g, p.b, p.a) for p in reduced}

    return ConversionResult(
        box_shadow_css=box_shadow,
        html_snippet=html,
        width=orig_w,
        height=orig_h,
        pixel_count=len(scaled),
        color_count=len(unique_colors),
    )
