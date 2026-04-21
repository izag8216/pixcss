"""Tests for the CLI interface."""

from __future__ import annotations

from pathlib import Path

import pytest
from PIL import Image

from pixcss.cli import main


def _make_sprite(tmp_path: Path, w: int = 4, h: int = 4) -> Path:
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    img.putpixel((0, 0), (255, 0, 0, 255))
    img.putpixel((1, 1), (0, 255, 0, 255))
    p = tmp_path / "sprite.png"
    img.save(p)
    return p


class TestConvertCommand:
    def test_default_css_output(self, tmp_path, capsys):
        sprite = _make_sprite(tmp_path)
        assert main(["convert", str(sprite)]) == 0
        out = capsys.readouterr().out
        assert "box-shadow:" in out
        assert "rgb(255, 0, 0)" in out

    def test_html_output(self, tmp_path, capsys):
        sprite = _make_sprite(tmp_path)
        assert main(["convert", str(sprite), "--output", "html"]) == 0
        out = capsys.readouterr().out
        assert "<div style=" in out

    def test_scale_option(self, tmp_path, capsys):
        sprite = _make_sprite(tmp_path)
        assert main(["convert", str(sprite), "--scale", "2"]) == 0
        out = capsys.readouterr().out
        assert "0px" in out or "2px" in out

    def test_file_not_found(self, capsys):
        assert main(["convert", "/nonexistent.png"]) == 1
        assert "file not found" in capsys.readouterr().err

    def test_output_to_file(self, tmp_path, capsys):
        sprite = _make_sprite(tmp_path)
        outfile = tmp_path / "out.css"
        assert main(["convert", str(sprite), "--output-file", str(outfile)]) == 0
        assert outfile.exists()
        content = outfile.read_text()
        assert "box-shadow:" in content

    def test_max_colors(self, tmp_path, capsys):
        img = Image.new("RGBA", (4, 1), (0, 0, 0, 0))
        for i in range(4):
            img.putpixel((i, 0), (i * 50, 0, 0, 255))
        p = tmp_path / "grad.png"
        img.save(p)
        assert main(["convert", str(p), "--max-colors", "2"]) == 0

    def test_no_copy_flag(self, tmp_path, capsys):
        sprite = _make_sprite(tmp_path)
        assert main(["convert", str(sprite), "--no-copy"]) == 0
        assert "Copied to clipboard" not in capsys.readouterr().out

    def test_empty_image(self, tmp_path, capsys):
        img = Image.new("RGBA", (4, 4), (0, 0, 0, 0))
        p = tmp_path / "empty.png"
        img.save(p)
        assert main(["convert", str(p)]) == 1


class TestPreviewCommand:
    def test_preview_renders(self, tmp_path, capsys):
        sprite = _make_sprite(tmp_path)
        assert main(["preview", str(sprite)]) == 0
        out = capsys.readouterr().out
        assert len(out.strip()) > 0

    def test_preview_file_not_found(self, capsys):
        assert main(["preview", "/nonexistent.png"]) == 1


class TestHelpAndVersion:
    def test_no_command_shows_help(self, capsys):
        assert main([]) == 0

    def test_version(self, capsys):
        with pytest.raises(SystemExit) as exc_info:
            main(["--version"])
        assert exc_info.value.code == 0
