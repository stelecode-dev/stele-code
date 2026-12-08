# ===== extension: the rest of the Fira-style ligatures, built from Obel's own outlines =====
cmapO = f.getBestCmap()
def gn(ch): return cmapO[ord(ch)]
def mv2(path, dx=0, dy=0):
    q = pathops.Path(); path.draw(TransformPen(q.getPen(), (1,0,0,1,dx,dy))); return q
def G(ch, dx=0, dy=0): return mv2(P(gn(ch)), dx, dy)
def vc(name): b = bounds(name); return (b[1]+b[3])/2
EQC = (EQ[0][0]+EQ[1][1])/2                 # '=' centre (math axis)
HYC = (HY[0]+HY[1])/2
EMPTY = pathops.Path()
import math
HEAD = os.environ.get('HEAD', 'big'); HSCALE = float(os.environ.get('HEADSCALE', '1.35'))
def mirror(p):
    q = pathops.Path(); p.draw(TransformPen(q.getPen(), (-1,0,0,1,W,0))); return q
# Obel's arrowhead, measured per weight from its own '→' (points: 3 = back-lower, 4 = back-top, 5 = tip-top)
from fontTools.pens.recordingPen import DecomposingRecordingPen as _DRP
_rp = _DRP(gs); gs['arrowright'].draw(_rp); _ap = [a[-1] for op, a in _rp.value if a]
AR_TIP, AR_YO, AR_XB, AR_TOP = _ap[5][0], _ap[5][1], _ap[4][0], _ap[4][1]
AR_SL = (AR_TIP - AR_XB) / (AR_TOP - AR_YO)
AR_TH = (AR_TIP - AR_SL*(_ap[3][1] - AR_YO)) - _ap[3][0]
AR_BOT = bounds('arrowright')[1]
def shaft_end(cy_off=None):
    # where a shaft must stop to sit fully inside the arrowhead's solid tip (no notch, no poke-through)
    h = (HY[1]-HY[0])/2; yo = AR_YO - HYC; xin = AR_TIP + AR_SL*yo - AR_TH
    inner = xin + AR_SL*h; outer = AR_TIP - AR_SL*max(0, h - yo)
    return (inner + outer)/2
def chev_param(s, cy, with_shaft_to=None):
    # the arrowhead with its arms lengthened by s, the stroke kept as thick as Obel's
    TIP, SL, TH = AR_TIP, AR_SL, AR_TH
    yo = cy + (AR_YO - HYC)                        # where the outer edge reaches the tip
    ytop = cy + s*(AR_TOP - HYC); xback = TIP - SL*(ytop - yo)
    xin_c = TIP - SL*(cy - yo) - TH                # inner corner on the centre line
    up = [(TIP, yo), (xback, ytop), (xback, ytop - TH/SL), (xin_c, cy), (TIP, cy)]
    lo = [(x, 2*cy - y) for x, y in up]
    def poly(pts):
        q = pathops.Path(); pen = q.getPen(); pen.moveTo(pts[0]); [pen.lineTo(p) for p in pts[1:]]; pen.closePath(); return q
    return U(poly(up), poly(lo))
# wave pieces (~~>  <~~  ~~): one sine period per cell, Obel's tilde amplitude and stroke, centred on the arrow axis
WST = 166/161*(HY[1]-HY[0]); tb = bounds('asciitilde'); WAMP = (tb[3]-tb[1]-WST)/2
def wave(x0, x1, n=64):
    pts_c = [(x0 + (x1-x0)*i/n) for i in range(n+1)]
    def yc(x): return HYC + WAMP*math.sin(2*math.pi*x/W)
    def dy(x): return WAMP*2*math.pi/W*math.cos(2*math.pi*x/W)
    top, bot = [], []
    for x in pts_c:
        d = dy(x); nrm = math.hypot(1, d); ox, oy = -d/nrm*WST/2, 1/nrm*WST/2
        top.append((x+ox, yc(x)+oy)); bot.append((x-ox, yc(x)-oy))
    pts = top + bot[::-1]
    q = pathops.Path(); pen = q.getPen(); pen.moveTo(pts[0]); [pen.lineTo(p) for p in pts[1:]]; pen.closePath()
    q = pathops.op(q, R(x0, -9e3, x1, 9e3), pathops.PathOp.INTERSECTION)   # cut the ends square
    return pathops.op(q, pathops.Path(), pathops.PathOp.UNION)
add('wv.s', wave(tb[0], W+OV)); add('wv.m', wave(-OV, W+OV)); add('wv.e', wave(-OV, tb[2]))
if HEAD == 'big':
    big_r = chev_param(HSCALE, HYC)
    add('arr.r', U(big_r, hbar(-OV, HY[0], shaft_end(), HY[1])))
    add('arr.l', mirror(new['arr.r']))
    KDB = (EQ[1][1]-EQC + 240) / (AR_TOP-HYC)        # double heads: arms reach well past the '=' bars
    big_dr = chev_param(KDB*HSCALE/1.35*1.15, EQC)
    def segmid_p(path, y):
        xs = hslices(path, y-1, y+1); s_ = max(xs, key=lambda t: t[1]); return (s_[0]+s_[1])/2
    add('dbl.r', U(big_dr, *[hbar(-OV, a, segmid_p(big_dr, (a+b)/2), b) for a,b in EQ]))
    add('dbl.l', mirror(new['dbl.r']))

def tighten_paths(seq, gap=100, dy=None):
    # pull the glyphs of a sequence towards each other: every ink gap becomes at most `gap`, the group stays centred
    dy = dy or {}; n = len(seq); bx = [bounds(gn(c)) for c in seq]
    lefts = [i*W+bx[i][0] for i in range(n)]; rights = [i*W+bx[i][2] for i in range(n)]
    widths = [bx[i][2]-bx[i][0] for i in range(n)]
    # narrow marks (| : . ; !) keep a visible gap of about 1.4x their own width; joins (negative gap) are left as asked
    ng = [min(lefts[i+1]-rights[i], gap if (gap < 0 or min(widths[i], widths[i+1]) > 350) else max(gap, 1.4*min(widths[i], widths[i+1]))) for i in range(n-1)]
    x = (lefts[0]+rights[-1])/2 - (sum(widths)+sum(ng))/2; out = []
    for i in range(n):
        out.append(G(seq[i], x-lefts[i], dy.get(i, 0))); x += widths[i] + (ng[i] if i < n-1 else 0)
    return out
SPECS = []
def spec(seq, paths): SPECS.append((seq, paths))
def tighten(seq, gap=100, dy=None): spec(seq, tighten_paths(seq, gap, dy))

colon_dy = EQC - vc('colon'); period_dy = EQC - vc('period'); ast_dy = vc('less') - vc('asterisk')
g = 100
for s in ['||','|||']: tighten(s, 520)
for s in ['::',':::','..','...',';;','//','///','**','##','###','####','&&','!!','??','%%',
          '<<','>>','<<<','>>>','/*','*/','.?','?.','..<','..^','..=','^=','?=','&&=','??=','**=','//=','=!=',
          '~@','<$','$>','<$>','<+','+>','<+>','|>>','<<|','#?','#:','#!','#=','#_','#_(']:
    tighten(s, g)
for s in ['#{','#[','#(',']#']: tighten(s, -60)
for s in ['[|','|]','{|','|}']: tighten(s, 40)
tighten('<|>', 40)
for s in ['</','/>','</>']: tighten(s, -120)
for s in ['++','+++']: tighten(s, -20)
tighten('www', -60)
for s in ['~-','-~']: tighten(s, -20)
tighten('<>', -30)
ah = bounds('asterisk')[3]-bounds('asterisk')[1]
tighten('***', g, {0: -ah*0.12, 1: ah*0.18, 2: -ah*0.12})      # *** : the middle star sits higher
for s in ['<*','*>','<*>']: tighten(s, g, {i: ast_dy for i,c in enumerate(s) if c == '*'})
for s in [':=','::=','=:','=:=',':=:',':>','<:',':<','>:']: tighten(s, g, {i: colon_dy for i,c in enumerate(s) if c == ':'})
for s in ['.=','.-']: tighten(s, g, {0: period_dy})
def slice_w(name, y):
    xs = hslices(P(name), y-1, y+1); return max(b-a for a,b in xs) if xs else 0
sb = bounds('slash')
tighten('\\/', -slice_w('slash', sb[1]+15))
tighten('/\\', -slice_w('slash', sb[3]-15))
# triangles: built like Fira's, from Obel's own chevron plus a bar closing its open side, centred over the two cells
TRI_H, TRI_W = 1250, 1000
def tri(side):
    # an outline triangle drawn with the stroke of Obel's |, as tall as the arrowheads, centred on the cell boundary
    t = bounds('bar')[2] - bounds('bar')[0]
    Ht, Wt, c = TRI_H, TRI_W, EQC
    if side == 'l': A, B, C = (-Wt/2, c), (Wt/2, c+Ht/2), (Wt/2, c-Ht/2)
    else:           A, B, C = (Wt/2, c), (-Wt/2, c-Ht/2), (-Wt/2, c+Ht/2)
    import math
    a, b, cc = math.dist(B, C), math.dist(A, C), math.dist(A, B); per = a+b+cc
    I = ((a*A[0]+b*B[0]+cc*C[0])/per, (a*A[1]+b*B[1]+cc*C[1])/per)
    area = abs((B[0]-A[0])*(C[1]-A[1]) - (C[0]-A[0])*(B[1]-A[1]))/2; r = 2*area/per; k = (r - t)/r
    inner = [(I[0]+(p[0]-I[0])*k, I[1]+(p[1]-I[1])*k) for p in (A, B, C)]
    def poly(pts):
        q = pathops.Path(); pen = q.getPen(); pen.moveTo(pts[0]); [pen.lineTo(p) for p in pts[1:]]; pen.closePath(); return q
    return D(U(poly([A, B, C])), U(poly(inner)))
TRI_L, TRI_R = tri('l'), tri('r')
th = TRI_W/2
bxc0 = (bounds('bar')[0]+bounds('bar')[2])/2; GAPB, STEP = 330, 540
def barat(abs_x, cell): return G('|', abs_x - (cell*W + bxc0))
spec('<|', [EMPTY, TRI_L]);  spec('|>', [EMPTY, TRI_R])
spec('<||',  [EMPTY, TRI_L, barat(W+th+GAPB, 2)])
spec('<|||', [EMPTY, TRI_L, barat(W+th+GAPB, 2), barat(W+th+GAPB+STEP, 3)])
spec('||>',  [barat(2*W-th-GAPB, 0), EMPTY, TRI_R])
spec('|||>', [barat(3*W-th-GAPB-STEP, 0), barat(3*W-th-GAPB, 1), EMPTY, TRI_R])

# 0xFF: the x between 0 and a hex digit becomes Obel's ×
add('x.hex', P('multiply'))
# connected underscores
ub = bounds('underscore')
add('us.s', hbar(ub[0], ub[1], W+OV, ub[3])); add('us.m', hbar(-OV, ub[1], W+OV, ub[3])); add('us.e', hbar(-OV, ub[1], ub[2], ub[3]))
add('gt.cm', G('>', -(bounds('greater')[0] - 60)))   # '>' pulled onto the line, for '-->' as a comment close

# arrow tails, through-heads, nested heads, bars (⊢ ⊣ ⊨ ⫤ ↦)
def seg_mid(name, y, side):
    xs = hslices(P(name), y-1, y+1)
    s = max(xs, key=lambda t: t[1]) if side == 'right' else min(xs, key=lambda t: t[0]); return (s[0]+s[1])/2
def chevron(name, side):
    # just the arrowhead of Obel's → / ←, without the shaft
    src = P(name)
    arm = pathops.op(src, R(-9e3, HY[1]+20, 9e3, 9e3), pathops.PathOp.INTERSECTION)
    ab = arm.bounds
    if side == 'r':
        xc = ab[0]; xi = min(a for a,b in hslices(src, HY[1]+5, HY[1]+7))
        return D(pathops.op(src, R(xc, -9e3, 9e3, 9e3), pathops.PathOp.INTERSECTION), R(xc-1, HY[0]-1, xi, HY[1]+1))
    xc = ab[2]; xi = max(b for a,b in hslices(src, HY[1]+5, HY[1]+7))
    return D(pathops.op(src, R(-9e3, -9e3, xc, 9e3), pathops.PathOp.INTERSECTION), R(xi, HY[0]-1, xc+1, HY[1]+1))
if HEAD == 'big':
    CH_R = chev_param(HSCALE, HYC); CH_L = mirror(CH_R)
else:
    CH_R, CH_L = chevron('arrowright','r'), chevron('arrowleft','l')
TIP_R, TIP_L = CH_R.bounds[2], CH_L.bounds[0]
# <!-- (Fira style): '<' becomes a left arrowhead whose shaft runs up to the '!', the line restarts after it
CM_GAP, CM_TIP = 100, 200
exb = bounds('exclam')
add('lt.cm', U(mv2(CH_L, CM_TIP - TIP_L), hbar(CM_TIP + (AR_TIP - shaft_end()), HY[0], W + exb[0] - CM_GAP, HY[1])))
add('cm.l1', EMPTY)
add('cm.l2', hbar(exb[2] + CM_GAP - 2*W, HY[0], bounds('hyphen')[2], HY[1]))
add('cm.l3', hbar(exb[2] + CM_GAP - 3*W, HY[0], bounds('hyphen')[2], HY[1]))   # <!---
Dh = max(380, AR_TH + 140)                                  # distance between nested chevrons
TR_X, TL_X = 800, 400                      # where a tail chevron's point sits in its cell
TR_CH, TL_CH = mv2(CH_R, TR_X - TIP_R), mv2(CH_L, TL_X - TIP_L)
def segmid_path(path, y, side):
    xs = hslices(path, y-1, y+1)
    s_ = max(xs, key=lambda t: t[1]) if side == 'right' else min(xs, key=lambda t: t[0]); return (s_[0]+s_[1])/2
add('tail.r', U(TR_CH, hbar(segmid_path(TR_CH, HYC, 'right'), HY[0], W+OV, HY[1])))
add('tail.l', U(TL_CH, hbar(-OV, HY[0], segmid_path(TL_CH, HYC, 'left'), HY[1])))
add('arr.rc', U(new['arr.r'], hbar(W/2, HY[0], W+OV, HY[1])))
add('arr.lc', U(new['arr.l'], hbar(-OV, HY[0], W/2, HY[1])))
def vstretch(p, k):
    q = pathops.Path(); p.draw(TransformPen(q.getPen(), (1,0,0,k,0,HYC*(1-k)))); return q
KD = ((bounds('arrowdblright')[3]-bounds('arrowdblright')[1]) + (EQ[1][1]-DB[1][1]) - (EQ[0][0]-DB[0][0])) / (CH_R.bounds[3]-CH_R.bounds[1])
CHD_R, CHD_L = vstretch(CH_R, KD), vstretch(CH_L, KD)     # chevrons as tall as the double-arrow heads
if HEAD == 'big':
    CHD_R = chev_param(KDB*HSCALE/1.35*1.15, HYC); CHD_L = mirror(CHD_R)
TRD_CH, TLD_CH = mv2(CHD_R, TR_X - TIP_R), mv2(CHD_L, TL_X - TIP_L)
add('tail.dr', U(TRD_CH, *[hbar(segmid_path(TRD_CH, (a+b)/2, 'right'), a, W+OV, b) for a,b in EQ]))
add('tail.dl', U(TLD_CH, *[hbar(-OV, a, segmid_path(TLD_CH, (a+b)/2, 'left'), b) for a,b in EQ]))
add('nest.rd',  mv2(CHD_R, Dh - W)); add('nest.ld', mv2(CHD_L, W - Dh))
add('nest.rtd', mv2(CHD_R, (W + TR_X - Dh) - TIP_R)); add('nest.ltd', mv2(CHD_L, (TL_X + Dh - W) - TIP_L))
add('nest.r',  mv2(CH_R, Dh - W))                              # ->>  =>>  second head just right of the first
add('nest.l',  mv2(CH_L, W - Dh))                              # <<-  <<=
add('nest.rt', mv2(CH_R, (W + TR_X - Dh) - TIP_R))             # >>-  >>=  feather just left of the tail
add('nest.lt', mv2(CH_L, (TL_X + Dh - W) - TIP_L))             # -<<  =<<
bb = bounds('bar'); bxc = (bb[0]+bb[2])/2
BAR = pathops.op(P('bar'), R(-9e3, AR_BOT, 9e3, AR_TOP), pathops.PathOp.INTERSECTION)   # bar trimmed to the arrow height
add('bar.l',  U(BAR, hbar(bxc, HY[0], W+OV, HY[1])))
add('bar.r',  U(BAR, hbar(-OV, HY[0], bxc, HY[1])))
BARF = P('bar')                                            # full-height | for Markdown table rules (|---|---|)
add('bar.c',  U(BARF, hbar(-OV, HY[0], W+OV, HY[1])))
add('bar.lf', U(BARF, hbar(bxc, HY[0], W+OV, HY[1])))
add('bar.rf', U(BARF, hbar(-OV, HY[0], bxc, HY[1])))
add('bar.ld', U(BAR, *[hbar(bxc, a, W+OV, b) for a,b in EQ]))
add('bar.rd', U(BAR, *[hbar(-OV, a, bxc, b) for a,b in EQ]))
# =/= : ≠ across three cells (/= uses the two-cell ≠)
for nme in ('ne3.1','ne3.2'): add(nme, EMPTY)
add('ne3.3', U(slash_hull(-nx-W/2), *[R(eqx[0]-2*W, a, eqx[2], b) for a,b in EQ]))

# glyphs for the generic specs
SPEC_NAMES = []
for i,(seq,paths) in enumerate(SPECS):
    names = []
    for k,p in enumerate(paths):
        nm = f'lg{i}.{k}'; add(nm, p); names.append(nm)
    SPEC_NAMES.append((seq, names))
