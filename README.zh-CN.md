<p align="center">
  <a href="README.md">English</a> · <a href="README.ja.md">日本語</a> · <b>简体中文</b> · <a href="README.zh-TW.md">繁體中文</a> · <a href="README.ko.md">한국어</a>
</p>

<h1 align="center">Stele Code</h1>

<p align="center">
  Stele Code 是一款以 <a href="https://typographic.systems/obel-mono">Obel Mono</a> 和 Noto Sans CJK 为基础的编程用等宽字体。<br>
  它继承了 Obel Mono 的西文字形和 OpenType 特性，并收录了 CJK 字形和 155 种编程连字。
</p>

<p align="center">
  <a href="https://stelecode.com">网站</a> · <a href="https://github.com/stelecode-dev/stele-code/releases/latest">下载</a>
</p>

<!-- 样张（字重一览，以及中日韩文字混排的代码示例）
<p align="center"><img src="docs/specimen.png" alt="Stele Code 样张" width="800"></p>
-->

## 设计

- **字形构成：** 西文字母、数字和符号使用 Obel Mono 的字形。CJK 字形，以及 Obel Mono 未包含的全角标点和括号，取自 Noto Sans CJK。
- **字宽：** 西文和 CJK 的步进宽度（advance width）分别设为 0.6 em 和 1.0 em。为保持 Obel Mono 的西文比例，西文与 CJK 的宽度比采用 3:5。
- **连字：** 以 Fira Code 的连字集为基础，收录 155 种编程连字。连字轮廓依据 Obel Mono 的符号字形重新设计。

## 字重

收录从 Thin（100）到 Black（900）共 9 种字重。每种字重均提供正体和斜体，共 18 种样式。

为平衡西文与 CJK 的视觉字重，Medium 及以上字重中 Noto Sans CJK 的 `wght` 轴取值如下。

| 西文（Obel Mono） | Thin | ExtraLight | Light | Regular | Medium | SemiBold | Bold | ExtraBold | Black |
|---|---|---|---|---|---|---|---|---|---|
| CJK（Noto Sans CJK） | 100 | 200 | 300 | 400 | 460 | 520 | 580 | 640 | 700 |

斜体中，CJK 字形的倾斜角度与西文一致。

## 字形辨识

Noto Sans CJK 中的片假名，字面设计得比形似的汉字（カ 与 力、ロ 与 口 等）更小。Stele Code 直接沿用这些字形，因此在标识符和字符串中也能区分二者。

<!-- 字形对比图
<p align="center"><img src="docs/forms.png" alt="片假名与汉字的字形对比" width="800"></p>
-->

## OpenType 特性

继承了 Obel Mono 的以下 OpenType 特性。

| 特性 | 说明 |
|---|---|
| `ss01` | 在视觉上遮盖 API 密钥等字符串 |
| `ss02` | 手写风格字形（Handwritten） |
| `cv01`–`cv16` | Character Variants |

## 地区版本

提供 4 个版本，分别对应各地区的汉字字形和标点。

各版本的基准 CJK 字体，以及缺失字形的补全顺序如下。

| 版本 | 基准字体 | 字形补全顺序 |
|---|---|---|
| **Stele Code J** | Noto Sans JP | SC → TC → KR |
| **Stele Code SC** | Noto Sans SC | TC → JP → KR |
| **Stele Code TC** | Noto Sans TC | SC → JP → KR |
| **Stele Code K** | Noto Sans KR | TC → SC → JP |

所有版本的韩文字形均使用 Noto Sans KR。

每个版本都有独立的字体家族名称，可以同时安装在同一环境中。

## 安装

从 [Releases](https://github.com/stelecode-dev/stele-code/releases/latest) 下载所需版本的 zip 文件并解压。每个版本包含 18 个 TTF 文件：9 种字重 × 正体和斜体。

### Windows

选中 `.ttf` 文件，在右键菜单中选择“安装”或“为所有用户安装”。

### macOS

用“字体册”打开 `.ttf` 文件并安装。

### Linux

以下示例为当前用户安装 Stele Code J。

```sh
mkdir -p ~/.local/share/fonts
cp SteleCodeJ-*.ttf ~/.local/share/fonts/
fc-cache -f
```

## 设置

指定字体家族名称时，请包含地区版本的标识符。以下设置示例使用 `Stele Code J`。

**VS Code**（settings.json）

```json
"editor.fontFamily": "'Stele Code J'",
"editor.fontLigatures": true,
"terminal.integrated.fontFamily": "'Stele Code J'"
```

### 其他编辑器和终端

| 应用程序 | 设置 |
|---|---|
| JetBrains IDEs | Settings → Editor → Font |
| Zed | `"buffer_font_family": "Stele Code J"` |
| Sublime Text | `"font_face": "Stele Code J"` |
| Windows Terminal | `"font": { "face": "Stele Code J" }` |
| iTerm2 | Settings → Profiles → Text |
| Ghostty | `font-family = "Stele Code J"` |
| WezTerm | `config.font = wezterm.font("Stele Code J")` |

如需启用或停用连字，请参阅各应用程序的 OpenType 特性设置。

## 从源码构建

### 所需条件

- Python 3
- fontTools
- skia-pathops
- Obel Mono（静态 TTF）
- Noto Sans JP / SC / TC / KR（可变 TTF）

### 依赖包

```bash
pip install fonttools skia-pathops
```

### 源字体

构建时使用 Obel Mono 的静态 TTF 文件，以及 Google Fonts 发布的以下可变字体。

- `NotoSansJP[wght].ttf`
- `NotoSansSC[wght].ttf`
- `NotoSansTC[wght].ttf`
- `NotoSansKR[wght].ttf`

### 构建

```bash
./build.sh path/to/ObelMono/ttf/static path/to/noto
```

| 参数 | 说明 |
|---|---|
| 1 | 存放 Obel Mono 静态 TTF 的目录 |
| 2 | 存放 Noto Sans 可变 TTF 的目录 |

### 环境变量

| 变量 | 说明 |
|---|---|
| `REGIONS` | 要构建的地区版本（例：`"J K"`） |
| `STYLES` | 要构建的样式 |
| `JOBS` | 并行构建数 |
| `VERSION` | 写入字体的版本号 |

### 输出

生成的字体输出到以下路径。

```
dist/<region>/SteleCode<region>-<style>.ttf
```

## 许可证

Stele Code 依据 SIL Open Font License, Version 1.1（[OFL-1.1](OFL.txt)）发布。无论个人还是商业用途，均可免费使用、修改和再发布，也可嵌入软件和文档中。但禁止单独销售字体本身。

`build.sh` 和 `scripts/` 中的构建脚本同样适用此许可证。

## 致谢

- **Obel Mono** — Copyright 2026 The Obel Mono Project Authors. SIL Open Font License 1.1.
- **Noto Sans CJK** — Copyright 2014–2021 Adobe, with Reserved Font Name “Source”. SIL Open Font License 1.1.
- **Fira Code** — 编程连字集的参考来源。
