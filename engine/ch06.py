"""Chapter 6: Funk- und Satellitennavigation. Visual methods v_<visual> for the scenes in videos/06_*/.
Visual names carry the episode prefix (e27_ … e34_)."""
from common import *


# ---------------------------------------------------------------- helpers
def lab(s, p, size=24, col=FG): return txt(s, size, col).move_to(p)
def cvec(b):
    """Unit vector for a compass bearing b in degrees (0 = up/north, clockwise)."""
    return point(np.sin(b*DEGREES), np.cos(b*DEGREES))
def station(p, col=Y, s=.2):
    return RegularPolygon(3, color=col, stroke_width=3, fill_color=col, fill_opacity=.3).scale(s).move_to(p)
def mini_plane(p, hdg=0, s=.2): return plane().scale(s).rotate(-hdg*DEGREES).move_to(p)
def side_plane(p, s=1., col=X, left=False, tilt=0):
    pts = [(.62, 0), (.42, .1), (-.42, .1), (-.56, .34), (-.66, .34), (-.62, -.05), (.42, -.08)]
    g = VGroup(Polygon(*[point(*q) for q in pts], color=col, fill_color=col, fill_opacity=.3, stroke_width=3),
               Line(point(-.12, -.01), point(.22, -.12), color=col, stroke_width=4)).scale(s)
    if left: g.flip(UP)
    return g.rotate(tilt*DEGREES).move_to(p)
def sat_icon(p, s=1., col=FG):
    body = Square(.24*s, color=col, stroke_width=3, fill_color=col, fill_opacity=.3).move_to(p)
    pan = VGroup(*[Rectangle(width=.34*s, height=.15*s, color=X, stroke_width=2, fill_color=X, fill_opacity=.3).move_to(p+RIGHT*d*.31*s) for d in (-1, 1)])
    return VGroup(pan, body)
def row(a, b, w1=2.7, size=26, ca=MUTED, cb=FG):
    ta = txt(a, size, ca); tb = txt(b, size, cb); tb.next_to(ta.get_left(), RIGHT, buff=w1)
    return VGroup(ta, tb)
def pulses(centers, y0, amp, w, x0, x1, col, n=240, sw=3):
    xs = np.linspace(x0, x1, n); ys = y0+amp*sum(np.exp(-((xs-c)/w)**2) for c in centers)
    return path([point(x, y) for x, y in zip(xs, ys)], col, sw)
def lines_meet(p1, d1, p2, d2):
    t = np.linalg.solve(np.array([[d1[0], -d2[0]], [d1[1], -d2[1]]]), (p2-p1)[:2]); return p1+t[0]*d1
def circles_meet(c1, r1, c2, r2):
    d = np.linalg.norm(c2-c1); a = (r1*r1-r2*r2+d*d)/(2*d); h = np.sqrt(max(r1*r1-a*a, 0)); u = (c2-c1)/d; m = c1+a*u; v = point(-u[1], u[0])
    return m+h*v, m-h*v
def hyper_pts(F1, F2, dr, box=(-6.6, -.1, -3.2, 2.7), tmax=3, n=700):
    """Points P with |P-F1|-|P-F2| = dr, clipped to the box (x0, x1, y0, y1)."""
    C = (F1+F2)/2; u = normalize(F2-F1); v = point(-u[1], u[0]); c = np.linalg.norm(F2-F1)/2; a = dr/2; b = np.sqrt(c*c-a*a)
    pts = [C+u*a*np.cosh(t)+v*b*np.sinh(t) for t in np.linspace(-tmax, tmax, n)]
    return [p for p in pts if box[0] <= p[0] <= box[1] and box[2] <= p[1] <= box[3]]
def dbl(a, b, col=FG): return DoubleArrow(a, b, buff=0, color=col, stroke_width=3, tip_length=.16, max_tip_length_to_length_ratio=.3)
def clock(p, col=FG, r=.22):
    return VGroup(Circle(radius=r, color=col, stroke_width=3).move_to(p), Line(p, p+UP*r*.7, color=col, stroke_width=3), Line(p, p+RIGHT*r*.55, color=col, stroke_width=3))
def ring_updater(center, col=Y, n=4, rmax=2.5, speed=.7, r0=.2):
    rings = VGroup(*[Circle(radius=1, color=col, stroke_width=3) for _ in range(n)]); rs = [r0+(rmax-r0)*k/n for k in range(n)]
    def upd(m, dt):
        for i, ci in enumerate(m):
            rs[i] += dt*speed
            if rs[i] > rmax: rs[i] = r0
            ci.become(Circle(radius=rs[i], color=col, stroke_width=3, stroke_opacity=max(0, 1-rs[i]/rmax)).move_to(center))
    rings.add_updater(upd); return rings
# Shared GNSS geometry (2D illustration): receiver and three satellites.
GN_P = point(-3.0, -.3); GN_S = [point(-4.4, .7), point(-1.5, .6), point(-2.6, -1.6)]


class Ch06:
    # The text list next to a diagram is scheduled up front and faded in at its cue times while the diagram code runs:
    # ch6_cue(f) replaces cue(f) and first shows every queued list item that is due before f; ch6_done() shows the rest.
    def ch6_steps(self, items, pos=RIGHT*3.2, gap=.35, width=6, start=.13, end=.75):
        g = stack(items, pos, gap, width); n = len(g)
        self._ch6_q = sorted(getattr(self, '_ch6_q', [])+[(start+(end-start)*i/max(1, n-1), m) for i, m in enumerate(g)], key=lambda q: q[0])
        return g
    def ch6_cue(self, f):
        q = getattr(self, '_ch6_q', [])
        while q and q[0][0] <= f:
            tf, m = q.pop(0); self.cue(tf); self.a(FadeIn(m, shift=UP*.1), t=.8)
        self.cue(f)
    def ch6_done(self):
        q = getattr(self, '_ch6_q', [])
        while q:
            tf, m = q.pop(0); self.cue(tf); self.a(FadeIn(m, shift=UP*.1), t=.8)

    # ============================================================ 27 NDB / ADF
    def v_e27_overview(self):
        intro = txt('Bordsensoren   +   Funksignale von außen', 36).move_to(UP*.3)
        self.a(FadeIn(intro, shift=UP*.1)); self.cue(.3); self.a(FadeOut(intro), t=.6)
        data = [('NDB / ADF', 'relative Peilung', Y), ('VOR', 'Radial (Richtung)', X), ('DME', 'Schrägentfernung', GREEN),
                ('LORAN-C', 'hyperbolische Standlinie', Z), ('ILS', 'Kurs- und Gleitwegabweichung', Y), ('GNSS', 'Positionslösung', GREEN)]
        for i, (s, info, c) in enumerate(data):
            self.cue(.36+.052*i); y = 2.15-.82*i
            box = RoundedRectangle(width=2.6, height=.62, corner_radius=.12, color=c).move_to(point(-4.2, y))
            self.a(Create(box), FadeIn(fit(txt(s, 26, c), 2.4).move_to(box)), t=.6)
            self.a(GrowArrow(arrow(point(-2.8, y), point(-1.5, y), MUTED)), FadeIn(txt(info, 27).move_to(point(-1.3, y), aligned_edge=LEFT)), t=.5)
        self.cue(.68); self.a(FadeIn(txt('eine Messung → eine Standlinie (LOP)    ·    zwei Standlinien → Ort', 26, Y).move_to(point(0, -2.85))))

    def v_e27_bearing(self):
        c = point(-3.6, -1.1); S = c+3.0*cvec(60); st = station(S, Y, .22)
        self.a(FadeIn(st), FadeIn(lab('NDB', S+point(.55, .1), 24, Y)))
        rings = [Circle(radius=.25, color=Y, stroke_width=3).move_to(S) for _ in range(3)]
        self.add(*rings); self.a(LaggedStart(*[r.animate.scale(5).set_stroke(opacity=0) for r in rings], lag_ratio=.3), t=2.2); self.remove(*rings)
        h = ValueTracker(0)
        self.cue(.22)
        north = VGroup(DashedLine(c, c+UP*2.7, color=MUTED), lab('N', c+UP*2.95, 24, MUTED))
        pl = always_redraw(lambda: mini_plane(c, h.get_value(), .2))
        hd = always_redraw(lambda: arrow(c+.5*cvec(h.get_value()), c+2.3*cvec(h.get_value()), X))
        self.a(FadeIn(north), FadeIn(pl), GrowArrow(hd))
        self.cue(.34)
        bl = DashedLine(c+.5*cvec(60), S-.25*cvec(60), color=Y)
        arc = always_redraw(lambda: Arc(radius=1.0, start_angle=(90-h.get_value())*DEGREES, angle=-(60-h.get_value())*DEGREES, arc_center=c, color=Z, stroke_width=5))
        ang = always_redraw(lambda: txt(f'{60-h.get_value():.0f}°', 26, Z).move_to(c+1.4*cvec((h.get_value()+60)/2)))
        self.a(Create(bl), Create(arc), FadeIn(ang))
        texts = [fit(m, 6).move_to(point(3.4, 2.0-.7*i)) for i, m in enumerate([txt('NDB: sendet ungerichtet', 30, Y), txt('ADF: Richtung an Bord', 30, X), txt('relative Peilung: gegen die Längsachse', 26, Z)])]
        self.a(FadeIn(texts[0]), t=.6)
        self.cue(.2); self.a(FadeIn(texts[1]), t=.6); self.cue(.32); self.a(FadeIn(texts[2]), t=.6)
        eqt = always_redraw(lambda: fit(txt(f'Steuerkurs {h.get_value():.0f}°  +  rel. Peilung {60-h.get_value():.0f}°  =  60°', 26), 6).move_to(point(3.4, -.4)))
        self.cue(.46); self.a(FadeIn(eqt), t=.6)
        self.cue(.52); self.a(h.animate.set_value(30), t=3)
        self.cue(.66); self.a(FadeIn(fit(txt('Richtung zur Station bleibt 60°', 26, GREEN), 6).move_to(point(3.4, -1.1))))
        self.cue(.88); self.a(FadeIn(fit(txt('Seitenwind: Längsachse ≠ Kurs über Grund', 24, MUTED), 6).move_to(point(3.4, -2.3))))

    def v_e27_loop(self):
        self.ch6_steps([txt('Rahmenantenne: Acht', 30, X), txt('Minimum zeigt zur Station', 26), txt('zwei Minima → 180° mehrdeutig', 26, Z),
                    txt('Hilfsantenne: rundum gleich', 26, Y), txt('Kombination → eindeutig', 28, GREEN), txt('Formen schematisch', 22, MUTED)],
                   pos=RIGHT*3.7, width=5.4, start=.14, end=.9)
        c = point(-3.4, -.4); S = c+RIGHT*2.75
        self.add(DashedLine(c+LEFT*2.75, S+LEFT*.3, color=GRID))
        st = station(S, Y, .2); self.a(FadeIn(st), FadeIn(lab('NDB', S+UP*.45, 22, Y)), t=.8)
        phi = ValueTracker(35)
        def eight():
            f = phi.get_value()*DEGREES
            return ParametricFunction(lambda t: c+1.7*abs(np.cos(t-f))*point(np.cos(t), np.sin(t)), t_range=[0, TAU, TAU/240], color=X, stroke_width=4)
        E = always_redraw(eight)
        loop = always_redraw(lambda: Line(c-.32*point(np.cos(phi.get_value()*DEGREES), np.sin(phi.get_value()*DEGREES)), c+.32*point(np.cos(phi.get_value()*DEGREES), np.sin(phi.get_value()*DEGREES)), color=Y, stroke_width=8))
        self.ch6_cue(.12); self.a(Create(E), FadeIn(loop), t=1.5)
        self.ch6_cue(.27); self.a(phi.animate.set_value(90), t=3)
        self.ch6_cue(.44); a1 = arrow(c+RIGHT*.25, c+RIGHT*2.0, GREEN); a2 = arrow(c+LEFT*.25, c+LEFT*2.0, Z)
        q = lab('?', c+point(-2.2, .35), 34, Z); amb = lab('180° mehrdeutig', c+UP*2.25, 28, Z)
        self.a(GrowArrow(a1), GrowArrow(a2), FadeIn(q), FadeIn(amb))
        self.ch6_cue(.62)
        omni = Circle(radius=.85, color=Y, stroke_width=3).move_to(c); omni = DashedVMobject(omni, num_dashes=30)
        self.a(Create(omni), FadeIn(lab('Hilfsantenne', c+point(0, -2.25), 24, Y)))
        self.ch6_cue(.74); E.clear_updaters()
        card = ParametricFunction(lambda t: c+.85*(1-np.cos(t))*point(np.cos(t), np.sin(t)), t_range=[0, TAU, TAU/240], color=GREEN, stroke_width=5)
        self.a(Transform(E, card), FadeOut(a2), FadeOut(q), FadeOut(amb), t=2)
        self.a(FadeIn(lab('eindeutig', c+UP*2.25, 28, GREEN)), t=.6)
        self.ch6_done()

    def v_e27_specs(self):
        self.ch6_steps([row('Frequenz', '190–1750 kHz', 2.7, 28), row('Kanalraster', '1 kHz', 2.7, 28), row('Sendeleistung', '100–200 W', 2.7, 28),
                    row('Modulation', 'AM', 2.7, 28), row('Polarisation', 'vertikal', 2.7, 28), row('Reichweite', '10–150 NM', 2.7, 28),
                    txt('Quellenwerte der Vorlesung', 22, MUTED)], pos=RIGHT*3.2, width=5.6, gap=.4, start=.1, end=.66)
        T = point(-3.6, -.2)
        mast = VGroup(Line(point(-5.6, -2.4), point(-1.6, -2.4), color=MUTED, stroke_width=3), Line(point(-3.6, -2.4), T, color=Y, stroke_width=5),
                      Line(point(-4.0, -2.4), point(-3.6, -1.2), color=Y, stroke_width=3), Line(point(-3.2, -2.4), point(-3.6, -1.2), color=Y, stroke_width=3), Dot(T, color=Y))
        self.a(Create(mast), t=1.2); self.add(ring_updater(T, Y, 4, 2.4)); self.add(lab('vertikal polarisiert', point(-3.6, -2.8), 22, MUTED))
        self.ch6_cue(.82); self.a(FadeIn(fit(txt('Boden einfach · Richtung im Bordgerät', 26, GREEN), 5.8).move_to(point(3.2, -3.0))))
        self.ch6_done()

    def v_e27_fix(self):
        hint = fit(txt('seit ca. 1939', 24, MUTED), 5).move_to(point(3.5, 2.55)); self.a(FadeIn(hint), t=.6)
        items = stack([txt('1  Homing: Station vorne', 28, Y), txt('2  Luftstraßen markieren', 28), txt('3  Kreuzpeilung: zwei Standlinien', 28, GREEN),
                       txt('Peilfehler → Fehlerviereck', 24, Z), txt('4  Marker bei Instrumentenanflügen', 28, X)], RIGHT*3.5, .42, 5.8)
        S0 = point(-3.4, 1.9); s0 = station(S0, Y, .2); py = ValueTracker(-2.6)
        pl = always_redraw(lambda: mini_plane(point(-3.4, py.get_value()), 0, .18))
        bl = always_redraw(lambda: DashedLine(point(-3.4, py.get_value()+.45), S0+DOWN*.22, color=Y))
        self.cue(.12); self.a(FadeIn(s0), FadeIn(pl), FadeIn(bl), FadeIn(items[0]))
        hl = lab('rel. Peilung 0°', point(-1.8, -1.6), 24, Y); self.a(FadeIn(hl), t=.6); self.a(py.animate.set_value(.5), t=3)
        self.cue(.3); self.a(FadeOut(VGroup(s0, pl, bl, hl)), t=.6)
        A = point(-5.6, 1.6); B = point(-1.3, 1.9); P = point(-3.8, -1.3)
        sa, sb = station(A, Y, .2), station(B, Y, .2)
        air = Line(A, B, color=GRID, stroke_width=12, stroke_opacity=.7)
        self.a(FadeIn(sa), FadeIn(sb), Create(air), FadeIn(lab('Luftstraße', (A+B)/2+UP*.4, 22, MUTED)), FadeIn(items[1]))
        self.cue(.45); pl2 = mini_plane(P, 40, .16)
        la = Line(A, A+(P-A)*1.4, color=X, stroke_width=4); lb = Line(B, B+(P-B)*1.3, color=GREEN, stroke_width=4)
        self.a(FadeIn(pl2), Create(la), FadeIn(items[2]))
        self.cue(.55); self.a(Create(lb))
        self.cue(.63); dp = Dot(P, color=Y, radius=.09); self.a(FadeIn(dp), Flash(P, color=Y), FadeIn(lab('Ort', P+point(-.75, .05), 26, Y)))
        self.cue(.72)
        def rotd(d, a): return np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])@d
        da, db = P-A, P-B; da2, db2 = rotd(da, 7*DEGREES), rotd(db, -7*DEGREES)
        la2 = DashedLine(A, A+da2*1.4, color=X); lb2 = DashedLine(B, B+db2*1.3, color=GREEN)
        quad = Polygon(P, lines_meet(A, da2, B, db), lines_meet(A, da2, B, db2), lines_meet(A, da, B, db2), color=Z, fill_color=Z, fill_opacity=.45, stroke_width=2)
        self.a(Create(la2), Create(lb2), FadeIn(items[3])); self.a(FadeOut(pl2), FadeIn(quad)); self.add(dp)
        self.cue(.88); self.a(FadeIn(items[4]))

    def v_e27_errors(self):
        self.ch6_steps([txt('Schweigekegel ≈ 30–40°', 28, Z), txt('Ionosphärenreflexion', 28, X), txt('Küsten- und Geländeeffekt', 28),
                    txt('Flugzeugstruktur → Kalibrierung', 26), txt('Schräglage im Kurvenflug', 26), txt('Seitenwind: Längsachse ≠ Kurs', 26, MUTED)],
                   pos=RIGHT*3.5, width=5.8, start=.06, end=.9)
        T = point(-3.4, -1.7)
        ground = Line(point(-6.4, -2.4), point(-.4, -2.4), color=MUTED, stroke_width=3); mast = VGroup(Line(point(-3.4, -2.4), T, color=Y, stroke_width=5), Dot(T, color=Y))
        dx = 4.0*np.tan(35*DEGREES); cone = Polygon(T, T+point(-dx, 4.0), T+point(dx, 4.0), color=Z, fill_color=Z, fill_opacity=.12, stroke_width=3)
        self.a(Create(ground), Create(mast), t=.8)
        self.ch6_cue(.05); arc = Arc(radius=1.0, start_angle=PI/2, angle=35*DEGREES, arc_center=T, color=Z)
        al = lab('30–40°', T+point(-.62, 1.32), 24, Z); self.a(Create(cone), Create(arc), FadeIn(al))
        px = ValueTracker(-6.0)
        pl = always_redraw(lambda: side_plane(point(px.get_value(), 1.2), .7, X))
        warn = lab('Peilung unzuverlässig', point(-3.4, 2.65), 26, Z)
        warn.add_updater(lambda m: m.set_opacity(1 if abs(px.get_value()+3.4) < 2.9*np.tan(35*DEGREES) else 0))
        self.ch6_cue(.12); self.add(pl, warn); self.a(px.animate(rate_func=linear).set_value(-.9), t=5)
        warn.clear_updaters(); warn.set_opacity(0)
        self.ch6_cue(.36); self.a(FadeOut(VGroup(cone, arc, al)), t=.6)
        P = point(-.9, 1.2); R = point(-2.0, 2.45)
        iono = DashedLine(point(-6.2, 2.45), point(-.5, 2.45), color=X)
        self.a(Create(iono), FadeIn(lab('Ionosphäre', point(-5.3, 2.75), 22, X)))
        self.a(Create(Line(T, P, color=GREEN, stroke_width=4)), Create(path([T, R, P], Z, 4)), t=1.5)
        self.add(lab('direkt', point(-2.0, -.6), 22, GREEN), lab('reflektiert', point(-3.0, 1.6), 22, Z))
        self.ch6_done()

    def v_e27_distance(self):
        self.ch6_steps([eq(r'\Delta s=\frac{v\,t}{3600}\ \mathrm{NM}', 38), eq(r'10^\circ\approx0{,}17\ \mathrm{rad}\approx\tfrac16', 38),
                    eq(r'\Delta s\approx c\cdot\tfrac16', 38), eq(r'c[\mathrm{NM}]\approx\frac{t[\mathrm s]\,v[\mathrm{kt}]}{600}', 40, GREEN),
                    eq(r'100\ \mathrm{kt}:\quad c\approx t/6', 38, Y), txt('nur für diese Geometrie', 24, MUTED)],
                   pos=RIGHT*3.4, width=5.6, gap=.38, start=.3, end=.88)
        S = point(-3.4, -2.6); yf = 1.0; off = 3.6*np.tan(12*DEGREES); A = point(-3.4-off, yf); B = point(-3.4+off, yf)
        self.a(FadeIn(station(S, Y, .2)), FadeIn(lab('NDB', S+point(.6, 0), 22, Y)), Create(DashedLine(point(-6.4, yf), point(-.4, yf), color=GRID)), t=.8)
        self.add(DashedLine(S+UP*.2, point(-3.4, yf), color=MUTED), lab('Querlinie', point(-2.6, -1.6), 20, MUTED))
        px = ValueTracker(-5.9)
        pl = always_redraw(lambda: mini_plane(point(px.get_value(), yf), 90, .15))
        tr = always_redraw(lambda: Line(A, point(min(max(px.get_value(), A[0]+.01), B[0]), yf), color=GREEN, stroke_width=7))
        self.ch6_cue(.08); self.add(tr); self.a(FadeIn(pl), t=.6); self.a(px.animate(rate_func=linear).set_value(A[0]), t=1.6)
        self.ch6_cue(.17); self.a(Create(Line(S, A, color=Y, stroke_width=3)), t=.6)
        self.a(px.animate(rate_func=linear).set_value(B[0]), t=3)
        self.a(Create(Line(S, B, color=Y, stroke_width=3)), Create(Arc(radius=1.1, start_angle=(90+12)*DEGREES, angle=-24*DEGREES, arc_center=S, color=Y)), t=.6)
        self.add(lab('10°', S+point(0, 1.38), 22, Y), lab('v·t', point(-3.4, yf+.38), 24, GREEN), eq('c', 36, Y).move_to(point(-3.68, -.6)), lab('Winkel vergrößert', point(-5.0, -2.9), 20, MUTED))
        self.a(px.animate(rate_func=linear).set_value(-1.0), t=1.6)
        self.ch6_done()

    def v_e27_quiz(self):
        g = stack([txt('100 kt · Peilung ändert sich in 90 s um 10°', 36), txt('Pause: Wie weit ist das NDB entfernt?', 34, Y),
                   eq(r'c\approx\frac{t}{6}=\frac{90}{6}=15\ \mathrm{NM}', 44, GREEN), eq(r'c\approx\frac{90\cdot100}{600}=15\ \mathrm{NM}', 40),
                   txt('Warum liefert eine Peilung keinen Ort?', 32, Y), txt('nur eine Standlinie → zweite Peilung oder Entfernung', 30, GREEN)], ORIGIN, .42, 12)
        for m, f in zip(g, [.06, .25, .42, .55, .65, .82]): self.cue(f); self.a(FadeIn(m, shift=UP*.1))

    # ============================================================ 28 VOR
    def v_e28_radials(self):
        self.ch6_steps([txt('Radial: Halbgerade von der Station weg', 26), txt('magnetisch referenziert', 26), txt('090-Radial liegt östlich', 26, X),
                    txt('zur Station: Kurs 270°', 26, Z), txt('unabhängig vom Steuerkurs', 26, GREEN)], pos=RIGHT*3.75, width=5.2, start=.12, end=.84)
        c = point(-3.4, -.3)
        rose = VGroup(Circle(radius=2.0, color=GRID, stroke_width=3).move_to(c), *[Line(c+(1.85 if a % 30 else 1.7)*cvec(a), c+2.0*cvec(a), color=MUTED, stroke_width=2) for a in range(0, 360, 10)])
        vor = RegularPolygon(6, color=X, stroke_width=3, fill_color=X, fill_opacity=.3).scale(.18).move_to(c)
        self.a(Create(rose), FadeIn(vor), FadeIn(lab('mw N', c+UP*2.3, 22, MUTED)), t=1.5)
        self.ch6_cue(.1); self.a(Create(VGroup(*[Line(c+.2*cvec(a), c+1.7*cvec(a), color=GRID, stroke_width=2) for a in range(0, 360, 30)])), t=1.2)
        self.ch6_cue(.22); r90 = arrow(c+RIGHT*.2, c+RIGHT*2.75, X); self.a(GrowArrow(r90), FadeIn(lab('Radial 090', c+point(2.05, .35), 24, X)))
        self.ch6_cue(.28); r270 = arrow(c+LEFT*.2, c+LEFT*2.75, Y); self.a(GrowArrow(r270), FadeIn(lab('Radial 270', c+point(-2.05, .35), 24, Y)))
        h = ValueTracker(270); px = ValueTracker(2.45)
        pl = always_redraw(lambda: mini_plane(c+RIGHT*px.get_value(), h.get_value(), .16))
        self.ch6_cue(.38); self.a(FadeIn(pl))
        self.ch6_cue(.48); self.a(px.animate.set_value(1.15), FadeIn(lab('Flugzeug östlich: Kurs 270° zur Station', point(c[0], -2.65), 22, Z)), t=2.5)
        self.ch6_cue(.82); self.a(h.animate.set_value(450), t=3); self.a(FadeIn(lab('Nase egal: immer noch Radial 090', point(c[0], -3.08), 22, GREEN)), t=.6)
        self.ch6_done()

    def v_e28_lighthouse(self):
        self.ch6_steps([txt('Rundumblitz bei Nord = Referenz', 26), txt('rotierender Strahl', 26, Y), eq(r'\theta=\frac{\Delta t}{T}\cdot360^\circ', 42),
                    eq(r'\Delta t=\tfrac T4\ \Rightarrow\ \theta=90^\circ', 38, GREEN), txt('VOR: dasselbe Prinzip, elektronisch', 24, MUTED)],
                   pos=RIGHT*3.6, width=5.6, start=.2, end=.9)
        c = point(-3.4, -.2); O = c+RIGHT*2.2; a = ValueTracker(0)
        self.a(FadeIn(Dot(c, color=Y, radius=.1)), FadeIn(VGroup(Dot(O, color=GREEN), lab('Beobachter', O+DOWN*.4, 22, GREEN))),
               FadeIn(VGroup(DashedLine(c, c+UP*2.5, color=MUTED), lab('N', c+UP*2.75, 22, MUTED))), t=.9)
        beam = always_redraw(lambda: Polygon(c, c+2.7*cvec(a.get_value()-4), c+2.7*cvec(a.get_value()+4), color=Y, fill_color=Y, fill_opacity=.35, stroke_width=2))
        self.ch6_cue(.12); self.a(FadeIn(beam), t=.6)
        self.ch6_cue(.22); self.a(Flash(c, color=FG, flash_radius=.7, line_length=.35, num_lines=14), t=.6); self.a(a.animate(rate_func=linear).set_value(360), t=4)
        x0, L, yt = -6.0, 5.2, -2.85
        tl = VGroup(Line(point(x0, yt), point(x0+L, yt), color=MUTED, stroke_width=3), *[VGroup(Line(point(x0+L*k/4, yt-.1), point(x0+L*k/4, yt+.1), color=MUTED, stroke_width=3),
              lab(s, point(x0+L*k/4, yt-.32), 20, MUTED)) for k, s in enumerate(['0', 'T/4', 'T/2', '3T/4', 'T'])])
        bar = always_redraw(lambda: Line(point(x0, yt), point(x0+L*max(a.get_value(), .5)/360, yt), color=GREEN, stroke_width=8))
        arc = always_redraw(lambda: Arc(radius=1.1, start_angle=PI/2, angle=-max(a.get_value(), .5)*DEGREES, arc_center=c, color=GREEN, stroke_width=5))
        self.ch6_cue(.4); a.set_value(0); self.a(Create(tl), t=.8)
        self.ch6_cue(.5); self.add(bar, arc); self.a(Flash(c, color=FG, flash_radius=.7, line_length=.35, num_lines=14), t=.6); self.a(a.animate(rate_func=linear).set_value(90), t=1.2)
        self.a(Flash(O, color=GREEN, flash_radius=.35), t=.8)
        self.add(lab('Δt = T/4', point(x0+L/8, yt+.35), 22, GREEN), lab('90°', c+point(1.0, 1.0), 26, GREEN))
        self.ch6_done()

    def v_e28_phase(self):
        self.ch6_steps([txt('Referenz: überall gleiche Phase', 24, X), txt('variabel: Phase hängt von der Richtung ab', 24, Y), txt('Δφ legt das Radial fest', 26, GREEN),
                    txt('360° Phase = 360° Richtung', 24)], pos=RIGHT*4.4, width=4.3, gap=.5, start=.15, end=.8)
        c0 = point(-5.75, 1.75); th = ValueTracker(0); x0, x1, P = -4.4, 1.6, 3.0
        mp = VGroup(Circle(radius=.7, color=GRID, stroke_width=3).move_to(c0), Dot(c0, color=Y, radius=.07), Line(c0+UP*.7, c0+UP*.9, color=MUTED, stroke_width=3), lab('N', c0+UP*1.08, 18, MUTED))
        obs = always_redraw(lambda: Dot(c0+.7*cvec(th.get_value()), color=GREEN, radius=.09))
        self.a(FadeIn(mp), FadeIn(obs), FadeIn(lab('Empfänger', c0+DOWN*.95, 18, GREEN)), t=.8)
        ref = FunctionGraph(lambda x: 1.35+.55*np.sin(2*PI*(x-x0)/P), x_range=[x0, x1], color=X, stroke_width=4)
        var = always_redraw(lambda: FunctionGraph(lambda x: -.45+.55*np.sin(2*PI*(x-x0)/P-th.get_value()*DEGREES), x_range=[x0, x1], color=Y, stroke_width=4))
        self.ch6_cue(.12); self.a(Create(ref), FadeIn(lab('Referenz 30 Hz', point(-3.0, 2.2), 22, X)), t=1.4)
        self.ch6_cue(.24); self.a(Create(var), FadeIn(lab('richtungsabhängig 30 Hz', point(-2.6, -1.3), 22, Y)), t=1.4)
        xr = x0+P/4
        def marks():
            xv = xr+th.get_value() % 360/360*P
            g = VGroup(DashedLine(point(xr, 1.9), point(xr, .45), color=X), DashedLine(point(xv, .45), point(xv, .1), color=Y))
            if xv-xr > .12: g.add(dbl(point(xr, .35), point(xv, .35), GREEN), lab('Δφ', point((xr+xv)/2, .62), 22, GREEN))
            return g
        mk = always_redraw(marks)
        ro = always_redraw(lambda: txt(f'Δφ = {int(round(th.get_value())) % 360}°   →   Radial {int(round(th.get_value())) % 360:03d}', 30, GREEN).move_to(point(-1.4, -2.15)))
        self.ch6_cue(.36); self.add(mk); self.a(FadeIn(ro), t=.6); self.a(th.animate.set_value(90), t=2.5)
        self.ch6_cue(.6); self.a(th.animate.set_value(225), t=3)
        self.ch6_cue(.72); self.a(th.animate.set_value(360), t=2.5)
        self.ch6_cue(.9); self.a(FadeIn(lab('Kurven schematisch, keine echte Signalform', point(-1.4, -2.85), 20, MUTED)), t=.6)
        self.ch6_done()

    def v_e28_signal(self):
        self.ch6_steps([row('Frequenz', '108,000–117,975 MHz', 2.2, 24), row('Raster', '50 kHz', 2.2, 24), row('Leistung', 'ca. 100 W', 2.2, 24),
                    row('Modulation', 'AM + FM-Hilfsträger', 2.2, 24), row('Polarisation', 'horizontal', 2.2, 24), row('Reichweite', '25–130 NM', 2.2, 24)],
                   pos=RIGHT*3.6, width=5.6, gap=.42, start=.45, end=.9)
        yb = -1.6
        ax = VGroup(Arrow(point(-6.3, yb), point(-.4, yb), buff=0, color=MUTED, stroke_width=3, max_tip_length_to_length_ratio=.04), lab('Frequenz (schematisch)', point(-1.5, -2.5), 20, MUTED))
        self.a(Create(ax), t=.8)
        b30 = Rectangle(width=.16, height=1.4, color=X, fill_color=X, fill_opacity=.6).move_to(point(-5.6, yb+.7))
        self.ch6_cue(.08); self.a(GrowFromEdge(b30, DOWN), FadeIn(lab('30 Hz', point(-5.6, -1.95), 22, X)))
        sub = Rectangle(width=.16, height=1.4, color=Y, fill_color=Y, fill_opacity=.6).move_to(point(-2.2, yb+.7)); ph = [0.]
        def osc(m, dt): ph[0] += dt*2*PI*.5; m.move_to(point(-2.2+.8*np.sin(ph[0]), yb+.7))
        self.ch6_cue(.15); self.a(GrowFromEdge(sub, DOWN), FadeIn(lab('9,96 kHz (FM)', point(-2.2, -1.95), 22, Y))); sub.add_updater(osc)
        br = VGroup(Line(point(-3.0, .1), point(-1.4, .1), color=Y, stroke_width=3), Line(point(-3.0, -.05), point(-3.0, .25), color=Y, stroke_width=3), Line(point(-1.4, -.05), point(-1.4, .25), color=Y, stroke_width=3),
                    lab('9,48', point(-3.0, .45), 22, Y), lab('10,44 kHz', point(-1.3, .45), 22, Y), lab('± 480 Hz', point(-2.2, .9), 22, Y))
        self.ch6_cue(.22); self.a(FadeIn(br))
        b1020 = Rectangle(width=.16, height=.8, color=GREEN, fill_color=GREEN, fill_opacity=.6).move_to(point(-4.3, yb+.4))
        self.ch6_cue(.33); self.a(GrowFromEdge(b1020, DOWN), FadeIn(lab('1020 Hz', point(-4.3, -1.95), 22, GREEN)), FadeIn(lab('Kennung', point(-4.3, -.6), 20, GREEN)))
        self.ch6_done()

    def v_e28_cdi(self):
        self.ch6_steps([txt('Nadel:\nKurslinie links/rechts', 22), txt('TO:\nKurs zur Station', 22, GREEN), txt('FROM:\nvon der Station weg', 22, GREEN)],
                   pos=point(5.25, .4), width=2.6, gap=.5, start=.2, end=.7)
        V = point(-3.4, 1.3); cx = -3.4; ci = point(2.0, .4)
        vor = RegularPolygon(6, color=X, stroke_width=3, fill_color=X, fill_opacity=.3).scale(.18).move_to(V)
        crs = DashedLine(point(cx, -3.2), point(cx, 2.8), color=GREEN)
        inst = VGroup(Circle(radius=1.45, color=FG, stroke_width=3).move_to(ci), *[Circle(radius=.06, color=MUTED, stroke_width=2).move_to(ci+RIGHT*k*.3) for k in (-4, -3, -2, -1, 1, 2, 3, 4)],
                      Square(.16, color=MUTED, stroke_width=2).move_to(ci))
        self.a(FadeIn(vor), Create(crs), FadeIn(lab('Kurs 000', point(cx-.75, -2.9), 22, GREEN)), Create(inst), FadeIn(lab('OBS 000', ci+DOWN*1.8, 24, GREEN)), t=1.2)
        px, py, h = ValueTracker(-2.3), ValueTracker(-2.5), ValueTracker(0)
        pl = always_redraw(lambda: mini_plane(point(px.get_value(), py.get_value()), h.get_value(), .16))
        nd = always_redraw(lambda: Line(ci+point(np.clip(1.1*(cx-px.get_value()), -1.25, 1.25), -1.05), ci+point(np.clip(1.1*(cx-px.get_value()), -1.25, 1.25), 1.05), color=Y, stroke_width=6))
        tf = always_redraw(lambda: txt('TO' if py.get_value() < V[1] else 'FROM', 26, GREEN).move_to(ci+UP*1.75))
        self.ch6_cue(.33); self.a(FadeIn(pl), FadeIn(nd), FadeIn(tf))
        self.ch6_cue(.48); self.a(px.animate.set_value(-2.9), py.animate.set_value(-1.8), h.animate.set_value(-35), t=1.8)
        self.a(px.animate.set_value(cx), py.animate.set_value(-.9), h.animate.set_value(0), t=1.8)
        self.ch6_cue(.8); self.a(py.animate(rate_func=linear).set_value(2.4), t=4)
        self.ch6_done()

    def v_e28_cone(self):
        self.ch6_steps([txt('Schweigekegel ≈ 12°', 28, Z), txt('große Höhe: mehrere NM', 26), txt('rote Warnflagge', 26, Z),
                    txt('Mehrwegeausbreitung', 26), txt('Phasenfehler im Empfänger', 26), txt('Bedienfehler (OBS)', 26)], pos=RIGHT*3.6, width=5.4, start=.07, end=.9)
        A = point(-3.4, -2.2); H = 4.6; dx = H*np.tan(6*DEGREES)
        self.a(Create(Line(point(-6.4, -2.4), point(-.4, -2.4), color=MUTED, stroke_width=3)), FadeIn(RegularPolygon(6, color=X, stroke_width=3, fill_color=X, fill_opacity=.3).scale(.18).move_to(A)), t=.8)
        cone = Polygon(A, A+point(-dx, H), A+point(dx, H), color=Z, fill_color=Z, fill_opacity=.18, stroke_width=3)
        self.ch6_cue(.06); self.a(Create(cone), FadeIn(lab('≈ 12°', A+point(0, H+.25), 24, Z)))
        self.ch6_cue(.2)
        for y, s in [(-.6, 'niedrig'), (1.9, 'hoch: breiter')]:
            w = (y-A[1])*np.tan(6*DEGREES); self.a(Create(Line(point(-3.4-w, y), point(-3.4+w, y), color=GREEN, stroke_width=6)), FadeIn(lab(s, point(-2.0, y), 22, GREEN)), t=.7)
        ic = point(-5.6, -1.2); inst = VGroup(Circle(radius=.5, color=FG, stroke_width=3).move_to(ic), Line(ic+DOWN*.38, ic+UP*.38, color=Y, stroke_width=4))
        flag = VGroup(Rectangle(width=.42, height=.2, color=Z, fill_color=Z, fill_opacity=.9).move_to(ic+point(.12, .18)), lab('OFF', ic+point(.12, .18), 14, BG))
        px = ValueTracker(-6.0); yp = 1.2
        pl = always_redraw(lambda: side_plane(point(px.get_value(), yp), .6, X))
        flag.add_updater(lambda m: m.set_opacity(1 if abs(px.get_value()+3.4) < (yp-A[1])*np.tan(6*DEGREES)+.1 else 0))
        self.ch6_cue(.33); self.a(FadeIn(inst), FadeIn(pl)); self.add(flag)
        self.a(px.animate(rate_func=linear).set_value(-4.0), t=1.2); self.a(px.animate(rate_func=linear).set_value(-2.8), t=3.5); self.a(px.animate(rate_func=linear).set_value(-.9), t=1.2)
        flag.clear_updaters(); flag.set_opacity(1); self.add(lab('rote Warnflagge', ic+DOWN*.75, 20, Z))
        self.ch6_done()

    def v_e28_quiz(self):
        g = stack([txt('1  VOR-Radial oder NDB-Peilung: was ist anders?', 32, Y), txt('NDB: relativ zur Längsachse, ändert sich beim Drehen', 28),
                   txt('VOR: magnetisch, an der Station fest, unabhängig vom Steuerkurs', 28, GREEN),
                   txt('2  Auf Radial 270, direkt zur Station: OBS? TO/FROM?', 32, Y), txt('OBS 090 · TO   →   nach Überflug FROM', 32, GREEN),
                   txt('Radial = Ort relativ zur Station, nicht der geflogene Kurs', 24, MUTED)], ORIGIN, .45, 12)
        for m, f in zip(g, [.04, .2, .3, .45, .72, .88]): self.cue(f); self.a(FadeIn(m, shift=UP*.1))

    # ============================================================ 29 DME
    def v_e29_principle(self):
        self.ch6_steps([txt('Interrogator (Bord) fragt', 28, X), txt('Transponder (Boden) antwortet', 28, Y), txt('feste Verzögerung 50 µs', 28, Z),
                    txt('gemessen: Gesamtzeit Δt', 28), txt('Flugzeug sendet zuerst', 26, MUTED)], pos=RIGHT*3.5, width=5.6, start=.14, end=.86)
        P = point(-1.4, 1.9); G = point(-5.6, -1.0)
        self.a(FadeIn(side_plane(P, .8, X, left=True)), FadeIn(station(G, Y, .22)), FadeIn(lab('Bodenstation', G+DOWN*.5, 22, Y)), FadeIn(lab('Interrogator', P+UP*.55, 22, X)),
               Create(DashedLine(P+point(-.5, -.1), G+point(.2, .15), color=GRID)), t=1)
        x0, y = -6.2, -2.4; segs = [(x0, -4.4, Y, 'Hinweg'), (-4.4, -3.6, Z, '50 µs'), (-3.6, -1.8, GREEN, 'Rückweg')]
        lines = [Line(point(a, y), point(b, y), color=c, stroke_width=9) for a, b, c, _ in segs]
        tags = [lab(s, point((a+b)/2, y+.38), 20, c) for a, b, c, s in segs]
        d = Dot(P+point(-.5, -.1), color=Y, radius=.1)
        self.ch6_cue(.2); self.add(d); self.a(d.animate.move_to(G+point(.2, .15)), Create(lines[0]), FadeIn(tags[0]), t=1.6)
        self.ch6_cue(.3); self.a(Flash(G, color=Z, flash_radius=.4), Create(lines[1]), FadeIn(tags[1]), t=1.2)
        self.a(d.animate.set_color(GREEN).move_to(P+point(-.5, -.1)), Create(lines[2]), FadeIn(tags[2]), t=1.6)
        self.ch6_cue(.48); br = Brace(VGroup(*lines), DOWN, color=FG); self.a(FadeIn(br), FadeIn(eq(r'\Delta t', 34).next_to(br, DOWN, buff=.08)))
        self.ch6_done()

    def v_e29_formula(self):
        self.ch6_steps([eq(r'\Delta t=\frac{2R}{c_0}+50\ \mu\mathrm s', 40), eq(r'\Delta t-50\ \mu\mathrm s=\frac{2R}{c_0}', 40),
                    eq(r'R=\frac{c_0}{2}\left(\Delta t-50\ \mu\mathrm s\right)', 44, GREEN), eq(r'c_0\cdot1\ \mu\mathrm s\approx300\ \mathrm m', 38),
                    eq(r'\frac{300\ \mathrm m}{2}=150\ \mathrm m', 40, Y)], pos=RIGHT*3.5, width=5.8, gap=.42, start=.12, end=.78)
        y = 1.9; segs = [(-6.2, -4.4, Y, r'R/c_0'), (-4.4, -3.6, Z, r'50\,\mu\mathrm s'), (-3.6, -1.8, GREEN, r'R/c_0')]
        lines = VGroup(*[Line(point(a, y), point(b, y), color=c, stroke_width=9) for a, b, c, _ in segs])
        self.a(Create(lines), *[FadeIn(eq(s, 26, c).move_to(point((a+b)/2, y+.38))) for a, b, c, s in segs], t=1.2)
        br = Brace(lines, DOWN, color=FG); self.a(FadeIn(br), FadeIn(eq(r'\Delta t', 32).next_to(br, DOWN, buff=.06)), t=.6)
        y1, y2 = -.5, -1.9; L = 5.0
        self.ch6_cue(.62)
        r1 = VGroup(Line(point(-6.0, y1), point(-6.0+L, y1), color=MUTED, stroke_width=3), Line(point(-6.0, y1-.12), point(-6.0, y1+.12), color=MUTED), Line(point(-1.0, y1-.12), point(-1.0, y1+.12), color=MUTED))
        self.a(Create(r1), FadeIn(lab('1 µs Laufzeit → 300 m Weg', point(-3.5, y1+.4), 22)), t=.8)
        d = Dot(point(-6.0, y1), color=Y); self.add(d); self.a(d.animate(rate_func=linear).move_to(point(-1.0, y1)), t=1.5)
        self.ch6_cue(.78)
        r2 = VGroup(Line(point(-6.0, y2), point(-6.0+L/2, y2), color=MUTED, stroke_width=3), Line(point(-6.0, y2-.12), point(-6.0, y2+.12), color=MUTED), Line(point(-3.5, y2-.12), point(-3.5, y2+.12), color=MUTED), station(point(-3.5, y2+.3), Y, .14))
        self.a(Create(r2), FadeIn(lab('hin und zurück: R = 150 m', point(-3.5, y2-.5), 22, Y)), t=.8)
        d2 = Dot(point(-6.0, y2), color=GREEN); self.add(d2)
        self.a(d2.animate(rate_func=linear).move_to(point(-3.5, y2)), t=.8); self.a(d2.animate(rate_func=linear).move_to(point(-6.0, y2)), t=.8)
        self.ch6_done()

    def v_e29_slant(self):
        self.ch6_steps([eq(r'R^2=d^2+h^2', 44), eq(r'd=\sqrt{R^2-h^2}', 44, GREEN), txt('weit weg: R ≈ d', 28), txt('über der Station: d = 0, R = h', 28, Y),
                    txt('DME zeigt beim Überflug nicht null', 24, MUTED)], pos=RIGHT*3.5, width=5.6, start=.28, end=.9)
        S = point(-5.8, -2.2); yp = .9; px = ValueTracker(-.9)
        self.a(Create(Line(point(-6.4, -2.2), point(-.4, -2.2), color=MUTED, stroke_width=3)), FadeIn(station(S+UP*.15, Y, .2)), FadeIn(lab('DME', S+point(0, -.45), 22, Y)), t=.8)
        def tri():
            x = px.get_value(); F = point(x, -2.2); A = point(x, yp); g = VGroup()
            if x-S[0] > .05:
                g.add(Line(S, F, color=Y, stroke_width=6), DashedLine(F, A, color=MUTED), Line(S, A, color=X, stroke_width=5))
                g.add(eq('d', 32, Y).move_to((S+F)/2+DOWN*.35), eq('h', 32, MUTED).move_to((F+A)/2+RIGHT*.3), eq('R', 34, X).move_to((S+A)/2+normalize(point(-(A-S)[1], (A-S)[0]))*.35))
            else: g.add(Line(S, A, color=X, stroke_width=5), eq('R=h', 32, X).move_to((S+A)/2+RIGHT*.65))
            return g
        T = always_redraw(tri); pl = always_redraw(lambda: side_plane(point(px.get_value(), yp+.22), .6, X, left=True))
        self.ch6_cue(.08); self.a(FadeIn(T), FadeIn(pl))
        self.ch6_cue(.52); self.a(px.animate.set_value(-3.2), t=2.5)
        self.ch6_cue(.72); self.a(px.animate.set_value(S[0]), t=3)
        self.ch6_done()

    def v_e29_pulses(self):
        self.ch6_steps([row('Band', 'UHF 960–1215 MHz', 1.9, 24), row('Raster', '1 MHz', 1.9, 24), row('Modulation', 'Pulse (AM)', 1.9, 24),
                    row('Boden', '1–15 kW', 1.9, 24), row('Bord', '≈ 1,25 kW', 1.9, 24)], pos=point(3.75, .5), width=5, gap=.45, start=.08, end=.88)
        yA, yG = 1.5, -.3
        base = VGroup(Line(point(-6.1, yA), point(.4, yA), color=MUTED, stroke_width=2), Line(point(-6.1, yG), point(.4, yG), color=MUTED, stroke_width=2),
                      lab('Bord', point(-5.6, yA+.95), 22, X), lab('Boden', point(-5.6, yG+.95), 22, Y), lab('Zeit →', point(-.2, yG-.35), 20, MUTED))
        self.a(Create(base), t=.8)
        q = pulses([-5.5, -5.25], yA, .6, .045, -6.1, -4.8, X)
        self.ch6_cue(.2); self.a(Create(q), FadeIn(lab('Doppelimpuls', point(-3.9, yA+.45), 20, X)), t=1)
        self.a(Create(DashedLine(point(-5.2, yA-.05), point(-4.75, yG+.05), color=MUTED)), Create(pulses([-4.7, -4.45], yG, .35, .045, -4.95, -4.2, MUTED)), t=.8)
        dead = Rectangle(width=2.0, height=.75, color=Z, fill_color=Z, fill_opacity=.12, stroke_width=2).move_to(point(-3.7, yG+.375))
        self.ch6_cue(.36); self.a(FadeIn(dead), FadeIn(lab('≈ 100 µs gesperrt', point(-3.7, yG+1.0), 20, Z)))
        br = VGroup(Line(point(-4.7, yG-.55), point(-3.7, yG-.55), color=GREEN, stroke_width=3), Line(point(-4.7, yG-.45), point(-4.7, yG-.65), color=GREEN), Line(point(-3.7, yG-.45), point(-3.7, yG-.65), color=GREEN))
        self.ch6_cue(.48); self.a(Create(br), FadeIn(lab('50 / 56 µs', point(-4.2, yG-.9), 20, GREEN)))
        self.a(Create(pulses([-3.7, -3.45], yG, .6, .045, -3.95, -3.2, GREEN)), FadeIn(lab('Antwort', point(-2.9, yG-.9), 20, GREEN)), t=.9)
        self.a(Create(DashedLine(point(-3.4, yG+.05), point(-2.8, yA-.05), color=MUTED)), Create(pulses([-2.75, -2.5], yA, .35, .045, -3.0, -2.25, GREEN)), t=.8)
        self.ch6_done()

    def v_e29_correlation(self):
        self.ch6_steps([txt('variierende Abfragefolge', 24), txt('eigene Antwort:\nimmer gleiche Zeit', 24, GREEN), txt('fremde Antworten: zufällig', 24, MUTED),
                    txt('Zeitkorrelation trennt sie', 24, Y)], pos=point(4.6, .6), width=3.8, gap=.5, start=.2, end=.86)
        rng = np.random.default_rng(7); x0, x1, own = -5.6, 2.2, -.6; ys = [2.05-.6*i for i in range(6)]
        self.add(lab('Zeit ab eigener Abfrage →', point(-2.0, 2.55), 20, MUTED))
        ticks = []
        for i, y in enumerate(ys):
            self.ch6_cue(.14+.07*i)
            others = [x for x in rng.uniform(x0+.4, x1-.1, 6) if abs(x-own) > .35][:3]
            g = VGroup(Line(point(x0, y), point(x1, y), color=GRID, stroke_width=2), Line(point(x0, y-.2), point(x0, y+.2), color=X, stroke_width=4), lab(str(i+1), point(x0-.35, y), 20, X))
            tk = [Line(point(x, y-.18), point(x, y+.18), color=MUTED, stroke_width=5) for x in others]+[Line(point(own, y-.18), point(own, y+.18), color=GREEN, stroke_width=6)]
            ticks += tk; self.a(FadeIn(g), *[Create(t) for t in tk], t=.7)
        self.ch6_cue(.62); yb = -2.95; counts = {}; sq = []
        self.add(Line(point(x0, yb), point(x1, yb), color=MUTED, stroke_width=2))
        for t in ticks:
            x = t.get_center()[0]; b = int(round(x/.2)); n = counts.get(b, 0); counts[b] = n+1
            sq.append(Square(.13, color=t.get_color(), fill_color=t.get_color(), fill_opacity=.8, stroke_width=1).move_to(point(b*.2, yb+.08+.15*n)))
        self.a(*[TransformFromCopy(t, s) for t, s in zip(ticks, sq)], t=2.2)
        self.ch6_cue(.8); col = VGroup(*[s for s, t in zip(sq, ticks) if t.get_color() == ManimColor(GREEN)])
        self.a(Create(SurroundingRectangle(col, color=GREEN, buff=.08)), FadeIn(lab('eigene Antwort', point(own+1.35, yb+.55), 22, GREEN)))
        self.ch6_done()

    def v_e29_window(self):
        self.ch6_steps([eq(r'200\cdot1852\ \mathrm m=370\,400\ \mathrm m', 36), eq(r'\frac{2\cdot370\,400\ \mathrm m}{3\cdot10^8\ \mathrm{m/s}}\approx2{,}47\ \mathrm{ms}', 36),
                    eq(r'+\ 50\ \mu\mathrm s=0{,}05\ \mathrm{ms}', 36), eq(r'\approx2{,}52\ \mathrm{ms}\approx2{,}5\ \mathrm{ms}', 40, GREEN),
                    txt('später: nicht Antwort auf diese Abfrage', 22, MUTED)], pos=RIGHT*3.4, width=6, gap=.45, start=.26, end=.88)
        G = point(-3.6, -.3); r = 2.4; P = G+r*cvec(55)
        self.a(FadeIn(station(G, Y, .2)), Create(DashedVMobject(Circle(radius=r, color=GREEN).move_to(G), num_dashes=50)), FadeIn(lab('200 NM', G+point(0, -r-.3), 24, GREEN)), t=1.2)
        self.a(FadeIn(mini_plane(P, 235, .14)))
        for f in (.1, .55):
            self.ch6_cue(f); d = Dot(P, color=Y); self.add(d)
            self.a(d.animate(rate_func=linear).move_to(G), t=1.2); self.a(d.animate(rate_func=linear).set_color(GREEN).move_to(P), t=1.2); self.remove(d)
        self.ch6_done()

    def v_e29_errors(self):
        self.ch6_steps([txt('Reflexion: längerer Weg', 26, Z), txt('Fading: Amplitude schwankt', 26), txt('Flankenerkennung', 26, Y), txt('Zeitbasis', 26),
                    eq(r'\pm1\ \mu\mathrm s\ \to\ \pm150\ \mathrm m', 38, GREEN)], pos=RIGHT*3.6, width=5.4, start=.2, end=.88)
        S = point(-6.0, .5); P = point(-.9, 2.3); Rf = point(-3.6, -.45)
        self.a(FadeIn(station(S, Y, .18)), FadeIn(side_plane(P, .55, X, left=True)), Create(Line(point(-4.8, -.45), point(-2.4, -.45), color=MUTED, stroke_width=4)), t=.8)
        self.ch6_cue(.16); self.a(Create(Line(S, P+point(-.35, -.05), color=GREEN, stroke_width=4)), FadeIn(lab('direkt', point(-3.3, 1.75), 20, GREEN)), t=.9)
        self.a(Create(path([S, Rf, P+point(-.3, -.12)], Z, 4)), FadeIn(lab('reflektiert: länger', point(-1.6, 0), 20, Z)), t=1.2)
        yb, th = -3.0, -2.15; amp = ValueTracker(1.1); xc = -3.6; w = .55
        self.ch6_cue(.38)
        self.a(Create(Line(point(-6.2, yb), point(-.6, yb), color=MUTED, stroke_width=2)), Create(DashedLine(point(-6.2, th), point(-.6, th), color=Z)), FadeIn(lab('Schwelle', point(-5.6, th+.25), 20, Z)), t=.8)
        cur = always_redraw(lambda: FunctionGraph(lambda x: yb+amp.get_value()*np.exp(-((x-xc)/w)**2), x_range=[-6.2, -.6], color=GREEN, stroke_width=4))
        def cross():
            A = amp.get_value(); x = xc-w*np.sqrt(np.log(A/(th-yb))); return VGroup(Dot(point(x, th), color=Y, radius=.08), DashedLine(point(x, th), point(x, yb), color=Y))
        cr = always_redraw(cross)
        self.a(Create(cur), FadeIn(cr), t=1)
        self.ch6_cue(.5); self.a(amp.animate.set_value(.95), t=2.5); self.add(lab('schwächer → später erkannt', point(-2.2, -1.72), 20, Y))
        self.ch6_done()

    def v_e29_quiz(self):
        g = stack([txt('1  Was misst DME direkt?', 34, Y), txt('Schrägentfernung R   →   d = √(R² − h²)', 32, GREEN), txt('2  Senkrechter Überflug: Anzeige?', 34, Y),
                   txt('nicht null, sondern ≈ Höhe h', 32, GREEN), txt('3  Antwort kommt 1 µs zu spät?', 34, Y), txt('≈ 150 m · Entfernung erscheint zu groß', 32, GREEN)], ORIGIN, .45, 12)
        for m, f in zip(g, [.04, .2, .38, .48, .66, .8]): self.cue(f); self.a(FadeIn(m, shift=UP*.1))

    # ============================================================ 30 LORAN-C
    def v_e30_intro(self):
        self.ch6_steps([txt('historisch: US-Netz 2010 stillgelegt', 26, MUTED), txt('Langwelle 100 kHz', 30), txt('Master + Slaves W, X, Y, Z', 30, Y),
                    txt('Pulsgruppen (Bursts)', 28), txt('gemessen: Zeitdifferenzen', 30, GREEN), txt('Reichweite ≈ 500–3000 NM', 26)],
                   pos=RIGHT*3.5, width=5.8, start=.03, end=.9)
        st = {'M': (point(-3.4, .3), Y), 'W': (point(-5.2, 1.4), GREEN), 'X': (point(-1.6, 1.4), GREEN), 'Y': (point(-3.4, -1.8), GREEN)}
        self.a(*[FadeIn(VGroup(Dot(p, color=c, radius=.11), lab(k, p+point(.3, .25), 24, c))) for k, (p, c) in st.items()], FadeIn(mini_plane(point(-2.4, -.8), 30, .13)), t=1)
        for i, (k, (p, c)) in enumerate(st.items()):
            self.ch6_cue(.38+.06*i); r = Circle(radius=.12, color=c, stroke_width=4).move_to(p); self.add(r)
            self.a(r.animate.scale(12.5).set_stroke(opacity=0), t=1.4); self.remove(r)
        self.ch6_done()

    def v_e30_hyperbola(self):
        self.ch6_steps([eq(r'\Delta R=c_0\,\Delta t', 40), eq(r'|r_1-r_2|=\text{konst.}\ \Rightarrow\ \text{Hyperbel}', 34, GREEN), txt('Sender = Brennpunkte', 26)],
                   pos=point(3.4, 1.55), width=6, gap=.4, start=.08, end=.4)
        F1, F2 = point(-5.4, -.3), point(-1.4, -.3); a = .8; C = (F1+F2)/2; b = np.sqrt(4-a*a); t = ValueTracker(-1.0)
        self.a(*[FadeIn(VGroup(Dot(p, color=Y, radius=.1), lab(s, p+DOWN*.38, 22, Y))) for p, s in [(F1, 'Sender 1'), (F2, 'Sender 2')]], t=.8)
        H = path([C+point(a*np.cosh(s), b*np.sinh(s)) for s in np.linspace(-1.1, 1.1, 120)], GREEN, 5)
        self.ch6_cue(.3); self.a(Create(H), t=1.5)
        def P(): s = t.get_value(); return C+point(a*np.cosh(s), b*np.sinh(s))
        g = always_redraw(lambda: VGroup(Line(F1, P(), color=X, stroke_width=3), Line(F2, P(), color=Z, stroke_width=3), Dot(P(), color=GREEN, radius=.1)))
        r1 = lambda: np.linalg.norm(P()-F1); r2 = lambda: np.linalg.norm(P()-F2)
        def readout(tex, f, col, y):
            l = eq(tex, 36, col).move_to(point(2.4, y), aligned_edge=RIGHT); n = DecimalNumber(f(), num_decimal_places=2, font_size=36, color=col).next_to(l, RIGHT, buff=.15)
            n.add_updater(lambda m: m.set_value(f())); return VGroup(l, n)
        ro = [readout(r'r_1=', r1, X, -.5), readout(r'r_2=', r2, Z, -1.1), readout(r'r_1-r_2=', lambda: r1()-r2(), GREEN, -1.75)]
        self.ch6_cue(.48); self.a(FadeIn(g), *[FadeIn(m) for m in ro], FadeIn(lab('(Zeichnungseinheiten)', point(3.4, -2.3), 20, MUTED)))
        self.a(t.animate.set_value(1.0), t=4); self.a(t.animate.set_value(-.3), t=2)
        self.ch6_cue(.72)
        fam = VGroup(*[path(hyper_pts(F1, F2, s*2*aa), MUTED, 2) for aa in (.35, 1.25, 1.65) for s in (1, -1)], path(hyper_pts(F1, F2, -1.6), GREEN, 2))
        mid = DashedLine(point(-3.4, -3.1), point(-3.4, 2.5), color=Y)
        self.a(Create(fam), t=2); self.a(Create(mid), FadeIn(lab('Δt = 0', point(-3.4, 2.75), 22, Y)))
        self.ch6_done()

    def v_e30_fix(self):
        self.ch6_steps([txt('eine Zeitdifferenz = eine Standlinie', 26), txt('Master–X: erste Hyperbel', 26, X), txt('Master–Y: zweite Hyperbel', 26, GREEN),
                    txt('Schnitt = Position', 30, Y), txt('wie Kreuzpeilung, nur gekrümmt', 24), txt('Sender in mehreren Ketten möglich', 24, MUTED)],
                   pos=RIGHT*3.6, width=5.6, start=.06, end=.86)
        M, Xs, Ys = point(-3.4, -2.0), point(-6.0, 1.0), point(-.8, 1.1); P = point(-3.1, .7)
        for p, s, c in [(M, 'M', Y), (Xs, 'X', X), (Ys, 'Y', GREEN)]: self.add(Dot(p, color=c, radius=.11), lab(s, p+point(.3, .28), 24, c))
        pl = mini_plane(P, 20, .12); self.a(FadeIn(pl), t=.6)
        h1 = path(hyper_pts(M, Xs, np.linalg.norm(P-M)-np.linalg.norm(P-Xs)), X, 5); h2 = path(hyper_pts(M, Ys, np.linalg.norm(P-M)-np.linalg.norm(P-Ys)), GREEN, 5)
        self.ch6_cue(.12); self.a(Create(DashedLine(M, Xs, color=GRID)), Create(DashedLine(M, Ys, color=GRID)), t=.8)
        self.ch6_cue(.35); self.a(Create(h1), FadeIn(lab('M–X', point(-5.4, -.6), 24, X)), t=1.6)
        self.ch6_cue(.48); self.a(Create(h2), FadeIn(lab('M–Y', point(-1.2, -.3), 24, GREEN)), t=1.6)
        self.ch6_cue(.6); self.a(FadeOut(pl), Flash(P, color=Y), FadeIn(Dot(P, color=Y, radius=.1)), FadeIn(lab('Position', P+point(.95, .3), 26, Y)))
        self.ch6_done()

    def v_e30_equations(self):
        self.ch6_steps([eq(r'R_M=c_0T_M', 40, Y), eq(r'R_X=c_0(T_X-\tau_{\mathrm{BTT}}-\tau_{\mathrm{CD}})', 36, X), eq(r'R_X-R_M=c_0(T_X-T_M-\tau_{\mathrm{BTT}}-\tau_{\mathrm{CD}})', 32, GREEN),
                    txt('messbar: nur die Differenz', 24), eq(r'\tau_{\mathrm{BTT}}+\tau_{\mathrm{CD}}=10\ \mathrm{ms}', 34), txt('Zahlenbeispiel der Vorlesung', 20, MUTED)],
                   pos=point(3.55, -.4), width=6.2, gap=.4, start=.36, end=.92)
        y = 2.0; tl = Arrow(point(-6.2, y), point(.1, y), buff=0, color=MUTED, stroke_width=3, max_tip_length_to_length_ratio=.04)
        self.a(Create(tl), FadeIn(lab('Zeit ab Mastersendung', point(-1.9, y+.75), 20, MUTED)), t=.8)
        def tick(x, col): return Line(point(x, y-.15), point(x, y+.15), color=col, stroke_width=4)
        self.ch6_cue(.05); self.a(Create(tick(-6.0, Y)), FadeIn(lab('M sendet', point(-6.0, y+.4), 20, Y)), t=.6)
        self.ch6_cue(.1); self.a(Create(tick(-3.9, MUTED)), FadeIn(eq(r'\tau_{\mathrm{BTT}}', 28, MUTED).move_to(point(-3.9, y+.42))), t=.6)
        self.ch6_cue(.2); self.a(Create(tick(-2.5, X)), FadeIn(lab('X sendet', point(-2.5, y+.4), 20, X)), t=.6)
        cd = VGroup(Line(point(-3.9, y-.45), point(-2.5, y-.45), color=MUTED, stroke_width=3), Line(point(-3.9, y-.35), point(-3.9, y-.55), color=MUTED), Line(point(-2.5, y-.35), point(-2.5, y-.55), color=MUTED))
        self.a(Create(cd), FadeIn(eq(r'\tau_{\mathrm{CD}}', 28, MUTED).move_to(point(-3.2, y-.8))), t=.6)
        self.ch6_cue(.3); self.a(Create(tick(-4.8, Y)), FadeIn(eq('T_M', 30, Y).move_to(point(-4.8, y-.45))), Create(tick(-.7, X)), FadeIn(eq('T_X', 30, X).move_to(point(-.7, y-.45))), t=.8)
        Mp, Xp, E = point(-5.6, -1.7), point(-1.2, -1.7), point(-3.0, -.4)
        self.add(Dot(Mp, color=Y, radius=.1), lab('M', Mp+DOWN*.35, 22, Y), Dot(Xp, color=X, radius=.1), lab('X', Xp+DOWN*.35, 22, X), Dot(E, color=GREEN, radius=.1), lab('Empfänger', E+UP*.35, 20, GREEN))
        self.a(Create(DashedLine(Mp, Xp, color=MUTED)), FadeIn(lab('Basislinie', point(-3.4, -2.0), 20, MUTED)), t=.6)
        d = Dot(Mp, color=MUTED); self.add(d); self.a(d.animate(rate_func=linear).move_to(Xp), t=1.4); self.remove(d)
        self.a(Create(Line(Mp, E, color=Y, stroke_width=4)), FadeIn(eq('R_M', 28, Y).move_to(point(-4.6, -.75))), Create(Line(Xp, E, color=X, stroke_width=4)), FadeIn(eq('R_X', 28, X).move_to(point(-1.75, -.75))), t=.9)
        self.ch6_done()

    def v_e30_burst(self):
        self.ch6_steps([txt('8 Pulse pro Gruppe', 28), txt('≈ 27 Trägerzyklen pro Puls', 26), eq(r'T=\frac{1}{100\ \mathrm{kHz}}=10\ \mu\mathrm s', 36),
                    txt('Nulldurchgang 3. Zyklus', 26, GREEN), eq(r'c_0\cdot10\ \mu\mathrm s\approx3\ \mathrm{km}', 38, Z), txt('falscher Zyklus → 3 km Fehler', 24, MUTED)],
                   pos=RIGHT*3.6, width=5.4, start=.05, end=.88)
        y0 = 2.05; xs = [-6.0+.62*k for k in range(8)]
        def env(n): n = np.maximum(n, 0); return (n/6.5)**2*np.exp(2*(1-n/6.5))
        burst = VGroup(*[path([point(x+.45*s, y0+.38*env(30*s)) for s in np.linspace(0, 1, 40)], X, 3) for x in xs])
        self.a(Create(Line(point(-6.2, y0), point(-.8, y0), color=MUTED, stroke_width=2)), Create(burst), FadeIn(lab('8 Pulse', point(-3.6, y0+.62), 22, X)), t=1.4)
        box = Rectangle(width=.55, height=.6, color=Y).move_to(point(xs[0]+.22, y0+.18))
        x0, cw, yb, A = -6.2, .2, -.95, 1.4
        frame = Rectangle(width=5.9, height=3.1, color=GRID).move_to(point(-3.25, yb))
        self.ch6_cue(.12); self.a(Create(box), Create(frame), Create(DashedLine(box.get_corner(DL), frame.get_corner(UL), color=Y)), Create(DashedLine(box.get_corner(DR), frame.get_corner(UR), color=Y)), t=1)
        car = path([point(x0+n*cw, yb+A*env(n)*np.sin(2*PI*n)) for n in np.linspace(0, 29, 1400)], X, 3)
        self.ch6_cue(.2); self.a(Create(car), FadeIn(lab('≈ 27 Zyklen', point(-2.2, yb+1.25), 22, X)), t=2.5)
        xm = x0+3*cw; xw = x0+4*cw
        self.ch6_cue(.4); self.a(Create(DashedLine(point(xm, yb-1.45), point(xm, yb+1.45), color=GREEN)), FadeIn(lab('3. Zyklus', point(xm+.1, yb+1.75), 22, GREEN).shift(RIGHT*.5)), t=.8)
        self.ch6_cue(.62); self.a(Create(DashedLine(point(xw, yb-1.45), point(xw, yb+.9), color=Z)), t=.6)
        self.a(GrowFromCenter(dbl(point(xm, yb-1.25), point(xw, yb-1.25), Z)), FadeIn(lab('1 Zyklus = 10 µs ≙ 3 km', point(-3.25, yb-1.85), 22, Z)))
        self.ch6_done()

    def v_e30_chains(self):
        self.ch6_steps([txt('100 kHz · Impuls-AM · vertikal', 26), txt('≈ 1 MW · Antennen ≈ 300 m', 26), txt('Sylt · Lessay · Værlandet', 24, Y),
                    txt('Lessay · Soustons · Sylt', 24, X), txt('Fehler: Mehrwegeausbreitung', 24, Z), txt('Land · Schnee · Süß- und Salzwasser', 22, Z),
                    txt('falsche Zykluszuordnung', 24, Z)], pos=RIGHT*3.4, width=5.8, gap=.36, start=.05, end=.88)
        def m(lat, lon): return point(-3.6+(lon-3.5)*.45, -.4+(lat-52.5)*.29)
        S = {'Værlandet': m(61.3, 4.7), 'Sylt': m(54.8, 8.3), 'Lessay': m(49.15, -1.5), 'Soustons': m(43.75, -1.3)}
        self.a(*[FadeIn(VGroup(Dot(p, color=FG, radius=.1), lab(k, p+RIGHT*(.25+len(k)*.075), 22))) for k, p in S.items()], t=1)
        self.ch6_cue(.4); c1 = Polygon(S['Sylt'], S['Lessay'], S['Værlandet'], color=Y, stroke_width=4); self.a(Create(c1), t=1.2)
        self.ch6_cue(.47); c2 = Polygon(S['Lessay'], S['Soustons'], S['Sylt'], color=X, stroke_width=4).shift(point(.06, -.06)); self.a(Create(c2), t=1.2)
        self.add(lab('Lage schematisch', point(-1.4, -2.6), 20, MUTED))
        self.ch6_done()

    def v_e30_history(self):
        tl = Line(point(-6.4, 0), point(6.4, 0), color=MUTED, stroke_width=3); self.a(Create(tl), t=1)
        ev = [('Zweiter\nWeltkrieg', 'LORAN-A', .1), ('', 'LORAN-B\nexperimentell', .2), ('1957', 'LORAN-C\nin den USA', .3), ('1958', 'US Coast\nGuard', .4),
              ('1974', 'ersetzt\nLORAN-A', .5), ('2009', 'Abschaltung\nangekündigt', .6), ('1.9.2010', 'Caribou\n(Maine)', .7)]
        for i, (yr, d, f) in enumerate(ev):
            x = -5.7+1.9*i; s = 1 if i % 2 == 0 else -1; self.cue(f)
            g = VGroup(Line(point(x, -.15), point(x, .15), color=Y, stroke_width=4), lab(d, point(x, s*1.35), 22, GREEN if i == 6 else FG))
            if yr: g.add(lab(yr, point(x, s*.5), 22, Y))
            self.a(FadeIn(g, shift=UP*.1*s), t=.7)
        self.cue(.86); self.a(FadeIn(txt('Prinzip: Zeitdifferenz · wichtig auch für GNSS', 26, MUTED).move_to(point(0, -2.7))))

    def v_e30_quiz(self):
        g = stack([txt('1  Warum Hyperbeln und keine Kreise?', 34, Y), txt('gemessen: Zeitdifferenz → Entfernungsdifferenz', 30, GREEN),
                   txt('konstante Entfernungsdifferenz zu zwei Brennpunkten = Hyperbel', 27), txt('2  Falscher Trägerzyklus: wie groß ist der Fehler?', 32, Y),
                   eq(r'10\ \mu\mathrm s\cdot c_0\approx3\ \mathrm{km}', 44, GREEN), txt('kleiner Zeitfehler → großer Ortsfehler', 26, MUTED)], ORIGIN, .45, 12)
        for m, f in zip(g, [.04, .2, .35, .55, .72, .86]): self.cue(f); self.a(FadeIn(m, shift=UP*.1))

    # ============================================================ 31 ILS / VASI
    def v_e31_overview(self):
        yg = -1.6; td = point(1.9, yg); sl = np.tan(14*DEGREES)
        def gp(x): return point(x, yg+(td[0]-x)*sl)
        scene = VGroup(Line(point(-6.5, yg), point(6.5, yg), color=MUTED, stroke_width=3), Line(point(1.2, yg), point(4.6, yg), color=FG, stroke_width=9),
                       lab('Bahn', point(2.9, yg+.3), 20, MUTED))
        self.a(Create(scene), Create(DashedLine(gp(-6.3), td, color=GREEN)), t=1.2)
        loc = VGroup(*[Rectangle(width=.08, height=.3, color=Y, fill_color=Y, fill_opacity=.6).move_to(point(5.25+.12*k, yg+.15)) for k in range(4)])
        gs = VGroup(Line(point(1.9, yg), point(1.9, yg+.7), color=X, stroke_width=4), *[Dot(point(1.9, yg+h), color=X, radius=.06) for h in (.25, .45, .65)])
        mk = VGroup(*[Ellipse(width=.5, height=2.2, color=GREEN, fill_color=GREEN, fill_opacity=.12).move_to(point(x, yg+1.1)) for x in (-4.6, -.4)])
        names = [('Outer Marker', -4.6, GREEN), ('Middle Marker', -.4, GREEN), ('Glide Slope', 1.9, X), ('Localizer', 5.4, Y)]
        x = ValueTracker(-6.0); pl = always_redraw(lambda: side_plane(gp(x.get_value())+UP*.25, .55, X, tilt=-14))
        self.add(pl); self.a(x.animate(rate_func=linear).set_value(-4.0), t=3)
        self.cue(.18); self.a(FadeIn(loc), FadeIn(lab(names[3][0], point(5.4, yg-.35), 20, Y)), FadeIn(lab('1  Localizer: seitlich', point(-4.0, 2.5), 26, Y)))
        self.a(x.animate(rate_func=linear).set_value(-2.0), t=3)
        self.cue(.4); self.a(FadeIn(gs), FadeIn(lab(names[2][0], point(1.9, yg-.35), 20, X)), FadeIn(lab('2  Glide Slope: vertikal', point(.2, 2.5), 26, X)))
        self.cue(.62); self.a(FadeIn(mk), *[FadeIn(lab(s, point(px, yg-.35), 20, c)) for s, px, c in names[:2]], FadeIn(lab('3  Marker: Bezugspunkte', point(4.4, 2.5), 26, GREEN)))
        self.a(x.animate(rate_func=linear).set_value(.6), t=3)
        self.cue(.8); self.a(FadeIn(txt('LLZ 108,10–111,95 MHz     ·     GS 329,15–335,00 MHz', 24).move_to(point(0, -2.55))), FadeIn(txt('Kreuzzeiger: seitliche und vertikale Abweichung', 24, MUTED).move_to(point(0, -3.05))))

    def v_e31_localizer(self):
        self.ch6_steps([txt('AM mit 90 Hz und 150 Hz', 24), txt('150 Hz: eine Seite', 24, X), txt('90 Hz: andere Seite', 24, Y), txt('Mitte: beide gleich', 24, GREEN),
                    txt('bis 21 Dipole', 24), txt('schematisch', 20, MUTED)], pos=point(4.75, .4), width=3.6, gap=.42, start=.08, end=.9)
        A = point(-6.0, -.2); xe = .6; hw = (xe-A[0])*np.tan(20*DEGREES)
        rw = Rectangle(width=1.8, height=.35, color=FG, stroke_width=3).move_to(point(-4.8, -.2))
        up = Polygon(A, point(xe, -.2), point(xe, -.2+hw), color=X, fill_color=X, fill_opacity=.15, stroke_width=2)
        dn = Polygon(A, point(xe, -.2), point(xe, -.2-hw), color=Y, fill_color=Y, fill_opacity=.15, stroke_width=2)
        self.a(FadeIn(rw), FadeIn(VGroup(*[Rectangle(width=.08, height=.08, color=Y, fill_color=Y, fill_opacity=.8).move_to(A+UP*.12*k) for k in range(-2, 3)])), FadeIn(lab('Localizer', A+DOWN*.55, 20, Y)), t=.8)
        self.ch6_cue(.12); self.a(FadeIn(up), FadeIn(dn), Create(DashedLine(A, point(xe, -.2), color=MUTED)), t=1.2)
        self.ch6_cue(.3); self.a(FadeIn(lab('150 Hz stärker', point(-2.0, 1.25), 24, X)), FadeIn(lab('90 Hz stärker', point(-2.0, -1.65), 24, Y)))
        yp = ValueTracker(1.3); pl = always_redraw(lambda: mini_plane(point(-.7, -.2+yp.get_value()), 270, .14))
        base = -1.0; s = 5.5
        def bars():
            m150 = .2+.05*yp.get_value(); m90 = .2-.05*yp.get_value()
            return VGroup(Rectangle(width=.42, height=m90*s, color=Y, fill_color=Y, fill_opacity=.6).move_to(point(1.3, base+m90*s/2)),
                          Rectangle(width=.42, height=m150*s, color=X, fill_color=X, fill_opacity=.6).move_to(point(2.1, base+m150*s/2)))
        B = always_redraw(bars)
        self.ch6_cue(.44); self.a(FadeIn(pl), FadeIn(B), FadeIn(eq(r'm_{90}', 30, Y).move_to(point(1.3, base-.35))), FadeIn(eq(r'm_{150}', 30, X).move_to(point(2.1, base-.35))))
        self.ch6_cue(.5); self.a(yp.animate.set_value(-1.3), t=4); self.a(yp.animate.set_value(0), t=2)
        self.ch6_done()

    def v_e31_ddm(self):
        self.ch6_steps([eq(r'\mathrm{DDM}=m_{150}-m_{90}', 44), eq(r'm_{150}=m_{90}\approx20\,\%\ \Rightarrow\ \mathrm{DDM}=0', 34, GREEN),
                    txt('Vorzeichen: Seite · Betrag: Abstand', 24), txt('Kurssektor ±10° · außen bis ±35°', 24), txt('Beispiel 15,5 % · Off Course > 18 %', 24),
                    txt('Werte einer Lehrgrafik', 22, MUTED)], pos=point(3.6, .2), width=5.6, gap=.42, start=.06, end=.92)
        A = point(-6.2, -.3)
        def ray(a, L): return A+L*point(np.cos(a*DEGREES), np.sin(a*DEGREES))
        inner = Polygon(A, ray(10, 5.8), ray(-10, 5.8), color=GREEN, fill_color=GREEN, fill_opacity=.12, stroke_width=3)
        outer = VGroup(*[Polygon(A, ray(s*35, 4.2), ray(s*10, 4.2), color=MUTED, fill_color=MUTED, fill_opacity=.08, stroke_width=2) for s in (1, -1)])
        rw = Rectangle(width=1.4, height=.3, color=FG, stroke_width=3).move_to(point(-5.2, -.3))
        self.a(FadeIn(rw), Create(DashedLine(A, ray(0, 5.9), color=MUTED)), t=.8)
        self.ch6_cue(.4); self.a(FadeIn(inner), FadeIn(outer), FadeIn(lab('10°', point(-.75, 1.0), 22, GREEN)), FadeIn(lab('35°', point(-2.9, 2.45), 22, MUTED)), t=1.2)
        self.ch6_cue(.62); self.a(FadeIn(lab('15,5 %', point(-2.6, .12), 22, Y)))
        oc = lab('Off Course Clearance\nDDM > 18 %', point(-1.2, 1.85), 18, Z)
        self.ch6_cue(.7); self.a(FadeIn(oc), GrowArrow(arrow(point(-2.2, 1.6), point(-3.5, 1.0), Z)))
        self.ch6_cue(.8); self.a(GrowFromCenter(dbl(point(-4.35, -.64), point(-4.35, .04), Y)), FadeIn(lab('±107 m', point(-4.35, -1.0), 18, Y)))
        yp = ValueTracker(.45); pl = always_redraw(lambda: mini_plane(point(-1.0, -.3+yp.get_value()), 270, .13))
        def sign():
            v = yp.get_value(); s, c = ('DDM > 0', X) if v > .05 else (('DDM < 0', Y) if v < -.05 else ('DDM = 0', GREEN))
            return lab(s, point(-1.0, -.3+v-.55), 20, c)
        sg = always_redraw(sign)
        self.ch6_cue(.25); self.a(FadeIn(pl), FadeIn(sg)); self.a(yp.animate.set_value(-.45), t=2.5); self.a(yp.animate.set_value(0), t=1.5)
        self.ch6_done()

    def v_e31_glideslope(self):
        self.ch6_steps([txt('3 Antennen + Spiegelbilder', 26), txt('Interferenz: Zonen konstanter DDM', 24), txt('Gleitweg θ: DDM = 0', 26, GREEN),
                    txt('oben: 90 Hz überwiegt', 24, Y), txt('unten: 150 Hz überwiegt', 24, X), txt('Lehrgrafik: 0,24θ · 0,30θ · 1,75θ · 15 m · D', 22, MUTED)],
                   pos=RIGHT*3.6, width=5.6, start=.08, end=.9)
        yg = -1.6; G = point(-.8, yg); xl = -6.3
        def ln(a, col, sw=3, dash=False):
            e = point(xl, yg+(G[0]-xl)*np.tan(a*DEGREES)); return DashedLine(G, e, color=col) if dash else Line(G, e, color=col, stroke_width=sw)
        def zone(a1, a2, col): return Polygon(G, point(xl, yg+(G[0]-xl)*np.tan(a1*DEGREES)), point(xl, yg+(G[0]-xl)*np.tan(a2*DEGREES)), color=col, fill_color=col, fill_opacity=.15, stroke_width=0)
        self.a(Create(Line(point(-6.4, yg), point(.2, yg), color=MUTED, stroke_width=3)), t=.6)
        ants = VGroup(Line(G, G+UP*1.45, color=X, stroke_width=3), *[Dot(G+UP*h, color=X, radius=.08) for h in (.45, .9, 1.35)])
        mir = VGroup(DashedLine(G, G+DOWN*1.45, color=MUTED), *[Circle(radius=.08, color=MUTED, stroke_width=2).move_to(G+DOWN*h) for h in (.45, .9, 1.35)])
        self.ch6_cue(.06); self.a(FadeIn(ants), FadeIn(lab('3 Antennen', G+point(.1, 1.75), 20, X)))
        self.ch6_cue(.14); self.a(FadeIn(mir), FadeIn(lab('Spiegelbilder', G+point(-1.2, -1.15), 20, MUTED)))
        self.ch6_cue(.3); self.a(Create(ln(20, GREEN, 5)), Create(Arc(radius=1.6, start_angle=PI, angle=-20*DEGREES, arc_center=G, color=GREEN)), FadeIn(eq(r'\theta', 30, GREEN).move_to(G+point(-1.85, .3))))
        self.ch6_cue(.46); self.a(FadeIn(zone(20, 26, Y)), Create(ln(26, Y, 2, True)), FadeIn(eq(r'\mathrm{DDM}=-17{,}5\,\%\ \ (m_{90}>m_{150})', 28, Y).move_to(point(-3.9, 1.75))), GrowArrow(arrow(point(-4.3, 1.45), point(-4.3, .05), Y)))
        self.ch6_cue(.58); self.a(FadeIn(zone(14, 20, X)), Create(ln(14, X, 2, True)), FadeIn(eq(r'\mathrm{DDM}=+17{,}5\,\%\ \ (m_{150}>m_{90})', 28, X).move_to(point(-3.9, -2.35))), GrowArrow(arrow(point(-4.0, -2.05), point(-4.0, -.65), X)))
        x = ValueTracker(-6.0); pl = always_redraw(lambda: side_plane(point(x.get_value(), yg+(G[0]-x.get_value())*np.tan(20*DEGREES))+UP*.18, .5, X, tilt=-20))
        self.ch6_cue(.66); self.add(pl); self.a(x.animate(rate_func=linear).set_value(-2.6), t=5)
        self.ch6_done()

    def v_e31_crosspointer(self):
        self.ch6_steps([txt('senkrecht: Localizer', 22, Y), txt('waagerecht: Gleitweg', 22, GREEN), txt('DDM → Gleichstrom', 22), txt('Nadel zeigt zum Leitstrahl', 22, MUTED)],
                   pos=point(4.85, .1), width=3.4, gap=.5, start=.12, end=.46)
        ci = point(1.3, .1); R = 1.55
        inst = VGroup(Circle(radius=R, color=FG, stroke_width=3).move_to(ci), *[Circle(radius=.06, color=MUTED, stroke_width=2).move_to(ci+d*k*.3) for d in (RIGHT, UP) for k in (-4, -3, -2, -1, 1, 2, 3, 4)],
                      Square(.16, color=MUTED, stroke_width=2).move_to(ci))
        lat, ver = ValueTracker(0), ValueTracker(0)
        self.a(Create(inst), t=1)
        lnd = always_redraw(lambda: Line(ci+point(-1.1*lat.get_value(), -1.2), ci+point(-1.1*lat.get_value(), 1.2), color=Y, stroke_width=6))
        gsn = always_redraw(lambda: Line(ci+point(-1.2, 1.1*ver.get_value()), ci+point(1.2, 1.1*ver.get_value()), color=GREEN, stroke_width=6))
        self.ch6_cue(.1); self.a(FadeIn(lnd), FadeIn(lab('Localizer', ci+point(0, -1.85), 22, Y)))
        self.ch6_cue(.16); self.a(FadeIn(gsn), FadeIn(lab('Gleitweg', ci+point(0, 1.85), 22, GREEN)))
        tv = VGroup(Rectangle(width=4.4, height=1.9, color=GRID).move_to(point(-4.2, 1.45)), DashedLine(point(-6.3, 1.45), point(-2.1, 1.45), color=Y), lab('Draufsicht', point(-4.2, 2.65), 20, MUTED))
        sv = VGroup(Rectangle(width=4.4, height=1.9, color=GRID).move_to(point(-4.2, -1.55)), DashedLine(point(-6.3, -.85), point(-2.1, -2.25), color=GREEN), lab('Seitenansicht', point(-4.2, -2.75), 20, MUTED))
        self.ch6_cue(.3); self.a(FadeIn(tv), FadeIn(sv))
        tp = always_redraw(lambda: mini_plane(point(-4.2, 1.45-.55*lat.get_value()), 90, .13))
        sp = always_redraw(lambda: side_plane(point(-4.2, -1.55-.55*ver.get_value()), .45, X, tilt=-18))
        self.add(tp, sp)
        self.ch6_cue(.5); self.a(ver.animate.set_value(1), t=2)
        self.ch6_cue(.66); self.a(lat.animate.set_value(1), t=2)
        self.ch6_cue(.82); self.a(lat.animate.set_value(0), ver.animate.set_value(0), t=2.5)
        self.ch6_done()

    def v_e31_markers(self):
        yg = -.6; th = 3.6; k = 1.3; OM, MM = th-7.2*k, th-1.05*k; sl = 2.5/10.4
        def gp(x): return point(x, yg+(4.0-x)*sl)
        self.a(Create(Line(point(-6.5, yg), point(6.0, yg), color=MUTED, stroke_width=3)), Create(Line(point(th, yg), point(5.9, yg), color=FG, stroke_width=9)), Create(DashedLine(gp(-6.4), point(4.0, yg), color=GRID)),
               FadeIn(lab('Schwelle', point(th, yg-.3), 18, MUTED)), t=1)
        fo = Ellipse(width=.6, height=2.4, color=X, fill_color=X, fill_opacity=.12).move_to(point(OM, yg+1.2)); fm = Ellipse(width=.6, height=2.4, color=Y, fill_color=Y, fill_opacity=.12).move_to(point(MM, yg+1.2))
        self.cue(.05); self.a(FadeIn(fo), FadeIn(fm), FadeIn(lab('7200 ± 300 m', point(OM+.2, yg-.3), 18, X)), FadeIn(lab('1050 ± 150 m', point(MM, yg-.3), 18, Y)), t=.8)
        lo = Circle(radius=.22, color=X, fill_color=X, fill_opacity=.12).move_to(point(5.4, 2.4)); lm = Circle(radius=.22, color=Y, fill_color=Y, fill_opacity=.12).move_to(point(6.2, 2.4))
        self.add(lo, lm, lab('OM', point(5.4, 1.95), 18, X), lab('MM', point(6.2, 1.95), 18, Y))
        x = ValueTracker(-6.3); pl = always_redraw(lambda: side_plane(gp(x.get_value())+UP*.2, .5, X, tilt=-13.5))
        lo.add_updater(lambda m: m.set_fill(opacity=.9 if abs(x.get_value()-OM) < .45 else .12)); lm.add_updater(lambda m: m.set_fill(opacity=.9 if abs(x.get_value()-MM) < .45 else .12))
        def bars(y, pat, col, x0=-2.6, sc=.005):
            g = VGroup(); xx = x0
            for rep in range(6):
                for on, d in pat:
                    if xx+d*sc > 3.4: return g
                    if on: g.add(Rectangle(width=d*sc, height=.28, color=col, fill_color=col, fill_opacity=.7, stroke_width=1).move_to(point(xx+d*sc/2, y)))
                    xx += d*sc
            return g
        self.cue(.12); self.add(pl); self.a(x.animate(rate_func=linear).set_value(OM+.6), t=4)
        self.cue(.3); self.a(FadeIn(lab('Outer · 400 Hz', point(-4.6, -1.8), 22, X)), Create(bars(-1.8, [(1, 300), (0, 100)], X)), t=1.5)
        self.cue(.46); self.a(x.animate(rate_func=linear).set_value(MM+.6), t=5)
        self.cue(.6); self.a(FadeIn(lab('Middle · 1300 Hz', point(-4.6, -2.5), 22, Y)), Create(bars(-2.5, [(1, 300), (0, 100), (1, 100), (0, 100)], Y)), t=1.5)
        self.add(lab('Balken: Ton an (Skala 100 ms ≙ 0,5)', point(.4, -3.1), 18, MUTED))
        self.cue(.84); self.a(x.animate(rate_func=linear).set_value(3.2), t=2.5)

    def v_e31_specs(self):
        y = 1.4; rw = VGroup(Rectangle(width=8.0, height=.45, color=FG, stroke_width=3).move_to(point(0, y)), lab('10', point(-3.6, y), 22), lab('28', point(3.6, y), 22))
        self.a(Create(rw), t=1)
        def arr(x, yy, w, col): return VGroup(*[Rectangle(width=.07, height=.07, color=col, fill_color=col, fill_opacity=.9).move_to(point(x, yy+w*k)) for k in range(-2, 3)])
        self.cue(.55)
        self.a(FadeIn(arr(-4.5, y, .1, Y)), FadeIn(lab('LOC 28', point(-4.5, y-.65), 20, Y)), FadeIn(Dot(point(3.0, y-.45), color=Y)), FadeIn(lab('GS 28', point(3.0, y-.75), 20, Y)),
               GrowArrow(arrow(point(6.6, y-.15), point(4.6, y-.15), Y)), FadeIn(lab('Anflug 28', point(5.6, y-.5), 20, Y)))
        self.cue(.62)
        self.a(FadeIn(arr(4.5, y, .1, X)), FadeIn(lab('LOC 10', point(4.5, y+.65), 20, X)), FadeIn(Dot(point(-3.0, y+.45), color=X)), FadeIn(lab('GS 10', point(-3.0, y+.75), 20, X)),
               GrowArrow(arrow(point(-6.6, y+.15), point(-4.6, y+.15), X)), FadeIn(lab('Anflug 10', point(-5.6, y+.5), 20, X)))
        cols = [-5.7, -1.9, 2.6]; rows = [('', 'Localizer', 'Glide Slope'), ('Frequenz', '108,10–111,95 MHz', '329,15–335,00 MHz'), ('Raster', '50 kHz', '150 kHz'),
                                         ('Leistung', '25 W', '10 W'), ('Reichweite', '25 NM', '10 NM')]
        for i, r in enumerate(rows):
            self.cue(.05+.1*i) if i < 3 else self.cue(.12+.04*i)
            yy = -.5-.5*i; g = VGroup(txt(r[0], 24, MUTED).move_to(point(cols[0], yy), aligned_edge=LEFT))
            for j, s in enumerate(r[1:]): g.add(txt(s, 24, [Y, X][j] if i == 0 else FG).move_to(point(cols[j+1], yy), aligned_edge=LEFT))
            self.a(FadeIn(g), t=.6)
        self.cue(.88); self.a(FadeIn(txt('Lehrwerte · Beispiel Nürnberg · Skizze schematisch', 20, MUTED).move_to(point(0, -3.1))))

    def v_e31_vasi(self):
        yg = -2.4; N, F = point(-3.2, yg), point(-1.0, yg); aN, aF = 16, 26; xl = -6.3
        def split(P, a):
            e = P+(P[0]-xl)/np.cos(a*DEGREES)*point(-np.cos(a*DEGREES), np.sin(a*DEGREES)); n = point(-np.sin(a*DEGREES), -np.cos(a*DEGREES))*.04
            return VGroup(Line(P-n, e-n, color=FG, stroke_width=3), Line(P+n, e+n, color=Z, stroke_width=3))
        self.a(Create(Line(point(-6.4, yg), point(.2, yg), color=MUTED, stroke_width=3)), *[FadeIn(Rectangle(width=.3, height=.14, color=FG, fill_color=FG, fill_opacity=.6).move_to(P+UP*.07)) for P in (N, F)],
               FadeIn(lab('nah', N+DOWN*.3, 20)), FadeIn(lab('fern', F+DOWN*.3, 20)), t=.8)
        self.cue(.12); self.a(Create(split(N, aN)), Create(split(F, aF)), FadeIn(lab('weiß oben · rot unten', point(-2.0, .9), 20, MUTED)), t=1.4)
        ci = point(3.6, .6)
        def panel(far, near):
            g = VGroup()
            for yy, cc in ((.5, far), (-.4, near)):
                for xx in (-.5, .5): g.add(Rectangle(width=.75, height=.36, color=cc, fill_color=cc, fill_opacity=.85).move_to(ci+point(xx, yy)))
            return g
        self.add(lab('fern', ci+point(-1.45, .5), 22, MUTED), lab('nah', ci+point(-1.45, -.4), 22, MUTED), lab('Bild für den Piloten', ci+UP*1.25, 22, MUTED))
        states = [(-2.0, Z, Z, 'unter dem Gleitpfad: zu tief', Z, .4), (-.7, Z, FG, 'auf dem Gleitpfad', GREEN, .52), (.95, FG, FG, 'über dem Gleitpfad: zu hoch', Y, .64)]
        pl = None; pn = None; tt = None
        for yy, far, near, s, col, f in states:
            self.cue(f); npl = side_plane(point(-5.6, yy), .55, X, tilt=-12); npn = panel(far, near); ntt = lab(s, ci+DOWN*1.1, 26, col)
            if pl is None: self.a(FadeIn(npl), FadeIn(npn), FadeIn(ntt))
            else: self.a(Transform(pl, npl), Transform(pn, npn), Transform(tt, ntt))
            if pl is None: pl, pn, tt = npl, npn, ntt
        self.cue(.75)
        g = stack([txt('Rot über Weiß: alles gut', 24, GREEN), txt('Rot über Rot: zu tief', 24, Z), txt('Weiß über Weiß: zu hoch', 24, Y)], point(3.6, -2.4), .2, 5)
        for i, m in enumerate(g): self.a(FadeIn(m), t=.6)

    def v_e31_minima(self):
        self.ch6_steps([txt('DH: Höhe über der Schwelle', 24, Y), txt('DA: Höhe über MSL', 24, GREEN), txt('Landung oder Durchstarten', 24, Z), txt('RVR: Sicht entlang der Bahn', 24, X)],
                   pos=point(3.9, 1.7), width=5.2, gap=.3, start=.2, end=.62)
        ye, ym = -1.6, -2.8; td = point(1.2, ye); sl = 3.0/7.4
        def gp(x): return point(x, ye+(td[0]-x)*sl)
        self.a(Create(DashedLine(point(-6.3, ye), point(5.6, ye), color=MUTED)), Create(Line(point(1.2, ye), point(5.4, ye), color=FG, stroke_width=9)), Create(DashedLine(point(-6.3, ym), point(5.6, ym), color=X)),
               FadeIn(lab('Schwellenhöhe', point(-5.3, ye-.25), 18, MUTED)), FadeIn(lab('MSL', point(-6.0, ym+.25), 20, X)), Create(DashedLine(gp(-6.2), td, color=GRID)), t=1)
        D = gp(-1.02); x = ValueTracker(-6.0); pl = always_redraw(lambda: side_plane(gp(x.get_value())+UP*.18, .5, X, tilt=-22))
        self.add(pl); self.a(x.animate(rate_func=linear).set_value(-1.3), t=4)
        self.ch6_cue(.12); self.a(Flash(D, color=Z), FadeIn(Dot(D, color=Z)), FadeIn(lab('Entscheidung', point(-2.4, .65), 22, Z)))
        self.a(GrowArrow(arrow(D, D+point(1.2, 1.3), Z)), FadeIn(lab('Durchstarten', D+point(1.75, 1.6), 20, Z)), GrowArrow(arrow(D+point(.15, -.12), D+point(1.2, -.55), GREEN)), FadeIn(lab('Landung', D+point(1.9, -.25), 20, GREEN)))
        self.ch6_cue(.32); self.a(GrowFromEdge(dbl(point(D[0], ye), point(D[0], D[1]-.1), Y), DOWN), FadeIn(lab('DH', point(D[0]+.35, ye+.22), 24, Y)))
        self.ch6_cue(.46); self.a(GrowFromEdge(dbl(point(-1.5, ym), point(-1.5, D[1]), GREEN), DOWN), FadeIn(lab('DA', point(-1.95, (ym+D[1])/2-.2), 24, GREEN)))
        self.ch6_cue(.6); self.a(GrowArrow(arrow(point(1.4, ye+.3), point(5.2, ye+.3), X)), FadeIn(lab('RVR', point(3.3, ye+.6), 24, X)))
        self.ch6_done()

    def v_e31_quiz(self):
        g = stack([txt('1  Drei Komponenten des ILS?', 34, Y), txt('Localizer · Glide Slope · Marker', 32, GREEN), txt('2  Gleitweg: m150 größer als m90. Vorzeichen? Lage?', 30, Y),
                   txt('DDM > 0  →  untere Zone, unter dem Gleitweg', 30, GREEN), txt('3  VASI: beide Balken weiß?', 34, Y), txt('zu hoch → steiler sinken, bis der ferne Balken rot ist', 28, GREEN)], ORIGIN, .45, 12)
        for m, f in zip(g, [.04, .16, .34, .55, .7, .84]): self.cue(f); self.a(FadeIn(m, shift=UP*.1))

    # ============================================================ 32 GNSS: vier Satelliten
    def v_e32_ranges(self):
        self.ch6_steps([eq(r'd=c_0\,(t_{\rm empf}-t_{\rm send})', 38), txt('Empfänger sendet nichts', 26), txt('Ergebnis: Kugelfläche um den Satelliten', 26, GREEN),
                    txt('2D-Bild: Bogen statt Kugel', 24, MUTED), txt('Satellitenposition nötig → Ephemeriden', 24, Y)], pos=RIGHT*3.5, width=5.8, start=.15, end=.88)
        S = point(-4.6, 1.8); R = point(-2.6, -1.0); d = np.linalg.norm(R-S); a0 = np.arctan2(*(R-S)[1::-1])
        self.a(FadeIn(sat_icon(S, 1.2)), FadeIn(VGroup(Dot(R, color=Y, radius=.1), lab('Empfänger', R+point(.2, -.4), 22, Y))), FadeIn(clock(S+point(.75, .35), GREEN)), FadeIn(clock(R+point(.7, .25), Y)), t=1)
        self.ch6_cue(.22)
        for k in range(3):
            w = Arc(radius=.3, start_angle=a0-.45, angle=.9, arc_center=S, color=GREEN, stroke_width=4); self.add(w)
            self.a(Transform(w, Arc(radius=d, start_angle=a0-.45, angle=.9, arc_center=S, color=GREEN, stroke_width=4)), t=1.3)
            if k < 2: self.remove(w)
        self.a(Create(DashedLine(S, R, color=MUTED)), FadeIn(eq('d', 32, GREEN).move_to((S+R)/2+point(-.3, -.2))))
        self.ch6_cue(.62); self.a(Indicate(w, color=GREEN), FadeIn(lab('Kugelfläche (hier: Bogen)', point(-1.6, .55), 22, GREEN)))
        self.ch6_done()

    def v_e32_intersection(self):
        self.ch6_steps([txt('1 Satellit: Kugelfläche', 26, X), txt('2 Satelliten: Schnittkreis\n(2D: zwei Punkte)', 24, GREEN), txt('3 Satelliten: (2D) ein Punkt', 26, Z),
                    txt('nur wenn die Laufzeiten stimmen …', 24, Y)], pos=point(3.9, .3), width=4.8, gap=.5, start=.05, end=.72)
        P = GN_P; r = [np.linalg.norm(P-s) for s in GN_S]; cols = [X, GREEN, Z]
        sats = [sat_icon(s, .9) for s in GN_S]; circ = [Circle(radius=ri, color=c, stroke_width=4).move_to(s) for ri, c, s in zip(r, cols, GN_S)]
        self.a(FadeIn(sats[0]), Create(circ[0]), t=1.2)
        self.ch6_cue(.08); self.a(FadeIn(sats[1]), Create(circ[1]), t=1.2)
        p1, p2 = circles_meet(GN_S[0], r[0], GN_S[1], r[1]); d1, d2 = Dot(p1, color=Y, radius=.1), Dot(p2, color=Y, radius=.1)
        self.ch6_cue(.15); self.a(FadeIn(d1), FadeIn(d2), Flash(p1, color=Y), Flash(p2, color=Y))
        self.ch6_cue(.3); self.a(FadeIn(sats[2]), Create(circ[2]), t=1.2)
        far = d1 if np.linalg.norm(p1-P) > np.linalg.norm(p2-P) else d2; near = d2 if far is d1 else d1
        self.a(FadeOut(far), near.animate.set_color(GREEN).scale(1.4), Flash(P, color=GREEN))
        self.ch6_done()

    def v_e32_clock(self):
        self.ch6_steps([txt('Satellit: Atomuhr', 26, GREEN), txt('Empfänger: einfache Uhr', 26, Z), eq(r'\rho_i=d_i+c_0\Delta t', 40), txt('Pseudostrecke statt Entfernung', 24),
                    eq(r'1\ \mu\mathrm s\cdot c_0\approx300\ \mathrm m', 36, Y), txt('Δt als weitere Unbekannte', 26, GREEN)], pos=point(3.75, .1), width=5.2, gap=.38, start=.05, end=.72)
        P = GN_P; r = [np.linalg.norm(P-s) for s in GN_S]; cols = [X, GREEN, Z]; b = ValueTracker(.3)
        self.add(*[sat_icon(s, .9) for s in GN_S], Dot(P, color=MUTED, radius=.05))
        circ = always_redraw(lambda: VGroup(*[Circle(radius=ri+b.get_value(), color=c, stroke_width=4).move_to(s) for ri, c, s in zip(r, cols, GN_S)]))
        def pts():
            g = VGroup()
            for i, j in ((0, 1), (0, 2), (1, 2)):
                q = circles_meet(GN_S[i], r[i]+b.get_value(), GN_S[j], r[j]+b.get_value()); g.add(Dot(min(q, key=lambda v: np.linalg.norm(v-P)), color=Y, radius=.08))
            return g
        D = always_redraw(pts)
        self.a(Create(circ), t=1.5); kg = lab('kein gemeinsamer Punkt', point(-3.0, 2.75), 24, Z)
        self.ch6_cue(.36); self.a(FadeIn(D), FadeIn(kg))
        rd = VGroup(eq(r'c_0\Delta t=', 32, Z), DecimalNumber(.3, num_decimal_places=2, font_size=32, color=Z)).arrange(RIGHT, buff=.15).move_to(point(-5.0, -2.95))
        rd[1].add_updater(lambda m: m.set_value(b.get_value()))
        self.ch6_cue(.66); self.a(FadeIn(rd)); self.a(b.animate.set_value(0), t=4)
        self.a(Flash(P, color=GREEN), FadeOut(kg), FadeIn(lab('gemeinsamer Punkt', point(-3.0, 2.75), 24, GREEN)), t=.8)
        self.ch6_done()

    def v_e32_equation(self):
        parts = [r'\rho_i', '=', r'\sqrt{(x-x_i)^2+(y-y_i)^2+(z-z_i)^2}', '+', r'c_0\Delta t', '+', r'\varepsilon_i']
        E = MathTex(*parts, font_size=50, color=FG).move_to(point(0, 1.9)); E[0].set_color(Y)
        self.a(Write(E[0:2]), t=1)
        self.cue(.12); self.a(Write(E[2]), E[2].animate.set_color(X), t=1.6)
        b1 = Brace(E[2], DOWN, color=X); self.a(FadeIn(b1), FadeIn(txt('geometrischer Abstand', 24, X).next_to(b1, DOWN, buff=.1)))
        self.cue(.38); self.a(Write(E[3:5]), E[4].animate.set_color(Z), t=1); b2 = Brace(E[4], DOWN, color=Z); self.a(FadeIn(b2), FadeIn(txt('Uhrenfehler', 24, Z).next_to(b2, DOWN, buff=.1)))
        self.cue(.46); self.a(Write(E[5:7]), E[6].animate.set_color(MUTED), t=1); b3 = Brace(E[6], DOWN, color=MUTED); self.a(FadeIn(b3), FadeIn(txt('Messabw.', 22, MUTED).next_to(b3, DOWN, buff=.1).shift(DOWN*.45)))
        self.cue(.55); unk = VGroup(*[VGroup(Square(1.0, color=c, fill_color=c, fill_opacity=.15), eq(s, 44, c)) for s, c in [('x', GREEN), ('y', GREEN), ('z', GREEN), (r'\Delta t', Z)]]).arrange(RIGHT, buff=.4).move_to(point(-1.2, -.9))
        for u in unk: u[1].move_to(u[0])
        self.a(LaggedStart(*[FadeIn(u, shift=UP*.15) for u in unk], lag_ratio=.3), t=2)
        self.add(txt('4 Unbekannte', 28).next_to(unk, RIGHT, buff=.5))
        self.cue(.7); self.a(FadeIn(txt('→  mindestens 4 Satelliten', 38, Y).move_to(point(0, -2.3))))
        self.cue(.82); self.a(FadeIn(txt('3 für den Ort · 1 für die Uhr', 26, MUTED).move_to(point(0, -3.0))))

    def v_e32_segments(self):
        sp = [point(x, 2.2) for x in (-2.2, 0, 2.2)]
        self.a(*[FadeIn(sat_icon(p, 1.1)) for p in sp], FadeIn(lab('Raumsegment: SV + Ersatz', point(4.9, 2.2), 24, X)), t=1)
        cb = RoundedRectangle(width=4.0, height=1.3, corner_radius=.15, color=Y).move_to(point(-4.0, -1.9)); ub = RoundedRectangle(width=4.0, height=1.3, corner_radius=.15, color=GREEN).move_to(point(4.0, -1.9))
        self.cue(.18); self.a(Create(cb), FadeIn(lab('Kontrollsegment', cb.get_center()+UP*.25, 28, Y)), FadeIn(lab('Monitoring · Kontrolle · Steuerung', cb.get_center()+DOWN*.3, 18)))
        self.cue(.32); a1 = arrow(sp[0]+point(-.3, -.3), cb.get_top()+point(.6, .05), MUTED); a2 = arrow(cb.get_top()+point(-.6, .05), sp[0]+point(-.75, -.25), Y)
        self.a(GrowArrow(a1), FadeIn(lab('überwachen', point(-1.6, .6), 20, MUTED)))
        self.a(GrowArrow(a2), FadeIn(lab('Uplink:\nBahndaten, Systemzeit', point(-5.3, .5), 20, Y)))
        self.cue(.58); self.a(Create(ub), FadeIn(lab('Nutzersegment', ub.get_center()+UP*.25, 28, GREEN)), FadeIn(lab('Empfänger, z. B. im Flugzeug', ub.get_center()+DOWN*.3, 18)))
        self.cue(.66); self.a(*[GrowArrow(arrow(p+point(.2, -.3), ub.get_top()+point(-1.2+1.2*i, .05), GREEN)) for i, p in enumerate(sp)], FadeIn(lab('Navigationssignale', point(5.55, .55), 20, GREEN)), t=1.2)
        self.cue(.8); self.a(Indicate(ub, color=GREEN), FadeIn(lab('nur empfangen → beliebig viele Nutzer', point(0, -3.05), 24, GREEN)))

    def v_e32_satellite(self):
        self.ch6_steps([txt('Bahnhöhe ≈ 20 200 km', 28, Y), txt('Bahnneigung ≈ 55°', 28, GREEN), txt('Atomuhr: Zeitbasis', 26), txt('Kommunikation · Missionsdaten', 24),
                    txt('Lage- und Bahnregelung', 24), txt('Uplink · Querlinks', 24), txt('system- und generationsabhängig', 22, MUTED)], pos=RIGHT*3.6, width=5.4, gap=.33, start=.05, end=.9)
        c = point(-3.4, -.2); re = .7; R = re*26578/6378
        self.a(FadeIn(Circle(radius=re, color=X, fill_color=X, fill_opacity=.25).move_to(c)), Create(DashedLine(c+LEFT*(R+.2), c+RIGHT*(R+.2), color=MUTED)), FadeIn(lab('Äquatorebene', c+point(-2.4, -.3), 20, MUTED)), t=1)
        self.ch6_cue(.06); self.a(Create(DashedVMobject(Circle(radius=R, color=GRID).move_to(c), num_dashes=60)), GrowArrow(arrow(c+RIGHT*re, c+RIGHT*R, Y)), FadeIn(lab('20 200 km', c+point((re+R)/2+.2, -.3), 22, Y)))
        orb = Ellipse(width=2*R, height=.7, color=GREEN, stroke_width=4).move_to(c).rotate(55*DEGREES)
        self.ch6_cue(.14); self.a(Create(orb), Create(Arc(radius=1.15, start_angle=0, angle=55*DEGREES, arc_center=c, color=GREEN)), FadeIn(lab('55°', c+point(1.4, .55), 24, GREEN)), t=1.4)
        s = sat_icon(orb.point_from_proportion(0), .8); self.add(s)
        self.ch6_cue(.25); self.a(MoveAlongPath(s, orb, rate_func=linear), t=6)
        self.ch6_done()

    def v_e32_ephemeris(self):
        self.ch6_steps([txt('Ephemeriden: tatsächliche Bahn', 26), txt('Bezugszeitpunkt + Bahnparameter', 26), txt('P: größte Erdnähe', 24, Y), txt('S: aktuelle Position', 24),
                    txt('Bodensegment aktualisiert', 24), txt('ohne genaue Zeit: nicht eindeutig', 22, MUTED)], pos=RIGHT*3.75, width=5.2, start=.1, end=.8)
        C = point(-3.2, -.2); a, b = 2.6, 1.6; f = np.sqrt(a*a-b*b); Ef = C+LEFT*f
        orb = Ellipse(width=2*a, height=2*b, color=GREEN, stroke_width=4).move_to(C)
        self.a(FadeIn(Circle(radius=.35, color=X, fill_color=X, fill_opacity=.3).move_to(Ef)), Create(orb), t=1.2)
        Pp = C+LEFT*a; self.ch6_cue(.3); self.a(FadeIn(Dot(Pp, color=Y)), FadeIn(lab('P', Pp+LEFT*.3, 26, Y)), FadeIn(lab('Perigäum', Pp+point(.1, -.45), 20, Y)))
        E = ValueTracker(PI); sp = lambda: C+point(a*np.cos(E.get_value()), b*np.sin(E.get_value()))
        s = always_redraw(lambda: VGroup(sat_icon(sp(), .8), lab('S', sp()+point(.45, .35), 26, FG)))
        self.ch6_cue(.42); self.add(s); self.a(FadeIn(lab('t₀', Pp+point(-.35, .5), 22, Y)), t=.5); self.a(E.animate.set_value(PI+2.4), t=3)
        self.ch6_cue(.62); upl = DashedLine(Ef+point(.3, .2), sp()+point(-.2, -.2), color=Y)
        self.a(Create(upl), FadeIn(lab('Bodensegment: Bahndaten', point(-1.4, -2.55), 22, Y)))
        self.ch6_cue(.88); self.a(FadeIn(lab('Ellipse stark übertrieben', point(-3.2, -2.95), 20, MUTED)))
        self.ch6_done()

    def v_e32_quiz(self):
        g = stack([txt('1  Warum vier Satellitensignale?', 34, Y), txt('x, y, z + Uhrenfehler Δt = 4 Unbekannte', 32, GREEN), txt('2  Empfängeruhr geht 1 µs falsch, ignoriert?', 32, Y),
                   eq(r'c_0\cdot1\ \mu\mathrm s\approx300\ \mathrm m', 42, GREEN), txt('3  Wer sendet die Systemzeit an die Satelliten?', 32, Y), txt('Kontroll- bzw. Bodensegment', 32, GREEN)], ORIGIN, .45, 12)
        for m, f in zip(g, [.04, .2, .42, .62, .75, .9]): self.cue(f); self.a(FadeIn(m, shift=UP*.1))

    # ============================================================ 33 GNSS-Signale und Fehler
    def v_e33_prn(self):
        self.ch6_steps([txt('Code: bekannt, wirkt zufällig', 24), txt('Kopie verschieben, vergleichen', 24, Y), txt('Maximum: Codes passen', 24, GREEN),
                    txt('Verschiebung = Laufzeit', 24, GREEN), txt('eigener Code je Satellit', 24, X)], pos=point(4.75, .3), width=3.8, gap=.5, start=.1, end=.9)
        rng = np.random.default_rng(11); N = 31; code = rng.choice([-1, 1], N); D = 7; x0, W, cw = -6.0, 16, .5
        def sq(off, y, col):
            # chip edges at k+off; explicit edge list (a running float position can stall on rounding)
            ed = [0.]+[k+off for k in range(int(np.floor(-off)), int(np.ceil(W-off))+1) if 1e-6 < k+off < W-1e-6]+[float(W)]; pts = []
            for a, b in zip(ed, ed[1:]):
                v = code[int(np.floor((a+b)/2-off)) % N]; pts += [point(x0+a*cw, y+.3*v), point(x0+b*cw, y+.3*v)]
            return path(pts, col, 3)
        self.a(Create(sq(D, 1.7, X)), FadeIn(lab('empfangen', point(-5.3, 2.3), 22, X)), t=1.2)
        s = ValueTracker(0); rep = always_redraw(lambda: sq(s.get_value(), .35, Y))
        self.ch6_cue(.2); self.a(Create(rep), FadeIn(lab('Kopie im Empfänger', point(-4.75, .95), 22, Y)), t=1)
        ts = np.linspace(0, W, 640, endpoint=False)
        def corr(sh): return np.mean([code[int(np.floor(t-D)) % N]*code[int(np.floor(t-sh)) % N] for t in ts])
        ax = VGroup(Line(point(-6.0, -2.2), point(0, -2.2), color=MUTED, stroke_width=2), Line(point(-6.0, -2.95), point(-6.0, -.75), color=MUTED, stroke_width=2), lab('Korrelation', point(-5.0, -.55), 20, MUTED), lab('Verschiebung →', point(.85, -2.2), 18, MUTED))
        self.ch6_cue(.3); self.a(Create(ax), t=.8)
        curve = path([point(-6.0+sh/12*6.0, -2.2+1.3*corr(sh)) for sh in np.linspace(0, 12, 241)], GREEN, 4)
        self.ch6_cue(.36); self.a(s.animate(rate_func=linear).set_value(12), Create(curve, rate_func=linear), t=8)
        self.a(s.animate.set_value(D), t=2)
        pk = point(-6.0+D/12*6.0, -2.2+1.3)
        self.ch6_cue(.7); self.a(Flash(pk, color=GREEN), FadeIn(lab('Maximum: Laufzeit', pk+point(1.7, .05), 22, GREEN)))
        self.ch6_done()

    def v_e33_message(self):
        self.ch6_steps([txt('Navigationsnachricht:', 28, Y), txt('Satellitenzeit', 26), txt('Synchronisation', 26), txt('Ephemeriden (eigene Bahn)', 26, Y),
                    txt('Almanach (Konstellation)', 26), txt('Ionosphärenkorrekturen', 26), txt('Status', 26), txt('Satellitenuhr: Zeitbasis', 24, GREEN)],
                   pos=RIGHT*3.6, width=5.4, gap=.28, start=.26, end=.7)
        ph = ValueTracker(0); rng = np.random.default_rng(3); chips = rng.choice([-1, 1], 64)
        def wave():
            p = ph.get_value(); xs = np.linspace(-6.2, -.6, 500)
            ys = [1.4+.5*chips[int(np.floor((x+6.2-p)/1.0)) % 64]*np.sin(2*PI*(x-p)/.28) for x in xs]
            return path([point(x, y) for x, y in zip(xs, ys)], X, 3)
        w = always_redraw(wave); ph.add_updater(lambda m, dt: m.increment_value(dt*.6)); self.add(ph)
        self.a(Create(w), FadeIn(lab('Träger mit Code', point(-3.4, 2.3), 22, X)), t=1.2)
        self.ch6_cue(.04); self.a(FadeIn(row('L1', '1575,42 MHz', 1.0, 30, X, FG).move_to(point(-3.6, .1))))
        self.ch6_cue(.14); self.a(FadeIn(row('L5', '1176,45 MHz (teilweise)', 1.0, 30, X, FG).move_to(point(-3.0, -.55))))
        self.ch6_cue(.78); self.a(FadeIn(fit(txt('Laufzeit + Nachricht → Entfernung zu bekannter Position', 22, GREEN), 6.2).move_to(point(-3.3, -2.3))))
        self.ch6_done()

    def v_e33_frames(self):
        x0, L = -6.2, 5.6
        self.add(lab('50 bit/s', point(-3.4, 2.75), 24, Y))
        sub = VGroup(Rectangle(width=L, height=.5, color=GREEN, fill_color=GREEN, fill_opacity=.15).move_to(point(x0+L/2, 1.9)), *[Line(point(x0+L*k/30, 1.65), point(x0+L*k/30, 2.15), color=GREEN, stroke_width=1) for k in range(1, 30)])
        self.cue(.1); self.a(FadeIn(sub), FadeIn(lab('Subframe', point(x0+.6, 2.38), 20, GREEN)))
        self.cue(.16); self.a(FadeIn(eq(r'\frac{300\ \mathrm{bit}}{50\ \mathrm{bit/s}}=6\ \mathrm s', 36, GREEN).move_to(point(3.2, 1.9))))
        fr = VGroup(*[Rectangle(width=L/5, height=.5, color=X, fill_color=GREEN if k == 0 else X, fill_opacity=.3 if k == 0 else .12).move_to(point(x0+L/10+L/5*k, .2)) for k in range(5)])
        self.cue(.3); self.a(FadeIn(fr), FadeIn(lab('Frame', point(x0+.45, .68), 20, X)), Create(DashedLine(fr[0].get_corner(UL), sub.get_corner(DL), color=GREEN)), Create(DashedLine(fr[0].get_corner(UR), sub[0].get_corner(DR), color=GREEN)))
        self.a(FadeIn(eq(r'5\cdot300=1500\ \mathrm{bit}', 34, X).move_to(point(3.2, .45))), FadeIn(eq(r'5\cdot6\ \mathrm s=30\ \mathrm s', 34, X).move_to(point(3.2, -.15))))
        su = VGroup(*[Rectangle(width=L/25, height=.5, color=Y, fill_color=X if k == 0 else Y, fill_opacity=.4 if k == 0 else .12, stroke_width=2).move_to(point(x0+L/50+L/25*k, -1.6)) for k in range(25)])
        self.cue(.48); self.a(FadeIn(su), FadeIn(lab('Superframe', point(x0+.7, -2.1), 20, Y)), Create(DashedLine(su[0].get_corner(UL), fr.get_corner(DL), color=X)), Create(DashedLine(su[0].get_corner(UR), fr.get_corner(DR), color=X)))
        self.a(FadeIn(eq(r'25\cdot30\ \mathrm s=750\ \mathrm s', 34, Y).move_to(point(3.2, -1.3))), FadeIn(eq(r'=12{,}5\ \mathrm{min}', 38, Y).move_to(point(3.2, -1.95))))
        self.cue(.72); self.a(FadeIn(txt('Ephemeriden · Almanach · System: unterschiedliche Zeitskalen', 24, MUTED).move_to(point(0, -2.85))))

    def v_e33_errors(self):
        self.ch6_steps([txt('Satellitenuhr', 26, Z), txt('Empfängeruhr (4. Unbekannte)', 26, Z), txt('Ephemeridenfehler', 26), txt('Ionosphäre · Troposphäre: Verzögerung', 24, X),
                    txt('Mehrweg · Abschattung', 26), txt('je Satellit verschieden', 24, MUTED)], pos=RIGHT*3.6, width=5.4, start=.06, end=.8)
        S = point(-5.4, 2.3); R = point(-2.0, -2.6); layers = [(.55, 1.15, X, 'Ionosphäre'), (-1.95, -1.3, GREEN, 'Troposphäre')]
        self.a(FadeIn(sat_icon(S, 1.1)), FadeIn(VGroup(Dot(R, color=Y, radius=.1), lab('Empfänger', R+point(0, -.4), 20, Y))), t=.8)
        for y0, y1, c, s in layers: self.add(Rectangle(width=6.0, height=y1-y0, stroke_width=0, fill_color=c, fill_opacity=.13).move_to(point(-3.4, (y0+y1)/2)), lab(s, point(-5.5, (y0+y1)/2), 20, c))
        self.add(Line(S, R, color=GRID, stroke_width=2))
        ys = np.linspace(0, 1, 401); pos = [S+(R-S)*u for u in ys]; slow = [any(y0 <= p[1] <= y1 for y0, y1, _, _ in layers) for p in pos]
        tcum = np.concatenate([[0], np.cumsum([(2.6 if s else 1.0) for s in slow[1:]])]); tcum /= tcum[-1]/1.35  # real signal needs 35 % longer here (schematic)
        tau = ValueTracker(0)
        ghost = always_redraw(lambda: Dot(S+(R-S)*min(tau.get_value(), 1), color=MUTED, radius=.09))
        real = always_redraw(lambda: Dot(S+(R-S)*np.interp(tau.get_value(), tcum, ys), color=Y, radius=.1))
        self.ch6_cue(.4); self.add(ghost, real); self.a(tau.animate(rate_func=linear).set_value(1.35), t=4.5)
        self.a(FadeIn(lab('Vakuum', R+point(.55, .35), 18, MUTED)), FadeIn(lab('verzögert → Strecke zu lang', point(-1.6, -.5), 20, Y)))
        self.ch6_cue(.08); self.a(FadeIn(clock(S+point(.8, .35), Z)), t=.5)
        self.ch6_cue(.16); self.a(FadeIn(clock(R+point(-.6, .25), Z)), t=.5)
        self.ch6_cue(.25); self.a(FadeIn(sat_icon(S+point(.6, -.3), 1.1).set_opacity(.35)), FadeIn(lab('Bahnfehler', S+point(1.6, -.5), 18, MUTED)), t=.6)
        self.ch6_cue(.55); self.a(FadeIn(Rectangle(width=.5, height=1.2, color=MUTED, fill_color=MUTED, fill_opacity=.2).move_to(R+point(1.5, .55))), t=.6)
        self.ch6_done()

    def v_e33_multipath(self):
        self.ch6_steps([txt('direkter Weg', 28, GREEN), txt('Reflexion an Gebäude/Gelände', 26, Z), txt('Umweg immer länger', 26), txt('→ zu große scheinbare Strecke', 26, Y),
                    txt('lokal: nicht von außen korrigierbar', 24), txt('Abschattung: direkter Weg blockiert', 24, MUTED)], pos=RIGHT*3.6, width=5.4, start=.06, end=.8)
        S = point(-5.8, 2.4); R = point(-3.6, -2.2); wall = -2.2; Rm = point(2*wall-R[0], R[1]); t = (wall-S[0])/(Rm[0]-S[0]); Q = S+(Rm-S)*t
        self.a(FadeIn(sat_icon(S, 1.1)), Create(Line(point(-6.4, -2.5), point(-.6, -2.5), color=MUTED, stroke_width=3)), FadeIn(Rectangle(width=.8, height=3.3, color=MUTED, fill_color=MUTED, fill_opacity=.2).move_to(point(-1.8, -.85))),
               FadeIn(VGroup(Line(R+DOWN*.3, R, color=Y, stroke_width=3), Dot(R, color=Y, radius=.1))), FadeIn(lab('Empfänger', R+point(-1.0, -.05), 20, Y)), t=1)
        dl = Line(S, R, color=GREEN, stroke_width=4); rl = path([S, Q, R], Z, 4)
        self.ch6_cue(.1); self.a(Create(dl), FadeIn(lab('direkt', point(-5.75, .5), 22, GREEN)))
        self.ch6_cue(.2); self.a(Create(rl), FadeIn(lab('Umweg', point(-2.95, .75), 22, Z)), t=1.5)
        self.ch6_cue(.36); d1, d2 = Dot(S, color=GREEN, radius=.1), Dot(S, color=Z, radius=.1); self.add(d1, d2)
        L1, L2 = np.linalg.norm(R-S), np.linalg.norm(Q-S)+np.linalg.norm(R-Q); T = 2.5
        self.a(MoveAlongPath(d1, dl, rate_func=linear, run_time=T*L1/L2), MoveAlongPath(d2, rl, rate_func=linear, run_time=T), t=T)
        self.add(lab('später', R+point(.75, .3), 20, Z))
        self.ch6_cue(.78); blk = Rectangle(width=.5, height=.9, color=Z, fill_color=Z, fill_opacity=.5).move_to((S+R)/2+point(.0, -.3))
        self.a(FadeIn(blk), dl.animate.set_stroke(opacity=.25), FadeIn(lab('Abschattung', blk.get_center()+LEFT*1.1, 20, Z)))
        self.ch6_done()

    def v_e33_dop(self):
        w = .32
        def case(P, angs, col, f, L=2.6):
            us = [point(np.cos(a*DEGREES), np.sin(a*DEGREES)) for a in angs]; g = VGroup()
            for u in us:
                n = point(-u[1], u[0]); g.add(*[Line(P+u*s*w-n*L, P+u*s*w+n*L, color=col, stroke_width=2) for s in (-1, 1)])
            sats = VGroup(*[VGroup(sat_icon(P+u*2.35, .75), DashedLine(P+u*.35, P+u*2.1, color=MUTED)) for u in us])
            vs = [lines_meet(P+us[0]*s1*w, point(-us[0][1], us[0][0]), P+us[1]*s2*w, point(-us[1][1], us[1][0])) for s1, s2 in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
            area = Polygon(*vs, color=Y, fill_color=Y, fill_opacity=.5, stroke_width=2)
            self.cue(f); self.a(FadeIn(sats), FadeIn(Dot(P, color=FG, radius=.07)), t=.8); self.a(Create(g), t=1.2); self.a(FadeIn(area), t=.8)
        self.add(lab('Ungünstige Geometrie', point(-3.4, 2.7), 28, Z), lab('Günstige Geometrie', point(3.4, 2.7), 28, GREEN), Line(point(0, -2.4), point(0, 2.4), color=GRID))
        case(point(-3.4, -.9), (80, 100), Z, .3); self.add(lab('großer DOP', point(-3.4, -2.6), 26, Z))
        case(point(3.4, -.9), (135, 45), GREEN, .5, 1.9); self.add(lab('kleiner DOP', point(3.4, -2.6), 26, GREEN))
        self.cue(.82); self.a(FadeIn(txt('DOP: Verstärkung gleicher Messfehler durch die Geometrie', 24, MUTED).move_to(point(0, -3.15))))

    def v_e33_dop_types(self):
        self.ch6_steps([txt('GDOP: Position + Uhr', 26), txt('PDOP: 3D-Position', 26), txt('HDOP: horizontal · VDOP: vertikal', 24), txt('HDOP < 4 sehr gut · > 8 schlecht', 24, GREEN),
                    txt('GDOP < 5 (Lehrmodell)', 24, GREEN)], pos=point(3.5, .6), width=5.6, gap=.4, start=.06, end=.42)
        c = point(-3.6, -.3); R = 2.2
        self.a(Create(Circle(radius=R, color=MUTED, stroke_width=3).move_to(c)), Create(DashedVMobject(Circle(radius=R/2, color=GRID).move_to(c), num_dashes=30)), FadeIn(Dot(c, color=FG, radius=.05)),
               FadeIn(lab('Zenit', c+point(.45, -.25), 18, MUTED)), FadeIn(lab('Horizont', c+point(0, -R-.3), 20, MUTED)), t=1)
        def cfg(pts): return VGroup(*[sat_icon(c+p, .6) for p in pts])
        A = [point(np.cos(a)*.3, np.sin(a)*.3) for a in np.linspace(0, TAU, 4, endpoint=False)+.4]
        B = [R*point(np.cos(a), np.sin(a)) for a in np.linspace(0, TAU, 4, endpoint=False)+.3]
        C3 = [ORIGIN]+[R*.95*point(np.cos(a), np.sin(a)) for a in np.linspace(0, TAU, 3, endpoint=False)+PI/2]
        s = cfg(A); t = lab('HDOP ungünstig', c+UP*(R+.35), 26, Z)
        self.ch6_cue(.5); self.a(FadeIn(s), FadeIn(t))
        self.ch6_cue(.62); self.a(Transform(s, cfg(B)), Transform(t, lab('VDOP oft schlechter', c+UP*(R+.35), 26, Y)), t=1.8)
        self.ch6_cue(.72); self.a(Transform(s, cfg(C3)), Transform(t, lab('gute PDOP-Geometrie', c+UP*(R+.35), 26, GREEN)), t=1.8)
        self.ch6_cue(.9); self.a(FadeIn(fit(txt('Lehrwerte, keine Zulassungsvorgaben', 22, MUTED), 5.6).move_to(point(3.5, -2.4))))
        self.ch6_done()

    def v_e33_geoid(self):
        self.ch6_steps([eq(r'h=H+N', 46), eq(r'H=h-N', 46, GREEN), txt('h: Ellipsoidhöhe (GNSS)', 26, Y), txt('H: Höhe über Geoid ≈ MSL', 26, GREEN), txt('N: Geoidundulation (±)', 26, Z),
                    txt('Geoidraster interpoliert → Höhenfehler', 22), txt('MSL-Geländehöhe ≠ AGL', 24, MUTED)], pos=RIGHT*3.6, width=5.4, gap=.32, start=.4, end=.92)
        def m(fx, fy): return point(-6.2+.62*fx, -2.6+1.1*fy)
        ell = path([m(fx, fy) for fx, fy in [(0, 1.2), (1, 1.25), (2, 1.34), (3, 1.42), (4, 1.35), (5, 1.28), (6, 1.22), (7, 1.16), (8, 1.2), (9, 1.29), (10, 1.34)]], X, 4)
        geo = path([m(fx, fy) for fx, fy in [(0, 1.6), (1, 1.7), (2, 1.45), (3, 1.9), (4, 1.85), (5, 1.32), (6, 1.3), (7, 1.7), (8, 1.95), (9, 1.75), (10, 1.72)]], GREEN, 4)
        ter = Polygon(*[m(*q) for q in [(0, 1.8), (1.3, 1.85), (2.6, 2.6), (4, 3.9), (5.2, 3.3), (6.7, 3.6), (8, 2.4), (10, 2.25), (10, 1.72), (8, 1.95), (7, 1.7), (6, 1.3), (5, 1.32), (4, 1.85), (3, 1.9), (2, 1.45), (1, 1.7), (0, 1.6)]],
                      color=MUTED, fill_color=GRID, fill_opacity=.6, stroke_width=2)
        self.a(Create(ell), FadeIn(lab('Ellipsoid (WGS 84)', m(8.4, .75), 20, X)), t=1.2)
        self.ch6_cue(.14); self.a(Create(geo), FadeIn(lab('Geoid ≈ MSL', m(8.9, 1.52), 20, GREEN)), t=1.2)
        self.a(FadeIn(ter), FadeIn(lab('Gelände', m(6.5, 3.95), 20, MUTED)))
        self.ch6_cue(.26); self.a(GrowFromEdge(dbl(m(7.1, 1.16), m(7.1, 1.7), Z), DOWN), FadeIn(eq('N', 30, Z).move_to(m(7.1, 1.43)+RIGHT*.3)))
        self.ch6_cue(.32); self.a(GrowFromEdge(dbl(m(4.38, 1.36), m(4.38, 3.75), Y), DOWN), FadeIn(eq('h', 32, Y).move_to(m(4.38, 2.6)+RIGHT*.3)))
        self.a(GrowFromEdge(dbl(m(3.92, 1.88), m(3.92, 3.8), GREEN), DOWN), FadeIn(eq('H', 32, GREEN).move_to(m(3.92, 2.8)+LEFT*.32)))
        self.ch6_done()

    def v_e33_quiz_signals(self):
        g = stack([txt('1  Vier Satelliten eng am Zenit: HDOP?', 34, Y), txt('groß, ungünstig: Blickrichtungen fast gleich', 30, GREEN), txt('2  Uhrkorrektur gegen Ionosphärenfehler?', 34, Y),
                   txt('nein: Uhr wirkt auf alle gleich, Ionosphäre je Satellit verschieden', 26, GREEN), txt('3  Welche Höhe liefert GNSS direkt?', 34, Y), eq(r'h\ \text{(Ellipsoid)},\qquad H=h-N', 40, GREEN)], ORIGIN, .45, 12)
        for m, f in zip(g, [.04, .18, .38, .56, .74, .86]): self.cue(f); self.a(FadeIn(m, shift=UP*.1))

    # ============================================================ 34 DGPS / SBAS / GBAS
    def v_e34_principle(self):
        self.ch6_steps([txt('Fehler regional ähnlich', 26), txt('Referenzstation: Position bekannt', 24, GREEN), eq(r'\Delta\rho=\rho_{\rm gem}-\rho_{\rm ber}', 36, Y),
                    txt('Korrektur an Empfänger der Umgebung', 22), eq(r'\rho_{\rm korr}=\rho-\Delta\rho', 38, GREEN), txt('Mehrweg am eigenen Empfänger bleibt', 22, MUTED)],
                   pos=RIGHT*3.6, width=5.4, gap=.36, start=.1, end=.88)
        S = point(-3.4, 2.4); G = point(-5.0, -1.8); A = point(-.8, -1.0); e = .55
        self.a(FadeIn(sat_icon(S, 1.1)), FadeIn(station(G, GREEN, .22)), FadeIn(lab('Referenz:\nPosition bekannt', G+point(1.75, -.75), 18, GREEN)), FadeIn(mini_plane(A, 200, .14)), t=1)
        uG, uA = normalize(G-S), normalize(A-S)
        self.ch6_cue(.2); self.a(Create(Line(S, G, color=GREEN, stroke_width=4)), FadeIn(lab('berechnet', (S+G)/2+point(-.75, .1), 20, GREEN)), t=1.2)
        self.ch6_cue(.32); mg = Line(S+point(.08, 0), G+uG*e+point(.08, 0), color=Z, stroke_width=3); self.a(Create(mg), FadeIn(lab('gemessen', G+uG*e+point(-.2, -.35), 20, Z)), t=1.2)
        self.a(Indicate(Line(G, G+uG*e, color=Y, stroke_width=8), color=Y), FadeIn(eq(r'\Delta\rho', 30, Y).move_to(G+uG*e/2+point(.5, -.1))))
        self.ch6_cue(.44); ma = Line(S, A+uA*e*.95, color=Z, stroke_width=3); self.a(Create(ma), t=1)
        self.ch6_cue(.5); link = VGroup(*[Arc(radius=r, start_angle=-.35, angle=.7, arc_center=G+point(.3, .15), color=Y, stroke_width=3).rotate(np.arctan2(*(A-G)[1::-1]), about_point=G+point(.3, .15)) for r in (.5, .8, 1.1)])
        self.a(LaggedStart(*[Create(a) for a in link], lag_ratio=.3), FadeIn(lab('Korrektur', (G+A)/2+point(.1, .5), 20, Y)), t=1.2)
        self.ch6_cue(.6); self.a(Transform(ma, Line(S, A, color=GREEN, stroke_width=4)), t=1.5)
        self.ch6_done()

    def v_e34_sbas(self):
        self.ch6_steps([txt('viele Referenzstationen', 26, GREEN), txt('über geostationäre Satelliten', 26, X), txt('großes Gebiet', 26), txt('+ Integritätsinformation', 26, Y),
                    txt('WAAS: Nordamerika', 28), txt('EGNOS: Europa', 28)], pos=RIGHT*3.6, width=5.4, start=.12, end=.88)
        reg = Ellipse(width=5.6, height=2.1, color=MUTED).move_to(point(-3.45, -1.9)); Gs = point(-3.4, 2.3)
        sts = [point(x, y) for x, y in [(-5.6, -1.8), (-4.6, -1.2), (-3.4, -2.5), (-2.3, -1.4), (-1.4, -2.0), (-4.2, -2.4)]]
        self.a(Create(reg), FadeIn(lab('großes Gebiet', point(-3.45, -3.2), 20, MUTED)), t=.8)
        self.ch6_cue(.1); self.a(*[FadeIn(station(p, GREEN, .14)) for p in sts], t=.8)
        up = point(-3.4, -1.75); self.add(Square(.22, color=Y, fill_color=Y, fill_opacity=.5).move_to(up))
        self.ch6_cue(.22); self.a(*[Create(DashedLine(p, up, color=GREEN, stroke_width=2)) for p in sts if np.linalg.norm(p-up) > .3], t=.8)
        self.ch6_cue(.3); self.a(FadeIn(sat_icon(Gs, 1.2)), FadeIn(lab('geostationär', Gs+point(1.5, 0), 22, X)), GrowArrow(arrow(up+UP*.2, Gs+DOWN*.3, Y)), FadeIn(lab('Uplink', point(-3.0, .6), 20, Y)))
        cone = Polygon(Gs+DOWN*.25, reg.get_left()+UP*.2, reg.get_right()+UP*.2, color=X, fill_color=X, fill_opacity=.1, stroke_width=2)
        pls = [mini_plane(point(x, y), 60, .1) for x, y in [(-5.2, -.9), (-3.0, -1.1), (-1.6, -.95)]]
        self.ch6_cue(.38); self.a(FadeIn(cone), *[FadeIn(p) for p in pls], t=1)
        self.ch6_cue(.5); self.a(FadeIn(lab('Korrekturen + Integrität', point(-5.0, .9), 22, X)))
        self.ch6_done()

    def v_e34_gbas(self):
        self.ch6_steps([txt('lokale Referenzstation', 26, GREEN), txt('Korrekturen per VHF-Datenlink', 26, Y), txt('Flugzeuge in der Umgebung', 26), txt('nah dran → Fehler sehr ähnlich', 24),
                    txt('SBAS: Satellit, groß · GBAS: VHF, lokal', 22, MUTED)], pos=RIGHT*3.6, width=5.4, start=.06, end=.86)
        c = point(-3.4, -.6); rw = Rectangle(width=3.4, height=.32, color=FG, stroke_width=3).move_to(c+DOWN*.9)
        self.a(FadeIn(rw), *[FadeIn(Dot(c+point(x, -.35), color=GREEN, radius=.07)) for x in (-1.6, -1.2, -.8)], FadeIn(lab('Referenzempfänger', c+point(-1.2, 0), 18, GREEN)), t=.8)
        M = c+point(.9, -.2); self.a(FadeIn(VGroup(Line(M+DOWN*.3, M+UP*.3, color=Y, stroke_width=4), Dot(M+UP*.3, color=Y))), FadeIn(lab('VHF', M+point(.4, .1), 20, Y)), t=.6)
        A = point(-1.5, 1.6); self.a(FadeIn(mini_plane(A, 225, .14)), t=.6)
        cov = DashedVMobject(Circle(radius=2.4, color=GREEN).move_to(c), num_dashes=50)
        self.ch6_cue(.12)
        for k in range(3):
            w = Arc(radius=.2, start_angle=-.5, angle=1.0, arc_center=M+UP*.3, color=Y, stroke_width=3).rotate(np.arctan2(*(A-M)[1::-1]), about_point=M+UP*.3); self.add(w)
            self.a(w.animate.scale(8, about_point=M+UP*.3).set_stroke(opacity=0), t=1.1); self.remove(w)
        self.add(lab('VHF-Datenlink', point(-.25, 1.0), 20, Y))
        self.ch6_cue(.4); self.a(Create(cov), FadeIn(lab('Flughafenumfeld', c+point(0, 2.6), 22, GREEN)), t=1.2)
        self.ch6_done()

    def v_e34_compare(self):
        cols = [-6.2, -2.4, 1.2, 4.6]; rows = [('', 'DGPS', 'SBAS', 'GBAS'), ('Quelle', 'Referenzstation', 'viele Referenzstationen', 'Station am Flughafen'),
                                              ('Übertragung', 'an die Umgebung', 'geostationäre Satelliten', 'VHF-Datenlink'), ('Abdeckung', 'Umgebung', 'großes Gebiet', 'Flughafenumfeld'),
                                              ('Beispiele', '—', 'WAAS · EGNOS', '—')]
        for i, r in enumerate(rows):
            self.cue([0, .08, .22, .32, .3][i] if i < 4 else .26); y = 2.3-.6*i
            g = VGroup(txt(r[0], 22, MUTED).move_to(point(cols[0], y), aligned_edge=LEFT), *[fit(txt(s, 28 if i == 0 else 22, [X, Y, GREEN][j] if i == 0 else FG), 3.2).move_to(point(cols[j+1], y)) for j, s in enumerate(r[1:])])
            self.a(FadeIn(g), t=.6)
        self.cue(.5); self.a(FadeIn(fit(txt('Kontrollfrage: Strecke quer durch Europa, fern jedes Flughafens: SBAS oder GBAS?', 26, Y), 12.6).move_to(point(0, -.9))))
        self.cue(.75); self.a(FadeIn(fit(txt('SBAS (EGNOS): großräumig', 30, GREEN), 12).move_to(point(0, -1.8))))
        self.cue(.88); self.a(FadeIn(fit(txt('GBAS nur im Flughafenumfeld mit Bodenstation', 26, MUTED), 12).move_to(point(0, -2.55))))

    def v_e34_chapter_recap(self):
        tiles = [('NDB / ADF', 'Peilung', Y), ('VOR', 'Phasendifferenz', X), ('DME', 'Laufzeit', GREEN), ('LORAN-C', 'Laufzeitdifferenz', Z),
                 ('ILS', 'Modulationsdifferenz', Y), ('GNSS', 'Pseudostrecken', GREEN), ('DGPS / SBAS / GBAS', 'Korrekturen', X)]
        pos = [point(x, 1.4) for x in (-4.65, -1.55, 1.55, 4.65)]+[point(x, -.6) for x in (-3.1, 0, 3.1)]; boxes = []
        for i, ((n, p, c), q) in enumerate(zip(tiles, pos)):
            self.cue(.1+.09*i); b = RoundedRectangle(width=2.9, height=1.35, corner_radius=.15, color=c).move_to(q); boxes.append(b)
            self.a(Create(b), FadeIn(fit(txt(n, 26, c), 2.6).move_to(q+UP*.25)), FadeIn(fit(txt(p, 22), 2.6).move_to(q+DOWN*.3)), t=.8)
        self.cue(.8); self.a(*[Indicate(boxes[i], color=Y, scale_factor=1.06) for i in (2, 3, 5)], t=1.2)
        self.a(GrowArrow(arrow(point(-2.2, -2.5), point(.9, -2.5), Y)), FadeIn(txt('Radar: Laufzeit des Echos', 28, Y).move_to(point(3.4, -2.5))))
