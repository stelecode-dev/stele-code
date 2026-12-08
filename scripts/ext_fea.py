# ===== extension FEA =====
FEA = FEA.replace("""lookup heads {
  sub hyphen greater' by arr.r;
  sub less' hyphen by arr.l;
  sub equal greater' by dbl.r;
  sub less' equal equal by dbl.l;
  sub less' equal greater by dbl.l;
} heads;""", """lookup cm1 { ignore sub less' exclam hyphen hyphen hyphen hyphen; sub less' exclam hyphen hyphen by lt.cm; } cm1;
lookup cm2 { sub lt.cm exclam hyphen' hyphen by cm.l1; } cm2;
lookup cm3 { sub lt.cm exclam cm.l1 hyphen' hyphen by cm.l1; sub lt.cm exclam cm.l1 hyphen' by cm.l2; sub lt.cm exclam cm.l1 cm.l1 hyphen' by cm.l3; } cm3;
lookup cc1 { ignore sub [hyphen less exclam] hyphen' hyphen greater; sub hyphen' hyphen greater by sh.s; } cc1;
lookup cc2 { sub sh.s hyphen' greater by sh.e; } cc2;
lookup cc3 { sub sh.s sh.e greater' by gt.cm; } cc3;
lookup heads {
  sub asciitilde greater' by arr.r;
  sub less' asciitilde by arr.l;
  sub hyphen greater' hyphen by arr.rc;
  sub hyphen greater' by arr.r;
  sub hyphen less' hyphen by arr.lc;
  sub hyphen less' by tail.l;
  sub less' hyphen by arr.l;
  sub greater' hyphen by tail.r;
  ignore sub bar' hyphen hyphen; ignore sub hyphen hyphen bar';
  sub bar' hyphen by bar.l;
  sub hyphen bar' by bar.r;
  sub bar' equal by bar.ld;
  sub equal bar' by bar.rd;
  sub equal greater' by dbl.r;
  sub greater' equal greater by tail.dr;
  sub greater' equal equal by tail.dr;
  sub greater greater' equal by tail.dr;
  sub less less' equal by dbl.l;
  sub less' equal equal by dbl.l;
  sub less' equal greater by dbl.l;
  sub less' equal less by dbl.l;
  sub less' equal bar by dbl.l;
  sub equal less' by tail.dl;
} heads;
lookup wv_rtl { rsub asciitilde' [arr.r wv.m] by wv.m; } wv_rtl;
lookup wv_ltr { sub [arr.l wv.m] asciitilde' by wv.m; sub asciitilde' asciitilde by wv.m; } wv_ltr;
lookup wv_ends {
  sub [arr.l wv.m wv.s] wv.m' [arr.r wv.m] by wv.m;
  sub [arr.l wv.m wv.s] wv.m' by wv.e;
  sub wv.m' [arr.r wv.m] by wv.s;
} wv_ends;
lookup nest {
  sub arr.r greater' by nest.r;
  sub dbl.r greater' by nest.rd;
  sub less' arr.l by nest.l;
  sub less' dbl.l by nest.ld;
  sub tail.l less' by nest.lt;
  sub tail.dl less' by nest.ltd;
  sub greater' tail.r by nest.rt;
  sub greater' tail.dr by nest.rtd;
} nest;""")
rep = [("rsub equal' [dbl.r dbl.m] by dbl.m;", "rsub equal' [dbl.r dbl.m tail.dl bar.rd] by dbl.m;"),
       ("sub [dbl.l dbl.m] equal' by dbl.m;", "sub [dbl.l dbl.m tail.dr bar.ld] equal' by dbl.m;"),
       ("sub [dbl.l dbl.m dbl.s] dbl.m' [dbl.r dbl.m] by dbl.m;", "sub [dbl.l dbl.m dbl.s tail.dr bar.ld] dbl.m' [dbl.r dbl.m tail.dl bar.rd] by dbl.m;"),
       ("sub [dbl.l dbl.m dbl.s] dbl.m' by dbl.e;", "sub [dbl.l dbl.m dbl.s tail.dr bar.ld] dbl.m' by dbl.e;"),
       ("sub dbl.m' [dbl.r dbl.m] by dbl.s;", "sub dbl.m' [dbl.r dbl.m tail.dl bar.rd] by dbl.s;"),
       ("rsub hyphen' [arr.r sh.m] by sh.m;", "rsub hyphen' [arr.r sh.m tail.l bar.r bar.rf bar.c arr.rc arr.lc] by sh.m;"),
       ("sub [arr.l sh.m] hyphen' by sh.m;", "sub [arr.l sh.m tail.r bar.l bar.lf bar.c arr.rc arr.lc] hyphen' by sh.m;"),
       ("sub [arr.l sh.m sh.s] sh.m' [arr.r sh.m] by sh.m;", "sub [arr.l sh.m sh.s tail.r bar.l bar.lf bar.c arr.rc arr.lc] sh.m' [arr.r sh.m tail.l bar.r bar.rf bar.c arr.rc arr.lc] by sh.m;"),
       ("sub [arr.l sh.m sh.s] sh.m' by sh.e;", "sub [arr.l sh.m sh.s tail.r bar.l bar.lf bar.c arr.rc arr.lc] sh.m' by sh.e;"),
       ("sub sh.m' [arr.r sh.m] by sh.s;", "sub sh.m' [arr.r sh.m tail.l bar.r bar.rf bar.c arr.rc arr.lc] by sh.s;"),
       ("  ignore sub exclam' equal equal;", "  ignore sub exclam' equal equal; ignore sub equal exclam' equal;"),
      ]
for a,b in rep:
    assert a in FEA, a; FEA = FEA.replace(a, b)
FEA = FEA.replace("lookup cmp2 {", """lookup slasheq {
  ignore sub slash slash' equal; ignore sub equal slash' equal; ignore sub slash' equal equal;
  sub slash' equal by ne.1;
  sub equal' slash equal by ne3.1;
} slasheq;
lookup slasheq2 { sub ne3.1 slash' equal by ne3.2; } slasheq2;
lookup slasheq3 { sub ne3.2 equal' by ne3.3; } slasheq3;
lookup cmp2 {""")
def fea_line_pos0(seq, names):
    gl = [gn(c) for c in seq]; out = []
    if len(set(seq)) == 1:
        c = gl[0]; out.append(f"  ignore sub {c} {gl[0]}' {' '.join(gl[1:])};")
        out.append(f"  ignore sub {gl[0]}' {' '.join(gl[1:])} {c};")
    out.append(f"  sub {gl[0]}' {' '.join(gl[1:])} by {names[0]};")
    return out
order = sorted(SPEC_NAMES, key=lambda t: -len(t[0]))
L = ["lookup tight {"]
# continuation rules first: they only match right after a spec has started, so a shorter spec can't grab the middle of a longer one
for seq, names in order:
    gl = [gn(c) for c in seq]
    for k in range(1, len(seq)):
        L.append(f"  sub {' '.join(names[:k])} {gl[k]}' {' '.join(gl[k+1:])} by {names[k]};".replace("' ;", "';"))
L += [f"  ignore sub {gn('/')}' {gn('*')} {gn('*')};", f"  ignore sub {gn('*')} {gn('*')}' {gn('/')};"]   # /** and **/ : leave the slash alone, let *** / ** take the stars
for seq, names in order: L += fea_line_pos0(seq, names)
L.append("} tight;")
HEXG = ' '.join(gn(c) for c in '0123456789ABCDEFabcdef')
EXT = "\n".join(L) + f"""
lookup hex {{ sub zero x' [{HEXG}] by x.hex; }} hex;
lookup us {{
  sub [us.s us.m] underscore' underscore by us.m;
  sub [us.s us.m] underscore' by us.e;
  sub underscore' underscore by us.s;
}} us;
"""
FEA = FEA.replace("feature calt {", EXT + "feature calt {")
FEA = FEA.replace("lookup heads; lookup dbl_rtl;", "lookup cm1; lookup cm2; lookup cm3; " + ("lookup cc1; lookup cc2; lookup cc3; " if os.environ.get('CM','')=='A' else "") + "lookup heads; lookup wv_rtl; lookup wv_ltr; lookup wv_ends; lookup nest; lookup dbl_rtl;")
FEA = FEA.replace("lookup cmp; lookup cmp2;", "lookup cmp; lookup slasheq; lookup slasheq2; lookup slasheq3; lookup cmp2;")
FEA = FEA.replace("lookup eqrun;\n} calt;", "lookup eqrun; lookup tight; lookup hex; lookup us;\n} calt;")
