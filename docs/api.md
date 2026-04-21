# API Reference

## `pixcss.converter`

Core conversion engine.

### `extract_pixels(image_path, threshold=128) -> list[Pixel]`

Load an image and extract non-transparent pixels.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `image_path` | `str \| Path` | required | Path to image file |
| `threshold` | `int` | `128` | Alpha threshold (0-255) for visibility |

Returns a list of `Pixel` objects.

### `reduce_palette(pixels, max_colors) -> list[Pixel]`

Reduce unique colors using median quantization.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `pixels` | `list[Pixel]` | required | Input pixel list |
| `max_colors` | `int` | required | Maximum unique colors (0 = no reduction) |

### `apply_scale(pixels, scale) -> list[Pixel]`

Scale pixel positions by a factor.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `pixels` | `list[Pixel]` | required | Input pixel list |
| `scale` | `int` | required | Scale multiplier |

### `generate_box_shadow(pixels, unit="px") -> str`

Generate CSS box-shadow declaration string.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `pixels` | `list[Pixel]` | required | Pixel list |
| `unit` | `str` | `"px"` | CSS unit suffix |

### `generate_html(box_shadow, width, height, scale=1, background="transparent") -> str`

Wrap box-shadow CSS into a complete HTML `<div>` snippet.

### `convert(image_path, scale=1, max_colors=0, unit="px", background="transparent", threshold=128) -> ConversionResult`

Full pipeline: image to CSS conversion. Returns a `ConversionResult` with:

| Field | Type | Description |
|-------|------|-------------|
| `box_shadow_css` | `str` | Raw box-shadow declaration |
| `html_snippet` | `str` | Complete HTML with inline styles |
| `width` | `int` | Original image width |
| `height` | `int` | Original image height |
| `pixel_count` | `int` | Number of visible pixels |
| `color_count` | `int` | Number of unique colors |

## `pixcss.preview`

Terminal preview renderer.

### `render_terminal(image_path, width=0, height=0, threshold=128) -> str`

Render pixel art as Unicode block characters.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `image_path` | `str \| Path` | required | Path to image |
| `width` | `int` | `0` | Resize width (0 = original) |
| `height` | `int` | `0` | Resize height (0 = original) |
| `threshold` | `int` | `128` | Alpha threshold |

## `pixcss.cli`

Command-line interface.

### `main(argv=None) -> int`

Entry point for the CLI. Returns exit code (0 = success, 1 = error).
