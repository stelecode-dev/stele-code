<p align="center">
  <a href="README.md">English</a> · <b>日本語</b> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a> · <a href="README.ko.md">한국어</a>
</p>

<h1 align="center">Stele Code</h1>

<p align="center">
  Stele Code は、<a href="https://typographic.systems/obel-mono">Obel Mono</a> と Noto Sans CJK をベースとしたプログラミング用等幅フォントです。<br>
  Obel Mono の欧文グリフおよび OpenType フィーチャーを継承し、CJK グリフと155種類のプログラミング用合字を収録しています。
</p>

<p align="center">
  <a href="https://stelecode.com">ウェブサイト</a> · <a href="https://github.com/stelecode-dev/stele-code/releases/latest">ダウンロード</a>
</p>

<!-- 見本画像（ウェイト一覧と、日中韓が混ざったコードの例）
<p align="center"><img src="docs/specimen.png" alt="Stele Code の見本" width="800"></p>
-->

## デザイン

- **グリフ構成:** 欧文、数字および記号には Obel Mono のグリフを使用しています。CJK グリフと、Obel Mono に含まれない全角句読点・括弧類は Noto Sans CJK から収録しています。
- **字幅:** 欧文と CJK のアドバンス幅をそれぞれ 0.6 em、1.0 em に設定しています。Obel Mono の欧文プロポーションを維持するため、Latin:CJK の比率として 3:5 を採用しています。
- **合字:** Fira Code の合字セットをもとに、155種類のプログラミング用合字を収録しています。合字のアウトラインは Obel Mono の記号グリフを基に再設計しています。

## ウェイト

Thin（100）から Black（900）までの9ウェイトを収録しています。各ウェイトにローマン体とイタリック体を用意し、計18スタイルで構成しています。

Medium 以上では、欧文と CJK の視覚的なウェイトを均衡させるため、Noto Sans CJK の `wght` 軸の値を以下のように設定しています。

| 欧文（Obel Mono） | Thin | ExtraLight | Light | Regular | Medium | SemiBold | Bold | ExtraBold | Black |
|---|---|---|---|---|---|---|---|---|---|
| CJK（Noto Sans CJK） | 100 | 200 | 300 | 400 | 460 | 520 | 580 | 640 | 700 |

イタリック体では、CJK グリフの傾斜角を欧文と統一しています。

## 字形の識別性

Noto Sans CJK のカタカナは、類似する漢字（カ と 力、ロ と 口 など）より字面が小さく設計されています。Stele Code はこの字形をそのまま使用しているため、識別子や文字列の中でも両者を区別できます。

<!-- 字形比較の画像
<p align="center"><img src="docs/forms.png" alt="カタカナと漢字の字形比較" width="800"></p>
-->

## OpenType 機能

Obel Mono の以下の OpenType フィーチャーを継承しています。

| 機能 | 説明 |
|---|---|
| `ss01` | API キーなどの文字列の視覚的マスキング |
| `ss02` | 手書き風の字形（Handwritten） |
| `cv01`–`cv16` | Character Variants |

## 地域別エディション

地域別の漢字字形および句読点に対応する4種類のエディションを提供しています。

各エディションで基準となる CJK フォントと、不足するグリフの補完順序は以下の通りです。

| エディション | 基準フォント | グリフの補完順 |
|---|---|---|
| **Stele Code J** | Noto Sans JP | SC → TC → KR |
| **Stele Code SC** | Noto Sans SC | TC → JP → KR |
| **Stele Code TC** | Noto Sans TC | SC → JP → KR |
| **Stele Code K** | Noto Sans KR | TC → SC → JP |

ハングルのグリフは、すべてのエディションで Noto Sans KR を使用しています。

各エディションには固有のフォントファミリー名が設定されており、同一環境への共存が可能です。

## インストール

[Releases](https://github.com/stelecode-dev/stele-code/releases/latest) から使う版の zip をダウンロードして展開してください。各版には 9ウェイト × ローマンとイタリックの18個の TTF が含まれています。

### Windows

`.ttf` ファイルを選択し、コンテキストメニューから「インストール」または「すべてのユーザーに対してインストール」を実行してください。

### macOS

`.ttf` ファイルを Font Book で開き、インストールしてください。

### Linux

以下は Stele Code J をユーザー単位でインストールする例です。

```sh
mkdir -p ~/.local/share/fonts
cp SteleCodeJ-*.ttf ~/.local/share/fonts/
fc-cache -f
```

## 設定

フォントファミリー名には地域別エディションの識別子を含めて指定してください。以下の設定例では `Stele Code J` を使用しています。

**VS Code**（settings.json）

```json
"editor.fontFamily": "'Stele Code J'",
"editor.fontLigatures": true,
"terminal.integrated.fontFamily": "'Stele Code J'"
```

### その他のエディタとターミナル

| アプリケーション | 設定 |
|---|---|
| JetBrains IDEs | Settings → Editor → Font |
| Zed | `"buffer_font_family": "Stele Code J"` |
| Sublime Text | `"font_face": "Stele Code J"` |
| Windows Terminal | `"font": { "face": "Stele Code J" }` |
| iTerm2 | Settings → Profiles → Text |
| Ghostty | `font-family = "Stele Code J"` |
| WezTerm | `config.font = wezterm.font("Stele Code J")` |

合字の有効化および無効化については、各アプリケーションの OpenType フィーチャー設定を参照してください。

## ソースからのビルド

### 必要なもの

- Python 3
- fontTools
- skia-pathops
- Obel Mono（静的 TTF）
- Noto Sans JP / SC / TC / KR（可変 TTF）

### 依存パッケージ

```bash
pip install fonttools skia-pathops
```

### ソースフォント

Obel Mono の静的 TTF ファイル、および Google Fonts から配布されている以下の可変フォントを使用します。

- `NotoSansJP[wght].ttf`
- `NotoSansSC[wght].ttf`
- `NotoSansTC[wght].ttf`
- `NotoSansKR[wght].ttf`

### ビルド

```bash
./build.sh path/to/ObelMono/ttf/static path/to/noto
```

| 引数 | 説明 |
|---|---|
| 1 | Obel Mono の静的 TTF を格納したディレクトリ |
| 2 | Noto Sans の可変 TTF を格納したディレクトリ |

### 環境変数

| 変数 | 説明 |
|---|---|
| `REGIONS` | ビルド対象の地域別エディション（例：`"J K"`） |
| `STYLES` | ビルド対象のスタイル |
| `JOBS` | 並列ビルド数 |
| `VERSION` | フォントに設定するバージョン番号 |

### 出力

生成されたフォントは以下のパスに出力されます。

```
dist/<region>/SteleCode<region>-<style>.ttf
```

## ライセンス

Stele Code は SIL Open Font License, Version 1.1（[OFL-1.1](OFL.txt)）の下で配布されています。個人・商用を問わず無償で使用・改変・再配布でき、ソフトウェアや文書への埋め込みも可能です。ただし、フォント単体での販売は禁止されています。

`build.sh` および `scripts/` 内のビルドスクリプトにも同ライセンスが適用されます。

## クレジット

- **Obel Mono** — Copyright 2026 The Obel Mono Project Authors. SIL Open Font License 1.1.
- **Noto Sans CJK** — Copyright 2014–2021 Adobe, with Reserved Font Name “Source”. SIL Open Font License 1.1.
- **Fira Code** — プログラミング用合字セットの参照元。
