"""Basic demo: convert a simple pixel art sprite to CSS."""

from pathlib import Path

from PIL import Image

from pixcss.converter import convert

# Create a small 5x5 pixel art heart
img = Image.new("RGBA", (5, 5), (0, 0, 0, 0))
heart_pixels = [
    (1, 0, 255, 50, 80, 255),
    (2, 0, 255, 50, 80, 255),
    (0, 1, 255, 50, 80, 255),
    (1, 1, 220, 30, 60, 255),
    (2, 1, 220, 30, 60, 255),
    (3, 1, 255, 50, 80, 255),
    (0, 2, 255, 50, 80, 255),
    (1, 2, 220, 30, 60, 255),
    (2, 2, 220, 30, 60, 255),
    (3, 2, 255, 50, 80, 255),
    (1, 3, 255, 50, 80, 255),
    (2, 3, 255, 50, 80, 255),
]
for x, y, r, g, b, a in heart_pixels:
    img.putpixel((x, y), (r, g, b, a))

sprite_path = Path(__file__).parent / "heart.png"
img.save(sprite_path)

# Convert at 2x scale
result = convert(sprite_path, scale=2)

print("=== HTML Output ===")
print(result.html_snippet)
print(f"\nStats: {result.pixel_count} pixels, {result.color_count} colors, {result.width}x{result.height}")
