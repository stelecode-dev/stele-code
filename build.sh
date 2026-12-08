#!/usr/bin/env bash
# Build Stele Code from its sources.
#
#   OBEL_DIR  folder with Obel Mono's static TTFs (ObelMono-Regular.ttf, ObelMono-BoldItalic.ttf, ...)
#   NOTO_DIR  folder with the variable Noto Sans CJK fonts from Google Fonts:
#             NotoSansJP[wght].ttf, NotoSansKR[wght].ttf, NotoSansSC[wght].ttf, NotoSansTC[wght].ttf
#
#   ./build.sh OBEL_DIR NOTO_DIR
#
# Optional settings (environment variables):
#   REGIONS="J SC TC K"   which regional families to build
#   STYLES="Regular Italic ..."   which styles to build (default: all 18)
#   JOBS=2                how many fonts to build at once
#   VERSION=0.100         version written into the fonts
#
# Output: dist/<region>/SteleCode<region>-<style>.ttf
# Needs: python3 with fonttools, skia-pathops (pip install fonttools skia-pathops)
set -euo pipefail
OBEL_DIR=$(realpath "$1"); NOTO_DIR=$(realpath "$2")
ROOT=$(cd "$(dirname "$0")" && pwd); S=$ROOT/scripts; WORK=$ROOT/work; DIST=$ROOT/dist
REGIONS=${REGIONS:-"J SC TC K"}; JOBS=${JOBS:-2}; export VERSION=${VERSION:-0.100}
mkdir -p "$WORK" "$DIST"

# Obel style -> weight of the CJK glyphs. Up to Regular the numbers match; above that they are compressed
# so the CJK side never looks heavier than the Latin (Black gets 700).
declare -A CJKW=([Thin]=100 [ExtraLight]=200 [Light]=300 [Regular]=400 [Medium]=460 [SemiBold]=520 [Bold]=580 [ExtraBold]=640 [Black]=700)
ALL="Thin ExtraLight Light Regular Medium SemiBold Bold ExtraBold Black"
STYLES=${STYLES:-"$ALL $(for w in $ALL; do [ $w = Regular ] && echo -n "Italic " || echo -n "${w}Italic "; done)"}
cjkw() { local s=${1%Italic}; [ -z "$s" ] && s=Regular; echo ${CJKW[$s]}; }

echo "== 1/3 static Noto instances"
need=$(for st in $STYLES; do cjkw $st; done | sort -u)
for w in $need; do for r in JP KR SC TC; do echo "$r $w"; done; done | xargs -P "$JOBS" -n 2 sh -c '
  out="'"$WORK"'/NotoSans$0-$1.ttf"; [ -f "$out" ] || fonttools varLib.instancer -q "'"$NOTO_DIR"'/NotoSans$0[wght].ttf" wght=$1 -o "$out"'

echo "== 2/3 ligatures"
for st in $STYLES; do echo $st; done | xargs -P "$JOBS" -I{} sh -c \
  'python3 "'"$S"'/build_lig.py" "'"$OBEL_DIR"'/ObelMono-{}.ttf" "'"$WORK"'/lig-{}.ttf" | tail -1'

echo "== 3/3 CJK merge"
for r in $REGIONS; do for st in $STYLES; do echo "$r $st $(cjkw $st)"; done; done | xargs -P "$JOBS" -n 3 sh -c '
  r=$0; st=$1; w=$2; W="'"$WORK"'"
  case $r in J) P=JP; FB="SC TC KR";; SC) P=SC; FB="TC JP KR";; TC) P=TC; FB="SC JP KR";; K) P=KR; FB="TC SC JP";; esac
  FBP=$(for x in $FB; do printf "%s:" "$W/NotoSans$x-$w.ttf"; done)
  case $st in *Italic) SL=1;; *) SL=0;; esac
  mkdir -p "'"$DIST"'/$r"
  REGION=$r SLANT=$SL FALLBACK=$FBP python3 "'"$S"'/merge_cjk.py" "$W/lig-$st.ttf" "$W/NotoSans$P-$w.ttf" "$W/NotoSansKR-$w.ttf" \
    "'"$DIST"'/$r/SteleCode$r-$st.ttf" "Stele Code $r" | tail -1'
echo "done: $DIST"
