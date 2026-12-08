import sys, copy
from fontTools.ttLib import TTFont, newTable
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
import pathops

SRC, OUT = sys.argv[1], sys.argv[2]
import os
OV = int(os.environ.get('OV','40')); IN = int(os.environ.get('IN','40'))  # connecting pieces overlap the neighbouring cell a little, like Fira Code, so no hairline gap shows
f = TTFont(SRC); gs = f.getGlyphSet(); W = 1200

# --- Italic: every piece is designed upright, then slanted like Obel's own italic ---
# Obel's italic symbols are its upright ones skewed by the italic angle about a fixed height, so we read the
# italic glyphs back upright (measurements and borrowed outlines alike), build as usual, and skew on the way out.
import math
from fontTools.pens.recordingPen import DecomposingRecordingPen
SK = math.tan(math.radians(-f['post'].italicAngle)); SKC = 0.0
if SK:
    from fontTools.pens.boundsPen import BoundsPen as _BP
    _bp = _BP(gs); gs['bar'].draw(_bp); _b = _bp.bounds        # '|' is centred in the cell when upright
    SKC = (_b[0]+_b[2])/2 - SK*(_b[1]+_b[3])/2 - W/2
    class _Upright:
        def __init__(self, g): self.g, self.width = g, g.width
        def draw(self, pen):
            rp = DecomposingRecordingPen(_orig); self.g.draw(rp)
            rp.replay(TransformPen(pen, (1, 0, -SK, 1, -SKC, 0)))
    class _UprightSet:
        def __getitem__(self, n): return _Upright(_orig[n])
        def __contains__(self, n): return n in _orig
        def keys(self): return _orig.keys()
    _orig = gs; gs = _UprightSet()
    print(f'italic: skew {SK:.4f}, offset {SKC:.1f}')

def P(name, dx=0):
    p = pathops.Path(); pen = p.getPen(glyphSet=gs)
    gs[name].draw(TransformPen(pen, (1,0,0,1,dx,0)) if dx else pen); return p
def R(x0,y0,x1,y1):
    p = pathops.Path(); pen = p.getPen()
    pen.moveTo((x0,y0)); pen.lineTo((x1,y0)); pen.lineTo((x1,y1)); pen.lineTo((x0,y1)); pen.closePath(); return p
def U(*ps):
    out = pathops.Path()
    for p in ps: out = pathops.op(out, p, pathops.PathOp.UNION)
    return out
def D(a,b): return pathops.op(a,b,pathops.PathOp.DIFFERENCE)

# --- measurements taken from Obel itself ---
def bounds(n):
    from fontTools.pens.boundsPen import BoundsPen
    bp = BoundsPen(gs); gs[n].draw(bp); return bp.bounds
def bars(n, x):
    s = pathops.op(P(n), R(x-1,-1000,x+1,3000), pathops.PathOp.INTERSECTION)
    from fontTools.pens.recordingPen import RecordingPen
    rp = RecordingPen(); s.draw(rp); out=[]; cur=[]
    for op,a in rp.value:
        if op in ('moveTo','lineTo','qCurveTo','curveTo'): cur += list(a)
        if op in ('closePath','endPath'):
            if cur: out.append((round(min(p[1] for p in cur)), round(max(p[1] for p in cur)))); cur=[]
    return sorted(out)
hy = bounds('hyphen');   HY = bars('arrowright', 150)[0]          # single shaft = hyphen height
EQ = bars('equal', 600); DB = bars('arrowdblright', 150)          # '=' bars / '⇒' bars
eqx = bounds('equal')
print('hyphen', hy, 'shaft', HY, 'eq', EQ, 'dbl', DB)

new = {}
def add(name, path):
    new[name] = path
def hbar(x0, y0, x1, y1):
    # only the small overhang into the neighbouring cell is slimmed; bars that are drawn across cells on purpose (≠, ≢) stay full
    lo = 0 if -OV <= x0 < 0 else x0; hi = W if W < x1 <= W+OV else x1
    parts=[R(lo, y0, hi, y1)]
    if lo != x0: parts.append(R(x0, y0+IN, 0, y1-IN))
    if hi != x1: parts.append(R(W, y0+IN, x1, y1-IN))
    return U(*parts)
def shaft(y, x0, x1): return U(*[hbar(x0,a,x1,b) for a,b in y]) if isinstance(y,list) else hbar(x0,y[0],x1,y[1])

# single-line shafts (hyphen height)
add('sh.s', hbar(hy[0], HY[0], W+OV, HY[1])); add('sh.m', hbar(-OV, HY[0], W+OV, HY[1])); add('sh.e', hbar(-OV, HY[0], hy[2], HY[1]))
add('arr.r', U(P('arrowright'), hbar(-OV, HY[0], W/2, HY[1])))
add('arr.l', U(P('arrowleft'),  hbar(W/2, HY[0], W+OV, HY[1])))
# double-line shafts (⇒ bars)
def hslices(path, y0, y1):
    from fontTools.pens.recordingPen import RecordingPen
    s = pathops.op(path, R(-9e3, y0, 9e3, y1), pathops.PathOp.INTERSECTION)
    rp = RecordingPen(); s.draw(rp); out=[]; cur=[]
    for op,a in rp.value:
        if op in ('moveTo','lineTo','qCurveTo','curveTo'): cur += list(a)
        if op in ('closePath','endPath'):
            if cur: out.append((min(p[0] for p in cur), max(p[0] for p in cur))); cur=[]
    return out
def spread_dbl(name):
    src = P(name); mid = (DB[0][1] + DB[1][0]) / 2          # split line between ⇒'s two bars
    dlo = EQ[0][0] - DB[0][0]; dhi = EQ[1][1] - DB[1][1]   # how far each half must move to land on the '=' bars
    lo = pathops.op(src, R(-9e3,-9e3,9e3,mid), pathops.PathOp.INTERSECTION)
    hi = pathops.op(src, R(-9e3,mid,9e3,9e3), pathops.PathOp.INTERSECTION)
    def mv(p, dy):
        q = pathops.Path(); p.draw(TransformPen(q.getPen(), (1,0,0,1,0,dy))); return q
    # close the gap by extending the arms' straight edges until they meet, so the tip stays pointed
    (xa, xb), = [max(hslices(src, mid-1, mid+1), key=lambda t:t[1]-t[0])]
    def edge_x(y, which):
        sl = max(hslices(src, y-1, y+1), key=lambda t:t[1])   # rightmost piece = the chevron
        return sl[0] if which=='in' else sl[1]
    k = 40
    def apex(which, x0):
        sl_lo = (x0 - edge_x(mid-k, which))/k    # dx per dy going up, lower arm
        sl_hi = (x0 - edge_x(mid+k, which))/k    # dx per dy going down, upper arm
        y1, y2 = mid+dlo, mid+dhi                # lower arm: x = x0 + sl_lo*(y-y1); upper: x = x0 + sl_hi*(y2-y)
        y = (sl_hi*y2 + sl_lo*y1)/(sl_lo+sl_hi) if (sl_lo+sl_hi) else (y1+y2)/2
        return (x0 + sl_lo*(y-y1), y)
    ao, ai = apex('out', xb), apex('in', xa)
    p = pathops.Path(); pen = p.getPen()
    pen.moveTo((xa, mid+dlo)); pen.lineTo((xb, mid+dlo)); pen.lineTo(ao); pen.lineTo((xb, mid+dhi)); pen.lineTo((xa, mid+dhi)); pen.lineTo(ai); pen.closePath()
    p = pathops.op(p, pathops.Path(), pathops.PathOp.UNION)
    return U(mv(lo, dlo), mv(hi, dhi), p)
add('dbl.s', shaft(EQ, eqx[0], W+OV)); add('dbl.m', shaft(EQ, -OV, W+OV)); add('dbl.e', shaft(EQ, -OV, eqx[2]))
add('dbl.r', U(spread_dbl('arrowdblright'), shaft(EQ, -OV, W/2)))
add('dbl.l', U(spread_dbl('arrowdblleft'),  shaft(EQ, W/2, W+OV)))
# '=' runs (= bars)
add('eq.s', shaft(EQ, eqx[0], W+OV)); add('eq.m', shaft(EQ, -OV, W+OV)); add('eq.e', shaft(EQ, -OV, eqx[2]))
# two-cell comparison ligatures: first cell empty spacer, second cell draws across both
for n in ('le.1','ge.1','ne.1'): add(n, pathops.Path())
from fontTools.pens.transformPen import TransformPen as TP
def Pxf(name, m):
    p = pathops.Path(); gs[name].draw(TP(p.getPen(glyphSet=gs), m)); return p
lb = bounds('lessequal'); cx=(lb[0]+lb[2])/2; SX=1.45
for nm,src in (('le.2','lessequal'),('ge.2','greaterequal')):
    full = Pxf(src,(SX,0,0,1,-cx*SX,0))
    LEB = bars('lessequal', 600)[0]                    # the bottom bar of ≤ (per weight)
    chev = pathops.op(full, R(-3000,LEB[1]+20,3000,3000), pathops.PathOp.INTERSECTION)
    bar  = R(-(cx-lb[0])*SX, LEB[0], (lb[2]-cx)*SX, LEB[1])
    add(nm, U(chev, bar))
TR = bars('equivalence', 600)
add('tr.s', shaft(TR, eqx[0], W+OV)); add('tr.m', shaft(TR, -OV, W+OV)); add('tr.e', shaft(TR, -OV, eqx[2]))
for n in ('nn.1','nn.2'): add(n, pathops.Path())
nx = (bounds('notequal')[0]+bounds('notequal')[2])/2
slash = D(P('notequal', dx=-nx), shaft(EQ, -W, W))
add('ne.2', U(slash, shaft(EQ, eqx[0]-W, eqx[2])))
def slash_hull(dx):
    # the slash of Obel's ≠, rebuilt whole: take the parts outside the bars and wrap them in a convex hull
    frag = pathops.op(Pxf('notequal',(1,0,0,1,dx,0)), U(R(-9e3,-9e3,9e3,EQ[0][0]), R(-9e3,EQ[1][1],9e3,9e3)), pathops.PathOp.INTERSECTION)
    from fontTools.pens.recordingPen import RecordingPen
    rp=RecordingPen(); frag.draw(rp); pts=[pt for op,a in rp.value for pt in a]
    pts=sorted(set((round(x,2),round(y,2)) for x,y in pts))
    def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];up=[]
    for p in pts:
        while len(lo)>=2 and cross(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up)>=2 and cross(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    hull=lo[:-1]+up[:-1]
    out=pathops.Path(); pen=out.getPen(); pen.moveTo(hull[0])
    for p in hull[1:]: pen.lineTo(p)
    pen.closePath(); return out
def long_slash(dx, ybot, ytop):
    ne = Pxf('notequal',(1,0,0,1,dx,0))
    def centre(y):
        xs = hslices(ne, y-1, y+1); return (min(a for a,b in xs)+max(b for a,b in xs))/2, max(b-a for a,b in xs)
    (x1,_),(x2,_) = centre(EQ[0][0]-60), centre(EQ[1][1]+60)
    slope = (x2-x1)/((EQ[1][1]+60)-(EQ[0][0]-60))
    _, wh = centre((EQ[0][1]+EQ[1][0])/2)          # horizontal stroke width, between the bars
    ym = (EQ[0][0]+EQ[1][1])/2; xm = x1 + slope*(ym-(EQ[0][0]-60))
    xb = xm + slope*(ybot-ym); xt = xm + slope*(ytop-ym)
    p = pathops.Path(); pen = p.getPen()
    pen.moveTo((xb-wh/2,ybot)); pen.lineTo((xb+wh/2,ybot)); pen.lineTo((xt+wh/2,ytop)); pen.lineTo((xt-wh/2,ytop)); pen.closePath()
    return p
over = EQ[0][0] - bounds('notequal')[1]           # how far Obel's ≠ slash reaches past its bars
slash3 = long_slash(-nx-W/2, TR[0][0]-over, TR[2][1]+over)
add('nn.3', U(slash3, shaft(TR, eqx[0]-2*W, eqx[2])))

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ext_glyphs.py'), encoding='utf-8').read())
PATTERNS = [
 ['sh.s','arr.r'], ['sh.s','sh.m','arr.r'], ['sh.s','sh.m','sh.m','arr.r'],
 ['arr.l','sh.e'], ['arr.l','sh.m','sh.e'], ['arr.l','sh.m','sh.m','sh.e'],
 ['arr.l','sh.m','arr.r'], ['arr.l','sh.m','sh.m','arr.r'],
 ['dbl.s','dbl.r'], ['dbl.s','dbl.m','dbl.r'], ['dbl.s','dbl.m','dbl.m','dbl.r'],
 ['dbl.l','dbl.m','dbl.e'], ['dbl.l','dbl.m','dbl.m','dbl.e'],
 ['dbl.l','dbl.m','dbl.r'], ['dbl.l','dbl.m','dbl.m','dbl.r'],
 ['eq.s','eq.e'], ['eq.s','eq.m','eq.e'], ['eq.s','eq.m','eq.m','eq.e'],
 ['tr.s','tr.m','tr.e'],
]
add('fz.sp', pathops.Path())
FUSED = []
for i, pat in enumerate(PATTERNS):
    n = len(pat); parts = []
    for k, g in enumerate(pat):
        q = pathops.Path(); new[g].draw(TransformPen(q.getPen(), (1,0,0,1,(k-(n-1))*W,0))); parts.append(q)
    name = f'fz.{i}'; add(name, U(*parts)); FUSED.append((pat, name))
# --- write glyphs ---
for name, path in new.items():
    pen = TTGlyphPen(None); path.draw(Cu2QuPen(TransformPen(pen, (1, 0, SK, 1, SKC, 0)) if SK else pen, 1.0, reverse_direction=False))
    g = pen.glyph(); f['glyf'][name] = g
    g.recalcBounds(f['glyf']) if g.numberOfContours else None
    f['hmtx'][name] = (W, g.xMin if g.numberOfContours else 0)
order = list(f['glyf'].glyphOrder)
f.setGlyphOrder(order); f['maxp'].numGlyphs = len(order)
if 'post' in f and f['post'].formatType == 2: f['post'].extraNames = []

FEA = r"""
@DBS = [dbl.s dbl.m dbl.e];
lookup heads {
  sub hyphen greater' by arr.r;
  sub less' hyphen by arr.l;
  sub equal greater' by dbl.r;
  sub less' equal equal by dbl.l;
  sub less' equal greater by dbl.l;
} heads;
lookup dbl_rtl {
  rsub equal' [dbl.r dbl.m] by dbl.m;
} dbl_rtl;
lookup dbl_ltr {
  sub [dbl.l dbl.m] equal' by dbl.m;
} dbl_ltr;
lookup dbl_ends {
  sub [dbl.l dbl.m dbl.s] dbl.m' [dbl.r dbl.m] by dbl.m;
  sub [dbl.l dbl.m dbl.s] dbl.m' by dbl.e;
  sub dbl.m' [dbl.r dbl.m] by dbl.s;
} dbl_ends;
lookup cmp {
  ignore sub less less' equal; ignore sub less' equal equal; ignore sub greater greater' equal;
  sub less' equal by le.1;
  ignore sub greater' equal equal;
  sub greater' equal by ge.1;
  ignore sub exclam' equal equal;
  sub exclam' equal by ne.1;
} cmp;
lookup cmp2 {
  sub le.1 equal' by le.2;
  sub ge.1 equal' by ge.2;
  sub ne.1 equal' by ne.2;
} cmp2;
lookup hy_rtl { rsub hyphen' [arr.r sh.m] by sh.m; } hy_rtl;
lookup hy_ltr { sub [arr.l sh.m] hyphen' by sh.m; } hy_ltr;
lookup hy_ends {
  sub [arr.l sh.m sh.s] sh.m' [arr.r sh.m] by sh.m;
  sub [arr.l sh.m sh.s] sh.m' by sh.e;
  sub sh.m' [arr.r sh.m] by sh.s;
} hy_ends;
lookup nn1 { ignore sub exclam' equal equal equal; sub exclam' equal equal by nn.1; } nn1;
lookup nn2 { sub nn.1 equal' equal by nn.2; } nn2;
lookup nn3 { sub nn.2 equal' by nn.3; } nn3;
lookup tri1 { ignore sub equal equal' equal equal; ignore sub equal' equal equal equal; sub equal' equal equal by tr.s; } tri1;
lookup tri2 { sub tr.s equal' equal by tr.m; } tri2;
lookup tri3 { sub tr.m equal' by tr.e; } tri3;
lookup eqrun {
  sub [equal eq.s eq.m] equal' equal by eq.m;
  sub [equal eq.s eq.m] equal' by eq.e;
  sub equal' equal by eq.s;
} eqrun;
feature calt {
  lookup heads; lookup dbl_rtl; lookup dbl_ltr; lookup dbl_ends; lookup cmp; lookup cmp2; lookup hy_rtl; lookup hy_ltr; lookup hy_ends; lookup nn1; lookup nn2; lookup nn3; lookup tri1; lookup tri2; lookup tri3; lookup eqrun;
} calt;
"""


exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ext_fea.py'), encoding='utf-8').read())
FUSE_FEA = "lookup fuse_last {\n" + "".join(f"  sub {' '.join(p[:-1])} {p[-1]}' by {nm};\n" for p,nm in sorted(FUSED,key=lambda t:-len(t[0]))) + "} fuse_last;\n"
FUSE_FEA += "lookup fuse_sp {\n" + "".join(f"  sub {p[i]}' {' '.join(p[i+1:-1])} {nm} by fz.sp;\n".replace("  "," ").replace("' "+" ","' ") for p,nm in sorted(FUSED,key=lambda t:-len(t[0])) for i in range(len(p)-1)) + "} fuse_sp;\n"
FEA = FEA.replace("feature calt {", FUSE_FEA + "feature calt {").replace("lookup eqrun;\n} calt;", "lookup eqrun; lookup fuse_last; lookup fuse_sp;\n} calt;")

# --- build calt in a scratch copy, then splice into Obel's own GSUB (keeps ss01 masking etc.) ---
import io
buf=io.BytesIO(); f.save(buf); buf.seek(0)
tmp=TTFont(buf); del tmp['GSUB']
addOpenTypeFeaturesFromString(tmp, FEA, tables=['GSUB'])
g0=f['GSUB'].table; g1=tmp['GSUB'].table
off=len(g0.LookupList.Lookup)
def shift(obj, seen=None):
    if seen is None: seen=set()
    if id(obj) in seen: return
    seen.add(id(obj))
    if hasattr(obj,'LookupListIndex') and hasattr(obj,'SequenceIndex'):
        obj.LookupListIndex += off
    if isinstance(obj,(list,tuple)):
        for x in obj: shift(x,seen)
    elif hasattr(obj,'__dict__'):
        for k,v in vars(obj).items():
            if k.startswith('_'): continue
            if isinstance(v,(list,tuple)) or hasattr(v,'__dict__'): shift(v,seen)
for lk in g1.LookupList.Lookup: shift(lk)
g0.LookupList.Lookup += g1.LookupList.Lookup; g0.LookupList.LookupCount=len(g0.LookupList.Lookup)
calt=[r for r in g1.FeatureList.FeatureRecord if r.FeatureTag=='calt'][0]
calt.Feature.LookupListIndex=[i+off for i in calt.Feature.LookupListIndex]
recs=g0.FeatureList.FeatureRecord; old=list(recs)
recs.append(calt)
newrecs=sorted(recs,key=lambda r:r.FeatureTag); remap={id(r):i for i,r in enumerate(newrecs)}
idx_old={i:remap[id(r)] for i,r in enumerate(old)}
g0.FeatureList.FeatureRecord=newrecs; g0.FeatureList.FeatureCount=len(newrecs)
ci=remap[id(calt)]
for sr in g0.ScriptList.ScriptRecord:
    lss=[sr.Script.DefaultLangSys]+[l.LangSys for l in sr.Script.LangSysRecord]
    for ls in lss:
        if ls is None: continue
        ls.FeatureIndex=sorted([idx_old[i] for i in ls.FeatureIndex]+[ci]); ls.FeatureCount=len(ls.FeatureIndex)
f.save(OUT); print('saved',OUT,'glyphs',len(f.getGlyphOrder()),'lookups',len(g0.LookupList.Lookup))
