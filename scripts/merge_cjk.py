import sys, unicodedata
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib.tables._c_m_a_p import cmap_format_12
BASE, JP, KR, OUT, FAMILY = sys.argv[1:6]   # JP = the region's main CJK font (Noto Sans JP / SC / TC / KR)
import os
REGION = os.environ.get('REGION', 'J')          # J, SC, TC or K: picks the glyph-name prefix and the Windows code page
f = TTFont(BASE); W = 1200; FW = 2000
ocm = f.getBestCmap()
def wide(cp):
    try: return unicodedata.east_asian_width(chr(cp)) in ('W', 'F')
    except ValueError: return False
def halfkana(cp): return 0xFF61 <= cp <= 0xFF9F
HANGUL = lambda cp: 0x1100<=cp<=0x11FF or 0x3130<=cp<=0x318F or 0xA960<=cp<=0xA97F or 0xAC00<=cp<=0xD7FF
glyf, hmtx = f['glyf'], f['hmtx']
# SLANT=1: lean the CJK glyphs by the base font's italic angle, about the middle of the ideographic face
import os, math
SL = math.tan(math.radians(-f['post'].italicAngle)) if os.environ.get('SLANT') == '1' else 0.0; YC = 760
def lean(pen): return TransformPen(pen, (1, 0, SL, 1, -SL*YC, 0)) if SL else pen
added = {}
def take(src, cps, prefix, tag):
    gs = src.getGlyphSet(); scm = src.getBestCmap(); upm = src['head'].unitsPerEm; k = FW / upm
    n = 0
    for cp in cps:
        if cp in ocm or cp in added or cp not in scm: continue
        gname = scm[cp]; adv = src['hmtx'][gname][0] * k
        cell = W if halfkana(cp) else FW
        dx = (cell - adv) / 2                       # centre narrower glyphs (e.g. Hangul at 0.92em) in their cell
        name = f'{prefix}{cp:04X}'
        pen = TTGlyphPen(None)
        gs[gname].draw(TransformPen(lean(pen), (k, 0, 0, k, dx, 0)))   # decomposes components, keeps quadratic outlines
        g = pen.glyph(); glyf[name] = g
        if g.numberOfContours: g.recalcBounds(glyf)
        hmtx[name] = (cell, g.xMin if g.numberOfContours else 0)
        added[cp] = name; n += 1
    print(tag, 'added', n)
def take_half(src, cps, prefix, tag, margin=60):
    # ambiguous-width symbols go into a half-width cell (terminal-safe); wide ones are shrunk uniformly to fit
    from fontTools.pens.boundsPen import BoundsPen
    gs = src.getGlyphSet(); scm = src.getBestCmap(); k = FW / src['head'].unitsPerEm; n = 0
    for cp in cps:
        if cp in ocm or cp in added or cp not in scm: continue
        gname = scm[cp]; bp = BoundsPen(gs); gs[gname].draw(bp)
        if bp.bounds is None: continue
        if src['hmtx'][gname][0] / src['head'].unitsPerEm >= 0.9:
            continue                                   # drawn as a full-width symbol in Noto: leave it to the full-width pass
        x0, y0, x1, y1 = [v * k for v in bp.bounds]
        ink = x1 - x0; s = min(1.0, (W - 2 * margin) / ink) if ink > 0 else 1.0
        cy = (y0 + y1) / 2
        dx = W / 2 - (x0 + x1) / 2 * s           # centre the ink in the cell
        dy = cy - cy * s                          # shrink around the glyph's own vertical centre
        pen = TTGlyphPen(None)
        gs[gname].draw(TransformPen(lean(pen), (k * s, 0, 0, k * s, dx, dy)))
        name = f'{prefix}{cp:04X}'; g = pen.glyph(); glyf[name] = g
        if g.numberOfContours: g.recalcBounds(glyf)
        hmtx[name] = (W, g.xMin if g.numberOfContours else 0)
        added[cp] = name; n += 1
    print(tag, 'added', n)
jp = TTFont(JP); kr = TTFont(KR)
jcm = jp.getBestCmap(); kcm = kr.getBestCmap()
take(kr, sorted(c for c in kcm if HANGUL(c)), 'ko.', 'Hangul (Noto Sans KR)')
PFX = {'J': 'ja.', 'SC': 'sc.', 'TC': 'tc.', 'K': 'kh.'}[REGION]
take(jp, sorted(c for c in jcm if (wide(c) or halfkana(c)) and not HANGUL(c)), PFX, f'Kana/Han ({REGION})')
# Fallback: everyday characters of the other three languages (JIS X 0208, GB2312, Big5, KS X 1001) that the region's
# own font lacks come from the other Noto fonts, in the order given, so every build shows all four without gaps
def _dbcs(codec, leads, trails):
    out = set()
    for a in leads:
        for b in trails:
            try: out.add(ord(bytes([a, b]).decode(codec)))
            except (UnicodeDecodeError, TypeError): pass
    return out
COMMON = (_dbcs('euc_jp', range(0xA1, 0xFF), range(0xA1, 0xFF)) | _dbcs('gb2312', range(0xA1, 0xFF), range(0xA1, 0xFF))
          | _dbcs('big5', range(0xA1, 0xFA), list(range(0x40, 0x7F)) + list(range(0xA1, 0xFF)))
          | _dbcs('euc_kr', range(0xA1, 0xFF), range(0xA1, 0xFF)))
for fb in [p for p in os.environ.get('FALLBACK', '').split(':') if p]:
    fbf = TTFont(fb); fcm = fbf.getBestCmap()
    take(fbf, sorted(c for c in fcm if c in COMMON and (wide(c) or halfkana(c)) and not HANGUL(c)), 'fb.', f'fallback from {os.path.basename(fb)}')
def ambiguous(cp):
    ch = chr(cp)
    return unicodedata.east_asian_width(ch) == 'A' and not unicodedata.category(ch).startswith('M')
take_half(jp, sorted(c for c in jcm if ambiguous(c)), 'jh.', 'Ambiguous-width letters (half cell)')
take(jp, sorted(c for c in jcm if ambiguous(c)), PFX, 'Ambiguous-width symbols drawn full-width (full cell, like Firge Console)')
order = list(glyf.glyphOrder); f.setGlyphOrder(order); f['maxp'].numGlyphs = len(order)
# cmap: BMP into the existing format 4 tables, everything into a format 12 table
for t in f['cmap'].tables:
    if t.isUnicode() and t.format == 4:
        t.cmap.update({c: n for c, n in added.items() if c <= 0xFFFF})
full = dict(f.getBestCmap()); full.update(added)
t12 = [t for t in f['cmap'].tables if t.format == 12]
if not t12:
    t = cmap_format_12(12); t.platformID, t.platEncID, t.language, t.cmap = 3, 10, 0, {}; f['cmap'].tables.append(t); t12 = [t]
for t in t12: t.cmap = full
# Windows: declare Japanese and Korean code pages so the font is treated as a CJK font
os2 = f['OS/2']; os2.ulCodePageRange1 |= (1 << {'J': 17, 'SC': 18, 'TC': 20, 'K': 19}[REGION]) | (1 << 19)   # + Korean, since Hangul is in every build
for bit in (48, 49, 50, 52, 54, 56, 59):   # CJK symbols, hiragana, katakana, hangul jamo, CJK compat, hangul, CJK ideographs
    if bit < 32: os2.ulUnicodeRange1 |= 1 << bit
    elif bit < 64: os2.ulUnicodeRange2 |= 1 << (bit - 32)
f['post'].formatType = 2.0; f['post'].extraNames = []; f['post'].mapping = {}
# Names: the family becomes FAMILY (e.g. "Stele Code J"); credits keep Obel Mono and Noto Sans CJK, as the OFL requires
VERSION = os.environ.get('VERSION', '0.100')
PS = FAMILY.replace(' ', '')
COPY = ('Copyright 2026 The Stele Code Project Authors (https://stelecode.com). '
        'Based on Obel Mono: Copyright 2026 The Obel Mono Project Authors (https://typographic.systems). '
        "Noto Sans CJK: Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'.")
for rec in f['name'].names:
    s = rec.toUnicode()
    if rec.nameID == 0: rec.string = COPY
    elif rec.nameID in (1, 4, 16, 18): rec.string = s.replace('Obel Mono', FAMILY)
    elif rec.nameID == 3: rec.string = s.replace('ObelMono', PS).replace('1.004;TSYS', f'{VERSION};STLC')
    elif rec.nameID == 5: rec.string = f'Version {VERSION}; based on Obel Mono 1.004 and Noto Sans CJK'
    elif rec.nameID == 6: rec.string = s.replace('ObelMono', PS)
    elif rec.nameID == 8: rec.string = 'Stele Code Project'
    elif rec.nameID == 9: rec.string = 'Cody Collier (Obel Mono); Stele Code Project Authors (CJK merge, ligatures)'
    elif rec.nameID == 11: rec.string = 'https://stelecode.com'
f['head'].fontRevision = float(VERSION)
os2.achVendID = 'STLC'
f.save(OUT); print('saved', OUT, 'glyphs', len(order))
