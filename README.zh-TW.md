<p align="center">
  <a href="README.md">English</a> · <a href="README.ja.md">日本語</a> · <a href="README.zh-CN.md">简体中文</a> · <b>繁體中文</b> · <a href="README.ko.md">한국어</a>
</p>

<h1 align="center">Stele Code</h1>

<p align="center">
  Stele Code 是一款以 <a href="https://typographic.systems/obel-mono">Obel Mono</a> 和 Noto Sans CJK 為基礎的程式設計用等寬字型。<br>
  它承襲了 Obel Mono 的西文字形與 OpenType 特性，並收錄 CJK 字形及 155 種程式設計用連字。
</p>

<p align="center">
  <a href="https://stelecode.com">網站</a> · <a href="https://github.com/stelecode-dev/stele-code/releases/latest">下載</a>
</p>

<!-- 樣張（字重一覽，以及中日韓文字混排的程式碼範例）
<p align="center"><img src="docs/specimen.png" alt="Stele Code 樣張" width="800"></p>
-->

## 設計

- **字形構成：** 西文字母、數字與符號使用 Obel Mono 的字形。CJK 字形，以及 Obel Mono 未收錄的全形標點與括號，取自 Noto Sans CJK。
- **字寬：** 西文與 CJK 的步進寬度（advance width）分別設為 0.6 em 與 1.0 em。為維持 Obel Mono 的西文比例，西文與 CJK 的寬度比採用 3:5。
- **連字：** 以 Fira Code 的連字集為基礎，收錄 155 種程式設計用連字。連字的輪廓依據 Obel Mono 的符號字形重新設計。

## 字重

收錄從 Thin（100）到 Black（900）共 9 種字重。每種字重皆提供正體與斜體，共 18 種樣式。

為平衡西文與 CJK 的視覺字重，Medium 以上字重中 Noto Sans CJK 的 `wght` 軸設定值如下。

| 西文（Obel Mono） | Thin | ExtraLight | Light | Regular | Medium | SemiBold | Bold | ExtraBold | Black |
|---|---|---|---|---|---|---|---|---|---|
| CJK（Noto Sans CJK） | 100 | 200 | 300 | 400 | 460 | 520 | 580 | 640 | 700 |

斜體中，CJK 字形的傾斜角度與西文一致。

## 字形辨識

Noto Sans CJK 的片假名，字面設計得比外形相似的漢字（カ 與 力、ロ 與 口 等）更小。Stele Code 直接沿用這些字形，因此在識別字與字串中也能區分兩者。

<!-- 字形比較圖
<p align="center"><img src="docs/forms.png" alt="片假名與漢字的字形比較" width="800"></p>
-->

## OpenType 特性

承襲了 Obel Mono 的以下 OpenType 特性。

| 特性 | 說明 |
|---|---|
| `ss01` | 在視覺上遮蔽 API 金鑰等字串 |
| `ss02` | 手寫風格字形（Handwritten） |
| `cv01`–`cv16` | Character Variants |

## 地區版本

提供 4 個版本，分別對應各地區的漢字字形與標點。

各版本的基準 CJK 字型，以及缺少字形的補足順序如下。

| 版本 | 基準字型 | 字形補足順序 |
|---|---|---|
| **Stele Code J** | Noto Sans JP | SC → TC → KR |
| **Stele Code SC** | Noto Sans SC | TC → JP → KR |
| **Stele Code TC** | Noto Sans TC | SC → JP → KR |
| **Stele Code K** | Noto Sans KR | TC → SC → JP |

所有版本的韓文字形皆使用 Noto Sans KR。

每個版本都有獨立的字型家族名稱，可同時安裝於同一環境。

## 安裝

從 [Releases](https://github.com/stelecode-dev/stele-code/releases/latest) 下載所需版本的 zip 檔並解壓縮。每個版本包含 18 個 TTF 檔：9 種字重 × 正體與斜體。

### Windows

選取 `.ttf` 檔案，在右鍵選單中選擇「安裝」或「為所有使用者安裝」。

### macOS

以「字體簿」開啟 `.ttf` 檔案並安裝。

### Linux

以下範例為目前使用者安裝 Stele Code J。

```sh
mkdir -p ~/.local/share/fonts
cp SteleCodeJ-*.ttf ~/.local/share/fonts/
fc-cache -f
```

## 設定

指定字型家族名稱時，請包含地區版本的識別碼。以下設定範例使用 `Stele Code J`。

**VS Code**（settings.json）

```json
"editor.fontFamily": "'Stele Code J'",
"editor.fontLigatures": true,
"terminal.integrated.fontFamily": "'Stele Code J'"
```

### 其他編輯器與終端機

| 應用程式 | 設定 |
|---|---|
| JetBrains IDEs | Settings → Editor → Font |
| Zed | `"buffer_font_family": "Stele Code J"` |
| Sublime Text | `"font_face": "Stele Code J"` |
| Windows Terminal | `"font": { "face": "Stele Code J" }` |
| iTerm2 | Settings → Profiles → Text |
| Ghostty | `font-family = "Stele Code J"` |
| WezTerm | `config.font = wezterm.font("Stele Code J")` |

如需啟用或停用連字，請參閱各應用程式的 OpenType 特性設定。

## 從原始碼建置

### 必要項目

- Python 3
- fontTools
- skia-pathops
- Obel Mono（靜態 TTF）
- Noto Sans JP / SC / TC / KR（可變 TTF）

### 相依套件

```bash
pip install fonttools skia-pathops
```

### 來源字型

建置時使用 Obel Mono 的靜態 TTF 檔，以及 Google Fonts 發布的以下可變字型。

- `NotoSansJP[wght].ttf`
- `NotoSansSC[wght].ttf`
- `NotoSansTC[wght].ttf`
- `NotoSansKR[wght].ttf`

### 建置

```bash
./build.sh path/to/ObelMono/ttf/static path/to/noto
```

| 參數 | 說明 |
|---|---|
| 1 | 存放 Obel Mono 靜態 TTF 的目錄 |
| 2 | 存放 Noto Sans 可變 TTF 的目錄 |

### 環境變數

| 變數 | 說明 |
|---|---|
| `REGIONS` | 要建置的地區版本（例：`"J K"`） |
| `STYLES` | 要建置的樣式 |
| `JOBS` | 平行建置數 |
| `VERSION` | 寫入字型的版本號碼 |

### 輸出

產生的字型會輸出至以下路徑。

```
dist/<region>/SteleCode<region>-<style>.ttf
```

## 授權

Stele Code 依據 SIL Open Font License, Version 1.1（[OFL-1.1](OFL.txt)）發布。不論個人或商業用途，皆可免費使用、修改及再散布，也可嵌入軟體與文件中。但禁止單獨販售字型本身。

`build.sh` 與 `scripts/` 中的建置指令碼同樣適用此授權。

## 致謝

- **Obel Mono** — Copyright 2026 The Obel Mono Project Authors. SIL Open Font License 1.1.
- **Noto Sans CJK** — Copyright 2014–2021 Adobe, with Reserved Font Name “Source”. SIL Open Font License 1.1.
- **Fira Code** — 程式設計用連字集的參考來源。
