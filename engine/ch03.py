"""Chapter 3: Kreisel. Visual methods v_<visual> for the scenes in videos/03_*/."""
from common import *

# ---------------------------------------------------------------------------
# Oblique 3D projection for gyro sketches: world x right, y depth, z up.
AZ, EL = 25*DEGREES, 20*DEGREES
B_VERT = np.array([[0., 1, 0], [0, 0, 1], [1, 0, 0]])  # local spin x -> up, inner axis y -> lateral, outer axis z -> fore-aft

def p3(v, c=ORIGIN, s=1., el=EL):
    x, y, z = v; ca, sa = np.cos(AZ), np.sin(AZ)
    return c+s*point(x*ca-y*sa, z*np.cos(el)+(x*sa+y*ca)*np.sin(el))

def poly3(pts, c, s, color, sw=4, el=EL):
    return VMobject(color=color, stroke_width=sw).set_points_as_corners(np.array([p3(p, c, s, el) for p in pts]))

def ring3(M, r, i, j, c, s, color, sw=4, fill=0., n=72, center=(0, 0, 0), el=EL):
    e = np.eye(3); o = np.array(center, float)
    m = poly3([o+M@(r*np.cos(t)*e[i]+r*np.sin(t)*e[j]) for t in np.linspace(0, TAU, n+1)], c, s, color, sw, el)
    if fill: m.set_fill(color, fill)
    return m

def arrow3(a, b, c, s, color):
    return arrow(p3(a, c, s), p3(b, c, s), color)

def gimbal(psi=0., theta=0., spin=0., B=np.eye(3), c=ORIGIN, s=1., R1=1.9, R2=1.45, r=.8, Lext=1.0):
    """Two-gimbal gyro. Local frame: outer axis z, inner axis y, spin axis x. B maps local to world."""
    Mo = B@rot(2, psi); Mi = Mo@rot(1, theta); W, H = R1+.45, R1+.4
    P = lambda M, v: p3(M@np.array(v, float), c, s)
    g = VGroup()
    g.frame = VMobject(color=MUTED, stroke_width=5).set_points_as_corners([P(B, v) for v in [(-W, 0, -H), (W, 0, -H), (W, 0, H), (-W, 0, H), (-W, 0, -H)]])
    g.oaxis = DashedLine(P(B, (0, 0, -H-.3)), P(B, (0, 0, H+.3)), color=FG, stroke_width=2)
    g.ostubs = VGroup(*[line(P(Mo, (0, 0, k*R1)), P(B, (0, 0, k*H)), FG, 6) for k in (-1, 1)])
    g.outer = ring3(Mo, R1, 1, 2, c, s, X, 5)
    g.iaxis = DashedLine(P(Mo, (0, -R1-.3, 0)), P(Mo, (0, R1+.3, 0)), color=FG, stroke_width=2)
    g.istubs = VGroup(*[line(P(Mi, (0, k*R2, 0)), P(Mo, (0, k*R1, 0)), FG, 6) for k in (-1, 1)])
    g.inner = ring3(Mi, R2, 0, 1, c, s, Y, 5)
    g.rotor = ring3(Mi, r, 1, 2, c, s, GREEN, 4, .3)
    Ms = Mi@rot(0, spin)
    g.spokes = VGroup(*[line(P(Ms, (0, -r*np.cos(a), -r*np.sin(a))), P(Ms, (0, r*np.cos(a), r*np.sin(a))), GREEN, 3) for a in (0, PI/3, 2*PI/3)])
    g.saxis = line(P(Mi, (-R2, 0, 0)), P(Mi, (R2, 0, 0)), Z, 6)
    g.L = arrow(P(Mi, (R2, 0, 0)), P(Mi, (R2+Lext, 0, 0)), Z)
    g.center = Dot(P(B, (0, 0, 0)), radius=.07, color=FG)
    g.add(g.frame, g.oaxis, g.ostubs, g.outer, g.iaxis, g.istubs, g.inner, g.rotor, g.spokes, g.saxis, g.L)
    return g

def keep_axis(B, sdir=np.array([1., 0, 0])):
    """Gimbal angles (psi, theta) that keep the spin axis pointing along world direction sdir."""
    sb = B.T@sdir
    return np.arctan2(sb[1], sb[0]), -np.arcsin(np.clip(sb[2], -1, 1))

def rotor2d(c, r=.32, a=0., color=GREEN):
    return VGroup(Circle(radius=r, color=color, stroke_width=3, fill_opacity=.25).move_to(c), *[line(c+r*point(np.cos(a+k*PI/3), np.sin(a+k*PI/3)), c-r*point(np.cos(a+k*PI/3), np.sin(a+k*PI/3)), color, 2) for k in range(3)])

def spring(a, b, n=7, w=.13, color=MUTED):
    d = b-a; L = np.linalg.norm(d); u = d/L; q = point(-u[1], u[0])
    pts = [a, a+u*L*.12]+[a+u*L*(.12+.76*(k+.5)/n)+q*w*(1 if k % 2 else -1) for k in range(n)]+[a+u*L*.88, b]
    return path(pts, color, 3)

def horizon_disc(c, R, roll, d):
    """Attitude indicator ball clipped to a circle: horizon rotated by roll (rad, ccw) and offset d along its normal."""
    n = roll+PI/2; al = np.arccos(np.clip(d/R, -.999, .999))
    arc = lambda a0, a1: [c+R*point(np.cos(t), np.sin(t)) for t in np.linspace(a0, a1, 50)]
    sky = Polygon(*arc(n-al, n+al), stroke_width=0, fill_color=X, fill_opacity=.45)
    ground = Polygon(*arc(n+al, n-al+TAU), stroke_width=0, fill_color=Y, fill_opacity=.28)
    u = point(np.cos(roll), np.sin(roll)); nv = point(-np.sin(roll), np.cos(roll)); m = c+nv*d; h = R*np.sin(al)
    ladder = VGroup(*[line(m+nv*k*.32-u*(.3 if k % 2 == 0 else .17), m+nv*k*.32+u*(.3 if k % 2 == 0 else .17), FG, 2) for k in (-2, -1, 1, 2)])
    return VGroup(sky, ground, ladder, line(m-u*h, m+u*h, FG, 4))


class Ch03:
    # ------------------------------------------------------------- helpers
    def _c3_spin(self, rate=5.):
        t = ValueTracker(0); t.add_updater(lambda m, dt: m.increment_value(rate*dt)); self.add(t); return t

    def _c3_seq(self, items, cues, pos=RIGHT*3.4, gap=.35, width=5.9):
        g = stack(items, pos, gap, width)
        for m, f in zip(g, cues): self.cue(f); self.a(FadeIn(m, shift=UP*.1), t=.8)
        return g

    def _c3_live(self, f):
        """Draw f() once with Create, then keep it redrawn every frame."""
        m = f(); self.a(Create(m), t=1.6); self.remove(m); d = always_redraw(f); self.add(d); return d

    # ======================================================== episode 13
    def v_e13_cockpit(self):
        names = ['Fahrtmesser', 'Kreiselhorizont', 'Höhenmesser', 'Wendezeiger', 'Kurskreisel', 'Variometer']
        pos = [point(-5.0+2.1*(i % 3), .95-(i//3)*2.4) for i in range(6)]
        rings = [Circle(radius=.72, color=MUTED, stroke_width=4).move_to(p) for p in pos]
        ticks = VGroup(*[line(p+.6*point(np.cos(a), np.sin(a)), p+.7*point(np.cos(a), np.sin(a)), MUTED, 2) for p in pos for a in np.linspace(0, TAU, 12, endpoint=False)])
        self.a(*[Create(r) for r in rings], FadeIn(ticks), *[FadeIn(txt(n, 21).next_to(r, DOWN, buff=.12)) for n, r in zip(names, rings)], t=1.8)
        g = stack([txt('Sechs Hauptinstrumente', 30), txt('+ Magnetkompass: Richtungsbezug', 25, Y), txt('Luftdruck', 33, X), txt('Fahrtmesser · Höhenmesser · Variometer', 24),
                   txt('Kreisel als Referenz', 33, GREEN), txt('Horizont · Kurskreisel · Wendezeiger', 24), txt('Warum Referenz? Wie gelagert?', 26, MUTED)], RIGHT*3.55, .32, 5.7)
        self.cue(.05); self.a(FadeIn(g[0]))
        cc = point(-2.9, 2.45); comp = VGroup(Circle(radius=.36, color=Y, stroke_width=3).move_to(cc), Polygon(cc+UP*.27, cc+RIGHT*.07, cc+DOWN*.27, cc+LEFT*.07, color=Y, fill_opacity=.5, stroke_width=2), txt('Kompass', 21, Y).next_to(cc, RIGHT, buff=.5))
        self.cue(.22); self.a(FadeIn(comp), FadeIn(g[1]))
        needles = VGroup(*[line(pos[i], pos[i]+.5*point(np.cos(a), np.sin(a)), X, 4) for i, a in [(0, 2.2), (2, .9), (5, PI)]])
        self.cue(.41); self.a(*[rings[i].animate.set_color(X) for i in (0, 2, 5)], Create(needles), FadeIn(g[2]), FadeIn(g[3]))
        sp = self._c3_spin(4.)
        self.cue(.50); self.a(*[rings[i].animate.set_color(GREEN) for i in (1, 3, 4)], FadeIn(g[4]), FadeIn(g[5]))
        self.add(*[always_redraw(lambda i=i: rotor2d(pos[i], .36, sp.get_value())) for i in (1, 3, 4)])
        self.cue(.72); self.a(FadeIn(g[6]))

    def v_e13_symmetric(self):
        sp = self._c3_spin(4.); cs = [point(-5.0, 1.15), point(-2.4, 1.15), point(-5.0, -1.45), point(-2.4, -1.45)]
        k, z, ke, rad = cs
        sphere = VGroup(Circle(radius=.68, color=X, fill_opacity=.2).move_to(k), Ellipse(width=1.36, height=.36, color=X, stroke_width=2).move_to(k))
        e1, e2 = Ellipse(width=1.2, height=.34, color=Y).move_to(z+UP*.55), Ellipse(width=1.2, height=.34, color=Y).move_to(z+DOWN*.55)
        cyl = VGroup(e1, e2, line(z+point(-.6, .55), z+point(-.6, -.55), Y), line(z+point(.6, .55), z+point(.6, -.55), Y))
        cone = VGroup(Ellipse(width=1.3, height=.36, color=GREEN).move_to(ke+DOWN*.55), line(ke+point(-.65, -.55), ke+UP*.7, GREEN), line(ke+point(.65, -.55), ke+UP*.7, GREEN))
        def wheel():
            M = rot(2, sp.get_value()); c0 = rad+DOWN*.05
            return VGroup(ring3(np.eye(3), .85, 0, 1, c0, 1, Z, 4, .15), ring3(np.eye(3), .18, 0, 1, c0, 1, Z, 3),
                          *[line(p3(M@(.18*np.array([np.cos(a), np.sin(a), 0])), c0), p3(M@(.85*np.array([np.cos(a), np.sin(a), 0])), c0), Z, 2) for a in np.linspace(0, TAU, 6, endpoint=False)])
        names = ['Kugel', 'Zylinder', 'Kegel', 'Rad']; shapes = [sphere, cyl, cone, wheel()]
        for i, (sh, c) in enumerate(zip(shapes, cs)):
            self.a(Create(sh), Create(DashedLine(c+DOWN*1.0, c+UP*1.0, color=FG, stroke_width=2)), FadeIn(txt(names[i], 23, MUTED).move_to(c+DOWN*1.22)), t=.7)
        self.remove(shapes[3]); self.add(always_redraw(wheel))
        self._c3_seq([txt('Schnell rotierender starrer Körper', 27), txt('Symmetrisch: Masse und Geometrie', 27), txt('Symmetrieachse = Figurenachse', 27, Z),
                      txt('Läufer dreht um die Laufachse', 27, GREEN), txt('Ideal: Laufachse = Hauptträgheitsachse', 24, MUTED)], [.1, .27, .42, .62, .82])

    def v_e13_angular_momentum(self):
        c = point(-3.4, -1.0); w = ValueTracker(1.); ang = ValueTracker(0.); self.add(ang); el = 36*DEGREES  # steeper view so the disc reads as a disc
        ang.add_updater(lambda m, dt: m.increment_value(2.2*w.get_value()*dt))
        R = 1.95; rs = [(.85, 0.), (1.7, 2.6)]; q3 = lambda v: p3(v, c, 1., el)
        def disc():
            a = ang.get_value(); o = q3((0, 0, 0))
            g = VGroup(ring3(np.eye(3), R, 0, 1, c, 1, GREEN, 4, .12, el=el), DashedLine(q3((0, 0, -1.0)), o, color=FG, stroke_width=2))
            for r, a0 in rs:
                q = q3((r*np.cos(a+a0), r*np.sin(a+a0), 0)); u = normalize(q-o)
                g.add(line(o, q, MUTED, 2), Dot(q, radius=.09, color=Y), eq(r'\mathrm dm', 26, Y).move_to(q+u*.38), eq('r', 26).move_to((o+q)/2+rotate_vector(u, PI/2)*.2))
            return g
        def Larrow():
            tip = q3((0, 0, .9+1.0*w.get_value()))
            return VGroup(arrow(q3((0, 0, 0)), tip, Z), eq(r'\boldsymbol L', 34, Z).move_to(tip+point(.38, -.1)))
        d = disc(); self.a(Create(d), t=1.5); self.remove(d); self.add(always_redraw(disc))
        self.cue(.2); la = Larrow(); self.a(GrowArrow(la[0]), FadeIn(la[1])); self.remove(*la); self.add(always_redraw(Larrow))
        g = stack([eq(r'\boldsymbol L=J\,\boldsymbol\omega', 46, Z), eq(r'J=\int r^2\,\mathrm dm', 46, Y), txt('r² : Masse am Rand zählt viel mehr', 26),
                   txt('schneller drehen → größerer Drall', 26, GREEN), txt('ältere Notation: T für den Drall', 23, MUTED)], RIGHT*3.4, .38, 5.9)
        for m, f in zip(g[:3], [.22, .5, .58]): self.cue(f); self.a(FadeIn(m, shift=UP*.1), t=.8)
        self.cue(.68); self.a(w.animate.set_value(1.7), FadeIn(g[3], shift=UP*.1), t=2.5)
        self.cue(.93); self.a(FadeIn(g[4], shift=UP*.1), t=.8)

    def v_e13_dof(self):
        c = LEFT*3.3; st = {k: ValueTracker(0.) for k in ['x', 'y', 'z', 'r', 'p', 'w']}
        def body():
            o = c+body_proj(np.array([st['x'].get_value(), st['y'].get_value(), st['z'].get_value()]))
            R = rot(2, st['w'].get_value())@rot(1, st['p'].get_value())@rot(0, st['r'].get_value())
            return VGroup(body_axes(o), body_plane(R, o))
        b = body(); self.a(Create(b), t=1.5); self.remove(b); self.add(always_redraw(body))
        g = stack([txt('3 translatorisch: entlang x, y, z', 27, MUTED), txt('3 rotatorisch: um x, y, z', 27, GREEN), txt('Kreisel: Drehungen entscheidend', 27),
                   txt('Läufer: Eigendrehung um die Laufachse', 25, Y), txt('Laufachse: zwei weitere Schwenkachsen', 25, X)], RIGHT*3.4, .38, 5.8)
        self.cue(.04); self.a(FadeIn(g[0]))
        for k in ['x', 'y', 'z']:
            self.a(st[k].animate.set_value(.5), t=.9); self.a(st[k].animate.set_value(0), t=.7)
        self.cue(.2); self.a(FadeIn(g[1]))
        for k in ['r', 'p', 'w']:
            self.a(st[k].animate.set_value(25*DEGREES), t=1.1); self.a(st[k].animate.set_value(0), t=.9)
        self.cue(.4); self.a(FadeIn(g[2])); self.cue(.52); self.a(FadeIn(g[3])); self.cue(.62); self.a(FadeIn(g[4]))
        self.cue(.68); self.a(st['r'].animate.set_value(15*DEGREES), st['p'].animate.set_value(10*DEGREES), st['w'].animate.set_value(-15*DEGREES), t=2.5)
        self.a(st['r'].animate.set_value(0), st['p'].animate.set_value(0), st['w'].animate.set_value(0), t=2)

    def v_e13_gimbal(self):
        c = point(-3.2, -.3); s = .95; sp = self._c3_spin(5.); G = gimbal(c=c, s=s)
        items = [txt('Gestell (flugzeugfest)', 27, MUTED), txt('äußere Rahmenachse', 25), txt('Außenrahmen', 27, X), txt('innere Rahmenachse', 25),
                 txt('Innenrahmen', 27, Y), txt('Läufer und Laufachse', 27, GREEN), txt('Achsen ⟂ · gemeinsamer Schwerpunkt', 24), txt('schematisch, nicht maßstäblich', 22, MUTED)]
        g = stack(items, RIGHT*3.5, .3, 5.6)
        parts = [[G.frame], [G.oaxis, G.ostubs], [G.outer], [G.iaxis, G.istubs], [G.inner], [G.rotor, G.saxis, G.L]]
        for i, (ps, f) in enumerate(zip(parts, [.17, .27, .3, .4, .43, .62])):
            self.cue(f); self.a(*[Create(p) for p in ps], FadeIn(g[i], shift=UP*.1), t=1.0)
        self.add(always_redraw(lambda: gimbal(spin=sp.get_value(), c=c, s=s).spokes))
        self.cue(.53); self.a(Indicate(G.oaxis, color=Y), Indicate(G.iaxis, color=Y), t=1.2)
        self.cue(.86); self.a(FadeIn(G.center, scale=2), FadeIn(g[6]))
        self.cue(.93); self.a(FadeIn(g[7]))

    def v_e13_rigidity(self):
        c = point(-3.3, -.35); s = .82; sp = self._c3_spin(6.); yaw, pit = ValueTracker(0.), ValueTracker(0.)
        def scene():
            B = rot(2, yaw.get_value())@rot(1, pit.get_value()); psi, th = keep_axis(B)
            g = gimbal(psi, th, sp.get_value(), B, c, s, Lext=1.3)
            W, H = 1.9+.45, 1.9+.4
            plate = Polygon(*[p3(B@np.array(v), c, s) for v in [(-W, -1.0, -H), (W, -1.0, -H), (W, 1.0, -H), (-W, 1.0, -H)]], color=MUTED, fill_opacity=.25, stroke_width=2)
            return VGroup(plate, g)
        ref = DashedLine(p3((0, 0, 0), c, s), p3((1.45+1.6, 0, 0), c, s), color=Z, stroke_width=2, stroke_opacity=.7)
        self._c3_live(scene); self.add(ref); lab = txt('raumfest', 22, Z).next_to(ref.get_end(), UP, buff=.25)
        g = stack([txt('Großer Drall: Achse richtungsstabil', 26), txt('Kräftefrei: kein Moment', 26), txt('Figurenachse bleibt raumfest,', 26, Z),
                   txt('auch bei bewegtem Stützpunkt', 26, Z), txt('Leichter Rotor, hohe Drehzahl', 26, GREEN)], RIGHT*3.4, .35, 5.9)
        for m, f in zip(g[:4], [.1, .26, .43, .45]): self.cue(f); self.a(FadeIn(m, shift=UP*.1), t=.8)
        self.cue(.5); self.a(FadeIn(lab), t=.5)
        self.a(yaw.animate.set_value(45*DEGREES), t=3); self.a(pit.animate.set_value(-22*DEGREES), t=3)
        self.a(yaw.animate.set_value(-35*DEGREES), pit.animate.set_value(15*DEGREES), t=4)
        self.a(yaw.animate.set_value(0), pit.animate.set_value(0), t=3)
        self.cue(.86); self.a(FadeIn(g[4], shift=UP*.1), t=.8)

    def v_e13_ideal(self):
        c = point(-3.3, -.35); s = .82; sp = self._c3_spin(6.); G = gimbal(c=c, s=s)
        parts = VGroup(G.frame, G.oaxis, G.ostubs, G.outer, G.iaxis, G.istubs, G.inner, G.rotor, G.saxis, G.L)
        self.a(Create(parts), t=1.8); self.add(always_redraw(lambda: gimbal(spin=sp.get_value(), c=c, s=s).spokes))
        cog = Dot(G.center.get_center(), radius=.12, color=Y)
        g = stack([txt('1  Laufachse = Hauptträgheitsachse', 25), txt('2  Achsen schneiden sich im Schwerpunkt', 25), txt('3  starre Bauteile, keine Wärmedehnung', 25),
                   txt('4  reibungsfreie Lager, kein Luftwiderstand', 25), txt('→ keine unerwünschten Momente', 26, GREEN), txt('Real: nie perfekt → echte Drift', 26, Z)], RIGHT*3.45, .34, 5.8)
        acts = [lambda: [Indicate(VGroup(G.saxis, G.L), color=Y)], lambda: [FadeIn(cog, scale=2.5)], lambda: [Indicate(VGroup(G.outer, G.inner), color=FG)],
                lambda: [Indicate(VGroup(G.ostubs, G.istubs), color=Y, scale_factor=1.3)], lambda: [], lambda: []]
        for m, f, act in zip(g, [.12, .24, .41, .6, .72, .85], acts):
            self.cue(f); self.a(FadeIn(m, shift=UP*.1), *act(), t=1.0)

    def v_e13_restraint(self):
        xs = [-4.95, -1.65, 1.65, 4.95]; y = .2; sp = self._c3_spin(5.)
        heads = [('frei', FG), ('gefesselt', X), ('schwerkraftgestützt', GREEN), ('Wendezeiger', Y)]
        subs = ['raumfeste Achse', 'slaved gyro', 'earth-tied gyro', 'Rückstellfeder']
        for x, (h, col), sb in zip(xs, heads, subs):
            self.add(RoundedRectangle(width=3.05, height=4.4, corner_radius=.15, color=GRID, stroke_width=2).move_to(point(x, y)))
        def panel(i, f): self.cue(f); self.a(FadeIn(txt(heads[i][0], 27, heads[i][1]).move_to(point(xs[i], 2.0))), FadeIn(txt(subs[i], 21, MUTED).move_to(point(xs[i], -1.65))), t=.7)
        # 1 free: frame turns, axis stays
        c1 = point(xs[0], .25); fr = Square(1.9, color=MUTED).move_to(c1)
        panel(0, .1); self.a(Create(fr), FadeIn(rotor2d(c1, .45)), GrowArrow(arrow(c1+RIGHT*.45, c1+RIGHT*1.25, Z)), t=1); self.a(Rotate(fr, 40*DEGREES), t=2)
        # 2 slaved: compass reference pulls the axis
        c2 = point(xs[1], -.1); a2 = ValueTracker(25*DEGREES); box = VGroup(RoundedRectangle(width=1.5, height=.5, corner_radius=.1, color=X), txt('Kompass', 20, X)).move_to(point(xs[1], 1.25))
        ax2 = always_redraw(lambda: arrow(c2+.45*point(np.cos(a2.get_value()), np.sin(a2.get_value())), c2+1.25*point(np.cos(a2.get_value()), np.sin(a2.get_value())), Z))
        panel(1, .2); self.a(FadeIn(box), FadeIn(rotor2d(c2, .45)), Create(DashedLine(c2, c2+RIGHT*1.3, color=X, stroke_width=2)), t=.8); self.add(ax2)
        self.a(GrowArrow(arrow(box.get_bottom(), c2+UP*.5, X)), t=.5); self.a(a2.animate.set_value(0), t=2)
        # 3 earth-tied: pendulum pulls the axis to the vertical
        c3 = point(xs[2], -.05); a3 = ValueTracker(28*DEGREES)
        ax3 = always_redraw(lambda: arrow(c3+.45*point(-np.sin(a3.get_value()), np.cos(a3.get_value())), c3+1.25*point(-np.sin(a3.get_value()), np.cos(a3.get_value())), Z))
        panel(2, .42); self.a(FadeIn(rotor2d(c3, .45)), Create(DashedLine(c3+DOWN*1.25, c3+UP*1.4, color=GREEN, stroke_width=2)), t=.8); self.add(ax3)
        pend = VGroup(line(c3+point(.75, -.2), c3+point(.75, -1.05), GREEN, 2), Dot(c3+point(.75, -1.1), radius=.1, color=GREEN))
        self.a(FadeIn(pend), GrowArrow(arrow(c3+point(1.15, -.4), c3+point(1.15, -1.15), FG)), t=.6); self.a(a3.animate.set_value(0), t=2)
        # 4 turn indicator: frame restrained by springs
        c4 = point(xs[3], .2); tl = ValueTracker(0.)
        def frame4():
            a = tl.get_value(); R = lambda v: c4+rotate_vector(v, a)
            box4 = Rectangle(width=1.2, height=1.3, color=Y).rotate(a).move_to(c4)
            return VGroup(box4, Ellipse(width=.3, height=1.0, color=GREEN, fill_opacity=.3).rotate(a).move_to(c4), line(R(LEFT*.6), R(RIGHT*.6), Z, 4),
                          spring(R(point(-.6, .5)), c4+point(-1.35, .5)), spring(R(point(.6, .5)), c4+point(1.35, .5)))
        walls = VGroup(line(c4+point(-1.35, .1), c4+point(-1.35, .9), MUTED, 4), line(c4+point(1.35, .1), c4+point(1.35, .9), MUTED, 4))
        panel(3, .66); self.a(FadeIn(walls), FadeIn(f4 := frame4()), t=.8); self.remove(f4); self.add(always_redraw(frame4))
        for v in [18, -12, 8, 0]: self.a(tl.animate.set_value(v*DEGREES), t=1.0)
        self.cue(.85); self.a(FadeIn(txt('Auslenkung gegen die Feder = Anzeige', 25, Y).move_to(point(0, -2.65))))

    def v_e13_quiz(self):
        self._c3_seq([txt('Drehzahl verdoppeln: Was passiert mit L?', 32), txt('Doppelter Abstand: Beitrag zu J?', 32), txt('Pause', 30, Y),
                      eq(r'L=J\omega:\quad 2\omega\ \Rightarrow\ 2L', 42, GREEN), eq(r'r^2\,\mathrm dm:\quad (2r)^2=4r^2', 42, GREEN),
                      txt('Bauteile der kardanischen Lagerung?', 32), txt('Gestell · Außenrahmen · Innenrahmen · Läufer', 30, X), txt('äußere und innere Rahmenachse · Laufachse', 30, X)],
                     [.08, .3, .45, .58, .7, .79, .86, .9], pos=DOWN*.15, gap=.36, width=12)

    # ======================================================== episode 14
    def v_e14_dl_vector(self):
        o = point(-6.0, -1.3); L0 = o+RIGHT*4.2; L1 = L0+UP*1.5
        g = stack([eq(r'\boldsymbol M=\frac{\mathrm d\boldsymbol L}{\mathrm dt}', 48, Y), txt('dL zeigt in Richtung von M', 26), txt('M ⟂ L: Länge fast gleich, Richtung neu', 25),
                   txt('Viele kleine Schritte → Kreis', 26, GREEN), txt('= Präzession', 30, GREEN)], RIGHT*3.5, .38, 5.6)
        self.cue(.2); self.a(FadeIn(g[0]))
        self.cue(.27); self.a(GrowArrow(arrow(o, L0, X)), FadeIn(eq(r'\boldsymbol L(t)', 32, X).next_to((o+L0)/2, DOWN, buff=.15)))
        self.cue(.33); self.a(GrowArrow(arrow(L0, L1, Y)), FadeIn(eq(r'\mathrm d\boldsymbol L', 32, Y).next_to((L0+L1)/2, RIGHT, buff=.12)), FadeIn(g[1]))
        self.cue(.47); self.a(FadeIn(g[2]))
        self.cue(.58); self.a(GrowArrow(arrow(o, L1, FG)), FadeIn(eq(r'\boldsymbol L(t+\mathrm dt)', 32).move_to((o+L1)/2+point(-.55, .45))))
        old = VGroup(*[m for m in self.mobjects if isinstance(m, VMobject) and m not in (self.heading, self.footer, g[0], g[1], g[2]) and not isinstance(m, NumberPlane)])
        self.cue(.74); c = point(-3.5, -.35); R = 2.0; n = 24
        self.a(FadeOut(old), FadeIn(g[3]), FadeIn(Dot(c, color=FG)), t=.8)
        tips = VGroup(); cur = arrow(c, c+RIGHT*R, X); self.add(cur)
        for k in range(n):
            a0, a1 = TAU*k/n, TAU*(k+1)/n; p0 = c+R*point(np.cos(a0), np.sin(a0)); p1 = c+R*point(np.cos(a1), np.sin(a1))
            d = arrow(p0, p1, Y); seg = line(p0, p1, GREEN, 3)
            self.a(GrowArrow(d), t=.2); self.a(Transform(cur, arrow(c, p1, X)), FadeOut(d), FadeIn(seg), t=.2); tips.add(seg)
        self.cue(.93); self.a(FadeIn(g[4]))

    def _c3_heavy(self, phi, spin, c, s, el=32*DEGREES):
        """Gyro on a post: pivot at the origin, horizontal axle at azimuth phi, rotor at distance l."""
        l, r = 1.9, .7; d = np.array([np.cos(phi), np.sin(phi), 0]); q = np.array([-np.sin(phi), np.cos(phi), 0]); z = np.array([0, 0, 1.])
        P = lambda v: p3(v, c, s, el); rc = l*d
        Mr = np.column_stack([d, q, z])@rot(0, spin)
        g = VGroup(line(P((0, 0, -2.3)), P((0, 0, 0)), MUTED, 6), Polygon(*[P(v) for v in [(-.7, -.7, -2.3), (.7, -.7, -2.3), (.7, .7, -2.3), (-.7, .7, -2.3)]], color=MUTED, fill_opacity=.2, stroke_width=2),
                   line(P((0, 0, 0)), P(rc+.35*d), FG, 5), ring3(np.column_stack([d, q, z]), r, 1, 2, c, s, GREEN, 4, .3, center=rc, el=el),
                   *[line(P(rc+Mr@(0, -r*np.cos(a), -r*np.sin(a))), P(rc+Mr@(0, r*np.cos(a), r*np.sin(a))), GREEN, 2) for a in (0, PI/3, 2*PI/3)], Dot(P((0, 0, 0)), radius=.09, color=FG))
        return g, P, d, q, rc

    def v_e14_heavy_gyro(self):
        c = point(-3.4, .55); s = 1.0; sp = self._c3_spin(9.); phi = ValueTracker(-50*DEGREES)
        shown = {k: ValueTracker(0.) for k in ['F', 'M', 'L']}
        def scene():
            g, P, d, q, rc = self._c3_heavy(phi.get_value(), sp.get_value(), c, s)
            path_ = DashedVMobject(ring3(np.eye(3), 1.9, 0, 1, c, s, MUTED, 2, el=32*DEGREES), num_dashes=40)
            out = VGroup(path_, g)
            o = shown['F'].get_value()
            if o > 0: out.add(arrow(P(rc), P(rc+(0, 0, -1.3)), Y).set_opacity(o), eq(r'F=mg', 30, Y).next_to(P(rc+(0, 0, -1.3)), DOWN, buff=.12).set_opacity(o),
                              eq(r'\ell', 32).move_to(P(rc/2)+point(0, -.28)).set_opacity(o))
            o = shown['M'].get_value()
            if o > 0: out.add(arrow(P((0, 0, 0)), P(1.2*q), GREEN).set_opacity(o), eq(r'\boldsymbol M', 32, GREEN).move_to(P(1.45*q)).set_opacity(o))
            o = shown['L'].get_value()
            if o > 0: out.add(arrow(P(rc+.35*d), P(rc+1.3*d), Z).set_opacity(o), eq(r'\boldsymbol L', 32, Z).move_to(P(rc+1.55*d)).set_opacity(o),
                              arrow(P(rc+1.3*d), P(rc+1.3*d+.7*q), GREEN).set_opacity(o), eq(r'\mathrm d\boldsymbol L', 28, GREEN).move_to(P(rc+1.3*d+.95*q)+UP*.15).set_opacity(o))
            return out
        self._c3_live(scene)
        g = stack([eq(r'F=mg', 40, Y), eq(r'M=F\ell=mg\ell', 40, GREEN), txt('M waagrecht und ⟂ zur Laufachse', 25), txt('dL waagrecht → Achse schwenkt', 25, Z), txt('Drehebene ⟂ Krafteinleitung', 25, MUTED)], RIGHT*3.6, .4, 5.2)
        self.cue(.22); self.a(shown['F'].animate.set_value(1), FadeIn(g[0]))
        self.cue(.32); self.a(shown['M'].animate.set_value(1), FadeIn(g[1]))
        self.cue(.55); self.a(shown['L'].animate.set_value(1), FadeIn(g[2]))
        self.cue(.66); self.a(FadeIn(g[3])); self.a(phi.animate(rate_func=linear).set_value(35*DEGREES), t=self.total*.18)
        self.a(FadeIn(g[4]), phi.animate(rate_func=linear).set_value(45*DEGREES), t=2)

    def v_e14_precession_rate(self):
        o = point(-6.0, -1.9); L0 = o+RIGHT*3.6; L1 = L0+UP*1.31
        self.a(GrowArrow(arrow(o, L0, X)), FadeIn(eq(r'\boldsymbol L', 32, X).next_to((o+L0)/2, DOWN, buff=.12)))
        g = stack([eq(r'\mathrm dL=M\,\mathrm dt', 42, Y), eq(r'\mathrm d\alpha=\frac{\mathrm dL}{L}', 42), eq(r'\Omega_{\mathrm P}=\frac{\mathrm d\alpha}{\mathrm dt}\approx\frac{M}{L}', 44, GREEN),
                   txt('Annahmen: Orientierung, |L| ≈ konstant', 23, MUTED), txt('größeres M → schneller', 26), VGroup(txt('doppelter Drall → halbe', 26, Z), eq(r'\Omega_{\mathrm P}', 32, Z)).arrange(RIGHT, buff=.15)], RIGHT*3.5, .33, 5.6)
        self.cue(.13); self.a(GrowArrow(arrow(L0, L1, Y)), FadeIn(eq(r'\mathrm d\boldsymbol L', 30, Y).next_to((L0+L1)/2, RIGHT, buff=.1)), FadeIn(g[0]))
        self.cue(.27); self.a(GrowArrow(arrow(o, L1, FG)), Create(Arc(radius=1.3, start_angle=0, angle=np.arctan2(1.31, 3.6), arc_center=o, color=GREEN)), FadeIn(eq(r'\mathrm d\alpha', 30, GREEN).move_to(o+point(1.65, .3))), FadeIn(g[1]))
        self.cue(.4); self.a(FadeIn(g[2])); self.cue(.46); self.a(FadeIn(g[3]))
        self.cue(.6); self.a(FadeIn(g[4]))
        t = ValueTracker(0.); cs = [point(-5.0, 1.35), point(-2.2, 1.35)]
        for cc, lab in zip(cs, [r'\boldsymbol L', r'2\boldsymbol L']):
            self.add(DashedVMobject(Circle(radius=.95, color=MUTED, stroke_width=2).move_to(cc), num_dashes=30), Dot(cc, radius=.06))
        def arrows():
            out = VGroup()
            for cc, k, w, lab, rate in zip(cs, [1., .5], [4, 9], [r'\boldsymbol L', r'2\boldsymbol L'], [r'\Omega_{\mathrm P}', r'\Omega_{\mathrm P}/2']):
                a = k*t.get_value(); tip = cc+.95*point(np.cos(a), np.sin(a))
                out.add(arrow(cc, tip, X).set_stroke(width=w), eq(lab, 28, X).move_to(cc+point(0, -1.25)), eq(rate, 28, GREEN).move_to(cc+point(0, 1.25)))
            return out
        self.cue(.66); a0 = arrows(); self.a(FadeIn(a0), FadeIn(g[5])); self.remove(a0); self.add(always_redraw(arrows))
        self.a(t.animate(rate_func=linear).set_value(2*TAU), t=self.total*.95-self.elapsed)

    def v_e14_counterweight(self):
        c = point(-3.2, .45); s = 1.0; sp = self._c3_spin(9.); phi = ValueTracker(0.); on = {'v': 0.}
        phi.add_updater(lambda m, dt: m.increment_value(.32*on['v']*dt)); self.add(phi)
        wa, wb = ValueTracker(0.), ValueTracker(0.)
        def scene():
            g, P, d, q, rc = self._c3_heavy(phi.get_value(), sp.get_value(), c, s)
            path_ = DashedVMobject(ring3(np.eye(3), 1.9, 0, 1, c, s, MUTED, 2, el=32*DEGREES), num_dashes=40)
            cw = Polygon(*[P(-1.6*d+u*q+v*np.array([0, 0, 1])) for u, v in [(-.3, -.3), (.3, -.3), (.3, .3), (-.3, .3)]], color=MUTED, fill_opacity=.4)
            out = VGroup(path_, line(P((0, 0, 0)), P(-1.6*d), FG, 5), cw, g)
            if wa.get_value() > 0:
                a = wa.get_value(); tip = rc+.45*d
                out.add(line(P(tip), P(tip+(0, 0, -.45)), Y, 2).set_opacity(a), Square(.32, color=Y, fill_opacity=.5).move_to(P(tip+(0, 0, -.6))).set_opacity(a),
                        arrow(P(tip+(0, 0, -.8)), P(tip+(0, 0, -1.5)), Y).set_opacity(a))
            if wb.get_value() > 0:
                b = wb.get_value(); tip = -2.05*d
                out.add(line(P(tip), P(tip+(0, 0, -.45)), GREEN, 2).set_opacity(b), Square(.32, color=GREEN, fill_opacity=.5).move_to(P(tip+(0, 0, -.6))).set_opacity(b))
            return out
        self._c3_live(scene)
        g = stack([txt('Zusatzgewicht → Moment → Präzession', 26, Y), txt('Ausgleichsgewicht → M = 0 → Stopp', 26, GREEN), txt('Rotor dreht weiter!', 26),
                   txt('Eigendrehung: schnell, erzeugt L', 26, GREEN), txt('Präzession: langsam, nur mit M', 26, Y)], RIGHT*3.6, .42, 5.3)
        self.cue(.14); self.a(wa.animate.set_value(1), FadeIn(g[0])); on['v'] = 1.
        self.cue(.27); self.a(wb.animate.set_value(1), FadeIn(g[1])); self.cue(.35); on['v'] = 0.
        self.cue(.4); self.a(FadeIn(g[2])); self.cue(.62); self.a(FadeIn(g[3])); self.cue(.78); self.a(FadeIn(g[4]))

    def v_e14_nutation(self):
        c = point(-3.3, -2.0); s = 1.2; Lf = 2.6; th0, a, k = .5, .1, 9
        T = ValueTracker(0.)
        def tip(t):
            th = th0+a*np.cos(k*t); ph = t+(a/np.sin(th0))*np.sin(k*t)
            return Lf*np.array([np.sin(th)*np.cos(ph), np.sin(th)*np.sin(ph), np.cos(th)])
        P = lambda v: p3(v, c, s)
        base = VGroup(DashedLine(P((0, 0, -.2)), P((0, 0, 3.3)), color=FG, stroke_width=2), Dot(P((0, 0, 0)), radius=.08))
        self.a(FadeIn(base))
        def scene():
            t = T.get_value(); v = tip(t); u = v/np.linalg.norm(v); e1 = normalize(np.cross(u, [0, 0, 1.])); e2 = np.cross(u, e1)
            disc = poly3([.62*v+.5*(np.cos(w)*e1+np.sin(w)*e2) for w in np.linspace(0, TAU, 49)], c, s, GREEN, 3).set_fill(GREEN, .25)
            ts = np.linspace(0, max(t, 1e-3), max(2, int(240*t/TAU)+2))
            return VGroup(poly3([tip(x) for x in ts], c, s, GREEN, 3), line(P((0, 0, 0)), P(v), Z, 5), disc, Dot(P(v), radius=.06, color=Z))
        self.add(always_redraw(scene))
        self.a(T.animate(rate_func=linear).set_value(.45), t=self.total*.08)
        g = stack([txt('Nutation: kleinere Taumelbewegung', 26), txt('momentane Drehachse ≠ Figurenachse', 25), txt('R  Raumachse', 28), txt('P  Präzession: groß, langsam', 28, Y),
                   txt('N  Nutation: klein, schneller', 28, GREEN), txt('räumlich und zeitlich trennen', 24, MUTED)], RIGHT*3.5, .38, 5.6)
        for m, f, dur in zip(g, [.1, .22, .55, .63, .72, .93], [.07, .28, .04, .04, .17, .0]):
            self.cue(f); self.a(FadeIn(m, shift=UP*.1), t=.8)
            if f == .55: self.add(txt('R', 30).move_to(P((0, 0, 3.3))+point(.3, .1)))
            if f == .63:
                pc = DashedVMobject(poly3([Lf*np.array([np.sin(th0)*np.cos(w), np.sin(th0)*np.sin(w), np.cos(th0)]) for w in np.linspace(0, TAU, 80)], c, s, Y, 2), num_dashes=40)
                self.add(pc); self.add(txt('P', 30, Y).move_to(P(Lf*np.array([np.sin(th0)*np.cos(3.3), np.sin(th0)*np.sin(3.3), np.cos(th0)]))+point(-.45, -.3)))
            if f == .72: self.add(txt('N', 30, GREEN).move_to(P(tip(.05))+point(.45, .2)))
            if dur: self.a(T.animate(rate_func=linear).set_value(T.get_value()+dur*TAU/.62), t=self.total*dur-.8)

    def v_e14_apparent_drift(self):
        h = ValueTracker(0.); cl, cr = point(-3.4, -.25), point(3.4, -.25); R = 1.75
        for cc, title in [(cl, 'Pol: scheinbare Azimutdrift'), (cr, 'Äquator: scheinbares Kippen')]:
            self.add(txt(title, 27, Y if cc is cl else GREEN).move_to(cc+UP*2.25))
        def left():
            a = h.get_value()*15*DEGREES
            g = VGroup(Circle(radius=R, color=X, stroke_width=3, fill_opacity=.08).move_to(cl))
            for k in range(6): g.add(line(cl, cl+R*point(np.cos(a+k*PI/3), np.sin(a+k*PI/3)), GRID if k else Y, 2 if k else 4))
            g.add(rotor2d(cl, .3), arrow(cl+RIGHT*.3, cl+RIGHT*1.45, GREEN))
            if a > .02: g.add(Arc(radius=.95, start_angle=0, angle=a, arc_center=cl, color=Y), eq(r'%d^\circ' % round(np.degrees(a)), 28, Y).move_to(cl+1.25*point(np.cos(a/2), np.sin(a/2))))
            return g
        def right():
            b = -PI/2+h.get_value()*15*DEGREES; p = cr+R*point(np.cos(b), np.sin(b)); up = point(np.cos(b), np.sin(b)); east = point(-np.sin(b), np.cos(b))
            g = VGroup(Circle(radius=R, color=X, stroke_width=3, fill_opacity=.08).move_to(cr), Dot(cr, radius=.06), line(p-east*.75, p+east*.75, Y, 4), line(p, p+up*.35, MUTED, 2), Dot(p, radius=.07, color=FG))
            g.add(arrow(p, p+RIGHT*1.0, GREEN))
            ang = np.arctan2(np.cross(east, RIGHT)[2], np.dot(east, RIGHT))
            if abs(ang) > .02: g.add(Arc(radius=.55, start_angle=np.arctan2(east[1], east[0]), angle=-(h.get_value()*15*DEGREES), arc_center=p, color=GREEN))
            return g
        self.a(FadeIn(left()), FadeIn(right()), t=1.2); self.remove(*self.mobjects[-2:])
        self.add(always_redraw(left), always_redraw(right))
        for cc in (cl, cr): self.add(CurvedArrow(cc+R*1.12*point(np.cos(-.9), np.sin(-.9)), cc+R*1.12*point(np.cos(-.3), np.sin(-.3)), color=MUTED, stroke_width=3, tip_length=.18))
        clock = always_redraw(lambda: eq(r't=%d\ \mathrm h' % round(h.get_value()), 36).move_to(point(0, 1.4)))
        self.cue(.22); self.a(FadeIn(clock), FadeIn(eq(r'\approx15^\circ/\mathrm h', 36, X).move_to(point(0, .7))))
        self.cue(.5); self.a(h.animate(rate_func=linear).set_value(6), t=self.total*.26)
        self.cue(.82); self.a(FadeIn(txt('Kreisel bleibt raumfest · die Erde dreht sich darunter', 27, MUTED).move_to(point(0, -2.65))))

    def v_e14_earth_components(self):
        c = point(-3.7, -.75); R = 2.0; ph = 50*DEGREES; u = point(np.cos(ph), np.sin(ph)); n = point(-np.sin(ph), np.cos(ph)); p = c+R*u; W = 1.55
        self.a(Create(Circle(radius=R, color=X, stroke_width=3).move_to(c)), Create(DashedLine(c+DOWN*2.45, c+UP*2.45, color=FG, stroke_width=2)), Create(DashedLine(c+LEFT*R, c+RIGHT*R, color=MUTED, stroke_width=2)))
        self.add(txt('N', 24).move_to(c+UP*2.62+LEFT*.25))
        g = stack([eq(r'\Omega_{\mathrm E}\approx15^\circ/\mathrm h', 40, X), txt('Lot: vertikale Komponente', 25, Z), eq(r'\dot\psi\approx15^\circ/\mathrm h\cdot\sin\varphi', 38, Z), txt('scheinbare Azimutdrift', 23, Z),
                   txt('Nord: horizontale Komponente', 25, GREEN), eq(r'\dot\theta\approx15^\circ/\mathrm h\cdot\cos\varphi', 38, GREEN), txt('scheinbares Kippen', 23, GREEN), txt('Mitschrift teils δ statt φ', 22, MUTED)], RIGHT*3.35, .22, 5.8)
        self.cue(.1); self.a(Create(line(c, p, MUTED, 2)), Create(Arc(radius=.6, start_angle=0, angle=ph, arc_center=c, color=Y)), FadeIn(eq(r'\varphi', 30, Y).move_to(c+point(.8, .33))), FadeIn(Dot(p, color=FG)))
        self.cue(.14); self.a(GrowArrow(arrow(p, p+UP*W, X)), FadeIn(eq(r'\boldsymbol\Omega_{\mathrm E}', 30, X).next_to(p+UP*W, LEFT, buff=.1)), FadeIn(g[0]))
        self.cue(.25); self.a(Create(DashedLine(p-n*1.3, p+n*1.3, color=Y, stroke_width=2)), Create(DashedLine(p, p+u*1.4, color=MUTED, stroke_width=2)))
        self.cue(.42); self.a(Create(Arc(radius=.55, start_angle=np.arctan2(n[1], n[0]), angle=-ph, arc_center=p, color=Y)), FadeIn(eq(r'\varphi', 28, Y).move_to(p+.82*point(np.cos(np.arctan2(n[1], n[0])-ph/2), np.sin(np.arctan2(n[1], n[0])-ph/2)))))
        tv, tn = p+u*W*np.sin(ph), p+n*W*np.cos(ph)
        self.cue(.5); self.a(GrowArrow(arrow(p, tv, Z)), Create(DashedLine(p+UP*W, tv, color=Z, stroke_width=2)), FadeIn(g[1]), FadeIn(g[2]))
        self.cue(.62); self.a(FadeIn(g[3]))
        self.cue(.7); self.a(GrowArrow(arrow(p, tn, GREEN)), Create(DashedLine(p+UP*W, tn, color=GREEN, stroke_width=2)), FadeIn(g[4]), FadeIn(g[5]))
        self.cue(.82); self.a(FadeIn(g[6])); self.cue(.93); self.a(FadeIn(g[7]))

    def v_e14_drift_curve(self):
        ax = Axes(x_range=[0, 90, 15], y_range=[0, 15, 5], x_length=6.2, y_length=3.7, tips=False, axis_config={'color': MUTED, 'include_numbers': False}).move_to(point(-2.75, -.15))
        nums = VGroup(*[txt(f'{v}°', 19, MUTED).next_to(ax.c2p(v, 0), DOWN, buff=.12) for v in [0, 45, 90]], *[txt(f'{v}', 19, MUTED).next_to(ax.c2p(0, v), LEFT, buff=.1) for v in [0, 5, 10, 15]])
        self.a(Create(ax), FadeIn(nums), FadeIn(txt('Breite φ', 22).next_to(ax.c2p(90, 0), DOWN, buff=.45)), FadeIn(txt('°/h', 22).next_to(ax.c2p(0, 15), UP, buff=.15)))
        sinc = ax.plot(lambda x: 15*np.sin(np.radians(x)), [0, 90], color=Z, stroke_width=5); cosc = ax.plot(lambda x: 15*np.cos(np.radians(x)), [0, 90], color=GREEN, stroke_width=5)
        g = stack([txt('Azimutdrift', 28, Z), eq(r'\dot\psi\approx15^\circ/\mathrm h\cdot\sin\varphi', 36, Z), txt('Kippen', 28, GREEN), eq(r'\dot\theta\approx15^\circ/\mathrm h\cdot\cos\varphi', 36, GREEN),
                   eq(r'15^\circ/\mathrm h\cdot\sin45^\circ\approx10{,}6^\circ/\mathrm h', 34, Y), txt('±Δλ-Terme: keine eigene Drehrate', 23, MUTED)], RIGHT*3.75, .3, 5.0)
        self.cue(.07); self.a(Create(sinc), FadeIn(g[0]), FadeIn(g[1]), t=2)
        self.cue(.19); self.a(Create(cosc), FadeIn(g[2]), FadeIn(g[3]), t=2)
        x = ValueTracker(0.)
        mk = always_redraw(lambda: VGroup(DashedLine(ax.c2p(x.get_value(), 0), ax.c2p(x.get_value(), 15), color=Y, stroke_width=2),
                                          Dot(ax.c2p(x.get_value(), 15*np.sin(np.radians(x.get_value()))), color=Z), Dot(ax.c2p(x.get_value(), 15*np.cos(np.radians(x.get_value()))), color=GREEN)))
        self.cue(.28); self.add(mk); self.a(x.animate.set_value(90), t=3); self.a(x.animate.set_value(45), t=2)
        self.cue(.34); self.a(FadeIn(g[4]), FadeIn(eq(r'\approx10{,}6', 26, Y).next_to(ax.c2p(45, 10.6), RIGHT, buff=.25)))
        self.cue(.62); self.a(FadeIn(g[5]))

    def v_e14_quiz(self):
        self._c3_seq([txt('Präzession · Nutation · scheinbare Drift: Unterschied?', 32), txt('Pause', 30, Y),
                      VGroup(txt('Präzession: Ausweichbewegung bei Moment', 28, X), eq(r'\Omega_{\mathrm P}\approx M/L', 36, X)).arrange(RIGHT, buff=.4),
                      txt('Nutation: überlagerte, kleinere Taumelbewegung', 28, GREEN),
                      VGroup(txt('Scheinbare Drift: Erde dreht sich', 28, Z), eq(r'15^\circ/\mathrm h\cdot\sin\varphi', 36, Z)).arrange(RIGHT, buff=.4),
                      txt('Wo verschwindet die Azimutdrift?', 30), VGroup(txt('Am Äquator:', 30, Y), eq(r'\sin0^\circ=0', 40, Y)).arrange(RIGHT, buff=.3)],
                     [.05, .22, .3, .48, .64, .86, .93], pos=DOWN*.15, gap=.42, width=12)

    # ======================================================== episode 15
    def _c3_card(self, c, R):
        g = VGroup()
        for k in range(72):
            a = PI/2-k*5*DEGREES; big = k % 6 == 0; l = .22 if big else .11
            g.add(line(c+R*point(np.cos(a), np.sin(a)), c+(R-l)*point(np.cos(a), np.sin(a)), FG if big else MUTED, 3 if big else 2))
        for k, lb in enumerate(['N', '3', '6', 'E', '12', '15', 'S', '21', '24', 'W', '30', '33']):
            a = PI/2-k*30*DEGREES; g.add(txt(lb, 24, Y if lb == 'N' else FG).rotate(a-PI/2).move_to(c+(R-.48)*point(np.cos(a), np.sin(a))))
        return g

    def v_e15_heading_task(self):
        c = point(-3.4, -.3); R = 2.0; card = self._c3_card(c, R)
        fixed = VGroup(Circle(radius=R+.12, color=MUTED, stroke_width=6).move_to(c), Polygon(c+UP*(R-.05), c+UP*(R+.3)+LEFT*.16, c+UP*(R+.3)+RIGHT*.16, color=Y, fill_opacity=.8, stroke_width=2),
                       plane().scale(.3).move_to(c))
        self.a(Create(card), FadeIn(fixed), t=1.6)
        g = stack([txt('Anzeige: Kurs (Azimut)', 28), txt('Laufachse waagrecht, raumfest', 26, GREEN), txt('Flugzeug dreht → Skala bleibt stehen', 25), txt('Ablesen an der Nulllinie', 25, Y),
                   txt('Kein eigener Nordbezug!', 27, Z), txt('Nordbezug von außen', 26, X), txt('Korrektur gegen Drift', 26, X)], RIGHT*3.55, .32, 5.5)
        self.cue(.15); self.a(FadeIn(g[0])); self.cue(.27); self.a(FadeIn(g[1]))
        self.cue(.35); self.a(FadeIn(g[2])); self.a(Rotate(card, 60*DEGREES, about_point=c), t=3); self.a(FadeIn(g[3]))
        self.a(Rotate(card, -90*DEGREES, about_point=c), t=3.5)
        self.cue(.61); self.a(FadeIn(g[4]))
        self.cue(.79); self.a(FadeIn(g[5]))
        self.cue(.86); self.a(FadeIn(g[6]), FadeIn(txt('Drift', 24, Z).move_to(c+point(2.1, -1.95))), Rotate(card, 8*DEGREES, about_point=c, rate_func=linear), t=self.total*.12)

    def v_e15_exploded(self):
        y = .55; xs = [-5.4, -3.25, -1.1, 1.05, 3.2, 5.35]; c0 = point(0, y)
        casing = VGroup(RoundedRectangle(width=1.7, height=2.1, corner_radius=.2, color=MUTED, stroke_width=4), Circle(radius=.62, color=MUTED, stroke_width=3))
        gimbals = VGroup(Ellipse(width=1.05, height=2.0, color=X, stroke_width=4), Ellipse(width=1.8, height=.55, color=Y, stroke_width=4))
        gyro = rotor2d(ORIGIN, .55)
        card = VGroup(Circle(radius=.75, color=FG, stroke_width=3), *[line(.75*point(np.cos(a), np.sin(a)), .6*point(np.cos(a), np.sin(a)), FG, 2) for a in np.linspace(0, TAU, 12, endpoint=False)], txt('N', 24, Y).move_to(UP*.38))
        clutch = VGroup(Rectangle(width=.2, height=.9, color=Z, fill_opacity=.3).shift(LEFT*.16), Rectangle(width=.2, height=.9, color=Z, fill_opacity=.3).shift(RIGHT*.16), line(LEFT*.5, RIGHT*.5, Z, 3))
        knob = VGroup(line(LEFT*.75, ORIGIN, Y, 4), Circle(radius=.38, color=Y, fill_opacity=.25), *[line(.38*point(np.cos(a), np.sin(a)), .28*point(np.cos(a), np.sin(a)), Y, 2) for a in np.linspace(0, TAU, 12, endpoint=False)])
        parts = [casing, gimbals, gyro, card, clutch, knob]
        for p in parts: p.move_to(c0)
        self.add(DashedLine(point(-6.3, y), point(6.3, y), color=GRID, stroke_width=2))
        self.a(*[FadeIn(p) for p in parts], t=1.0)
        self.cue(.07); self.a(*[p.animate.move_to(point(x, y)) for p, x in zip(parts, xs)], t=2.2)
        gyro.add_updater(lambda m, dt: m.rotate(5*dt))
        en = ['CASING', 'GIMBALS', 'GYRO', 'Kursskala', 'SLIP CLUTCH', 'SET KNOB']; de = ['Gehäuse', 'Kardanrahmen', 'Läufer', 'mit Nulllinie', 'Rutschkupplung', 'Einstellknopf']; cols = [MUTED, X, GREEN, FG, Z, Y]
        lab = lambda i: VGroup(txt(en[i], 23, cols[i]).move_to(point(xs[i], -1.0)), txt(de[i], 19, MUTED).move_to(point(xs[i], -1.42)))
        for i, f in [(2, .16), (1, .26), (0, .44), (3, .5), (5, .56)]:
            self.cue(f); self.a(FadeIn(lab(i), shift=UP*.1), Indicate(parts[i], color=cols[i] if cols[i] != FG else Y), t=1.0)
        self.cue(.64); self.a(Rotate(knob, -TAU*.6, about_point=point(xs[5], y)), Rotate(card, 40*DEGREES, about_point=point(xs[3], y)), t=3)
        self.cue(.81); self.a(FadeIn(lab(4), shift=UP*.1), Indicate(clutch, color=Z), t=1.0)
        self.cue(.9); self.a(FadeIn(txt('Schematisches Explosionsmodell, nicht maßstäblich', 24, MUTED).move_to(point(0, -2.5))))

    def v_e15_real_errors(self):
        c = point(-3.3, -.35); s = .8; sp = self._c3_spin(6.); psi = ValueTracker(0.); fo = ValueTracker(0.); so = ValueTracker(0.)
        def scene():
            g = gimbal(psi.get_value(), 0, sp.get_value(), c=c, s=s); Mi = rot(2, psi.get_value()); S = Mi@np.array([0, 0, -.55])
            if so.get_value() > 0:
                g.add(DashedLine(p3((0, 0, 0), c, s), p3(S, c, s), color=Z, stroke_width=2).set_opacity(so.get_value()), Dot(p3(S, c, s), radius=.09, color=Z).set_opacity(so.get_value()),
                      txt('S', 24, Z).move_to(p3(S, c, s)+point(.3, -.12)).set_opacity(so.get_value()))
            if fo.get_value() > 0:
                g.add(arrow(p3(S, c, s), p3(S+Mi@np.array([-1.1, 0, 0]), c, s), Y).set_opacity(fo.get_value()), txt('F', 24, Y).move_to(p3(S+Mi@np.array([-1.25, 0, 0]), c, s)+DOWN*.2).set_opacity(fo.get_value()))
            return g
        self._c3_live(scene)
        g = stack([txt('Schwerpunkt exzentrisch / thermisch verlagert', 24), txt('Lagerreibung, unvollkommene Kugellager', 24), txt('Stromzuführungen, Verformung durch Vibration', 24),
                   txt('Störmomente durch Antrieb und Lagerung', 24), txt('Moment → Präzession → reale Drift', 26, Y), txt('reale Drift ≠ scheinbare Drift (Erde)', 26, Z)], RIGHT*3.5, .36, 5.7)
        self.cue(.15); self.a(FadeIn(g[0]), so.animate.set_value(1))
        self.cue(.23); self.a(FadeIn(g[1])); self.cue(.31); self.a(FadeIn(g[2])); self.cue(.41); self.a(FadeIn(g[3]))
        self.cue(.48); self.a(fo.animate.set_value(1), FadeIn(g[4]))
        self.a(psi.animate(rate_func=linear).set_value(25*DEGREES), t=self.total*.2)
        self.cue(.72); self.a(FadeIn(g[5]))

    def v_e15_drift_classes(self):
        ax = Axes(x_range=[-1, 1, .5], y_range=[-1.2, 1.2, .5], x_length=5.4, y_length=4.4, tips=True, axis_config={'color': MUTED, 'stroke_width': 2}).move_to(point(-3.2, -.25))
        self.a(Create(ax), FadeIn(txt('a', 26).next_to(ax.c2p(1, 0), DR, buff=.1)), FadeIn(txt('Störmoment M (schematisch)', 22).next_to(ax.c2p(0, 1.2), RIGHT, buff=.15)))
        fs = [(lambda x: x, X), (lambda x: .75*x*x, Y), (lambda x: .45, GREEN)]
        g = stack([txt('1  beschleunigungsproportional', 26, X), txt('Hebelarm: Schwerpunkt neben der Achse', 21), txt('2  beschleunigungsquadratisch', 26, Y), txt('Verformung: Richtung bleibt bei −a', 21),
                   txt('3  beschleunigungsunabhängig', 26, GREEN), txt('Stromzuführung · Lager · Turbine · EM', 21), txt('Day-to-Day Drift: thermische Lagerverschiebung', 21, MUTED)], RIGHT*3.65, .26, 5.3)
        def marks(f, col, x0): return [GrowArrow(arrow(ax.c2p(x, 0), ax.c2p(x, f(x)), col)) for x in (-x0, x0)]
        for (f, col), (c1, c2), (i, j), x0 in zip(fs, [(.08, .36), (.4, .5), (.62, .7)], [(0, 1), (2, 3), (4, 5)], [.85, .62, .38]):
            self.cue(c1); self.a(Create(ax.plot(f, [-1, 1], color=col, stroke_width=5)), FadeIn(g[i]), FadeIn(g[j]), t=1.5)
            self.cue(c2); self.a(*marks(f, col, x0), t=.8)
        self.cue(.81); self.a(FadeIn(g[6]))

    def v_e15_support_horizontal(self):
        c = point(-3.3, -.55); s = .8; sp = self._c3_spin(6.); th = ValueTracker(0.); mo = ValueTracker(0.)
        R2, Lx = 1.45, 1.0
        plane_ = Polygon(*[p3(v, c, s) for v in [(-2.6, -1.8, 0), (2.6, -1.8, 0), (2.6, 1.8, 0), (-2.6, 1.8, 0)]], stroke_width=0, fill_color=GRID, fill_opacity=.45)
        def scene():
            g = gimbal(0, th.get_value(), sp.get_value(), c=c, s=s, Lext=Lx)
            if mo.get_value() > 0:
                o = mo.get_value(); H = 1.9+.4; tip = rot(1, th.get_value())@np.array([R2+Lx, 0, 0])
                g.add(arrow(p3((0, 0, H+1.2), c, s), p3((0, 0, H+.3), c, s), GREEN).set_opacity(o), eq(r'\boldsymbol M', 30, GREEN).move_to(p3((0, 0, H+.8), c, s)+LEFT*.35).set_opacity(o),
                      arrow(p3(tip, c, s), p3(tip+np.array([0, 0, -.75]), c, s), Y).set_opacity(o), eq(r'\mathrm d\boldsymbol L', 28, Y).move_to(p3(tip+np.array([0, 0, -.4]), c, s)+RIGHT*.45).set_opacity(o))
            return g
        self.add(plane_); self._c3_live(scene); self.add(txt('Horizontalebene', 20, MUTED).next_to(p3((-2.6, -1.8, 0), c, s), DOWN, buff=.1))
        pc = point(-6.0, 2.0); pend = VGroup(line(pc, pc+DOWN*.6, FG, 2), Dot(pc+DOWN*.65, radius=.08), txt('Lotfühler', 21).next_to(pc, RIGHT, buff=.2))
        g = stack([txt('Zwei Aufgaben: Stützung · Führung', 26), txt('Stützung: Laufachse waagrecht', 26, GREEN), txt('Lotfühler meldet Neigung', 25), eq(r'\mathrm d\boldsymbol L\parallel\boldsymbol M', 38, Y),
                   txt('Spitze nach unten → M um die Hochachse', 24, GREEN), txt('Waagrecht → kein Moment mehr', 25)], RIGHT*3.6, .36, 5.4)
        self.cue(.16); self.a(FadeIn(g[0])); self.cue(.24); self.a(FadeIn(g[1]))
        self.cue(.32); self.a(th.animate.set_value(-18*DEGREES), t=2.5)
        self.cue(.4); al = txt('Neigung!', 21, Z).next_to(pend[2], DOWN, buff=.15); self.a(FadeIn(pend), FadeIn(al), FadeIn(g[2]))
        self.cue(.64); self.a(mo.animate.set_value(1), FadeIn(g[3]))
        self.cue(.8); self.a(FadeIn(g[4])); self.a(th.animate.set_value(0), t=4)
        self.a(mo.animate.set_value(0), FadeOut(al), FadeIn(g[5]))

    def v_e15_support_frame(self):
        c = point(-3.3, -.5); s = .8; sp = self._c3_spin(6.); th = ValueTracker(0.)
        self._c3_live(lambda: gimbal(0, th.get_value(), sp.get_value(), c=c, s=s))
        rd = always_redraw(lambda: VGroup(txt('Winkel Innen-/Außenrahmen:', 23), eq(r'%d^\circ' % round(90-abs(np.degrees(th.get_value()))), 34, Y)).arrange(RIGHT, buff=.2).move_to(point(-3.3, 2.45)))
        g = stack([txt('Innenrahmen ⟂ Außenrahmen', 27), txt('Laufachse → äußere Rahmenachse', 26, Z), txt('Rahmen in einer Ebene:', 26, Z), txt('ein Drehfreiheitsgrad geht verloren', 26, Z),
                   txt('Stützung hält 90°', 28, GREEN)], RIGHT*3.6, .38, 5.4)
        self.cue(.22); self.a(FadeIn(rd), FadeIn(g[0]))
        self.cue(.38); self.a(FadeIn(g[1])); self.a(th.animate.set_value(-72*DEGREES), t=4)
        self.cue(.57); self.a(FadeIn(g[2]), FadeIn(g[3]))
        self.cue(.82); self.a(FadeIn(g[4])); self.a(th.animate.set_value(0), t=3.5)

    def v_e15_slaving(self):
        y = .9; yb = -1.0
        def box(x, w, label, col, sub=None, h=1.0):
            b = RoundedRectangle(width=w, height=h, corner_radius=.12, color=col).move_to(point(x, y))
            t = txt(label, 23, col)
            if sub: t = VGroup(t, *[txt(x, 15, MUTED) for x in sub.split('|')]).arrange(DOWN, buff=.06)
            return VGroup(b, t.move_to(point(x, y)))
        ng = box(-5.3, 2.1, 'Nordgeber', X, 'Magnet-/|Induktionskompass', 1.15); sig = VGroup(Circle(radius=.32, color=FG).move_to(point(-3.35, y)), txt('Σ', 24).move_to(point(-3.35, y)))
        rg = box(-1.75, 1.5, 'Regler', FG); dm = box(.75, 2.6, 'Drehmomentgeber', Y); kr = box(3.45, 1.7, 'Kreisel', GREEN); an = box(5.55, 1.6, 'Anzeige', MUTED)
        a1 = arrow(point(-4.25, y), point(-3.67, y), X)
        fb = VGroup(path([point(3.45, y-.5), point(3.45, yb), point(-3.35, yb)], GREEN, 4), arrow(point(-3.35, yb), point(-3.35, y-.32), GREEN))
        self.cue(.12); self.a(FadeIn(ng)); self.cue(.2); self.a(FadeIn(kr), FadeIn(an), GrowArrow(arrow(point(4.3, y), point(4.75, y), MUTED)))
        self.cue(.28); self.a(FadeIn(sig), GrowArrow(a1), Create(fb), FadeIn(txt('+', 26).move_to(point(-3.85, y+.3))), FadeIn(txt('−', 26).move_to(point(-3.62, y-.5))),
                              FadeIn(txt('Kreiselkurs', 22, GREEN).move_to(point(0, yb-.3))))
        self.cue(.41); self.a(FadeIn(rg), GrowArrow(arrow(point(-3.03, y), point(-2.5, y), FG)), FadeIn(txt('Differenz', 16, MUTED).move_to(point(-2.6, y-.32))))
        self.cue(.47); self.a(FadeIn(dm), GrowArrow(arrow(point(-1.0, y), point(-.55, y), FG)), GrowArrow(arrow(point(2.05, y), point(2.6, y), Y)))
        loop = path([point(-4.25, y), point(-3.67, y), point(-3.03, y), point(-1.0, y), point(-.55, y), point(2.05, y), point(2.6, y), point(3.45, y), point(3.45, yb), point(-3.35, yb), point(-3.35, y-.32)], Y, 1)
        dots = [Dot(point(-4.25, y), radius=.08, color=Y) for _ in range(4)]
        self.cue(.55); self.add(*dots); self.a(LaggedStart(*[MoveAlongPath(d, loop, rate_func=linear) for d in dots], lag_ratio=.25), FadeIn(txt('Moment → Präzession im Azimut → Drift nachgeführt', 24).move_to(point(0, -1.9))), t=5)
        self.remove(*dots)
        self.cue(.75); self.a(FadeIn(txt('gefesselter Kreisel = slaved gyro', 26, X).move_to(point(0, -2.5))))
        self.cue(.8); self.a(a1.animate.set_opacity(.2), FadeIn(Cross(scale_factor=.22, stroke_color=Z, stroke_width=5).move_to(point(-3.96, y))),
                             FadeIn(txt('Polnähe: magnetische Führung abschaltbar → Kreisel läuft frei', 22, Z).move_to(point(-1.5, 2.25))))

    def v_e15_quiz(self):
        self._c3_seq([txt('Der Kurskreisel wandert im Kurs weg.', 32), txt('Scheinbare und reale Ursache? Welche Korrektur?', 30), txt('Pause', 30, Y),
                      VGroup(txt('scheinbar: Erddrehung', 28, Z), eq(r'15^\circ/\mathrm h\cdot\sin\varphi', 36, Z)).arrange(RIGHT, buff=.35),
                      txt('real: exzentrischer Schwerpunkt, Lagerreibung, Stromzuführung', 26, Y), txt('Korrektur im Azimut: Führung mit Nordgeber', 30, GREEN),
                      txt('Stützung: Laufachse waagrecht, Rahmen rechtwinklig', 27, X)],
                     [.05, .12, .3, .38, .52, .7, .82], pos=DOWN*.15, gap=.42, width=12)

    # ======================================================== episode 16
    def _c3_ai_symbol(self, c, k=1.):
        return VGroup(line(c+LEFT*1.0*k, c+LEFT*.3*k, Y, 6), line(c+LEFT*.3*k, c+point(-.3, -.15)*k, Y, 6), line(c+RIGHT*1.0*k, c+RIGHT*.3*k, Y, 6), line(c+RIGHT*.3*k, c+point(.3, -.15)*k, Y, 6), Dot(c, radius=.07*k+.02, color=Y))

    def v_e16_attitude(self):
        c = point(-3.3, -.25); R = 1.9; roll, pitch = ValueTracker(0.), ValueTracker(0.)
        hor = always_redraw(lambda: horizon_disc(c, R, roll.get_value()*DEGREES, -.06*pitch.get_value()))
        ticks = VGroup(*[line(c+R*point(np.cos(a), np.sin(a)), c+(R-(.25 if d % 30 == 0 else .15))*point(np.cos(a), np.sin(a)), FG, 3) for d in [-60, -30, -20, -10, 0, 10, 20, 30, 60] for a in [PI/2+d*DEGREES]])
        fixed = VGroup(Circle(radius=R+.06, color=MUTED, stroke_width=9).move_to(c), ticks, self._c3_ai_symbol(c))
        self.a(FadeIn(hor), Create(fixed), t=1.5)
        g = stack([txt('Fluglage gegenüber dem Erdhorizont', 27), txt('Nickwinkel θ', 28, X), txt('Rollwinkel φ', 28, Y), txt('Symbol fest · Horizont beweglich', 25),
                   txt('Referenz: Lotkreisel', 28, GREEN), txt('Didaktische Skizze, kein echtes Instrument', 21, MUTED)], RIGHT*3.5, .36, 5.7)
        self.cue(.08); self.a(FadeIn(g[0])); self.cue(.2); self.a(FadeIn(g[1]), FadeIn(g[2]))
        self.cue(.3); self.a(FadeIn(g[3]))
        self.cue(.5); self.a(pitch.animate.set_value(10), t=2.2)
        self.cue(.64); self.a(roll.animate.set_value(25), t=2.5)
        self.cue(.79); self.a(FadeIn(g[4])); self.a(roll.animate.set_value(0), pitch.animate.set_value(0), t=2.5)
        self.cue(.9); self.a(FadeIn(g[5]))

    def v_e16_vertical_gyro(self):
        c = point(-3.3, -.45); s = .78; sp = self._c3_spin(6.); th = ValueTracker(0.); mo = ValueTracker(0.); R1, R2, Lx = 1.9, 1.45, .9; H = R1+.4
        P = lambda v: p3(v, c, s)
        def scene():
            g = gimbal(0, th.get_value(), sp.get_value(), B_VERT, c, s, Lext=Lx)
            if mo.get_value() > 0:
                tip = B_VERT@rot(1, th.get_value())@np.array([R2+Lx, 0, 0])
                g.add(arrow(P(tip), P(tip+np.array([0, .75*np.sign(th.get_value() or 1), 0])), Y).set_opacity(mo.get_value()),
                      eq(r'\mathrm d\boldsymbol L', 28, Y).move_to(P(tip+np.array([0, .4, 0]))+UP*.3).set_opacity(mo.get_value()))
            return g
        self.add(DashedLine(P((0, 0, -2.4)), P((0, 0, 3.4)), color=GREEN, stroke_width=2)); self._c3_live(scene)
        self.add(txt('Lot', 22, GREEN).move_to(P((0, 0, 3.4))+RIGHT*.35))
        g = stack([txt('Rahmenachsen: fore & aft · lateral', 25), txt('Laufachse: vertical (Lot)', 25, Z), txt('driftet scheinbar und real', 25, MUTED), txt('Schwerkraftfühler:', 25),
                   txt('Pendel · Kugeln · Elektrolytlibellen', 24, GREEN), txt('Stützmoment → Präzession ins Lot', 25, Y), txt('einfache Bauart: nicht kunstflugtauglich', 24, Z)], RIGHT*3.55, .3, 5.6)
        lab = [(txt('fore & aft', 20, MUTED), P((0, -H-1.0, 0))+DOWN*.15), (txt('lateral', 20, MUTED), P((R1+1.05, 0, 0))+RIGHT*.2), (txt('vertical', 20, Z), P((0, 0, R2+Lx+.35))+RIGHT*.5)]
        self.cue(.18); self.a(FadeIn(g[0]), *[FadeIn(t.move_to(p)) for t, p in lab[:2]])
        self.cue(.27); self.a(FadeIn(g[1]), FadeIn(lab[2][0].move_to(lab[2][1])))
        self.cue(.35); self.a(FadeIn(g[2]), th.animate.set_value(-18*DEGREES), t=2.5)
        pc = point(-6.1, 1.9); pend = VGroup(line(pc, pc+DOWN*.65, FG, 2), Dot(pc+DOWN*.7, radius=.09), arrow(pc+point(.35, -.25), pc+point(.35, -.95), FG), eq('g', 24).move_to(pc+point(.6, -.6)))
        self.cue(.47); self.a(FadeIn(g[3]), FadeIn(g[4]), FadeIn(pend))
        self.cue(.6); self.a(FadeIn(g[5]), mo.animate.set_value(1)); self.a(th.animate.set_value(0), t=4); self.a(mo.animate.set_value(0), t=.6)
        self.cue(.9); self.a(FadeIn(g[6]))

    def v_e16_accel_error(self):
        ac = point(-3.6, 2.1); k = .8
        body = VGroup(Polygon(*[ac+k*point(*v) for v in [(-1.3, 0), (-1.1, .18), (1.0, .18), (1.35, 0), (1.0, -.18), (-1.1, -.18)]], color=FG, fill_color=GRID, fill_opacity=1),
                      Polygon(*[ac+k*point(*v) for v in [(-1.25, .05), (-1.3, .55), (-.9, .18)]], color=Z, fill_opacity=.3))
        self.a(FadeIn(body)); al = ValueTracker(0.); fo = ValueTracker(0.); gt = ValueTracker(0.)
        pv = point(-3.6, .95); Lp = 1.9; tgt = np.arctan(.45)
        self.add(DashedLine(pv, pv+DOWN*2.5, color=MUTED, stroke_width=2), Dot(pv, radius=.07), txt('wahres Lot', 19, MUTED).move_to(pv+point(.75, -2.3)))
        def pend():
            a = al.get_value(); b = pv+Lp*point(-np.sin(a), -np.cos(a)); o = fo.get_value()
            g = VGroup(line(pv, b, FG, 3), Dot(b, radius=.12, color=FG))
            if o > 0:
                g.add(arrow(b, b+DOWN*1.25, FG).set_opacity(o), eq(r'm\boldsymbol g', 26).move_to(b+point(.38, -1.0)).set_opacity(o),
                      arrow(b, b+LEFT*1.25*.45, Z).set_opacity(o), eq(r'-m\boldsymbol a', 26, Z).move_to(b+point(-.55, .3)).set_opacity(o),
                      arrow(b, b+point(-1.25*.45, -1.25), Y).set_opacity(o))
            if a > .02: g.add(Arc(radius=.75, start_angle=-PI/2, angle=-a, arc_center=pv, color=Y), txt('Lotfehler', 20, Y).move_to(pv+point(-1.2, -.55)))
            return g
        self.add(always_redraw(pend))
        gc = point(-1.3, -.5)
        gyro = always_redraw(lambda: VGroup(rotor2d(gc, .3), arrow(gc+.3*point(np.sin(gt.get_value()), np.cos(gt.get_value())), gc+1.25*point(np.sin(gt.get_value()), np.cos(gt.get_value())), GREEN),
                                            txt('Laufachse', 19, GREEN).move_to(gc+DOWN*.55)))
        g = stack([txt('Schwerkraft und Trägheit nicht unterscheidbar', 23), txt('Längsbeschleunigung a', 26, GREEN), txt('träge Kraft entgegen a', 26, Z), txt('Resultierende schräg', 26, Y),
                   txt('Stützung präzediert ins falsche Lot', 25, Y), txt('Beschleunigungsfehler', 30, Z)], RIGHT*3.65, .36, 5.3)
        self.cue(.05); self.a(FadeIn(g[0]))
        self.cue(.17); self.a(GrowArrow(arrow(ac+RIGHT*1.15, ac+RIGHT*2.1, GREEN)), FadeIn(eq(r'\boldsymbol a', 30, GREEN).move_to(ac+point(1.62, .3))), FadeIn(g[1]))
        self.cue(.31); self.a(fo.animate.set_value(1), FadeIn(g[2]))
        self.cue(.38); self.a(al.animate.set_value(tgt), FadeIn(g[3]), t=2)
        self.cue(.55); self.add(gyro); self.a(FadeIn(g[4])); self.a(gt.animate.set_value(15*DEGREES), t=self.total*.25)
        self.cue(.9); self.a(FadeIn(g[5]))

    def v_e16_turn_error(self):
        ac = point(-4.5, .7); b = -30*DEGREES; R = lambda v: ac+rotate_vector(v, b)
        plane_ = VGroup(line(R(LEFT*1.6), R(RIGHT*1.6), X, 6), line(R(ORIGIN), R(UP*.7), Z, 5), Circle(radius=.26, color=FG, fill_color=GRID, fill_opacity=1).move_to(ac))
        self.add(DashedLine(ac+UP*1.1, ac+DOWN*2.4, color=MUTED, stroke_width=2), txt('wahres Lot', 19, MUTED).move_to(ac+point(.7, -2.3)))
        self.a(FadeIn(plane_)); W = 1.5; F = W*np.tan(-b)
        g = stack([txt('Kurve: Fliehkraftanteile', 25), txt('auf Rotor und Pendelschwerpunkt', 23), txt('Resultierende ≠ wahres Lot', 25, Y), txt('Anzeige: Rollwinkel zu klein', 26, Y),
                   txt('Lotfühler misst die Resultierende,', 24, GREEN), txt('nicht die Schwerkraft allein', 24, GREEN)], RIGHT*3.75, .33, 4.9)
        self.cue(.17); self.a(GrowArrow(arrow(ac, ac+DOWN*W, FG)), FadeIn(eq(r'm\boldsymbol g', 26).move_to(ac+point(.38, -W+.2))), FadeIn(g[0]))
        self.a(GrowArrow(arrow(ac, ac+LEFT*F, Z)), FadeIn(txt('Fliehkraft', 19, Z).next_to(ac+LEFT*F, LEFT, buff=.1)), FadeIn(g[1]))
        self.cue(.36); res = ac+point(-F, -W); self.a(GrowArrow(arrow(ac, res, Y)), Create(DashedLine(ac+LEFT*F, res, color=Z, stroke_width=2)), Create(DashedLine(ac+DOWN*W, res, color=FG, stroke_width=2)), FadeIn(g[2]))
        pend = VGroup(line(ac+point(0, -.26), ac+point(0, -.26)+rotate_vector(DOWN*.9, b), GREEN, 3), Dot(ac+point(0, -.26)+rotate_vector(DOWN*.95, b), radius=.09, color=GREEN))
        self.a(FadeIn(pend), FadeIn(txt('Pendel', 19, GREEN).move_to(ac+point(.75, -.85))))
        cai = point(-1.1, .6); ra = ValueTracker(30.)
        ai = always_redraw(lambda: horizon_disc(cai, .95, ra.get_value()*DEGREES, 0))
        fixed = VGroup(Circle(radius=1.0, color=MUTED, stroke_width=6).move_to(cai), self._c3_ai_symbol(cai, .5),
                       DashedLine(cai+rotate_vector(LEFT*.95, 30*DEGREES), cai+rotate_vector(RIGHT*.95, 30*DEGREES), color=FG, stroke_width=3))
        self.cue(.52); self.a(FadeIn(ai), FadeIn(fixed), FadeIn(txt('gestrichelt: wahr', 19, MUTED).move_to(cai+DOWN*1.3)))
        self.cue(.62); self.a(ra.animate.set_value(19), t=4); self.a(FadeIn(g[3]))
        self.cue(.76); self.a(FadeIn(g[4]), FadeIn(g[5]))

    def v_e16_electric(self):
        c = point(-3.35, -.45); s = .82; sp = self._c3_spin(6.); G = gimbal(0, 0, 0, B_VERT, c, s, Lext=.7); R1, R2, r, H = 1.9, 1.45, .8, 2.3
        P = lambda v: p3(B_VERT@np.array(v, float), c, s)
        parts = VGroup(G.frame, G.oaxis, G.ostubs, G.outer, G.iaxis, G.istubs, G.inner, G.rotor, G.saxis, G.L)
        self.a(Create(parts), t=1.8); self.add(always_redraw(lambda: gimbal(0, 0, sp.get_value(), B_VERT, c, s).spokes))
        lib = lambda o, d: VGroup(line(P(o-d*.3), P(o+d*.3), X, 9), Dot(P(o), radius=.05, color=FG))
        comps = {'a': G.rotor, 'f': G.inner, 'g': G.outer, 'e': G.frame,
                 'b': VGroup(lib(np.array([.45, .55, 0]), np.array([0, 1., 0])), lib(np.array([.45, 0, -.6]), np.array([0, 0, 1.]))),
                 'c': VGroup(Square(.26, color=Z, fill_opacity=.6).move_to(P((0, -R1, 0))), Square(.26, color=Z, fill_opacity=.6).move_to(P((0, 0, -H)))),
                 'd1': Circle(radius=.15, color=GREEN, fill_opacity=.6).move_to(P((0, 0, H))), 'd2': Circle(radius=.15, color=GREEN, fill_opacity=.6).move_to(P((0, R1, 0)))}
        letters = {'a': [(P((0, 0, -r)), point(-.4, -.3))], 'f': [(P((R2*.7, R2*.7, 0)), point(.3, .15))], 'g': [(P((0, R1*.7, -R1*.7)), point(.3, -.2))], 'e': [(P((-2.35, 0, H)), point(-.3, .1))],
                   'b': [(P((.45, .85, 0)), point(.25, .15)), (P((.45, 0, -.9)), point(-.1, .3))], 'c': [(P((0, -R1, 0)), point(-.4, 0)), (P((0, 0, -H)), point(0, .35))],
                   'd1': [(P((0, 0, H)), point(-.35, .3))], 'd2': [(P((0, R1, 0)), point(.42, 0))]}
        names = {'a': ['a'], 'f': ['f'], 'g': ['g'], 'e': ['e'], 'b': ['b_1', 'b_2'], 'c': ['c_1', 'c_2'], 'd1': ['d_1'], 'd2': ['d_2']}
        rows = [('a', 'Läufer', GREEN), ('f', 'Innenrahmen', Y), ('g', 'Außenrahmen', X), ('e', 'Gestell', MUTED), ('b_1,\\,b_2', 'Elektrolytlibellen', X),
                ('c_1,\\,c_2', 'Drehmomenterzeuger', Z), ('d_1', 'Winkelabgriff Rollwinkel', GREEN), ('d_2', 'Winkelabgriff Nickwinkel', GREEN)]
        tab = VGroup(*[VGroup(eq(l, 34, col), txt(n, 24, col)) for l, n, col in rows])
        for row in tab: row[1].next_to(row[0], RIGHT, buff=.3)
        tab.arrange(DOWN, aligned_edge=LEFT, buff=.24).move_to(RIGHT*3.6)
        for row in tab: row[1].align_to(tab[0][0], LEFT).shift(RIGHT*1.05)
        for key, (l, n, col), f in zip(['a', 'f', 'g', 'e', 'b', 'c', 'd1', 'd2'], rows, [.22, .28, .33, .38, .45, .53, .78, .84]):
            self.cue(f); m = comps[key]; anims = [FadeIn(tab[[r_[0] for r_ in rows].index(l)])]
            if key in ('b', 'c', 'd1', 'd2'): anims.append(FadeIn(m, scale=1.4))
            else: anims.append(Indicate(m, color=col if col != MUTED else FG))
            anims += [FadeIn(eq(nm, 30, col).move_to(p+o)) for nm, (p, o) in zip(names[key], letters[key])]
            self.a(*anims, t=1.0)
        self.cue(.92); self.a(FadeIn(txt('fühlen · stützen · abgreifen', 26, Y).move_to(point(-3.35, 2.55))))

    def v_e16_turn_gyro(self):
        rate = ValueTracker(0.); yaw = ValueTracker(0.); yaw.add_updater(lambda m, dt: m.increment_value(-.35*rate.get_value()*dt)); self.add(yaw)
        ap = point(-5.35, 1.55)
        self.add(always_redraw(lambda: plane().scale(.33).rotate(yaw.get_value()).move_to(ap)), txt('Draufsicht', 19, MUTED).move_to(ap+DOWN*1.0))
        gc = point(-2.45, -.55); al = lambda: rate.get_value()*12*DEGREES
        case = Rectangle(width=3.0, height=2.5, color=MUTED, stroke_width=3).move_to(gc)
        def gy():
            a = al(); Rr = lambda v: gc+rotate_vector(v, a)
            return VGroup(Rectangle(width=1.6, height=1.3, color=Y).rotate(a).move_to(gc), Ellipse(width=.32, height=1.05, color=GREEN, fill_opacity=.3).rotate(a).move_to(gc), line(Rr(LEFT*.8), Rr(RIGHT*.8), Z, 4),
                          spring(Rr(point(-.8, .5)), gc+point(-1.5, .5)), spring(Rr(point(.8, .5)), gc+point(1.5, .5)), Dot(gc, radius=.07))
        dc = point(-5.35, -1.35)
        dial = VGroup(Circle(radius=.72, color=FG, stroke_width=3).move_to(dc), line(dc+UP*.72, dc+UP*.55, FG, 3), *[line(dc+.72*point(np.cos(PI/2-s_*25*DEGREES), np.sin(PI/2-s_*25*DEGREES)), dc+.55*point(np.cos(PI/2-s_*25*DEGREES), np.sin(PI/2-s_*25*DEGREES)), Y, 4) for s_ in (-1, 1)])
        ptr = always_redraw(lambda: line(dc, dc+.6*point(np.cos(PI/2-2.1*al()), np.sin(PI/2-2.1*al())), X, 5))
        g0 = gy(); self.a(Create(case), FadeIn(g0), FadeIn(dial), FadeIn(txt('Rückansicht', 19, MUTED).move_to(gc+DOWN*1.5)), t=1.4); self.remove(g0); self.add(always_redraw(gy), ptr)
        self.add(txt('Feder', 19, MUTED).move_to(gc+point(-1.15, .85)), txt('Zeiger', 19, MUTED).move_to(dc+DOWN*.95))
        g = stack([txt('Anzeige: Drehgeschwindigkeit', 26), txt('1 Drehfreiheitsgrad, Feder gefesselt', 25, Y), eq(r'\Omega_{\mathrm P}\approx\frac{M}{L}\ \Rightarrow\ M\approx L\,\dot\psi', 38, GREEN),
                   txt('Rahmen kippt, bis die Feder M aufbringt', 24), txt('schneller drehen → größere Auslenkung', 25, Y), txt('Gestänge → Zeiger', 25, X)], RIGHT*3.75, .36, 5.0)
        self.cue(.13); self.a(FadeIn(g[0])); self.cue(.31); self.a(FadeIn(g[1]))
        self.cue(.36); self.a(rate.animate.set_value(1), t=1.5)
        self.cue(.55); self.a(FadeIn(g[2])); self.cue(.68); self.a(FadeIn(g[3]))
        self.cue(.84); self.a(rate.animate.set_value(2), FadeIn(g[4]), t=1.5)
        self.cue(.95); self.a(FadeIn(g[5]), t=.6)

    def v_e16_standard_rate(self):
        c = point(-4.3, -.05); R = 1.55; ps = ValueTracker(0.)
        self.add(DashedVMobject(Circle(radius=R, color=GRID, stroke_width=2).move_to(c), num_dashes=50), txt('N ↑', 20, MUTED).move_to(c+point(-2.0, 1.6)))
        def pos(p): b = PI-p*DEGREES; return c+R*point(np.cos(b), np.sin(b))
        def scene():
            p = ps.get_value(); g = VGroup(plane().scale(.17).rotate(-p*DEGREES).move_to(pos(p)))
            if p > .5: g.add(Arc(radius=R, start_angle=PI, angle=-p*DEGREES, arc_center=c, color=Y, stroke_width=4))
            g.add(eq(r't=%d\ \mathrm s' % round(p/3), 32).move_to(point(-4.3, -2.25)), eq(r'\psi=%d^\circ' % round(p), 32, Y).move_to(point(-4.3, -2.85)))
            return g
        self.add(always_redraw(scene))
        dc = point(-1.05, .25); m = lambda d, r1, r2: line(dc+r1*point(np.cos(PI/2-d*DEGREES), np.sin(PI/2-d*DEGREES)), dc+r2*point(np.cos(PI/2-d*DEGREES), np.sin(PI/2-d*DEGREES)), Y, 5)
        dial = VGroup(Circle(radius=1.0, color=FG, stroke_width=3).move_to(dc), line(dc+UP*1.0, dc+UP*.78, FG, 3), m(-25, 1.0, .75), m(25, 1.0, .75), txt('2 MIN', 19, Y).move_to(dc+DOWN*.5))
        ptr = line(dc, dc+.85*UP, X, 6)
        self.a(FadeIn(dial), FadeIn(ptr), t=1.0)
        g = stack([txt('Standardkurve: Vollkreis in 2 min', 25), eq(r'\dot\psi_{\mathrm{Standard}}=\frac{360^\circ}{2\,\mathrm{min}}', 40), eq(r'=\frac{360^\circ}{120\,\mathrm s}=3^\circ/\mathrm s', 40, GREEN),
                   txt('Halbkreis: 1 min', 25, Y), txt('Interpretation: koordiniert geflogen?', 24), txt('Drehrate ≠ Rollwinkel', 26, Z)], RIGHT*3.9, .32, 4.6)
        self.cue(.13); self.a(Rotate(ptr, -25*DEGREES, about_point=dc), FadeIn(g[0]))
        self.cue(.17); self.a(ps.animate(rate_func=linear).set_value(180), t=self.total*.17)
        self.a(FadeIn(g[1])); self.a(ps.animate(rate_func=linear).set_value(360), t=self.total*.15); self.a(FadeIn(g[2]))
        self.cue(.51); self.a(FadeIn(g[3])); self.cue(.63); self.a(FadeIn(g[4])); self.cue(.85); self.a(FadeIn(g[5]))

    def v_e16_turn_slip(self):
        xs = [-5.2, -3.5, -1.8]; ys = [1.7, -.15, -2.0]; pa, pb = ValueTracker(0.), ValueTracker(0.)
        def grid():
            g = VGroup()
            for r_, y in enumerate(ys):
                for c_, x in enumerate(xs):
                    o = point(x, y)
                    g.add(Ellipse(width=1.42, height=1.62, color=FG, stroke_width=3).move_to(o), line(o+point(-.45, .05), o+point(.45, .05), MUTED, 2),
                          line(o+point(0, -.1), o+point(.45*(c_-1)*pa.get_value(), .58), X, 4), line(o+point(-.42, -.5), o+point(.42, -.5), FG, 2),
                          Dot(o+point(.29*(r_-1)*pb.get_value(), -.5), radius=.09, color=Y))
            return g
        g0 = grid(); self.a(Create(g0), t=2.0); self.remove(g0); self.add(always_redraw(grid))
        self.add(*[txt(s_, 18, MUTED).move_to(point(x, -3.0)) for s_, x in zip(['Zeiger links', 'Zeiger mittig', 'Zeiger rechts'], xs)])
        g = stack([txt('Turn-and-Slip Indicator', 27), txt('Inclinometer: Kugel', 26, Y), txt('Zeiger → Drehrate', 26, X), txt('Kugel → seitliche Beschleunigungswirkung', 23, Y),
                   txt('Kugel mittig: koordiniert', 26, GREEN), txt('3 × 3 = 9 Anzeigebeispiele', 26), txt('erst Zeiger, dann Kugel', 25, MUTED)], RIGHT*3.6, .32, 5.4)
        self.cue(.05); self.a(FadeIn(g[0])); self.cue(.12); self.a(FadeIn(g[1]))
        self.cue(.38); self.a(FadeIn(g[2]), pa.animate.set_value(1), t=1.5)
        self.cue(.45); self.a(FadeIn(g[3]), pb.animate.set_value(1), t=1.5)
        self.cue(.54); self.a(Create(SurroundingRectangle(VGroup(*[Ellipse(width=1.42, height=1.62).move_to(point(x, ys[1])) for x in xs]), color=GREEN, buff=.12, corner_radius=.15)), FadeIn(g[4]))
        self.cue(.66); self.a(FadeIn(g[5])); self.cue(.85); self.a(FadeIn(g[6]))

    def v_e16_oscillation(self):
        kw = dict(tips=False, axis_config={'color': MUTED, 'stroke_width': 2})
        a1 = Axes(x_range=[0, 10, 2], y_range=[0, 1.8, .5], x_length=5.4, y_length=2.0, **kw).move_to(point(-3.3, 1.35))
        a2 = Axes(x_range=[0, 3, .5], y_range=[0, 4, 1], x_length=5.4, y_length=2.0, **kw).move_to(point(-3.3, -1.6))
        g = stack([txt('1  Einschwingen', 27), txt('schwach gedämpft: Überschwingen', 23, Z), txt('viskose Flüssigkeit: ruhig', 23, GREEN), txt('2  Erzwungene Schwingung', 27),
                   txt('Resonanz nahe der Eigenfrequenz', 23, X), txt('andere Feder → andere Eigenfrequenz', 23, Y), txt('3  Lageregelungskreis (nicht vertieft)', 25, MUTED)], RIGHT*3.6, .3, 5.4)
        self.cue(.1); self.a(Create(a1), FadeIn(txt('Zeiger', 19, MUTED).next_to(a1, UP, buff=.08).align_to(a1, LEFT)), FadeIn(txt('t', 20, MUTED).next_to(a1, RIGHT, buff=.1)),
                             Create(DashedLine(a1.c2p(0, 1), a1.c2p(10, 1), color=MUTED, stroke_width=2)), FadeIn(g[0]))
        self.cue(.27); self.a(Create(a1.plot(lambda t: 1-np.exp(-.35*t)*np.cos(2.2*t), [0, 10], color=Z, stroke_width=4)), FadeIn(g[1]), t=2.5)
        self.cue(.37); self.a(Create(a1.plot(lambda t: 1-np.exp(-1.6*t)*(1+1.6*t), [0, 10], color=GREEN, stroke_width=4)), FadeIn(g[2]), t=2)
        amp = lambda w, w0: min(4., 1/np.sqrt((1-(w/w0)**2)**2+(2*.15*w/w0)**2))
        self.cue(.48); self.a(Create(a2), FadeIn(txt('Amplitude', 19, MUTED).next_to(a2, UP, buff=.08).align_to(a2, LEFT)), FadeIn(txt('Anregungsfrequenz', 19, MUTED).next_to(a2, DOWN, buff=.1)), FadeIn(g[3]))
        self.cue(.58); self.a(Create(a2.plot(lambda w: amp(w, 1.), [0, 3], color=X, stroke_width=4)), FadeIn(g[4]), t=2)
        self.cue(.65); self.a(Create(a2.plot(lambda w: amp(w, 1.7), [0, 3], color=Y, stroke_width=4)), GrowArrow(arrow(a2.c2p(1.1, 3.7), a2.c2p(1.6, 3.7), Y)), FadeIn(g[5]), t=2)
        self.cue(.79); self.a(FadeIn(g[6]))

    def v_e16_vacuum(self):
        def box(x, y, en, col, de, up=False):
            b = RoundedRectangle(width=1.9, height=.95, corner_radius=.12, color=col).move_to(point(x, y))
            return VGroup(b, txt(en, 19, col).move_to(point(x, y)), txt(de, 17, MUTED).next_to(b, UP if up else DOWN, buff=.1))
        f = box(-5.5, 0, 'Vacuum\nair filter', FG, 'Vakuumfilter'); h = box(-2.56, .95, 'Heading\nindicator', GREEN, 'Kurskreisel', True); a = box(-2.56, -.95, 'Attitude\nindicator', GREEN, 'Kreiselhorizont')
        gg = box(.76, 0, 'Suction\ngauge', Y, 'Saugdruckanzeige'); v = box(3.06, 1.0, 'Vacuum\nrelief valve', Z, 'Regelventil', True); p = box(3.06, -.95, 'Vacuum pump', X, 'Vakuumpumpe')
        o = box(5.54, -.95, 'Overboard\nvent line', MUTED, 'Abluftleitung')
        E = lambda b, d: b[0].get_critical_point(d)
        arrs = [arrow(E(f, RIGHT), E(h, LEFT), MUTED), arrow(E(f, RIGHT), E(a, LEFT), MUTED), arrow(E(h, RIGHT), E(gg, LEFT), MUTED), arrow(E(a, RIGHT), E(gg, LEFT), MUTED),
                arrow(E(gg, RIGHT), E(p, UP), MUTED), arrow(E(v, DOWN), E(p, UP), Z), arrow(E(p, RIGHT), E(o, LEFT), MUTED)]
        self.cue(.15); self.a(FadeIn(p))
        self.cue(.24); self.a(FadeIn(f), FadeIn(h), FadeIn(a), FadeIn(gg), t=1.2); self.a(*[GrowArrow(x) for x in arrs[:5]], t=1.0)
        route = lambda b: path([f[0].get_center(), E(f, RIGHT), E(b, LEFT), b[0].get_center(), E(b, RIGHT), E(gg, LEFT), gg[0].get_center(), E(gg, RIGHT), E(p, UP), p[0].get_center()], Y, 1)
        dots = [Dot(f[0].get_center(), radius=.08, color=Y) for _ in range(6)]
        self.add(*dots); self.a(LaggedStart(*[MoveAlongPath(d, route(h if i % 2 else a), rate_func=linear) for i, d in enumerate(dots)], lag_ratio=.2), t=4.5)
        self.remove(*dots)
        self.cue(.46); self.a(FadeIn(o), GrowArrow(arrs[6]))
        self.cue(.53); self.a(FadeIn(v), GrowArrow(arrs[5]))
        gc = point(.76, 1.4); nd = Line(gc, gc+.32*LEFT, color=Y, stroke_width=4)
        self.cue(.67); self.a(Create(Arc(radius=.38, start_angle=0, angle=PI, arc_center=gc, color=Y, stroke_width=3)), FadeIn(nd), Indicate(gg[0], color=Y), t=1.0)
        self.a(Rotate(nd, -105*DEGREES, about_point=gc), t=1.5)
        dots = [Dot(f[0].get_center(), radius=.08, color=Y) for _ in range(6)]
        full = lambda b: path([*route(b).get_anchors()[::2], p[0].get_center(), E(p, RIGHT), E(o, LEFT), o[0].get_center()], Y, 1)
        self.add(*dots); self.a(LaggedStart(*[MoveAlongPath(d, full(h if i % 2 else a), rate_func=linear) for i, d in enumerate(dots)], lag_ratio=.2), t=5); self.remove(*dots)
        self.cue(.76); self.a(FadeIn(txt('Vereinfachtes Luftweg- und Überwachungsschema', 24, MUTED).move_to(point(0, -2.35))))
        self.cue(.88); self.a(FadeIn(txt('Laserkreisel: genannt, in den Unterlagen nicht vertieft', 24, X).move_to(point(0, -2.9))))

    def v_e16_quiz(self):
        xs = [-4.2, 0, 4.2]; y = 1.6; r = .8; names = ['Kurskreisel', 'Kreiselhorizont', 'Wendezeiger']
        hc = point(xs[0], y); card = VGroup(*[line(hc+r*point(np.cos(a), np.sin(a)), hc+(r-.14)*point(np.cos(a), np.sin(a)), FG, 2) for a in np.linspace(0, TAU, 12, endpoint=False)], txt('N', 22, Y).move_to(hc+UP*.45))
        ac = point(xs[1], y); roll = ValueTracker(0.); ai = always_redraw(lambda: horizon_disc(ac, r, roll.get_value(), 0))
        tc = point(xs[2], y); ptr = line(tc, tc+UP*.62, X, 5)
        self.a(FadeIn(ai), *[Create(Circle(radius=r+.05, color=MUTED, stroke_width=5).move_to(point(x, y))) for x in xs], FadeIn(card), FadeIn(self._c3_ai_symbol(ac, .45)), FadeIn(ptr), FadeIn(Dot(tc, radius=.06)),
               *[FadeIn(txt(n, 24).move_to(point(x, y-1.15))) for n, x in zip(names, xs)])
        self.cue(.06); q = txt('Welche Größe zeigt jedes Instrument an?', 32).move_to(point(0, -.25)); self.a(FadeIn(q))
        self.cue(.25); self.a(FadeIn(txt('Pause', 28, Y).move_to(point(0, -.85))))
        ans = [('Kurs (Azimut)', X), ('Fluglage: Nick- und Rollwinkel', GREEN), ('Drehrate', Y)]
        for (s_, col), x, f, anim in zip(ans, xs, [.38, .5, .64], [Rotate(card, 40*DEGREES, about_point=hc), roll.animate.set_value(20*DEGREES), Rotate(ptr, -30*DEGREES, about_point=tc)]):
            self.cue(f); self.a(FadeIn(fit(txt(s_, 24, col), 3.9).move_to(point(x, -1.45))), anim, t=1.2)
        self.cue(.66); self.a(FadeIn(eq(r'\text{Standardkurve: }3^\circ/\mathrm s', 32, Y).move_to(point(xs[2], -1.95))))
        self.cue(.76); self.a(FadeIn(txt('Zusatz: 90° bei Standardrate?', 28).move_to(point(-2.0, -2.8))))
        self.cue(.9); self.a(FadeIn(eq(r'90^\circ/(3^\circ/\mathrm s)=30\ \mathrm s', 36, GREEN).move_to(point(3.0, -2.8))))
