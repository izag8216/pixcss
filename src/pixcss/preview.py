"""Terminal Unicode preview of pixel art."""

from __future__ import annotations

from pathlib import Path

from PIL import Image

BLOCK_CHARS = " \u2591\u2592\u2593\u2588"


def render_terminal(
    image_path: str | Path,
    width: int = 0,
    height: int = 0,
    threshold: int = 128,
) -> str:
    """Render pixel art as Unicode block characters for terminal preview."""
    img = Image.open(image_path).convert("RGBA")

    if width > 0 or height > 0:
        w = width or int(img.width * (height / img.height))
        h = height or int(img.height * (width / img.width))
        img = img.resize((w, h), Image.Resampling.NEAREST)

    lines: list[str] = []
    for y in range(img.height):
        row: list[str] = []
        for x in range(img.width):
            r, g, b, a = img.getpixel((x, y))
            if a < threshold:
                row.append(BLOCK_CHARS[0])
                continue
            brightness = (r * 299 + g * 587 + b * 114) / 1000
            idx = min(int(brightness / 256 * 4) + 1, 4)
            row.append(BLOCK_CHARS[idx])
        lines.append("".join(row))

    return "\n".join(lines)
