# Usage Guide

## Basic Conversion

Convert a pixel art sprite to CSS box-shadow:

```bash
pixcss convert my_sprite.png
```

Output:

```css
box-shadow:
    0px 0px 0px 0px rgb(255, 0, 0),
    1px 0px 0px 0px rgb(0, 255, 0),
    ...;
```

## HTML Output

Generate a complete HTML snippet:

```bash
pixcss convert my_sprite.png --output html
```

Output:

```html
<div style="
  width: 16px;
  height: 16px;
  box-shadow:
    0px 0px 0px 0px rgb(255, 0, 0),
    ...;
  background: transparent;
"></div>
```

## Scaling

Enlarge pixel art by a scale factor (each pixel becomes N x N):

```bash
pixcss convert sprite.png --scale 4
```

This is useful for small sprites that need to be visible at a larger size.

## Palette Reduction

Limit the number of unique colors to simplify output:

```bash
pixcss convert gradient.png --max-colors 8
```

Colors are merged using median quantization to find the best N-color approximation.

## Terminal Preview

Preview pixel art in the terminal before converting:

```bash
pixcss preview sprite.png
pixcss preview sprite.png --width 32 --height 32
```

Uses Unicode block characters (░▒▓█) to represent brightness levels.

## Save to File

Write output directly to a file:

```bash
pixcss convert sprite.png --output-file output.css
```

Or generate an HTML file automatically:

```bash
pixcss convert sprite.png --output file
```

## Custom CSS Units

Use any CSS unit for the box-shadow values:

```bash
pixcss convert sprite.png --unit em
```

## Using as a Python Library

```python
from pixcss.converter import convert

result = convert(
    "sprite.png",
    scale=2,
    max_colors=16,
    unit="px",
    background="#1a1a2e",
)

print(result.html_snippet)
print(f"Pixels: {result.pixel_count}")
print(f"Colors: {result.color_count}")
print(f"Size: {result.width}x{result.height}")
```
