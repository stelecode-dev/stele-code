<p align="center">
  <a href="README.md">English</a> · <a href="README.ja.md">日本語</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a> · <b>한국어</b>
</p>

<h1 align="center">Stele Code</h1>

<p align="center">
  Stele Code는 <a href="https://typographic.systems/obel-mono">Obel Mono</a>와 Noto Sans CJK를 기반으로 한 프로그래밍용 고정폭 글꼴입니다.<br>
  Obel Mono의 라틴 글리프와 OpenType 기능을 이어받고, CJK 글리프와 155종의 프로그래밍용 합자를 수록했습니다.
</p>

<p align="center">
  <a href="https://stelecode.com">웹사이트</a> · <a href="https://github.com/stelecode-dev/stele-code/releases/latest">다운로드</a>
</p>

<!-- 견본 이미지(굵기 목록과 한중일 문자가 섞인 코드 예시)
<p align="center"><img src="docs/specimen.png" alt="Stele Code 견본" width="800"></p>
-->

## 디자인

- **글리프 구성:** 라틴 문자, 숫자, 기호에는 Obel Mono의 글리프를 사용합니다. CJK 글리프와 Obel Mono에 없는 전각 문장 부호·괄호류는 Noto Sans CJK에서 가져왔습니다.
- **글자 폭:** 라틴과 CJK의 어드밴스 폭을 각각 0.6 em, 1.0 em으로 설정했습니다. Obel Mono의 라틴 비례를 유지하기 위해 라틴:CJK 비율로 3:5를 채택했습니다.
- **합자:** Fira Code의 합자 세트를 바탕으로 155종의 프로그래밍용 합자를 수록했습니다. 합자의 윤곽은 Obel Mono의 기호 글리프를 바탕으로 다시 설계했습니다.

## 굵기

Thin(100)부터 Black(900)까지 9가지 굵기를 수록했습니다. 각 굵기마다 정체와 이탤릭체를 제공하여 총 18개 스타일로 구성됩니다.

라틴과 CJK의 시각적 굵기를 맞추기 위해, Medium 이상에서는 Noto Sans CJK의 `wght` 축 값을 아래와 같이 설정했습니다.

| 라틴(Obel Mono) | Thin | ExtraLight | Light | Regular | Medium | SemiBold | Bold | ExtraBold | Black |
|---|---|---|---|---|---|---|---|---|---|
| CJK(Noto Sans CJK) | 100 | 200 | 300 | 400 | 460 | 520 | 580 | 640 | 700 |

이탤릭체에서는 CJK 글리프의 기울기 각도를 라틴과 통일했습니다.

## 글자꼴의 식별성

Noto Sans CJK의 가타카나는 모양이 비슷한 한자(カ와 力, ロ와 口 등)보다 글자면이 작게 설계되어 있습니다. Stele Code는 이 글자꼴을 그대로 사용하므로, 식별자나 문자열 안에서도 둘을 구별할 수 있습니다.

<!-- 글자꼴 비교 이미지
<p align="center"><img src="docs/forms.png" alt="가타카나와 한자의 글자꼴 비교" width="800"></p>
-->

## OpenType 기능

Obel Mono의 다음 OpenType 기능을 이어받았습니다.

| 기능 | 설명 |
|---|---|
| `ss01` | API 키 등의 문자열을 시각적으로 가림 |
| `ss02` | 손글씨풍 글자꼴(Handwritten) |
| `cv01`–`cv16` | Character Variants |

## 지역별 에디션

지역별 한자 글자꼴과 문장 부호에 대응하는 4가지 에디션을 제공합니다.

각 에디션의 기준 CJK 글꼴과 부족한 글리프를 보완하는 순서는 다음과 같습니다.

| 에디션 | 기준 글꼴 | 글리프 보완 순서 |
|---|---|---|
| **Stele Code J** | Noto Sans JP | SC → TC → KR |
| **Stele Code SC** | Noto Sans SC | TC → JP → KR |
| **Stele Code TC** | Noto Sans TC | SC → JP → KR |
| **Stele Code K** | Noto Sans KR | TC → SC → JP |

한글 글리프는 모든 에디션에서 Noto Sans KR을 사용합니다.

각 에디션에는 고유한 글꼴 패밀리 이름이 설정되어 있어, 같은 환경에 함께 설치할 수 있습니다.

## 설치

[Releases](https://github.com/stelecode-dev/stele-code/releases/latest)에서 사용할 에디션의 zip 파일을 내려받아 압축을 풀어 주세요. 각 에디션에는 9가지 굵기 × 정체와 이탤릭체, 총 18개의 TTF가 들어 있습니다.

### Windows

`.ttf` 파일을 선택하고, 바로 가기 메뉴에서 '설치' 또는 '모든 사용자용으로 설치'를 실행해 주세요.

### macOS

`.ttf` 파일을 서체 관리자에서 열어 설치해 주세요.

### Linux

다음은 Stele Code J를 현재 사용자에게 설치하는 예시입니다.

```sh
mkdir -p ~/.local/share/fonts
cp SteleCodeJ-*.ttf ~/.local/share/fonts/
fc-cache -f
```

## 설정

글꼴 패밀리 이름에는 지역별 에디션의 식별자까지 포함해 지정해 주세요. 아래 설정 예시에서는 `Stele Code J`를 사용합니다.

**VS Code**(settings.json)

```json
"editor.fontFamily": "'Stele Code J'",
"editor.fontLigatures": true,
"terminal.integrated.fontFamily": "'Stele Code J'"
```

### 기타 편집기와 터미널

| 애플리케이션 | 설정 |
|---|---|
| JetBrains IDEs | Settings → Editor → Font |
| Zed | `"buffer_font_family": "Stele Code J"` |
| Sublime Text | `"font_face": "Stele Code J"` |
| Windows Terminal | `"font": { "face": "Stele Code J" }` |
| iTerm2 | Settings → Profiles → Text |
| Ghostty | `font-family = "Stele Code J"` |
| WezTerm | `config.font = wezterm.font("Stele Code J")` |

합자를 켜거나 끄는 방법은 각 애플리케이션의 OpenType 기능 설정을 참고해 주세요.

## 소스에서 빌드하기

### 필요한 것

- Python 3
- fontTools
- skia-pathops
- Obel Mono(정적 TTF)
- Noto Sans JP / SC / TC / KR(가변 TTF)

### 의존 패키지

```bash
pip install fonttools skia-pathops
```

### 소스 글꼴

Obel Mono의 정적 TTF 파일과 Google Fonts에서 배포하는 다음 가변 글꼴을 사용합니다.

- `NotoSansJP[wght].ttf`
- `NotoSansSC[wght].ttf`
- `NotoSansTC[wght].ttf`
- `NotoSansKR[wght].ttf`

### 빌드

```bash
./build.sh path/to/ObelMono/ttf/static path/to/noto
```

| 인수 | 설명 |
|---|---|
| 1 | Obel Mono의 정적 TTF가 들어 있는 디렉터리 |
| 2 | Noto Sans의 가변 TTF가 들어 있는 디렉터리 |

### 환경 변수

| 변수 | 설명 |
|---|---|
| `REGIONS` | 빌드할 지역별 에디션(예: `"J K"`) |
| `STYLES` | 빌드할 스타일 |
| `JOBS` | 병렬 빌드 수 |
| `VERSION` | 글꼴에 기록할 버전 번호 |

### 출력

생성된 글꼴은 다음 경로에 출력됩니다.

```
dist/<region>/SteleCode<region>-<style>.ttf
```

## 라이선스

Stele Code는 SIL Open Font License, Version 1.1([OFL-1.1](OFL.txt))에 따라 배포됩니다. 개인·상업 용도에 관계없이 무료로 사용·수정·재배포할 수 있으며, 소프트웨어나 문서에 포함할 수도 있습니다. 단, 글꼴 자체만 따로 판매하는 것은 금지되어 있습니다.

`build.sh`와 `scripts/` 안의 빌드 스크립트에도 같은 라이선스가 적용됩니다.

## 크레딧

- **Obel Mono** — Copyright 2026 The Obel Mono Project Authors. SIL Open Font License 1.1.
- **Noto Sans CJK** — Copyright 2014–2021 Adobe, with Reserved Font Name “Source”. SIL Open Font License 1.1.
- **Fira Code** — 프로그래밍용 합자 세트의 참고 출처.
