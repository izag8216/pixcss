"""Tests for the core converter module."""

from __future__ import annotations

import tempfile
from pathlib import Path

import pytest
from PIL import Image

from pixcss.converter import (
    Pixel,
    apply_scale,
    convert,
    extract_pixels,
    generate_box_shadow,
    generate_html,
    reduce_palette,
)


def _make_image(pixels: list[tuple[int, int, int, int, int]], w: int = 4, h: int = 4) -> Path:
    """Create a temp image with specific RGBA pixels. pixels: [(x, y, r, g, b, a), ...]"""
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for x, y, r, g, b, a in pixels:
        img.putpixel((x, y), (r, g, b, a))
    tmp = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
    img.save(tmp.name)
    tmp.close()
    return Path(tmp.name)


class TestExtractPixels:
    def test_fully_transparent_image(self, tmp_path):
        img = Image.new("RGBA", (4, 4), (0, 0, 0, 0))
        path = tmp_path / "empty.png"
        img.save(path)
        assert extract_pixels(path) == []

    def test_single_pixel(self, tmp_path):
        img = Image.new("RGBA", (4, 4), (0, 0, 0, 0))
        img.putpixel((1, 2), (255, 0, 0, 255))
        path = tmp_path / "one.png"
        img.save(path)
        pixels = extract_pixels(path)
        assert len(pixels) == 1
        assert pixels[0] == Pixel(x=1, y=2, r=255, g=0, b=0, a=255)

    def test_threshold_filters_low_alpha(self, tmp_path):
        img = Image.new("RGBA", (4, 4), (0, 0, 0, 0))
        img.putpixel((0, 0), (255, 0, 0, 200))
        img.putpixel((1, 0), (0, 255, 0, 50))
        path = tmp_path / "alpha.png"
        img.save(path)
        pixels = extract_pixels(path, threshold=128)
        assert len(pixels) == 1
        assert pixels[0].r == 255

    def test_all_opaque(self, tmp_path):
        img = Image.new("RGBA", (3, 2), (128, 64, 32, 255))
        path = tmp_path / "full.png"
        img.save(path)
        pixels = extract_pixels(path)
        assert len(pixels) == 6

    def test_bmp_format(self, tmp_path):
        img = Image.new("RGB", (2, 2), (100, 150, 200))
        path = tmp_path / "test.bmp"
        img.save(path)
        pixels = extract_pixels(path)
        assert len(pixels) == 4


class TestReducePalette:
    def test_within_limit_no_change(self):
        pixels = [Pixel(0, 0, 255, 0, 0, 255), Pixel(1, 0, 0, 255, 0, 255)]
        result = reduce_palette(pixels, 5)
        assert len(result) == 2
        assert result[0].r == 255
        assert result[1].g == 255

    def test_reduces_many_colors(self):
        pixels = [Pixel(x=i, y=0, r=i * 10, g=0, b=0, a=255) for i in range(20)]
        result = reduce_palette(pixels, 4)
        assert len(result) == 20
        unique = {(p.r, p.g, p.b, p.a) for p in result}
        assert len(unique) <= 4

    def test_zero_max_colors_no_change(self):
        pixels = [Pixel(0, 0, 255, 0, 0, 255)]
        result = reduce_palette(pixels, 0)
        assert result == pixels

    def test_empty_list(self):
        assert reduce_palette([], 5) == []


class TestApplyScale:
    def test_scale_one(self):
        pixels = [Pixel(2, 3, 255, 0, 0, 255)]
        result = apply_scale(pixels, 1)
        assert result[0].x == 2
        assert result[0].y == 3

    def test_scale_two(self):
        pixels = [Pixel(2, 3, 255, 0, 0, 255)]
        result = apply_scale(pixels, 2)
        assert result[0].x == 4
        assert result[0].y == 6

    def test_scale_zero_returns_unchanged(self):
        pixels = [Pixel(5, 5, 0, 0, 0, 255)]
        result = apply_scale(pixels, 0)
        assert result[0].x == 5

    def test_empty_list(self):
        assert apply_scale([], 3) == []


class TestGenerateBoxShadow:
    def test_single_pixel(self):
        pixels = [Pixel(0, 0, 255, 0, 0, 255)]
        css = generate_box_shadow(pixels)
        assert "0px 0px 0px 0px rgb(255, 0, 0)" in css

    def test_custom_unit(self):
        pixels = [Pixel(1, 2, 0, 0, 0, 255)]
        css = generate_box_shadow(pixels, unit="em")
        assert "1em 2em" in css

    def test_alpha_handling(self):
        pixels = [Pixel(0, 0, 255, 0, 0, 128)]
        css = generate_box_shadow(pixels)
        assert "rgba(255, 0, 0, 0.5)" in css

    def test_empty_pixels(self):
        assert generate_box_shadow([]) == ""


class TestGenerateHtml:
    def test_wraps_css(self):
        html = generate_html("1px 2px 0px 0px red", 8, 8, 1)
        assert "<div style=" in html
        assert "width: 8px" in html
        assert "box-shadow:" in html

    def test_scaled_dimensions(self):
        html = generate_html("2px 4px 0px 0px red", 4, 3, 2)
        assert "width: 8px" in html
        assert "height: 6px" in html

    def test_custom_background(self):
        html = generate_html("1px 1px 0px 0px red", 4, 4, 1, "#222")
        assert "background: #222" in html


class TestConvert:
    def test_full_pipeline(self, tmp_path):
        img = Image.new("RGBA", (3, 2), (0, 0, 0, 0))
        img.putpixel((0, 0), (255, 0, 0, 255))
        img.putpixel((1, 0), (0, 255, 0, 255))
        img.putpixel((2, 1), (0, 0, 255, 255))
        path = tmp_path / "sprite.png"
        img.save(path)

        result = convert(path)
        assert result.pixel_count == 3
        assert result.color_count == 3
        assert result.width == 3
        assert result.height == 2
        assert "box-shadow" in result.html_snippet

    def test_with_scale(self, tmp_path):
        img = Image.new("RGBA", (2, 2), (128, 128, 128, 255))
        path = tmp_path / "gray.png"
        img.save(path)

        result = convert(path, scale=2)
        assert result.pixel_count == 4
        assert "2px" in result.box_shadow_css or "4px" in result.box_shadow_css

    def test_palette_reduction(self, tmp_path):
        img = Image.new("RGBA", (4, 1), (0, 0, 0, 0))
        for i in range(4):
            img.putpixel((i, 0), (i * 60, 0, 0, 255))
        path = tmp_path / "grad.png"
        img.save(path)

        result = convert(path, max_colors=2)
        assert result.color_count <= 2

    def test_empty_image(self, tmp_path):
        img = Image.new("RGBA", (4, 4), (0, 0, 0, 0))
        path = tmp_path / "empty.png"
        img.save(path)

        result = convert(path)
        assert result.pixel_count == 0
        assert result.box_shadow_css == ""

    def test_gif_format(self, tmp_path):
        img = Image.new("RGBA", (2, 2), (200, 100, 50, 255))
        path = tmp_path / "anim.gif"
        img.save(path, save_all=True)
        result = convert(path)
        assert result.pixel_count == 4
