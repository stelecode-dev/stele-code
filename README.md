<p align="center">
  <b>English</b> · <a href="README.ja.md">日本語</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a> · <a href="README.ko.md">한국어</a>
</p>

<h1 align="center">Stele Code</h1>

<p align="center">
  Stele Code is a monospaced programming font based on <a href="https://typographic.systems/obel-mono">Obel Mono</a> and Noto Sans CJK.<br>
  It inherits Obel Mono's Latin glyphs and OpenType features, and adds CJK glyphs and 155 programming ligatures.
</p>

<p align="center">
  <a href="https://stelecode.com">Website</a> · <a href="https://github.com/stelecode-dev/stele-code/releases/latest">Download</a>
</p>

<!-- Specimen (weights, and code mixing Japanese, Chinese and Korean)
<p align="center"><img src="docs/specimen.png" alt="Stele Code specimen" width="800"></p>
-->

## Design

- **Glyph sources:** Latin letters, digits and symbols use Obel Mono's glyphs. CJK glyphs, and the full-width punctuation and brackets that Obel Mono does not include, come from Noto Sans CJK.
- **Widths:** Latin and CJK advance widths are set to 0.6 em and 1.0 em. To keep Obel Mono's Latin proportions, the Latin:CJK ratio is 3:5.
- **Ligatures:** 155 programming ligatures, based on the Fira Code ligature set. Their outlines are redrawn from Obel Mono's symbol glyphs.

## Weights

Nine weights from Thin (100) to Black (900), each in roman and italic, for 18 styles in total.

From Medium up, the `wght` axis of Noto Sans CJK is set to the values below to balance the visual weight of Latin and CJK.

| Latin (Obel Mono) | Thin | ExtraLight | Light | Regular | Medium | SemiBold | Bold | ExtraBold | Black |
|---|---|---|---|---|---|---|---|---|---|
| CJK (Noto Sans CJK) | 100 | 200 | 300 | 400 | 460 | 520 | 580 | 640 | 700 |

In the italics, CJK glyphs slant at the same angle as the Latin.

## Distinguishable forms

In Noto Sans CJK, katakana are designed with a smaller face than the kanji they resemble (カ and 力, ロ and 口, and so on). Stele Code uses these forms unchanged, so the two stay distinguishable inside identifiers and strings.

<!-- Form comparison
<p align="center"><img src="docs/forms.png" alt="Katakana and kanji compared" width="800"></p>
-->

## OpenType features

The following OpenType features are inherited from Obel Mono.

| Feature | Description |
|---|---|
| `ss01` | Visually masks strings such as API keys |
| `ss02` | Handwritten forms |
| `cv01`–`cv16` | Character Variants |

## Regional editions

Four editions cover regional forms of Han characters and punctuation.

The base CJK font of each edition, and the order in which missing glyphs are filled in, are as follows.

| Edition | Base font | Glyph fallback order |
|---|---|---|
| **Stele Code J** | Noto Sans JP | SC → TC → KR |
| **Stele Code SC** | Noto Sans SC | TC → JP → KR |
| **Stele Code TC** | Noto Sans TC | SC → JP → KR |
| **Stele Code K** | Noto Sans KR | TC → SC → JP |

Hangul glyphs come from Noto Sans KR in every edition.

Each edition has its own font family name, so several can be installed side by side.

## Installation

Download the zip for your edition from [Releases](https://github.com/stelecode-dev/stele-code/releases/latest) and extract it. Each edition contains 18 TTFs: 9 weights × roman and italic.

### Windows

Select the `.ttf` files and choose “Install” or “Install for all users” from the context menu.

### macOS

Open the `.ttf` files in Font Book and install them.

### Linux

To install Stele Code J for the current user:

```sh
mkdir -p ~/.local/share/fonts
cp SteleCodeJ-*.ttf ~/.local/share/fonts/
fc-cache -f
```

## Configuration

Specify the font family name including the edition identifier. The examples below use `Stele Code J`.

**VS Code** (settings.json)

```json
"editor.fontFamily": "'Stele Code J'",
"editor.fontLigatures": true,
"terminal.integrated.fontFamily": "'Stele Code J'"
```

### Other editors and terminals

| Application | Configuration |
|---|---|
| JetBrains IDEs | Settings → Editor → Font |
| Zed | `"buffer_font_family": "Stele Code J"` |
| Sublime Text | `"font_face": "Stele Code J"` |
| Windows Terminal | `"font": { "face": "Stele Code J" }` |
| iTerm2 | Settings → Profiles → Text |
| Ghostty | `font-family = "Stele Code J"` |
| WezTerm | `config.font = wezterm.font("Stele Code J")` |

To turn ligatures on or off, see each application's OpenType feature settings.

## Building from source

### Requirements

- Python 3
- fontTools
- skia-pathops
- Obel Mono (static TTF)
- Noto Sans JP / SC / TC / KR (variable TTF)

### Dependencies

```bash
pip install fonttools skia-pathops
```

### Source fonts

The build uses Obel Mono's static TTF files and the following variable fonts distributed by Google Fonts.

- `NotoSansJP[wght].ttf`
- `NotoSansSC[wght].ttf`
- `NotoSansTC[wght].ttf`
- `NotoSansKR[wght].ttf`

### Build

```bash
./build.sh path/to/ObelMono/ttf/static path/to/noto
```

| Argument | Description |
|---|---|
| 1 | Directory containing Obel Mono's static TTFs |
| 2 | Directory containing the Noto Sans variable TTFs |

### Environment variables

| Variable | Description |
|---|---|
| `REGIONS` | Regional editions to build (e.g. `"J K"`) |
| `STYLES` | Styles to build |
| `JOBS` | Number of parallel builds |
| `VERSION` | Version number written into the fonts |

### Output

The fonts are written to:

```
dist/<region>/SteleCode<region>-<style>.ttf
```

## License

Stele Code is distributed under the SIL Open Font License, Version 1.1 ([OFL-1.1](OFL.txt)). It is free to use, modify and redistribute for personal and commercial purposes, and can be embedded in software and documents. However, the fonts may not be sold on their own.

The build scripts in `build.sh` and `scripts/` are under the same license.

## Credits

- **Obel Mono** — Copyright 2026 The Obel Mono Project Authors. SIL Open Font License 1.1.
- **Noto Sans CJK** — Copyright 2014–2021 Adobe, with Reserved Font Name “Source”. SIL Open Font License 1.1.
- **Fira Code** — Reference for the programming ligature set.
