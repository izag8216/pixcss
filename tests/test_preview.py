"""Tests for the terminal preview module."""

from __future__ import annotations

from pathlib import Path

import pytest
from PIL import Image

from pixcss.preview import BLOCK_CHARS, render_terminal


class TestRenderTerminal:
    def test_all_opaque_white(self, tmp_path):
        img = Image.new("RGBA", (3, 2), (255, 255, 255, 255))
        path = tmp_path / "white.png"
        img.save(path)
        result = render_terminal(path)
        lines = result.split("\n")
        assert len(lines) == 2
        assert all(c == BLOCK_CHARS[4] for c in lines[0])
        assert all(c == BLOCK_CHARS[4] for c in lines[1])

    def test_all_transparent(self, tmp_path):
        img = Image.new("RGBA", (3, 2), (0, 0, 0, 0))
        path = tmp_path / "clear.png"
        img.save(path)
        result = render_terminal(path)
        lines = result.split("\n")
        assert len(lines) == 2
        assert all(c == BLOCK_CHARS[0] for line in lines for c in line)

    def test_resize_width(self, tmp_path):
        img = Image.new("RGBA", (10, 10), (128, 128, 128, 255))
        path = tmp_path / "big.png"
        img.save(path)
        result = render_terminal(path, width=5)
        lines = result.split("\n")
        assert len(lines[0]) == 5
        assert len(lines) == 5

    def test_resize_height(self, tmp_path):
        img = Image.new("RGBA", (10, 10), (128, 128, 128, 255))
        path = tmp_path / "big.png"
        img.save(path)
        result = render_terminal(path, height=5)
        lines = result.split("\n")
        assert len(lines) == 5

    def test_mixed_pixels(self, tmp_path):
        img = Image.new("RGBA", (3, 1), (0, 0, 0, 0))
        img.putpixel((0, 0), (255, 255, 255, 255))
        img.putpixel((1, 0), (0, 0, 0, 0))
        img.putpixel((2, 0), (50, 50, 50, 255))
        path = tmp_path / "mix.png"
        img.save(path)
        result = render_terminal(path)
        line = result.strip()
        assert line[0] == BLOCK_CHARS[4]
        assert line[1] == BLOCK_CHARS[0]
        assert line[2] in BLOCK_CHARS[1:4]
