"""CLI interface for pixcss."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .converter import convert
from .preview import render_terminal


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pixcss",
        description="Convert pixel art images to CSS box-shadow declarations.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")

    sub = parser.add_subparsers(dest="command", help="Available commands")

    # convert
    conv = sub.add_parser("convert", help="Convert pixel art to CSS box-shadow")
    conv.add_argument("image", type=Path, help="Path to pixel art image (PNG/GIF/BMP)")
    conv.add_argument("--scale", type=int, default=1, help="Pixel scale factor (default: 1)")
    conv.add_argument("--max-colors", type=int, default=0, help="Reduce palette to N colors (0=unlimited)")
    conv.add_argument("--output", choices=["css", "html", "file"], default="css", help="Output format")
    conv.add_argument("--output-file", type=Path, default=None, help="Write output to file")
    conv.add_argument("--unit", default="px", help="CSS unit (default: px)")
    conv.add_argument("--background", default="transparent", help="Background color (default: transparent)")
    conv.add_argument("--no-copy", action="store_true", help="Skip clipboard copy")

    # preview
    prev = sub.add_parser("preview", help="Terminal Unicode preview of pixel art")
    prev.add_argument("image", type=Path, help="Path to pixel art image")
    prev.add_argument("--width", type=int, default=0, help="Preview width (0=original)")
    prev.add_argument("--height", type=int, default=0, help="Preview height (0=original)")

    return parser


def _copy_to_clipboard(text: str) -> bool:
    try:
        import pyperclip
        pyperclip.copy(text)
        return True
    except Exception:
        return False


def cmd_convert(args: argparse.Namespace) -> int:
    if not args.image.exists():
        print(f"Error: file not found: {args.image}", file=sys.stderr)
        return 1

    result = convert(
        args.image,
        scale=args.scale,
        max_colors=args.max_colors,
        unit=args.unit,
        background=args.background,
    )

    if result.pixel_count == 0:
        print("No visible pixels found in image.", file=sys.stderr)
        return 1

    if args.output == "html":
        output = result.html_snippet
    else:
        output = f"box-shadow:\n    {result.box_shadow_css};"

    if args.output_file:
        args.output_file.write_text(output, encoding="utf-8")
        print(f"Written to {args.output_file}")
    else:
        print(output)

    if args.output == "file" and args.output_file is None:
        out_path = args.image.stem + ".html"
        Path(out_path).write_text(result.html_snippet, encoding="utf-8")
        print(f"HTML file written to {out_path}")

    if not args.no_copy:
        if _copy_to_clipboard(output):
            print("(Copied to clipboard)")

    _print_stats(result)
    return 0


def cmd_preview(args: argparse.Namespace) -> int:
    if not args.image.exists():
        print(f"Error: file not found: {args.image}", file=sys.stderr)
        return 1

    preview = render_terminal(args.image, width=args.width, height=args.height)
    print(preview)
    return 0


def _print_stats(result) -> None:
    try:
        from rich.console import Console
        console = Console(stderr=True)
        console.print(
            f"\n[dim]{result.pixel_count} pixels, "
            f"{result.color_count} colors, "
            f"{result.width}x{result.height} (scale applied)[/dim]"
        )
    except ImportError:
        print(
            f"\n{result.pixel_count} pixels, "
            f"{result.color_count} colors, "
            f"{result.width}x{result.height} (scale applied)",
            file=sys.stderr,
        )


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    if args.command == "convert":
        return cmd_convert(args)
    elif args.command == "preview":
        return cmd_preview(args)

    return 0


if __name__ == "__main__":
    sys.exit(main())
