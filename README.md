<p align="center">
  <img src="assets/banner.svg" alt="pixcss" width="820">
</p>

<p align="center">
  <strong>Pixel Art to CSS Box-Shadow Converter</strong><br>
  Turn any pixel art image into a single-div CSS snippet
</p>

<p align="center">
  <a href="README.ja.md">日本語</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="MIT License">
  <img src="https://img.shields.io/badge/Tests-22%20passing-brightgreen?style=for-the-badge" alt="Tests">
</p>

---

## What is pixcss?

**pixcss** converts pixel art images (PNG, GIF, BMP) into pure CSS `box-shadow` declarations. Each pixel becomes a box-shadow value, producing a single `<div>` element that renders your pixel art without any images.

```css
/* A 3x2 pixel art heart becomes: */
box-shadow:
    0px 0px 0px 0px rgb(255, 0, 0),
    1px 0px 0px 0px rgb(255, 0, 0),
    2px 0px 0px 0px rgb(255, 0, 0),
    0px 1px 0px 0px rgb(255, 0, 0),
    1px 1px 0px 0px rgb(255, 0, 0),
    2px 1px 0px 0px rgb(255, 0, 0);
```

## Features

- **Multi-format input** -- PNG, GIF, BMP support
- **CSS & HTML output** -- raw box-shadow or complete HTML snippet
- **Palette reduction** -- limit colors for simpler output
- **Scale factor** -- enlarge pixels without image scaling
- **Terminal preview** -- Unicode block character rendering
- **Clipboard copy** -- auto-copy output to clipboard
- **Zero external APIs** -- fully offline, no network required

## Installation

```bash
# pip
pip install pixcss

# pipx (recommended for CLI tools)
pipx install pixcss

# from source
git clone https://github.com/izag8216/pixcss.git
cd pixcss && pip install -e .
```

## Quick Start

```bash
# Convert pixel art to CSS box-shadow
pixcss convert sprite.png

# Generate full HTML file
pixcss convert sprite.png --output html

# Scale 4x and limit to 16 colors
pixcss convert sprite.png --scale 4 --max-colors 16

# Preview in terminal
pixcss preview sprite.png

# Save to file
pixcss convert sprite.png --output-file style.css
```

## Usage

### `pixcss convert <image>`

Convert a pixel art image to CSS box-shadow.

| Option | Default | Description |
|--------|---------|-------------|
| `--scale N` | `1` | Multiply pixel positions by N |
| `--max-colors N` | `0` | Reduce palette to N colors (0 = unlimited) |
| `--output FORMAT` | `css` | Output format: `css`, `html`, `file` |
| `--output-file PATH` | - | Write output to file |
| `--unit UNIT` | `px` | CSS unit for values |
| `--background COLOR` | `transparent` | Div background color |
| `--no-copy` | - | Skip clipboard copy |

### `pixcss preview <image>`

Render pixel art as Unicode block characters in the terminal.

| Option | Default | Description |
|--------|---------|-------------|
| `--width N` | `0` | Resize width (0 = original) |
| `--height N` | `0` | Resize height (0 = original) |

## API Reference

See [docs/api.md](docs/api.md) for full API documentation.

## Examples

Check the [examples/basic/](examples/basic/) directory for a minimal demo script.

```python
from pixcss.converter import convert

result = convert("sprite.png", scale=2, max_colors=16)
print(result.html_snippet)
print(f"{result.pixel_count} pixels, {result.color_count} colors")
```

## License

MIT License -- see [LICENSE](LICENSE) for details.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development setup and guidelines.
