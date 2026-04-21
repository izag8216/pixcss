<p align="center">
  <img src="assets/banner.svg" alt="pixcss" width="820">
</p>

<p align="center">
  <strong>ピクセルアート → CSS Box-Shadow コンバータ</strong><br>
  ピクセルアート画像を1つのdivで表現できるCSSスニペットに変換
</p>

<p align="center">
  <a href="README.md">English</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="MIT License">
  <img src="https://img.shields.io/badge/Tests-22%20passing-brightgreen?style=for-the-badge" alt="Tests">
</p>

---

## pixcssとは？

**pixcss**は、ピクセルアート画像（PNG/GIF/BMP）を純粋なCSS `box-shadow` 宣言に変換します。各ピクセルがbox-shadow値になり、画像なしでピクセルアートを表示する単一の`<div>`要素が生成されます。

```css
/* 3x2ピクセルのハートアート: */
box-shadow:
    0px 0px 0px 0px rgb(255, 0, 0),
    1px 0px 0px 0px rgb(255, 0, 0),
    2px 0px 0px 0px rgb(255, 0, 0),
    0px 1px 0px 0px rgb(255, 0, 0),
    1px 1px 0px 0px rgb(255, 0, 0),
    2px 1px 0px 0px rgb(255, 0, 0);
```

## 特徴

- **マルチフォーマット入力** -- PNG、GIF、BMP対応
- **CSS & HTML出力** -- 生のbox-shadowまたは完全なHTMLスニペット
- **パレット削減** -- 色数制限でシンプルな出力に
- **スケールファクタ** -- 画像拡大なしでピクセルを拡大
- **ターミナルプレビュー** -- Unicodeブロック文字でレンダリング
- **クリップボードコピー** -- 出力を自動でクリップボードにコピー
- **外部API不要** -- 完全オフライン動作

## インストール

```bash
# pip
pip install pixcss

# pipx（CLIツールにおすすめ）
pipx install pixcss

# ソースから
git clone https://github.com/izag8216/pixcss.git
cd pixcss && pip install -e .
```

## クイックスタート

```bash
# ピクセルアートをCSS box-shadowに変換
pixcss convert sprite.png

# HTMLファイルを生成
pixcss convert sprite.png --output html

# 4倍スケール、16色に制限
pixcss convert sprite.png --scale 4 --max-colors 16

# ターミナルでプレビュー
pixcss preview sprite.png

# ファイルに保存
pixcss convert sprite.png --output-file style.css
```

## 使用方法

### `pixcss convert <画像>`

ピクセルアート画像をCSS box-shadowに変換します。

| オプション | デフォルト | 説明 |
|-----------|-----------|------|
| `--scale N` | `1` | ピクセル位置をN倍に拡大 |
| `--max-colors N` | `0` | パレットをN色に削減（0=無制限） |
| `--output FORMAT` | `css` | 出力形式: `css`, `html`, `file` |
| `--output-file PATH` | - | ファイルに出力 |
| `--unit UNIT` | `px` | 値のCSS単位 |
| `--background COLOR` | `transparent` | divの背景色 |
| `--no-copy` | - | クリップボードコピーをスキップ |

### `pixcss preview <画像>`

ピクセルアートをターミナルにUnicodeブロック文字でレンダリングします。

| オプション | デフォルト | 説明 |
|-----------|-----------|------|
| `--width N` | `0` | リサイズ幅（0=元のサイズ） |
| `--height N` | `0` | リサイズ高さ（0=元のサイズ） |

## APIリファレンス

完全なAPIドキュメントは [docs/api.md](docs/api.md) を参照してください。

## 使用例

[examples/basic/](examples/basic/) ディレクトリに最小限のデモスクリプトがあります。

```python
from pixcss.converter import convert

result = convert("sprite.png", scale=2, max_colors=16)
print(result.html_snippet)
print(f"{result.pixel_count} ピクセル, {result.color_count} 色")
```

## ライセンス

MIT License -- 詳細は [LICENSE](LICENSE) を参照してください。

## コントリビュート

開発環境のセットアップとガイドラインは [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。
