"""Chapter 4: Inertialnavigation. Visual methods v_<visual> for the scenes in videos/04_*/.
Visual names use the prefix ins_<episode word>_ (mess=17, flat=18, ned=19, err=20, plat=21, ecef=22)."""
from common import *

# ---------------------------------------------------------------- helpers
def box(label, pos, w=2.0, h=.8, color=FG, size=26, tex=False, solid=False):
    """Rounded block with a centred label; solid=True hides lines drawn behind it."""
    r = RoundedRectangle(width=w, height=h, corner_radius=.12, color=color, stroke_width=3)
    if solid: r.set_fill(BG, 1)
    r.move_to(pos)
    t = eq(label, size, color) if tex else Text(label, font_size=size, color=color, line_spacing=.8)
    if t.width > w-.2: t.scale_to_fit_width(w-.2)
    if t.height > h-.14: t.scale_to_fit_height(h-.14)
    return VGroup(r, t.move_to(pos))

def node(pos, r=.28, color=FG):
    """Summing junction."""
    return VGroup(Circle(radius=r, color=color, stroke_width=3).move_to(pos), eq('+', 30, color).move_to(pos))

def edge(b, d):
    """Point on the border of block b (box or node) in direction d from its centre."""
    m = b[0]; c = m.get_center(); d = normalize(np.array(d, dtype=float))
    if isinstance(m, Circle): return c + d*m.width/2
    e = min(m.width/2/max(abs(d[0]), 1e-9), m.height/2/max(abs(d[1]), 1e-9)); return c + d*e

def ar(a, b, color=MUTED, sw=4):
    return Arrow(a, b, buff=0, color=color, stroke_width=sw, tip_length=.17,
                 max_tip_length_to_length_ratio=.45, max_stroke_width_to_length_ratio=20)

def dar(a, b, color=MUTED):
    return DoubleArrow(a, b, buff=0, color=color, stroke_width=4, tip_length=.17,
                       max_tip_length_to_length_ratio=.3, max_stroke_width_to_length_ratio=20)

def link(a, b, color=MUTED, double=False):
    """Arrow from the edge of block a to the edge of block b along the centre line."""
    d = b[0].get_center()-a[0].get_center(); p, q = edge(a, d), edge(b, -d)
    return dar(p, q, color) if double else ar(p, q, color)

def elbow(pts, color=MUTED, dashed=False):
    """Polyline whose last segment carries the arrow tip."""
    pts = [np.array(p, dtype=float) for p in pts]; g = VGroup()
    if len(pts) > 2:
        body = path(pts[:-1], color, 3)
        g.add(DashedVMobject(body, num_dashes=max(6, int(sum(np.linalg.norm(pts[i+1]-pts[i]) for i in range(len(pts)-2))*5))) if dashed else body)
    g.add(ar(pts[-2], pts[-1], color)); return g

def spring(a, b, n=7, w=.15, color=FG):
    a, b = np.array(a, dtype=float), np.array(b, dtype=float); d = b-a; L = np.linalg.norm(d); u = d/L; nrm = np.array([-u[1], u[0], 0])
    pts = [a, a+u*L*.12] + [a+u*L*(.12+.76*(i+.5)/n)+nrm*w*(1 if i % 2 == 0 else -1) for i in range(n)] + [a+u*L*.88, b]
    return path(pts, color, 3)

def frame3(R, c, L=2.0, names=('x', 'y', 'z'), cols=(X, Y, Z), size=30):
    """Projected 3-D axis triad rotated by R (uses body_proj from common)."""
    g = VGroup()
    for i in range(3):
        p = c + body_proj(R @ (np.eye(3)[i]*L)); g.add(ar(c, p, cols[i]), MathTex(names[i], font_size=size, color=cols[i]).move_to(p+normalize(p-c)*.3))
    return g

def small_plane(R, c, s): return body_plane(R).scale(s, about_point=ORIGIN).shift(c)

def mat(rows, size=34, hb=1.3, vb=.75, color=FG):
    m = Matrix(rows, h_buff=hb, v_buff=vb, left_bracket='(', right_bracket=')', element_to_mobject_config={'font_size': size})
    return m.set_color(color)

def plot_axes(origin, xr, yr, w, h):
    ax = Axes(x_range=xr, y_range=yr, x_length=w, y_length=h, tips=False,
              axis_config={'color': MUTED, 'stroke_width': 2, 'include_ticks': False})
    return ax.shift(origin-ax.c2p(0, 0))

def curve(ax, f, t0, t1, color, n=160, width=4):
    if t1-t0 < 1e-3: return VMobject()
    return path([ax.c2p(t, f(t)) for t in np.linspace(t0, t1, n)], color, width)

def side_plane(c, a=0., s=1.):
    """Side view, nose to +x, pitched by a (rad)."""
    pts = [(1.9, 0), (1.6, .22), (-1.3, .26), (-1.75, .95), (-2.05, .95), (-1.85, .12), (-1.9, -.05), (-1.4, -.25), (1.5, -.25)]
    Rm = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
    return Polygon(*[c+Rm@point(x*s, y*s) for x, y in pts], color=FG, fill_color=GRID, fill_opacity=.6, stroke_width=3)

def rear_plane(c, a=0.):
    """Rear view (aircraft right wing on screen right), rolled by a (rad, positive = right wing down)."""
    g = VGroup(Line(point(-2.3, -.05), point(2.3, -.05), color=X, stroke_width=7),
               Polygon(point(-.08, .35), point(0, 1.25), point(.08, .35), color=Z, fill_color=Z, fill_opacity=.3, stroke_width=3),
               Line(point(-.8, .5), point(.8, .5), color=Y, stroke_width=5),
               Circle(radius=.42, color=FG, fill_color=GRID, fill_opacity=1, stroke_width=3))
    return g.rotate(-a, about_point=ORIGIN).shift(c)


class Ch04:
    def c4at(self, f, *anims, t=1.):
        """Wait until fraction f of the scene, then play anims."""
        self.cue(f)
        if anims: self.a(*anims, t=t)

    def c4reveal(self, items, cues, t=1.):
        for m, f in zip(items, cues): self.c4at(f, FadeIn(m, shift=UP*.1), t=t)

    # ============================================================ 17 · Sechs Messgrößen
    def v_ins_mess_six(self):
        c = point(-3.7, -1.3); dirs = [point(2.7, 0), point(1.15, 1.55), point(0, 2.75)]; cols = [X, Y, Z]
        axes = VGroup(*[VGroup(line(c, c+d, MUTED, 2), MathTex(n, font_size=30, color=MUTED).move_to(c+d+normalize(d)*.3)) for d, n in zip(dirs, 'xyz')])
        self.a(Create(axes), t=1.5)
        acc = [ar(c, c+d*.78, col) for d, col in zip(dirs, cols)]
        alab = [eq(r'a_x', 32, X).move_to(c+dirs[0]*.78+DOWN*.38), eq(r'a_y', 32, Y).move_to(c+dirs[1]*.78+LEFT*.5),
                eq(r'a_z', 32, Z).move_to(c+dirs[2]*.78+LEFT*.5)]
        for i in range(3): self.c4at(.24+.06*i, GrowArrow(acc[i]), FadeIn(alab[i]), t=.8)
        def spin(center, d, col, r=.32):
            a = Arc(radius=r, start_angle=-.75*PI, angle=1.6*PI, color=col, stroke_width=4).add_tip(tip_length=.14)
            a.stretch(.38, 0); a.rotate(np.arctan2(d[1], d[0]), about_point=ORIGIN); return a.move_to(center)
        rings = [spin(c+d*.93, d, col) for d, col in zip(dirs, cols)]
        perp = normalize(point(1.55, -1.15))
        wlab = [eq(r'\omega_x', 32, X).move_to(c+dirs[0]*.93+UP*.62), eq(r'\omega_y', 32, Y).move_to(c+dirs[1]*.93+perp*.62),
                eq(r'\omega_z', 32, Z).move_to(c+dirs[2]*.93+RIGHT*.68)]
        for i in range(3): self.c4at(.42+.05*i, Create(rings[i]), FadeIn(wlab[i]), t=.8)
        g = stack([eq(r'\boldsymbol a_B=(a_x,a_y,a_z)^{\mathsf T}', 40), eq(r'\boldsymbol\omega_B=(\omega_x,\omega_y,\omega_z)^{\mathsf T}', 40),
                   txt('3 Beschleunigungen + 3 Drehraten', 28), txt('B = Body: flugzeugfeste Achsen', 26, MUTED), txt('= 6 Freiheitsgrade', 32, GREEN)], RIGHT*3.4, .4, 5.8)
        self.c4reveal(g, [.57, .63, .7, .76, .88])

    def v_ins_mess_roles(self):
        yT, yB = 1.35, -.9
        T1 = box('Drehraten ω', point(-5.6, yT), 2.2, .8, Y); T2 = box(r'\int', point(-3.85, yT), .8, .8, Y, 34, True); T3 = box('Lage', point(-2.3, yT), 1.5, .8, Y)
        B1 = box('Beschleunigung a', point(-5.6, yB), 2.2, .8, X); B2 = box('Drehen → N, E', point(-3.0, yB), 2.0, .8, GREEN)
        B3 = box(r'\int', point(-1.1, yB), .8, .8, X, 34, True); B4 = box('Geschwindigkeit', point(.85, yB), 2.3, .8, X)
        B5 = box(r'\int', point(2.9, yB), .8, .8, X, 34, True); B6 = box('Position', point(4.7, yB), 1.8, .8, GREEN)
        gy = txt('Kreisel / Gyros', 22, MUTED).next_to(T1, UP, .15); acc = txt('Beschleunigungsmesser', 22, MUTED).next_to(B1, DOWN, .15)
        self.c4at(.07, FadeIn(T1), FadeIn(gy))
        self.c4at(.15, GrowArrow(link(T1, T2, Y)), FadeIn(T2), t=.8); self.a(GrowArrow(link(T2, T3, Y)), FadeIn(T3), t=.8)
        self.c4at(.30, FadeIn(B1), FadeIn(acc))
        down = ar(point(-2.3, yT-.4), point(-2.3, yB+.4), Y); note = txt('orientierungsrichtig', 22, MUTED).move_to(point(-.95, .25))
        self.c4at(.44, GrowArrow(link(B1, B2, X)), FadeIn(B2), t=.8); self.a(GrowArrow(down), FadeIn(note), t=.8)
        self.c4at(.66, GrowArrow(link(B2, B3, X)), FadeIn(B3), t=.6); self.a(GrowArrow(link(B3, B4, X)), FadeIn(B4), t=.6)
        self.c4at(.74, GrowArrow(link(B4, B5, X)), FadeIn(B5), t=.6); self.a(GrowArrow(link(B5, B6, X)), FadeIn(B6), t=.6)
        self.c4at(.87, FadeIn(txt('Ohne Lage keine Navigation', 32, Y).move_to(point(0, -2.55)), shift=UP*.1))

    def v_ins_mess_force(self):
        def unit(H, drop):
            top = H+UP*1.1; mass_c = H+DOWN*drop
            hous = Rectangle(width=1.3, height=2.4, color=FG, stroke_width=3).move_to(H)
            datum = DashedLine(H+LEFT*.55, H+RIGHT*.55, color=MUTED, stroke_width=2)
            m = Square(.5, color=X, fill_color=X, fill_opacity=.35, stroke_width=3).move_to(mass_c)
            sp = spring(top, mass_c+UP*.25, 6, .13); axis = ar(H+point(-.45, .9), H+point(-.45, -.3), Z)
            return VGroup(hous, datum, sp, m, axis)
        H1, H2 = point(-5.0, .5), point(-2.25, .5)
        u1, u2 = unit(H1, .45), unit(H2, 0)
        self.a(Create(u1), Create(u2), t=1.6)
        self.add(txt('Messachse ↓', 20, Z).move_to(point(-3.6, 2.05)))
        g = stack([eq(r'f=m\,(a-g)', 48), txt('a: Beschleunigung entlang der Messachse', 24), txt('g: zugehörige Komponente der Erdbeschleunigung', 24),
                   txt('Sensor allein: Schwere ≈ Beschleunigung', 24, Y), txt('Schwere orientierungsrichtig herausrechnen', 26, GREEN)], RIGHT*3.4, .42, 6.0)
        self.c4reveal(g[:3], [.12, .2, .27])
        fup = ar(H1+point(.45, -.3), H1+point(.45, .55), GREEN)
        s1 = VGroup(txt('Stand', 26), eq(r'a=0', 34), eq(r'f=-mg', 34, GREEN)).arrange(DOWN, buff=.18).move_to(point(-5.0, -2.2))
        self.c4at(.42, GrowArrow(fup), FadeIn(s1))
        s2 = VGroup(txt('freier Fall', 26), eq(r'a=g', 34), eq(r'f=0', 34, GREEN)).arrange(DOWN, buff=.18).move_to(point(-2.25, -2.2))
        self.c4at(.58, u2.animate.shift(DOWN*.4), t=1.6); self.a(FadeIn(s2))
        self.c4reveal(g[3:], [.74, .88])

    def v_ins_mess_spring(self):
        P = [point(-4.35, .9), point(0, .9), point(4.35, .9)]; hx = [ValueTracker(0) for _ in P]; mx = [ValueTracker(0) for _ in P]
        def panel(i):
            def draw():
                c = P[i]+RIGHT*hx[i].get_value(); m = c+RIGHT*mx[i].get_value()
                return VGroup(Rectangle(width=3.3, height=1.2, color=FG, stroke_width=3).move_to(c),
                              DashedLine(c+UP*.55, c+DOWN*.55, color=MUTED, stroke_width=2),
                              spring(c+LEFT*1.65, m+LEFT*.25, 6, .13), spring(m+RIGHT*.25, c+RIGHT*1.65, 6, .13),
                              Square(.5, color=X, fill_color=X, fill_opacity=.35, stroke_width=3).move_to(m))
            return always_redraw(draw)
        panels = [panel(i) for i in range(3)]
        names = ['Ruhelage (datum)', 'Gehäuse nach rechts', 'Gehäuse nach links']
        labs = [txt(n, 24).move_to(P[i]+DOWN*.95) for i, n in enumerate(names)]
        self.a(*[FadeIn(p) for p in panels], FadeIn(labs[0]), t=1.2)
        steps = stack([txt('housing = Gehäuse  ·  datum = Ruhelage', 26, MUTED), txt('Gemessen: relative Auslenkung der Masse', 28),
                       txt('Größere Beschleunigung → größere Auslenkung', 28), txt('Nur entlang der eigenen Sensorachse', 28, Y)], point(0, -2.0), .2, 11)
        self.c4at(.12, FadeIn(steps[0]))
        acc2 = ar(P[1]+point(-.6, 1.0), P[1]+point(.6, 1.0), Y); acc3 = ar(P[2]+point(.6, 1.0), P[2]+point(-.6, 1.0), Y)
        self.c4at(.3, GrowArrow(acc2), FadeIn(labs[1]), FadeIn(txt('Beschleunigung', 22, Y).move_to(P[1]+UP*1.42)), t=.7)
        self.a(hx[1].animate.set_value(.35), mx[1].animate.set_value(-.32), t=1.6)
        self.c4at(.45, GrowArrow(acc3), FadeIn(labs[2]), t=.7)
        self.a(hx[2].animate.set_value(-.35), mx[2].animate.set_value(.32), t=1.6)
        for p in panels: p.clear_updaters()
        d2 = P[1]+RIGHT*.35+UP*.42; d3 = P[2]+LEFT*.35+UP*.42
        rel = VGroup(ar(d2, d2+LEFT*.32, Z), ar(d3, d3+RIGHT*.32, Z))
        self.c4at(.58, FadeIn(steps[1]), Create(rel))
        self.c4reveal(steps[2:], [.74, .88])

    def v_ins_mess_platform(self):
        c = point(-3.4, -.45); pl = plane().scale(.75).move_to(c+DOWN*.05)
        plat = VGroup(Square(1.8, color=GREEN, fill_color=GRID, fill_opacity=.9, stroke_width=3).move_to(c),
                      Rectangle(width=.3, height=1.2, color=X, fill_color=X, fill_opacity=.35).move_to(c+point(-.55, .25)),
                      Rectangle(width=1.2, height=.3, color=Y, fill_color=Y, fill_opacity=.35).move_to(c+point(.15, -.55)),
                      txt('N–S', 18, X).move_to(c+point(-.05, .45)), txt('W–E', 18, Y).move_to(c+point(.3, -.2)))
        north = VGroup(ar(c+UP*.95, c+UP*2.55, GREEN), txt('True North', 22, GREEN).move_to(c+UP*2.85))
        self.a(Create(pl), t=1.4); self.a(FadeIn(plat), GrowArrow(north[0]), FadeIn(north[1]))
        g = stack([txt('N–S accelerometer', 30, X), txt('W–E accelerometer', 30, Y), txt('Plattform → True North', 28, GREEN),
                   txt('Flugzeug dreht, Plattform bleibt', 26), txt('Fehlausrichtung: Kanäle vermischen', 26, Z), txt('Richtung + Ausrichtung entscheidend', 26, MUTED)], RIGHT*3.5, .38, 5.6)
        self.c4reveal(g[:3], [.08, .16, .3])
        self.c4at(.45, Rotate(pl, -50*DEGREES, about_point=c), FadeIn(g[3]), t=2.5)
        self.c4at(.6, Rotate(plat, 20*DEGREES, about_point=c), t=1.5)
        axis = rotate_vector(UP, 20*DEGREES); tip = c+RIGHT*2.1; foot = c+axis*np.dot(RIGHT*2.1, axis)
        self.a(GrowArrow(ar(c, tip, Z)), FadeIn(eq(r'a_E', 30, Z).move_to(tip+point(.15, .35))), t=.8)
        self.a(Create(DashedLine(tip, foot, color=MUTED)), GrowArrow(ar(c, foot, X)), FadeIn(g[4]), t=1.2)
        self.c4reveal(g[5:], [.88])

    def v_ins_mess_quiz(self):
        g = stack([txt('1  Welche sechs Sensorgrößen braucht ein INS?', 34), txt('2  Senkrechter Sensor steht still: Anzeige null?', 34), txt('Pause', 34, Y),
                   eq(r'a_x,\ a_y,\ a_z\qquad\omega_x,\ \omega_y,\ \omega_z', 46, GREEN), eq(r'f=m\,(0-g)=-mg\neq0', 46, GREEN),
                   txt('Schwere kennen und herausrechnen, sonst „steigt“ das stehende Flugzeug', 26, MUTED)], ORIGIN, .45, 12)
        self.c4reveal(g, [.04, .12, .28, .42, .6, .82])

    # ============================================================ 18 · Zweidimensionale INS
    def c4_ne_axes(self, c, up=2.9, right=3.0, down=1.2, left=1.2):
        g = VGroup(ar(c+DOWN*down, c+UP*up, GREEN), ar(c+LEFT*left, c+RIGHT*right, GREEN),
                   MathTex('N', font_size=32, color=GREEN).move_to(c+UP*(up+.3)), MathTex('E', font_size=32, color=GREEN).move_to(c+RIGHT*(right+.3)))
        return g

    def c4_flat_body(self, c, psi, s=.5, lx=2.3, ly=1.9):
        def draw():
            p = psi.get_value(); xd = point(np.sin(p), np.cos(p)); yd = point(np.cos(p), -np.sin(p))
            g = VGroup(plane().scale(s).rotate(-p, about_point=ORIGIN).shift(c), ar(c, c+xd*lx, X), ar(c, c+yd*ly, Y),
                       MathTex('x', font_size=32, color=X).move_to(c+xd*(lx+.3)-yd*.25), MathTex('y', font_size=32, color=Y).move_to(c+yd*(ly+.3)+xd*.25))
            if p > .02:
                g.add(Arc(radius=1.4, start_angle=PI/2, angle=-p, arc_center=c, color=Z, stroke_width=4),
                      MathTex(r'\Psi', font_size=32, color=Z).move_to(c+1.72*point(np.sin(p/2), np.cos(p/2))))
            return g
        return always_redraw(draw)

    def v_ins_flat_axes(self):
        c = point(-3.4, -.7); psi = ValueTracker(0)
        self.a(Create(self.c4_ne_axes(c)), t=1.2)
        body = self.c4_flat_body(c, psi)
        g = stack([txt('Navigation: N, E', 30, GREEN), txt('Sensorik: x (Nase), y (rechter Flügel)', 28), txt('Azimut Ψ: von Nord zur Längsachse', 28, Z),
                   txt('im Uhrzeigersinn gemessen', 24, MUTED), txt('Ψ = 0: Systeme fallen zusammen', 28, Y)], RIGHT*3.5, .4, 5.6)
        self.c4at(.1, FadeIn(g[0]))
        self.c4at(.2, FadeIn(body), FadeIn(g[1]))
        self.c4at(.34, psi.animate.set_value(35*DEGREES), FadeIn(g[2]), t=2)
        self.c4reveal(g[3:4], [.46])
        self.c4at(.66, psi.animate.set_value(0), FadeIn(g[4]), t=1.6)
        self.c4at(.8, psi.animate.set_value(35*DEGREES), t=1.6)
        body.clear_updaters()

    def v_ins_flat_matrix(self):
        c = point(-3.9, -1.3); p = 35*DEGREES; xd = point(np.sin(p), np.cos(p)); yd = point(np.cos(p), -np.sin(p))
        axes = VGroup(ar(c+DOWN*1.5, c+UP*3.0, GREEN), ar(c+LEFT*1.2, c+RIGHT*3.3, GREEN),
                      MathTex('N', font_size=32, color=GREEN).move_to(c+UP*3.3), MathTex('E', font_size=32, color=GREEN).move_to(c+RIGHT*3.6))
        psi = VGroup(Arc(radius=.9, start_angle=PI/2, angle=-p, arc_center=c, color=Z), MathTex(r'\Psi', font_size=28, color=Z).move_to(c+1.15*point(np.sin(p/2), np.cos(p/2))))
        self.a(Create(axes), Create(psi), t=1.2)
        L = 2.6; tip = c+xd*L; nN = c+UP*L*np.cos(p); nE = c+RIGHT*L*np.sin(p)
        ax_ = ar(c, tip, X); ax_l = eq('a_x', 32, X).move_to(tip+point(.3, .3))
        self.c4at(.04, GrowArrow(ax_), FadeIn(ax_l), t=.8)
        ph1 = VGroup(DashedLine(tip, nN, color=MUTED), DashedLine(tip, nE, color=MUTED), ar(c, nN, X), ar(c, nE, X),
                     eq(r'a_x\cos\Psi', 28, X).move_to(c+point(-1.0, 1.25)), eq(r'a_x\sin\Psi', 28, X).move_to(c+point(1.4, -.35)))
        self.c4at(.08, Create(ph1[:2]), t=.8); self.a(GrowArrow(ph1[2]), GrowArrow(ph1[3]), FadeIn(ph1[4:]), t=1.2)
        self.c4at(.26, FadeOut(ph1), ax_.animate.set_opacity(.35), t=.8)
        Ly = 1.6; ty = c+yd*Ly; yE = c+RIGHT*Ly*np.cos(p); yN = c+DOWN*Ly*np.sin(p)
        ph2 = VGroup(ar(c, ty, Y), eq('a_y', 32, Y).move_to(ty+point(.4, -.15)), DashedLine(ty, yE, color=MUTED), DashedLine(ty, yN, color=MUTED),
                     ar(c, yE, Y), ar(c, yN, Y), eq(r'a_y\cos\Psi', 28, Y).move_to(c+point(1.0, .38)), eq(r'-a_y\sin\Psi', 28, Y).move_to(c+point(-1.05, -.5)))
        self.a(GrowArrow(ph2[0]), FadeIn(ph2[1]), t=.8); self.a(Create(ph2[2:4]), t=.8); self.a(GrowArrow(ph2[4]), GrowArrow(ph2[5]), FadeIn(ph2[6:]), t=1.2)
        M = mat([[r'\cos\Psi', r'-\sin\Psi'], [r'\sin\Psi', r'\cos\Psi']], 34, 1.7)
        e3 = VGroup(eq(r'\begin{pmatrix}a_N\\a_E\end{pmatrix}=', 36), M, eq(r'\begin{pmatrix}a_x\\a_y\end{pmatrix}', 36)).arrange(RIGHT, buff=.15)
        g = stack([eq(r'a_N=\cos\Psi\,a_x-\sin\Psi\,a_y', 38), eq(r'a_E=\sin\Psi\,a_x+\cos\Psi\,a_y', 38), e3,
                   txt('1. Spalte = Richtung von x', 26, X), txt('2. Spalte = Richtung von y', 26, Y), txt('→ Formelsammlung', 24, MUTED)], point(3.2, -.15), .3, 6.3)
        self.c4reveal(g[:3], [.46, .54, .63])
        self.c4at(.75, Create(SurroundingRectangle(M.get_columns()[0], color=X, buff=.1)), FadeIn(g[3]))
        self.c4at(.83, Create(SurroundingRectangle(M.get_columns()[1], color=Y, buff=.1)), FadeIn(g[4]))
        self.c4reveal(g[5:], [.92])

    def v_ins_flat_check(self):
        c = point(-3.4, -.35); psi = ValueTracker(0)
        self.a(Create(self.c4_ne_axes(c, 2.7, 2.9, 2.2, 1.4)), t=1.0)
        body = self.c4_flat_body(c, psi, .5, 1.75, 1.8); self.add(body)
        num = DecimalNumber(0, num_decimal_places=0, unit=r'^\circ', font_size=36, color=Z)
        read = VGroup(eq(r'\Psi=', 36, Z), num).arrange(RIGHT, buff=.12).move_to(c+point(-1.9, -2.75))
        num.add_updater(lambda m: m.set_value(psi.get_value()/DEGREES))
        self.add(read)
        self.c4at(.07, psi.animate.set_value(90*DEGREES), t=2.5)
        g = stack([eq(r'\Psi=90^\circ', 40), eq(r'\cos90^\circ=0,\quad\sin90^\circ=1', 38),
                   eq(r'\begin{pmatrix}a_N\\a_E\end{pmatrix}=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\begin{pmatrix}a_x\\a_y\end{pmatrix}', 36),
                   eq(r'a_N=-a_y,\qquad a_E=a_x', 42, GREEN), txt('Kurve: Ψ ändert sich ständig', 28), txt('→ Matrix laufend aktualisieren', 28, Y),
                   txt('Ψ kommt aus den Drehratensensoren', 24, MUTED)], RIGHT*3.4, .36, 5.8)
        self.c4reveal(g[:4], [.12, .2, .3, .38])
        hint = VGroup(txt('Nase → Ost', 22, X).move_to(c+point(2.0, .45)), txt('rechter Flügel → Süd', 22, Y).move_to(c+point(1.55, -1.75)))
        self.c4at(.44, FadeIn(hint))
        self.c4at(.6, FadeOut(hint), t=.6)
        self.a(psi.animate.set_value(160*DEGREES), FadeIn(g[4]), t=3)
        self.c4reveal(g[5:], [.74, .84])
        self.c4at(.9, psi.animate.set_value(90*DEGREES), t=2)
        body.clear_updaters(); num.clear_updaters()

    def v_ins_flat_integrals(self):
        a1 = plot_axes(point(-6.1, .5), [0, 6, 1], [0, 1.2, 1], 5.2, 1.7); a2 = plot_axes(point(-6.1, -2.6), [0, 6, 1], [0, 3.2, 1], 5.2, 1.9)
        fa = lambda t: np.sin(PI*t/4)**2 if t <= 4 else 0.; v0 = .8
        fv = lambda t: v0+(t/2-np.sin(PI*t/2)/PI if t <= 4 else 2.)
        labs = VGroup(eq('a', 32, X).next_to(a1, LEFT, .12), eq('t', 28, MUTED).next_to(a1, RIGHT, .1), eq('v', 32, Y).next_to(a2, LEFT, .12), eq('t', 28, MUTED).next_to(a2, RIGHT, .1))
        self.a(Create(a1), Create(a2), FadeIn(labs), t=1.2)
        self.c4at(.04, Create(curve(a1, fa, 0, 6, X)), t=1.5)
        T = ValueTracker(0)
        def area():
            t1 = T.get_value()
            if t1 < .02: return VMobject()
            ts = np.linspace(0, t1, 80); return Polygon(a1.c2p(0, 0), *[a1.c2p(t, fa(t)) for t in ts], a1.c2p(t1, 0), stroke_width=0, fill_color=X, fill_opacity=.3)
        A = always_redraw(area); V = always_redraw(lambda: curve(a2, fv, 0, T.get_value(), Y)); self.add(A, V)
        dv0 = VGroup(Dot(a2.c2p(0, v0), color=GREEN, radius=.08), eq(r'v_0', 30, GREEN).move_to(a2.c2p(0, v0)+point(.42, .3)))
        e1 = eq(r'\Delta\boldsymbol v_{NE}=\int_{t_1}^{t_2}\begin{pmatrix}\cos\Psi&-\sin\Psi\\\sin\Psi&\cos\Psi\end{pmatrix}\begin{pmatrix}a_x\\a_y\end{pmatrix}\mathrm dt', 32)
        e6 = VGroup(eq(r'\boldsymbol v_0,\ \boldsymbol r_0', 34, GREEN), txt('müssen bekannt sein', 28, GREEN)).arrange(RIGHT, buff=.2)
        g = stack([e1, txt('Erst drehen, dann integrieren', 28, Y), eq(r'\boldsymbol v(t)=\boldsymbol v_0+\int_{t_0}^{t}\boldsymbol a(\tau)\,\mathrm d\tau', 36),
                   eq(r'\boldsymbol r(t)=\boldsymbol r_0+\int_{t_0}^{t}\boldsymbol v(\tau)\,\mathrm d\tau', 36), txt('Integral = Fläche unter der Kurve', 26), e6], point(3.3, .1), .4, 6.4)
        self.c4reveal(g[:4], [.08, .2, .32, .44])
        self.c4at(.55, FadeIn(dv0), FadeIn(g[4]), t=.8)
        self.a(T.animate(rate_func=linear).set_value(6), t=4)
        A.clear_updaters(); V.clear_updaters()
        self.c4at(.76, Indicate(dv0, color=GREEN, scale_factor=1.3), t=1.2); self.a(FadeIn(g[5], shift=UP*.1))

    def v_ins_flat_plots(self):
        ts = np.linspace(0, 7, 701); acc = np.where((ts >= .5) & (ts < 2), 1., 0.)+np.where((ts >= 4) & (ts < 5.5), -1., 0.)
        vel = np.concatenate([[0], np.cumsum((acc[1:]+acc[:-1])/2*np.diff(ts))]); dis = np.concatenate([[0], np.cumsum((vel[1:]+vel[:-1])/2*np.diff(ts))])
        x0 = -5.3; W = 7.4
        aa = plot_axes(point(x0, 1.95), [0, 7, 1], [-1.3, 1.3, 1], W, 1.3); av = plot_axes(point(x0, -.55), [0, 7, 1], [0, 1.8, 1], W, 1.2)
        ad = plot_axes(point(x0, -3.0), [0, 7, 1], [0, dis[-1]*1.1, 1], W, 1.3)
        labs = VGroup(*[txt(s, 20, col).rotate(PI/2).next_to(ax, LEFT, .2) for s, col, ax in [('Acceleration', X, aa), ('Velocity', Y, av), ('Distance', GREEN, ad)]])
        self.a(Create(aa), Create(av), Create(ad), FadeIn(labs), t=1.4)
        def part(ax, arr, t1, col):
            n = int(np.searchsorted(ts, t1))
            return path([ax.c2p(t, y) for t, y in zip(ts[:n+1], arr[:n+1])], col, 4) if n > 1 else VMobject()
        T1, T2 = ValueTracker(0), ValueTracker(0)
        A = always_redraw(lambda: part(aa, acc, T1.get_value(), X)); V = always_redraw(lambda: part(av, vel, T1.get_value(), Y))
        D = always_redraw(lambda: part(ad, dis, T2.get_value(), GREEN))
        cur = always_redraw(lambda: DashedLine(aa.c2p(T1.get_value(), 1.3), ad.c2p(T1.get_value(), 0), color=MUTED, stroke_width=2))
        self.add(A, V, D, cur)
        g = stack([txt('+ Puls: v steigt linear', 24), txt('Pause: v konstant', 24), txt('− Puls: v sinkt', 24), txt('Weg: zweite Integration, glatter', 24, GREEN),
                   txt('Anfangswerte hier null', 24, MUTED)], point(4.6, .0), .45, 3.9)
        self.c4at(.12, T1.animate(rate_func=linear).set_value(2.2), t=3); self.a(FadeIn(g[0]), t=.8)
        self.c4at(.27, T1.animate(rate_func=linear).set_value(3.9), t=2.5); self.a(FadeIn(g[1]), t=.8)
        self.c4at(.37, T1.animate(rate_func=linear).set_value(7), t=3.5); self.a(FadeIn(g[2]), t=.8)
        cur.clear_updaters(); self.remove(cur)
        cur2 = always_redraw(lambda: DashedLine(aa.c2p(T2.get_value(), 1.3), ad.c2p(T2.get_value(), 0), color=GREEN, stroke_width=2)); self.add(cur2)
        self.c4at(.58, T2.animate(rate_func=linear).set_value(7), t=5); self.a(FadeIn(g[3]), t=.8)
        for m in (A, V, D, cur2): m.clear_updaters()
        self.remove(cur2)
        self.c4reveal(g[4:], [.8])

    def v_ins_flat_chain(self):
        y0 = .9
        A = box('Beschleunigungs-\nmesser', point(-5.3, y0), 2.3, .95, X, 24); S = box('Servo-\nverstärker', point(-2.6, y0), 2.1, .95, FG, 24)
        I1 = box('Integrator 1', point(.05, y0), 2.1, .95, Y, 24); I2 = box('Integrator 2', point(2.75, y0), 2.1, .95, Y, 24)
        en = [txt(s, 18, MUTED).next_to(b, UP, .12) for s, b in [('Accelerometer', A), ('Servo amplifier', S), ('Integrator', I1), ('Integrator', I2)]]
        self.c4at(.05, FadeIn(A), FadeIn(en[0]))
        self.c4at(.15, GrowArrow(link(A, S)), FadeIn(S), FadeIn(en[1]))
        fb = elbow([point(-2.6, y0-.475), point(-2.6, -.35), point(-5.3, -.35), point(-5.3, y0-.475)], Z)
        self.c4at(.27, Create(fb), FadeIn(txt('Rückführung · recentering / feedback', 20, Z).move_to(point(-3.95, -.7))), t=1.4)
        self.c4at(.46, GrowArrow(link(S, I1)), FadeIn(I1), FadeIn(en[2])); self.a(GrowArrow(link(I1, I2)), FadeIn(I2), FadeIn(en[3]))
        vel = VGroup(ar(point(1.4, y0), point(1.4, 2.25), Y), txt('Geschwindigkeit · Velocity', 22, Y).move_to(point(1.4, 2.5)))
        out = VGroup(ar(point(3.8, y0), point(4.75, y0), GREEN), txt('Weg\nDistance', 22, GREEN).move_to(point(5.45, y0)))
        self.c4at(.55, GrowArrow(vel[0]), FadeIn(vel[1]), t=.8); self.a(GrowArrow(out[0]), FadeIn(out[1]), t=.8)
        dot = Dot(A.get_center(), color=Y, radius=.09)
        self.a(MoveAlongPath(dot, Line(A.get_center(), point(4.7, y0))), t=2.5); self.remove(dot)
        C = box('Digitalrechner\nDigital computer', point(1.2, -1.75), 3.0, .95, GREEN, 22)
        start = txt('Startposition', 22).move_to(point(-2.2, -1.75))
        flown = elbow([point(4.25, y0), point(4.25, -1.75), point(2.7, -1.75)], GREEN)
        self.c4at(.7, FadeIn(C), FadeIn(start), GrowArrow(ar(start.get_right()+RIGHT*.12, point(-.3, -1.75))))
        self.a(Create(flown), FadeIn(txt('geflogene\nStrecke', 20, GREEN).move_to(point(5.25, -.55))))
        self.c4at(.82, GrowArrow(ar(point(1.2, -2.225), point(1.2, -2.75), GREEN)), FadeIn(txt('aktuelle Position · Present position', 22, GREEN).move_to(point(1.2, -3.05))))
        self.c4at(.92, FadeIn(txt('vereinfachtes Funktionsschema', 20, MUTED).move_to(point(-4.6, -3.05))))

    def v_ins_flat_quiz(self):
        g = stack([eq(r'\Psi=180^\circ,\quad a_x>0,\quad a_y=0', 44), txt('Nord- und Ostbeschleunigung? Was fehlt für die Position?', 32), txt('Pause', 34, Y),
                   eq(r'\cos180^\circ=-1,\qquad\sin180^\circ=0', 42), eq(r'a_N=-a_x,\quad a_E=0\ \Rightarrow\ \text{nach S\"uden}', 42, GREEN),
                   eq(r'\text{Es fehlen: }\boldsymbol v_0,\ \boldsymbol r_0', 42, Y)], ORIGIN, .45, 12)
        self.c4reveal(g, [.04, .18, .42, .52, .64, .8])

    # ============================================================ 19 · Body nach NED
    def v_ins_ned_angles(self):
        c = point(-3.4, 0.); ps, th, ph = [ValueTracker(0) for _ in range(3)]
        R = lambda: rot(2, ps.get_value())@rot(1, th.get_value())@rot(0, ph.get_value())
        model = always_redraw(lambda: VGroup(body_plane(R(), c), frame3(R(), c, 2.0)))
        self.a(FadeIn(model), t=1.2)
        rows = [VGroup(eq(s, 46, col), txt(d, 26)).arrange(RIGHT, buff=.35) for s, col, d in
                [(r'\psi', Z, 'Heading / Azimut · Gieren'), (r'\theta', Y, 'Pitch · Nicken'), (r'\phi', X, 'Roll · Rollen')]]
        g = stack(rows+[txt('NED: North · East · Down', 28, GREEN), txt('Körperachsen drehen mit, NED bleibt', 24, MUTED), txt('Sensoren messen in Body-Achsen', 26, Y)], RIGHT*3.4, .4, 5.8)
        for i, (tr, val, f) in enumerate([(ps, 35, .08), (th, 20, .17), (ph, 30, .26)]):
            self.c4at(f, FadeIn(g[i]), t=.8); self.a(tr.animate.set_value(val*DEGREES), t=1.8)
        ned = VGroup()
        for i, n in enumerate('NED'):
            p = c+body_proj(np.eye(3)[i]*2.75); ned.add(DashedLine(c, p, color=GREEN, stroke_width=3), MathTex(n, font_size=32, color=GREEN).move_to(p+normalize(p-c)*.3))
        self.c4at(.4, Create(ned), FadeIn(g[3]), t=1.4)
        self.c4at(.62, ps.animate.set_value(70*DEGREES), th.animate.set_value(-10*DEGREES), ph.animate.set_value(-20*DEGREES), FadeIn(g[4]), t=3)
        self.c4at(.84, FadeIn(g[5]))
        self.a(ps.animate.set_value(35*DEGREES), th.animate.set_value(20*DEGREES), ph.animate.set_value(30*DEGREES), t=2.5)
        model.clear_updaters()

    def v_ins_ned_order(self):
        top = eq(r'\boldsymbol R^N_B=R_z(\psi)\,R_y(\theta)\,R_x(\phi)', 46).move_to(UP*2.35)
        sub = txt('unten B: Ausgangssystem  →  oben N: Zielsystem', 24, MUTED).move_to(UP*1.7)
        self.a(Write(top), t=1.5); self.c4at(.12, FadeIn(sub))
        ordr = txt('Reihenfolge: Gieren → Nicken → Rollen', 28).move_to(UP*1.12)
        nc = eq(r'R_zR_y\neq R_yR_z', 36, Z).move_to(UP*.55)
        self.c4at(.3, FadeIn(ordr)); self.c4at(.4, FadeIn(nc))
        cL, cR = point(-3.3, -1.35), point(3.3, -1.35); s1, s2, u1, u2 = [ValueTracker(0) for _ in range(4)]
        RL = lambda: rot(2, PI/2*s1.get_value())@rot(1, PI/4*s2.get_value()); RR = lambda: rot(1, PI/4*u1.get_value())@rot(2, PI/2*u2.get_value())
        def model(Rf, c):
            def draw():
                Rm = Rf(); nose = c+body_proj(Rm@np.array([1.6, 0, 0]))
                ref = VGroup(*[DashedLine(c, c+body_proj(np.eye(3)[i]*1.5), color=GREEN, stroke_width=2) for i in range(2)])
                return VGroup(ref, small_plane(Rm, c, .55), ar(c, nose, X))
            return always_redraw(draw)
        mL, mR = model(RL, cL), model(RR, cR)
        self.c4at(.5, FadeIn(mL), FadeIn(mR))
        for c in (cL, cR):
            for i, n in enumerate('NE'): self.add(MathTex(n, font_size=24, color=GREEN).move_to(c+body_proj(np.eye(3)[i]*1.75)))
        lL = txt('erst 90° Gieren, dann 45° Nicken', 22).move_to(point(-3.3, -3.05)); lR = txt('erst 45° Nicken, dann 90° Gieren', 22).move_to(point(3.3, -3.05))
        self.c4at(.6, FadeIn(lL), t=.6); self.a(s1.animate.set_value(1), t=1.6); self.a(s2.animate.set_value(1), t=1.6)
        self.c4at(.72, FadeIn(lR), t=.6); self.a(u1.animate.set_value(1), t=1.6); self.a(u2.animate.set_value(1), t=1.6)
        mL.clear_updaters(); mR.clear_updaters()
        self.c4at(.88, FadeIn(txt('andere Lage!', 32, Y).move_to(point(0, -1.0)), shift=UP*.1))

    def v_ins_ned_dcm(self):
        M = mat([[r'c_\psi c_\theta', r'c_\psi s_\theta s_\phi-s_\psi c_\phi', r'c_\psi s_\theta c_\phi+s_\psi s_\phi'],
                 [r's_\psi c_\theta', r's_\psi s_\theta s_\phi+c_\psi c_\phi', r's_\psi s_\theta c_\phi-c_\psi s_\phi'],
                 [r'-s_\theta', r'c_\theta s_\phi', r'c_\theta c_\phi']], 34, 3.7, .8)
        G = fit(VGroup(eq(r'\boldsymbol R^N_B=', 40), M).arrange(RIGHT, buff=.2), 12.4).move_to(point(0, 1.15))
        self.a(Write(G), t=2.5)
        cap = [eq(r'c_\alpha=\cos\alpha,\qquad s_\alpha=\sin\alpha', 34, MUTED).move_to(point(0, -.75)),
               txt('1. Spalte: Längsachse x im NED-System', 28, X).move_to(point(0, -1.5)),
               txt('−sθ: Nase hoch → Komponente nach oben (gegen Down)', 26).move_to(point(0, -2.2))]
        self.c4at(.12, FadeIn(cap[0]))
        col = SurroundingRectangle(M.get_columns()[0], color=X, buff=.12)
        self.c4at(.3, Create(col), FadeIn(cap[1]))
        self.c4at(.45, Indicate(M.get_entries()[6], color=Z, scale_factor=1.3), FadeIn(cap[2]), t=1.2)
        M2 = mat([[r'c_\psi', r'-s_\psi', '0'], [r's_\psi', r'c_\psi', '0'], ['0', '0', '1']], 36, 1.5, .8)
        G2 = VGroup(eq(r'\theta=\phi=0:\quad\boldsymbol R^N_B=', 40), M2).arrange(RIGHT, buff=.2).move_to(point(0, 1.15))
        self.c4at(.58, FadeOut(G), FadeOut(col), FadeOut(cap[1]), FadeOut(cap[2]), t=.8); self.a(FadeIn(G2), t=1.2)
        blk = SurroundingRectangle(VGroup(*[M2.get_entries()[i] for i in (0, 1, 3, 4)]), color=GREEN, buff=.12)
        self.c4at(.64, Create(blk), FadeIn(txt('= 2D-Drehmatrix aus Folge 18', 28, GREEN).move_to(point(0, -1.5))))
        self.c4at(.72, Indicate(M2.get_entries()[8], color=Z, scale_factor=1.4), FadeIn(txt('Down-Achse bleibt unverändert', 26).move_to(point(0, -2.2))), t=1.2)
        self.c4at(.9, FadeIn(txt('Merken: Matrix und Transponierte (Formelsammlung)', 26, Y).move_to(point(0, -2.95))))

    def v_ins_ned_transpose(self):
        M = mat([[f'r_{{{i}{j}}}' for j in range(1, 4)] for i in range(1, 4)], 38, 1.3, .85).move_to(point(-3.4, .5))
        cols = [X, Y, Z]; ent = M.get_entries()
        for j in range(3):
            for i in range(3): ent[3*i+j].set_color(cols[j])
        lab = eq(r'\boldsymbol R^N_B', 40).next_to(M, UP, .35)
        self.a(FadeIn(M), FadeIn(lab), t=1.2)
        g = stack([txt('Drehmatrix ist orthogonal', 28), eq(r'(\boldsymbol R^N_B)^{-1}=(\boldsymbol R^N_B)^{\mathsf T}', 38),
                   eq(r'\boldsymbol R^B_N=(\boldsymbol R^N_B)^{\mathsf T}', 44, GREEN), eq(r'=R_x(\phi)^{\mathsf T}\,R_y(\theta)^{\mathsf T}\,R_z(\psi)^{\mathsf T}', 36),
                   txt('rückwärts: erst Rollen, zuletzt Gieren zurück', 24, Y)], RIGHT*3.3, .45, 6.0)
        self.c4reveal(g[:1], [.2])
        rt = eq(r'\boldsymbol R^{\mathsf T}\boldsymbol R=\boldsymbol I', 36).move_to(point(-3.4, -2.3))
        self.c4at(.28, FadeIn(rt))
        self.c4reveal(g[1:2], [.38])
        diag = DashedLine(ent[0].get_center()+point(-.5, .4), ent[8].get_center()+point(.5, -.4), color=GRID, stroke_width=2)
        pos = [[ent[3*i+j].get_center() for j in range(3)] for i in range(3)]
        self.c4at(.45, Create(diag), t=.8); self.bring_to_back(diag)
        self.a(*[ent[3*i+j].animate.move_to(pos[j][i]) for i in range(3) for j in range(3) if i != j], t=2.5)
        self.a(Transform(lab, eq(r'\boldsymbol R^B_N=(\boldsymbol R^N_B)^{\mathsf T}', 40).next_to(M, UP, .35)), FadeIn(txt('Spalten → Zeilen', 26).move_to(point(-3.4, -1.5))), t=1)
        self.c4reveal(g[2:], [.56, .7, .85])

    def v_ins_ned_gravity(self):
        c = point(-3.4, .55); th = ValueTracker(0); L = 2.3
        def draw():
            t = th.get_value(); xd = rotate_vector(RIGHT, t); zd = rotate_vector(DOWN, t)
            g = VGroup(DashedLine(c, c+RIGHT*2.6, color=GRID, stroke_width=2), side_plane(c, t, .8),
                       line(c-xd*1.9, c+xd*2.6, X, 2), line(c-zd*.6, c+zd*2.6, Z, 2),
                       MathTex('x', font_size=30, color=X).move_to(c+xd*2.9), MathTex('z', font_size=30, color=Z).move_to(c+zd*2.9),
                       ar(c, c+DOWN*L, GREEN), eq('mg', 30, GREEN).move_to(c+DOWN*L+LEFT*.45))
            gx = c+xd*np.dot(DOWN*L, xd); gz = c+zd*np.dot(DOWN*L, zd)
            if t > .02:
                g.add(DashedLine(c+DOWN*L, gx, color=MUTED, stroke_width=2), DashedLine(c+DOWN*L, gz, color=MUTED, stroke_width=2), ar(c, gx, X), ar(c, gz, Z),
                      Arc(radius=1.3, start_angle=0, angle=t, arc_center=c, color=Y), MathTex(r'\theta', font_size=28, color=Y).move_to(c+1.6*rotate_vector(RIGHT, t/2)))
            return g
        fig = always_redraw(draw); self.a(FadeIn(fig), t=1.2)
        Gb = eq(r'\boldsymbol G_B=mg\begin{pmatrix}-\sin\theta\\\sin\phi\cos\theta\\\cos\phi\cos\theta\end{pmatrix}', 40, GREEN)
        g = stack([eq(r'\boldsymbol G_N=(0,\ 0,\ mg)^{\mathsf T}', 38), eq(r'\boldsymbol G_B=\boldsymbol R^B_N\,\boldsymbol G_N', 38),
                   eq(r'\text{nur 3. Zeile von }\boldsymbol R^N_B', 32, MUTED), Gb, txt('ψ fällt heraus', 28, Z),
                   txt('θ > 0: Schwere zieht nach hinten', 26, X), txt('Rollen: Anteil auf die y-Achse', 26, Y)], RIGHT*3.5, .3, 5.6)
        self.c4reveal(g[:5], [.08, .17, .26, .36, .5])
        self.c4at(.62, th.animate.set_value(25*DEGREES), t=2.5)
        fig.clear_updaters()
        self.add(eq(r'-mg\sin\theta', 26, X).move_to(c+point(-1.45, -.95)), eq(r'mg\cos\theta', 26, Z).move_to(c+point(1.85, -1.75)))
        self.c4reveal(g[5:], [.66, .84])

    def v_ins_ned_quiz(self):
        c = point(-3.6, .25); ph = ValueTracker(0); L = 2.2
        def draw():
            a = ph.get_value(); yd = point(np.cos(a), -np.sin(a)); zd = point(-np.sin(a), -np.cos(a))
            g = VGroup(rear_plane(c, a), line(c, c+yd*2.6, Y, 2), line(c, c+zd*2.5, Z, 2),
                       MathTex('y', font_size=30, color=Y).move_to(c+yd*2.85), MathTex('z', font_size=30, color=Z).move_to(c+zd*2.75),
                       ar(c, c+DOWN*L, GREEN), eq('mg', 30, GREEN).move_to(c+DOWN*(L+.3)+RIGHT*.1))
            if a > .02:
                gy = c+yd*L*np.sin(a); gz = c+zd*L*np.cos(a)
                g.add(DashedLine(c+DOWN*L, gy, color=MUTED, stroke_width=2), DashedLine(c+DOWN*L, gz, color=MUTED, stroke_width=2), ar(c, gy, Y), ar(c, gz, Z))
            return g
        fig = always_redraw(draw); self.a(FadeIn(fig), FadeIn(txt('Ansicht von hinten (schematisch)', 22, MUTED).move_to(c+UP*2.35)), t=1.2)
        g = stack([txt('1  Welche Winkel, welche Reihenfolge?', 28), txt('2  θ = 0, φ = 30°: Aufteilung von G?', 28), txt('Pause', 30, Y),
                   eq(r'\psi,\ \theta,\ \phi:\qquad R_z\,R_y\,R_x', 38), eq(r'\boldsymbol G_B=mg\,(0,\ \sin30^\circ,\ \cos30^\circ)^{\mathsf T}', 34),
                   eq(r'=mg\,(0,\ 0.5,\ 0.87)^{\mathsf T}', 38, GREEN), txt('Betrag bleibt mg', 26, MUTED)], RIGHT*3.4, .4, 6.0)
        self.c4reveal(g[:4], [.04, .14, .3, .46])
        self.c4at(.55, ph.animate.set_value(30*DEGREES), t=2)
        fig.clear_updaters()
        self.add(eq(r'mg\sin\phi', 26, Y).move_to(c+point(1.95, -.75)), eq(r'mg\cos\phi', 26, Z).move_to(c+point(-2.0, -1.6)))
        self.c4reveal(g[4:], [.62, .76, .9])

    # ============================================================ 20 · Fehlerwachstum
    def v_ins_err_bias(self):
        x0 = -6.0; W = 4.9
        A = [plot_axes(point(x0, y), [0, 4, 1], yr, W, 1.15) for y, yr in [(1.75, [0, 1.3, 1]), (-.55, [0, 4.4, 1]), (-2.85, [0, 8.8, 1])]]
        labs = VGroup(*[eq(s, 32, col).next_to(ax, LEFT, .12) for s, col, ax in [(r'\delta a', X, A[0]), (r'\delta v', Y, A[1]), (r'\delta r', GREEN, A[2])]],
                      *[eq('t', 26, MUTED).next_to(ax, RIGHT, .1) for ax in A])
        self.a(*[Create(a) for a in A], FadeIn(labs), t=1.4)
        g = stack([eq(r'\delta a=b=\text{konst.}', 40, X), eq(r'\delta v=\int b\,\mathrm dt=b\,t', 40, Y), eq(r'\delta r=\int b\,t\,\mathrm dt=\tfrac12\,b\,t^2', 40, GREEN),
                   eq(r't\to2t:\quad\delta r\to4\,\delta r', 40, Z), txt('Integratoren vergessen nichts', 28, MUTED)], RIGHT*3.4, .5, 5.6)
        self.c4at(.2, Create(curve(A[0], lambda t: 1., 0, 4, X)), FadeIn(g[0]))
        T1, T2 = ValueTracker(0), ValueTracker(0)
        V = always_redraw(lambda: curve(A[1], lambda t: t, 0, T1.get_value(), Y)); self.add(V)
        self.c4at(.34, T1.animate.set_value(4), FadeIn(g[1]), t=2.5); V.clear_updaters()
        def shade():
            t1 = T2.get_value()
            return Polygon(A[1].c2p(0, 0), A[1].c2p(t1, t1), A[1].c2p(t1, 0), stroke_width=0, fill_color=Y, fill_opacity=.3) if t1 > .02 else VMobject()
        S = always_redraw(shade); D = always_redraw(lambda: curve(A[2], lambda t: t*t/2, 0, T2.get_value(), GREEN)); self.add(S, D)
        self.c4at(.5, T2.animate.set_value(4), FadeIn(g[2]), t=3); S.clear_updaters(); D.clear_updaters()
        mk = VGroup(*[VGroup(DashedLine(A[2].c2p(t, 0), A[2].c2p(t, t*t/2), color=Z, stroke_width=2), Dot(A[2].c2p(t, t*t/2), color=Z, radius=.07)) for t in (2, 4)],
                    txt('t', 22, Z).next_to(A[2].c2p(2, 0), DOWN, .08), txt('2t', 22, Z).next_to(A[2].c2p(4, 0), DOWN, .08))
        self.c4at(.68, Create(mk), FadeIn(g[3]))
        self.c4reveal(g[4:], [.86])

    def v_ins_err_drift(self):
        tops = ['Drehrate', 'Lage', 'Schwere', 'Geschw.', 'Position']; es = [r'\varepsilon', r'\propto t', r'\propto t', r'\propto t^2', r'\propto t^3']; cols = [Z, Y, Y, X, GREEN]
        B = [box(e, point(-5.3+2.65*i, 1.55), 1.9, .8, col, 36, True) for i, (e, col) in enumerate(zip(es, cols))]
        T = [txt(s, 22, MUTED).next_to(b, UP, .15) for s, b in zip(tops, B)]
        ops = [r'\int', r'\times g', r'\int', r'\int']
        for i, f in enumerate([.06, .14, .26, .4, .47]):
            anims = [FadeIn(B[i]), FadeIn(T[i])]
            if i: anims += [GrowArrow(link(B[i-1], B[i])), FadeIn(eq(ops[i-1], 26, MUTED).move_to(point(-5.3+2.65*i-1.325, 2.0)))]
            self.c4at(f, *anims, t=.9)
        ax = plot_axes(point(-5.6, -2.85), [0, 1.8, .5], [0, 5.8, 1], 6.2, 2.7)
        self.c4at(.55, Create(ax), FadeIn(eq('t', 26, MUTED).next_to(ax, RIGHT, .1)), FadeIn(eq(r'\delta r', 28, MUTED).next_to(ax, UP, .1).align_to(ax, LEFT)), t=.9)
        l2 = txt('∝ t²: Beschleunigungsfehler', 26, X).move_to(point(3.9, -.9)); l3 = txt('∝ t³: Drehratenfehler', 26, Z).move_to(point(3.9, -1.6))
        self.c4at(.62, Create(curve(ax, lambda t: t*t, 0, 1.8, X)), FadeIn(l2), t=1.5)
        self.c4at(.7, Create(curve(ax, lambda t: t**3, 0, 1.8, Z)), FadeIn(l3), t=1.5)
        self.c4at(.86, FadeIn(fit(txt('vereinfachtes Fehlermodell, ohne Rückführungen', 22, MUTED), 5.2).move_to(point(3.9, -2.4))))

    def v_ins_err_tilt(self):
        O = point(-3.9, -.3); d = ValueTracker(0); G = 2.3
        hor = VGroup(DashedLine(point(-6.5, -.3), point(-.7, -.3), color=MUTED, stroke_width=2), txt('lokale Horizontale', 20, MUTED).move_to(point(-1.6, -.62)))
        def draw():
            a = d.get_value(); xd = rotate_vector(RIGHT, a)
            g = VGroup(Rectangle(width=3.6, height=.22, color=GREEN, fill_color=GREEN, fill_opacity=.3, stroke_width=3).rotate(a).move_to(O),
                       ar(O, O+xd*2.5, X), txt('Sensorachse x', 20, X).move_to(O+xd*2.5+UP*.38))
            if a > .01:
                foot = O+xd*np.dot(DOWN*G, xd)
                g.add(Arc(radius=1.7, start_angle=0, angle=a, arc_center=O, color=Y), MathTex(r'\delta\Theta', font_size=28, color=Y).move_to(O+2.05*rotate_vector(RIGHT, a/2)+UP*.05))
                g.add(DashedLine(O+DOWN*G, foot, color=MUTED, stroke_width=2), line(O, foot, Z, 7))
            return g
        fig = always_redraw(draw)
        grav = VGroup(ar(O, O+DOWN*G, Y), eq('g', 32, Y).move_to(O+DOWN*G+RIGHT*.3))
        self.a(Create(hor), FadeIn(fig), GrowArrow(grav[0]), FadeIn(grav[1]), t=1.4)
        g = stack([txt('Schuler-Schwingung', 34, Y), txt('Ursache: Anfangs-Kippfehler δΘ', 26), eq(r'g\sin\delta\Theta\approx g\,\delta\Theta', 40, Z),
                   eq(r'\delta\Theta=100\cdot10^{-6}\ \mathrm{rad}=100\ \mu\mathrm{rad}', 36), eq(r'\Rightarrow\ \text{scheinbar}\approx100\ \mu g', 40, GREEN),
                   txt('wird zu v und r integriert', 26), txt('Winkel in der Skizze stark übertrieben', 22, MUTED)], RIGHT*3.4, .38, 6.0)
        self.c4reveal(g[:2], [.05, .14])
        self.c4at(.22, d.animate.set_value(14*DEGREES), t=2)
        fig.clear_updaters()
        self.c4at(.34, FadeIn(g[2]), FadeIn(eq(r'g\sin\delta\Theta', 26, Z).move_to(O+point(-1.5, -.95))))
        self.c4reveal(g[3:], [.52, .63, .76, .9])

    def v_ins_err_schuler(self):
        x0 = -4.7; W = 10.3; w = 2*PI/84
        A = [plot_axes(point(x0, 1.95), [0, 168, 42], [-1.2, 1.2, 1], W, 1.3), plot_axes(point(x0, .35), [0, 168, 42], [-1.2, 1.2, 1], W, 1.3),
             plot_axes(point(x0, -2.0), [0, 168, 42], [0, 2.6, 1], W, 1.35)]
        fs = [lambda t: np.cos(w*t), lambda t: np.sin(w*t), lambda t: 1-np.cos(w*t)]; cols = [X, Y, GREEN]
        names = [('Lage', 'tilt / attitude'), ('Geschw.', 'velocity'), ('Position', 'position')]
        labs = VGroup(*[VGroup(txt(a, 24, col), txt(b, 16, MUTED)).arrange(DOWN, buff=.06).move_to(point(-5.9, (ax.c2p(0, 0)[1] if i < 2 else ax.c2p(0, 1.3)[1])))
                        for i, ((a, b), col, ax) in enumerate(zip(names, cols, A))])
        grid = VGroup(*[DashedLine(A[0].c2p(t, 1.2), A[2].c2p(t, 0), color=GRID, stroke_width=2) for t in (42, 84, 126, 168)])
        ticks = VGroup(*[txt(str(t), 20, MUTED).next_to(A[2].c2p(t, 0), DOWN, .12) for t in (0, 42, 84, 126, 168)])
        self.a(*[Create(a) for a in A], FadeIn(labs), Create(grid), FadeIn(ticks), t=1.6)
        self.c4at(.1, FadeIn(txt('Zeit in Minuten  ·  Amplituden nicht maßstabsgetreu', 22, MUTED).move_to(point(.45, -2.85))))
        T = ValueTracker(0)
        Cs = [always_redraw(lambda ax=ax, f=f, col=col: curve(ax, f, 0, T.get_value(), col)) for ax, f, col in zip(A, fs, cols)]; self.add(*Cs)
        self.c4at(.26, T.animate(rate_func=linear).set_value(168), t=10)
        for cv in Cs: cv.clear_updaters()
        per = VGroup(dar(A[0].c2p(0, 1.45), A[0].c2p(84, 1.45), Y), txt('84 min', 24, Y).move_to(A[0].c2p(42, 1.45)+UP*.25))
        self.c4at(.5, Create(per), t=1)
        ph = VGroup(Dot(A[0].c2p(0, 1), color=X, radius=.08), Dot(A[1].c2p(0, 0), color=Y, radius=.08), Dot(A[2].c2p(0, 0), color=GREEN, radius=.08))
        self.c4at(.6, FadeIn(ph), t=.6); self.a(Indicate(ph, scale_factor=1.6), t=1.2)
        pk = VGroup(Dot(A[2].c2p(42, 2), color=Z, radius=.08), Dot(A[2].c2p(126, 2), color=Z, radius=.08),
                    txt('≈ 0,7 NM', 24, Z).move_to(A[2].c2p(42, 2)+point(-1.1, .12)))
        self.c4at(.76, FadeIn(pk))

    def v_ins_err_loop(self):
        E0 = point(-3.4, -6.5); R = 5.0
        self.a(Create(Arc(radius=R, start_angle=55*DEGREES, angle=70*DEGREES, arc_center=E0, color=X, stroke_width=4)), t=1.2)
        al = ValueTracker(112*DEGREES)
        def craft():
            a = al.get_value(); p = E0+(R+.7)*point(np.cos(a), np.sin(a)); u = point(np.cos(a), np.sin(a)); tng = point(-np.sin(a), np.cos(a))
            return VGroup(DashedLine(p, p-u*.62, color=MUTED, stroke_width=2), line(p-tng*.5, p+tng*.5, GREEN, 6), Dot(p, color=Y, radius=.1))
        cr = always_redraw(craft); self.add(cr)
        lab = VGroup(txt('Nachführrate', 22), eq(r'v/R_E', 30)).arrange(RIGHT, buff=.2).move_to(point(-3.4, -.05))
        self.c4at(.06, al.animate.set_value(68*DEGREES), FadeIn(lab), t=4)
        cr.clear_updaters()
        pv = point(-3.4, 2.55); ph = ValueTracker(0)
        def pend():
            a = .45*np.sin(ph.get_value()); b = pv+1.6*point(np.sin(a), -np.cos(a))
            return VGroup(line(pv+LEFT*.4, pv+RIGHT*.4, MUTED, 4), line(pv, b, FG, 3), Dot(b, color=Y, radius=.13))
        pd = always_redraw(pend)
        g = stack([txt('Kippfehler → falsche Beschleunigung', 24), txt('→ Geschwindigkeitsfehler', 24), txt('→ Schuler-Schleife dreht zurück', 24),
                   txt('wie ein Pendel mit der Länge eines Erdradius', 24, Y), eq(r'T=2\pi\sqrt{R_E/g}\approx84\ \mathrm{min}', 38, Y),
                   eq(r'\delta r_{\max}\approx2R_E\,\delta\Theta\approx1276\ \mathrm m\approx0.7\ \mathrm{NM}', 32, GREEN),
                   txt('Formeln: Ergänzung zur Mitschrift', 22, MUTED)], RIGHT*3.4, .38, 6.0)
        self.c4reveal(g[:3], [.28, .35, .42])
        self.c4at(.5, FadeIn(pd), FadeIn(g[3]), FadeIn(eq(r'\ell=R_E', 30, Y).move_to(pv+point(1.1, -.05))), t=.8)
        self.a(ph.animate(rate_func=linear).set_value(4*PI), t=6); pd.clear_updaters()
        self.c4reveal(g[4:], [.68, .82, .92])

    def v_ins_err_gyro(self):
        w = 2*PI/84; ax = plot_axes(point(-6.1, -2.3), [0, 168, 42], [0, 3, 1], 7.2, 4.2)
        ticks = VGroup(*[txt(str(t), 20, MUTED).next_to(ax.c2p(t, 0), DOWN, .12) for t in (0, 42, 84, 126, 168)])
        self.a(Create(ax), FadeIn(ticks), FadeIn(txt('Zeit in Minuten', 22, MUTED).move_to(point(-2.5, -3.05))),
               FadeIn(txt('Positionsfehler (schematisch)', 22, GREEN).move_to(point(-4.3, 2.3))), t=1.2)
        g = stack([txt('Konstante Kreiseldrift', 30, Y), txt('Ortsfehler = Schuler-Anteil', 26), txt('+ wachsende Komponente', 26, GREEN),
                   eq(r'0.2\ ^\circ/\mathrm s\ \leftrightarrow\ 1\ \mathrm{NM/h}', 40), txt('Beispielwert der Vorlesung, Einheit °/s', 22, MUTED),
                   txt('keine allgemeine Kalibrierbeziehung', 22, MUTED), txt('Fehler wächst mit der Flugzeit', 28, Z)], point(4.3, .2), .38, 4.6)
        self.c4reveal(g[:1], [.04])
        self.c4at(.14, Create(curve(ax, lambda t: .55*(1-np.cos(w*t)), 0, 168, MUTED, 200, 3)), FadeIn(g[1]), t=2)
        self.c4at(.28, Create(DashedLine(ax.c2p(0, .55), ax.c2p(168, .55+.012*168), color=GREEN, stroke_width=2)), t=1.2)
        self.c4at(.36, Create(curve(ax, lambda t: .012*t+.55*(1-np.cos(w*t)), 0, 168, GREEN, 200)), FadeIn(g[2]), t=2.5)
        self.c4reveal(g[3:], [.5, .62, .7, .86])

    def v_ins_err_quiz(self):
        g = stack([txt('1  Warum wächst ein konstanter Beschleunigungsfehler quadratisch?', 30), txt('2  Welche Fehlergröße führt zur Schuler-Schwingung? Periode?', 30),
                   txt('Pause', 32, Y), eq(r'\delta v=b\,t\ \Rightarrow\ \delta r=\tfrac12\,b\,t\cdot t=\tfrac12\,b\,t^2', 44, GREEN),
                   eq(r'2t\ \Rightarrow\ 4\,\delta r', 42), txt('Anfangs-Kippfehler der Plattform  ·  T ≈ 84 min', 32, GREEN)], ORIGIN, .48, 12)
        self.c4reveal(g, [.04, .14, .32, .46, .64, .82])

    # ============================================================ 21 · Plattform und Strap-down
    def v_ins_plat_compare(self):
        L = point(-3.4, .1); Rc = point(3.4, .1); al = ValueTracker(0)
        plat = VGroup(Rectangle(width=2.0, height=.45, color=GREEN, fill_color=GREEN, fill_opacity=.3).move_to(L), ar(L, L+RIGHT*.75, GREEN), ar(L, L+UP*.6, GREEN),
                      MathTex('N', font_size=24, color=GREEN).move_to(L+point(.75, -.38)), MathTex('E', font_size=24, color=GREEN).move_to(L+point(.22, .62)),
                      Dot(L+point(-.6, -.05), color=Z, radius=.09), Dot(L+point(.45, -.05), color=Z, radius=.09))
        def gimbal():
            a = al.get_value()
            return VGroup(Square(2.8, color=MUTED, stroke_width=3).rotate(a).move_to(L), Ellipse(width=2.7, height=1.9, color=X, stroke_width=4).rotate(a).move_to(L),
                          Ellipse(width=1.15, height=2.3, color=Y, stroke_width=4).rotate(a/2).move_to(L))
        def strap():
            a = al.get_value(); xd = rotate_vector(RIGHT, a); zd = rotate_vector(DOWN, a)
            return VGroup(side_plane(Rc, a, .95), Rectangle(width=.5, height=.3, color=Z, fill_color=Z, fill_opacity=.35).rotate(a).move_to(Rc),
                          ar(Rc, Rc+xd*1.6, X), ar(Rc, Rc+zd*1.3, Z), MathTex('x_B', font_size=28, color=X).move_to(Rc+xd*1.95), MathTex('z_B', font_size=28, color=Z).move_to(Rc+zd*1.6))
        G = always_redraw(gimbal); S = always_redraw(strap)
        self.a(FadeIn(txt('Stabilisierte Plattform', 28, X).move_to(point(-3.4, 2.5))), FadeIn(G), FadeIn(plat), t=1.2)
        self.c4at(.14, FadeIn(txt('Rahmen regeln die Sensorlage', 24).move_to(point(-3.4, -1.95))))
        self.c4at(.22, al.animate.set_value(20*DEGREES), t=1.5); self.a(al.animate.set_value(-15*DEGREES), t=2); self.a(al.animate.set_value(0), t=1.2)
        self.c4at(.42, FadeIn(txt('Strap-down-System', 28, Y).move_to(point(3.4, 2.5))), FadeIn(S), t=1.2)
        self.c4at(.52, al.animate.set_value(20*DEGREES), t=1.5); self.a(FadeIn(txt('Sensorachsen folgen dem Flugzeug', 24).move_to(point(3.4, -1.95))))
        self.c4at(.7, al.animate.set_value(-15*DEGREES), t=2); self.a(FadeIn(txt('Lage per Drehmatrix aus Folge 19', 22, MUTED).move_to(point(3.4, -2.4))), al.animate.set_value(0), t=1.2)
        G.clear_updaters(); S.clear_updaters()
        self.c4at(.88, FadeIn(txt('mechanisch stabilisiert   ·   numerisch transformiert', 28, GREEN).move_to(point(0, -3.0)), shift=UP*.1))

    def v_ins_plat_challenges(self):
        E = point(-3.6, -1.0); r = 1.9
        earth_g = VGroup(Circle(radius=r, color=X, stroke_width=4).move_to(E), *[line(E, E+r*point(np.cos(a), np.sin(a)), GRID, 2) for a in np.linspace(0, TAU, 8, endpoint=False)])
        site = VGroup(Dot(E+r*point(np.cos(200*DEGREES), np.sin(200*DEGREES)), color=Z, radius=.1), ar(E+(r+.6)*point(np.cos(200*DEGREES), np.sin(200*DEGREES)), E+(r+.05)*point(np.cos(200*DEGREES), np.sin(200*DEGREES)), Z))
        earth_g.add(site)
        al = ValueTracker(130*DEGREES); wob = ValueTracker(0)
        def craft():
            a = al.get_value(); u = point(np.cos(a), np.sin(a)); tng = point(-np.sin(a), np.cos(a)); p = E+(r+.6)*u
            body = Triangle(color=Y, fill_color=Y, fill_opacity=.4, stroke_width=3).scale(.18).rotate(a-PI+wob.get_value()).move_to(p)
            return VGroup(ar(p, p-u*.55, MUTED), line(p-tng*.42+u*.2, p+tng*.42+u*.2, GREEN, 5), body)
        cr = always_redraw(craft)
        self.a(Create(earth_g), FadeIn(cr), t=1.4)
        g = stack([txt('1  Isolierung von der Flugzeugbewegung', 26), txt('2  Lotrichtung wandert mit der Erdkrümmung', 26),
                   txt('3  Erddrehung dreht die lokale Lotrichtung', 26), txt('→ Bewegungen fortlaufend erfassen', 26, Y), txt('→ Lagekorrekturen: aktiv nachführen', 26, GREEN)], RIGHT*3.4, .45, 6.0)
        self.c4at(.08, FadeIn(g[0])); self.a(wob.animate.set_value(.5), t=.7); self.a(wob.animate.set_value(-.5), t=.9); self.a(wob.animate.set_value(0), t=.6)
        trail = VGroup()
        for a in (130, 90, 50):
            u = point(np.cos(a*DEGREES), np.sin(a*DEGREES)); p = E+(r+.6)*u; trail.add(DashedLine(p, E, color=MUTED, stroke_width=2))
        self.c4at(.25, FadeIn(g[1])); self.a(al.animate.set_value(50*DEGREES), t=3.5); cr.clear_updaters(); self.a(Create(trail), t=1)
        rotarr = Arc(radius=r+.3, start_angle=-125*DEGREES, angle=60*DEGREES, arc_center=E, color=Z, stroke_width=4).add_tip(tip_length=.18)
        self.c4at(.5, FadeIn(g[2]), Create(rotarr), FadeIn(txt('Erddrehung', 22, Z).move_to(E+point(-2.35, -1.55))))
        self.a(Rotate(earth_g, 50*DEGREES, about_point=E), t=3)
        self.c4reveal(g[3:], [.72, .86])

    def v_ins_plat_gimbal(self):
        F = point(-3.6, .1)
        frame = Rectangle(width=4.6, height=3.6, color=MUTED, stroke_width=3).move_to(F)
        outer = Ellipse(width=3.7, height=2.8, color=X, stroke_width=4).move_to(F)
        roll = VGroup(*[VGroup(line(F+RIGHT*s*1.85, F+RIGHT*s*2.3, X, 4), Square(.24, color=X, fill_color=X, fill_opacity=.8).move_to(F+RIGHT*s*1.85)) for s in (-1, 1)])
        inner = Ellipse(width=2.6, height=2.0, color=Y, stroke_width=4).move_to(F)
        pitch = VGroup(*[VGroup(line(F+UP*s*1.0, F+UP*s*1.4, Y, 4), Square(.22, color=Y, fill_color=Y, fill_opacity=.8).move_to(F+UP*s*1.0)) for s in (-1, 1)])
        plate = VGroup(Rectangle(width=1.9, height=.6, color=GREEN, fill_color=GREEN, fill_opacity=.25).move_to(F),
                       *[Square(.22, color=GREEN, stroke_width=3).move_to(F+RIGHT*x) for x in (-.62, -.25)],
                       *[Circle(radius=.12, color=GREEN, stroke_width=3).move_to(F+RIGHT*x) for x in (.25, .62)],
                       line(F+DOWN*.3, F+DOWN*.55, Z, 4), Square(.22, color=Z, fill_color=Z, fill_opacity=.8).move_to(F+DOWN*.62), line(F+DOWN*.73, F+DOWN*1.0, Z, 4))
        K = point(-6.2, -2.95)
        cross = VGroup(ar(K, K+RIGHT*.75, FG), ar(K, K+point(.45, .35), FG), ar(K, K+UP*.7, FG),
                       txt('E', 18).move_to(K+RIGHT*.95), txt('N', 18).move_to(K+point(.62, .5)), txt('vertikal', 18).move_to(K+point(.0, .92)))
        plate.rotate(12*DEGREES, about_point=F)
        self.a(Create(frame), Create(outer), FadeIn(roll), Create(inner), FadeIn(pitch), FadeIn(plate), FadeIn(cross), t=2.2)
        p1 = stack([txt('Initial Alignment', 32, Y), txt('Ausrichtung an Lotrichtung und Nord', 26), txt('Anfangsposition eingeben', 26),
                    VGroup(txt('Startfall:', 26), eq(r'v_0=0,\quad a_0=0', 36)).arrange(RIGHT, buff=.25)], point(3.4, .6), .45, 6.0)
        self.c4reveal(p1[:2], [.05, .1])
        self.c4at(.14, Rotate(plate, -12*DEGREES, about_point=F), t=1.6)
        self.c4reveal(p1[2:], [.2, .27])
        self.c4at(.36, FadeOut(p1), t=.6)
        p2 = stack([txt('□ Accelerometers   ○ Gyros', 26, GREEN), txt('Mounting frame (Montagerahmen)', 26, MUTED), txt('■ Roll motor', 26, X), txt('■ Pitch motor', 26, Y),
                    txt('■ Azimuth motor', 26, Z), txt('Pfeilkreuz: N, E, vertikal', 26)], point(3.4, 1.15), .3, 6.0)
        for m, f, part in zip(p2, [.4, .48, .55, .58, .61, .66], [plate[1:5], frame, roll, pitch, plate[6], cross]):
            self.c4at(f, FadeIn(m, shift=UP*.1), t=.6); self.a(Indicate(part, scale_factor=1.15), t=.7)
        p3 = VGroup(txt('Regelung: Schuler-Schleifen, Integratoren,', 22), txt('cos-Breitenkorrektur, Servoantriebe', 22)).arrange(DOWN, buff=.1, aligned_edge=LEFT).move_to(point(3.4, -1.75))
        self.c4at(.76, FadeIn(p3))
        self.c4at(.9, FadeIn(txt('Blockschaltbild: nicht prüfungsrelevant', 26, Z).move_to(point(3.4, -2.6))))

    def v_ins_plat_strapdown(self):
        c = point(-3.4, -.2); ps, th, ph = [ValueTracker(0) for _ in range(3)]
        R = lambda: rot(2, ps.get_value())@rot(1, th.get_value())@rot(0, ph.get_value())
        model = always_redraw(lambda: VGroup(body_plane(R(), c), frame3(R(), c, 2.3)))
        self.a(FadeIn(model), t=1.2)
        rows = [VGroup(eq(s, 40, col), txt(d, 26)).arrange(RIGHT, buff=.35) for s, col, d in
                [(r'a_x,\ a_y,\ a_z', X, 'Beschleunigungen'), (r'u,\ v,\ w', Y, 'Geschwindigkeiten'), (r'p,\ q,\ r', Z, 'Drehraten')]]
        g = stack(rows+[txt('Sensoren rollen, nicken, gieren mit', 26), txt('Orientierungsmatrix aus p, q, r fortschreiben', 26, Y),
                        txt('Rechner statt Rahmen und Motoren', 28, GREEN)], RIGHT*3.4, .42, 6.0)
        self.c4reveal(g[:3], [.08, .2, .3])
        self.c4at(.44, FadeIn(g[3]), ph.animate.set_value(30*DEGREES), t=2); self.a(th.animate.set_value(20*DEGREES), t=1.8); self.a(ps.animate.set_value(30*DEGREES), t=1.8)
        self.c4at(.68, FadeIn(g[4]))
        self.c4at(.8, ps.animate.set_value(0), th.animate.set_value(0), ph.animate.set_value(0), FadeIn(g[5]), t=2.5)
        model.clear_updaters()

    def v_ins_plat_tilt(self):
        O = point(-4.2, -.4); d = 13*DEGREES; xd = rotate_vector(RIGHT, d); zd = rotate_vector(UP, d); G = 2.4
        hor = VGroup(line(point(-6.5, -.4), point(-.5, -.4), MUTED, 3), txt('lokale Horizontale', 20, MUTED).move_to(point(-1.5, -.7)))
        nor = VGroup(ar(O, O+UP*2.6, X), txt('Lotnormale', 20, X).move_to(O+point(1.0, 2.45)))
        sens = VGroup(line(O-xd*1.0, O, GREEN, 2), ar(O, O+xd*3.3, GREEN), txt('Sensorachse x', 20, GREEN).move_to(O+xd*3.3+point(-.4, .4)),
                      ar(O, O+zd*2.6, GREEN), txt('Sensorachse z', 20, GREEN).move_to(O+zd*2.6+point(-1.05, -.1)))
        grav = VGroup(ar(O, O+DOWN*G, Y), eq('g', 32, Y).move_to(O+DOWN*G+RIGHT*.3))
        self.a(Create(hor), GrowArrow(nor[0]), FadeIn(nor[1]), t=1.2); self.a(FadeIn(sens), GrowArrow(grav[0]), FadeIn(grav[1]), t=1.2)
        arc = VGroup(Arc(radius=1.4, start_angle=0, angle=d, arc_center=O, color=Y), MathTex(r'\delta\Theta', font_size=28, color=Y).move_to(O+1.85*rotate_vector(RIGHT, d/2)+UP*.08))
        self.c4at(.16, Create(arc), t=.8)
        foot = O+xd*np.dot(DOWN*G, xd)
        proj = VGroup(DashedLine(O+DOWN*G, foot, color=MUTED, stroke_width=2), line(O, foot, Z, 7), eq(r'g\sin\delta\Theta', 26, Z).move_to(foot+point(-.75, -.45)))
        self.c4at(.26, Create(proj[0]), t=.8); self.a(Create(proj[1]), FadeIn(proj[2]), t=.8)
        g = stack([eq(r'f_x=g\sin(\delta\Theta)', 38), eq(r'f_z=-g\cos(\delta\Theta)', 38), eq(r'f_x\approx g\,\delta\Theta,\qquad f_z\approx-g', 38, GREEN),
                   txt('Nick- und Rollfehler schätzbar', 26), txt('andere Kippachse: Querbeschleunigung', 24, MUTED), txt('Drehung um die Vertikale: Projektion bleibt', 24, Y),
                   txt('Heading nicht allein aus g', 28, Z)], RIGHT*3.5, .36, 5.6)
        self.c4reveal(g[:5], [.36, .43, .52, .62, .69])
        ring = Ellipse(width=1.5, height=.4, color=Y, stroke_width=3).move_to(O+UP*1.35); dot = Dot(ring.point_from_proportion(0), color=Y, radius=.08)
        self.c4at(.78, Create(ring), FadeIn(dot), FadeIn(g[5]), t=.8); self.a(MoveAlongPath(dot, ring), t=3)
        self.c4reveal(g[6:], [.9])

    def v_ins_plat_bias(self):
        Pc = point(-3.9, 2.0)
        icon = VGroup(Square(1.1, color=GREEN, fill_color=GREEN, fill_opacity=.15).move_to(Pc), ar(Pc, Pc+RIGHT*.85, X), MathTex('x', font_size=26, color=X).move_to(Pc+point(1.05, .2)))
        ang = txt('0°', 24).move_to(Pc+LEFT*1.1)
        self.a(FadeIn(icon), FadeIn(ang), Create(line(point(-6.2, -1.1), point(-1.6, -1.1), MUTED, 2)), t=1.0)
        def bar(x, s):
            b0 = point(x, -1.1); b1 = b0+UP*1.2; b2 = b1+UP*.8*s
            return VGroup(ar(b0, b1, Z, 6), ar(b1, b2, Y, 6), line(b2+LEFT*.3, b2+RIGHT*.3, FG, 3))
        B1, B2 = bar(-5.2, 1), bar(-2.6, -1)
        l1 = VGroup(txt('0°', 22).move_to(point(-5.2, -1.45)), eq(r'f^{0^\circ}', 28).move_to(point(-4.5, .9)))
        l2 = VGroup(txt('180°', 22).move_to(point(-2.6, -1.45)), eq(r'f^{180^\circ}', 28).move_to(point(-1.85, -.7)))
        leg = VGroup(VGroup(eq(r'\delta b_x', 30, Z), txt('Bias', 24, Z)).arrange(RIGHT, buff=.2), VGroup(eq(r'g\,\delta\Theta', 30, Y), txt('Schwereanteil', 24, Y)).arrange(RIGHT, buff=.2)).arrange(DOWN, buff=.2, aligned_edge=LEFT).move_to(point(-3.9, -2.55))
        g = stack([eq(r'f_x=\delta b_x+g\,\delta\Theta', 42), txt('Eine Messung: Anteile nicht trennbar', 26), txt('Drehung um 180° um die Hochachse', 26, Y),
                   eq(r'f^{0^\circ}=\delta b_x+g\,\delta\Theta', 38), eq(r'f^{180^\circ}=\delta b_x-g\,\delta\Theta', 38),
                   eq(r'\delta b_x=\tfrac12\,(f^{0^\circ}+f^{180^\circ})', 36, Z), eq(r'g\,\delta\Theta=\tfrac12\,(f^{0^\circ}-f^{180^\circ})', 36, GREEN)], RIGHT*3.3, .36, 6.0)
        self.c4reveal(g[:1], [.08])
        self.c4at(.14, Create(B1), FadeIn(l1), FadeIn(leg), t=1.2)
        self.c4reveal(g[1:3], [.22, .44])
        self.c4at(.5, Rotate(icon, PI, about_point=Pc), Transform(ang, txt('180°', 24).move_to(Pc+LEFT*1.55)), t=2.5)
        self.c4reveal(g[3:4], [.6])
        self.c4at(.7, Create(B2), FadeIn(l2), FadeIn(g[4]), t=1.2)
        self.c4reveal(g[5:], [.84, .9])

    def v_ins_plat_chain(self):
        y0 = .6
        fB = eq(r'\boldsymbol f^B', 34).move_to(point(-6.3, y0)); C = box(r'\boldsymbol C^N_B', point(-4.6, y0), 1.3, .85, X, 34, True)
        S = node(point(-2.4, y0)); I1 = box(r'\int', point(-.3, y0), 1.0, .85, Y, 34, True); I2 = box(r'\int', point(2.2, y0), 1.0, .85, Y, 34, True)
        out = eq(r'\boldsymbol R^N', 34, GREEN).move_to(point(4.3, y0))
        lab = lambda s, x: eq(s, 28).move_to(point(x, y0+.35))
        self.c4at(.05, FadeIn(fB)); self.c4at(.12, GrowArrow(ar(point(-5.95, y0), point(-5.25, y0))), FadeIn(C))
        self.c4at(.18, GrowArrow(link(C, S)), FadeIn(S), FadeIn(lab(r'\boldsymbol f^N', -3.3)))
        wB = eq(r'\boldsymbol\omega^B', 34).move_to(point(-6.3, -1.3)); W = box(r'\int\omega', point(-4.6, -1.3), 1.3, .85, Y, 32, True)
        self.c4at(.27, FadeIn(wB), GrowArrow(ar(point(-5.95, -1.3), point(-5.25, -1.3))), FadeIn(W)); self.a(GrowArrow(ar(point(-4.6, -.875), point(-4.6, y0-.425), Y)), t=.6)
        self.c4at(.37, GrowArrow(ar(point(-2.4, y0+1.3), point(-2.4, y0+.28), GREEN)), FadeIn(eq(r'\boldsymbol g^N', 30, GREEN).move_to(point(-2.4, y0+1.55))))
        self.c4at(.44, GrowArrow(link(S, I1)), FadeIn(I1), FadeIn(lab(r'\boldsymbol a^N', -1.45)))
        self.c4at(.5, GrowArrow(ar(point(-.3, y0+1.3), point(-.3, y0+.425))), FadeIn(eq(r'\boldsymbol v_0', 30).move_to(point(-.3, y0+1.55))))
        self.c4at(.55, GrowArrow(link(I1, I2)), FadeIn(I2), FadeIn(lab(r'\boldsymbol v^N', .95)))
        self.c4at(.59, GrowArrow(ar(point(2.2, y0+1.3), point(2.2, y0+.425))), FadeIn(eq(r'\boldsymbol R_0', 30).move_to(point(2.2, y0+1.55))))
        self.a(GrowArrow(ar(point(2.7, y0), point(3.95, y0), GREEN)), FadeIn(out))
        loop = elbow([point(2.2, y0-.425), point(2.2, -1.3), point(-3.95, -1.3)], MUTED, dashed=True)
        K1 = box(r'1/R_E', point(.95, -1.3), 1.1, .6, FG, 28, True, True); K2 = box(r'\cos(\mathrm{lat})', point(-1.5, -1.3), 1.7, .6, FG, 28, True, True)
        self.c4at(.7, Create(loop), t=1.4); self.a(FadeIn(K1), FadeIn(K2), FadeIn(txt('Schuler loop / Lagekorrektur', 22, MUTED).move_to(point(-.3, -1.9))))
        self.c4at(.8, FadeIn(txt('Vollständiges Regelungsdiagramm: nicht prüfungsrelevant', 24, Z).move_to(point(0, -2.5))))
        self.c4at(.92, FadeIn(txt('drehen → Schwere kompensieren → zweimal integrieren', 28, GREEN).move_to(point(0, -3.1)), shift=UP*.1))

    def v_ins_plat_quiz(self):
        g = stack([txt('1  Stabilisierte Plattform oder Strap-down: der Unterschied?', 32), txt('2  Warum ist Heading im Stand nicht aus g messbar?', 32), txt('Pause', 32, Y),
                   txt('Plattform: Kardanrahmen halten Sensoren horizontal und nach Nord', 27, GREEN), txt('Strap-down: Sensoren fest, Lage per Drehmatrix kompensiert', 27, GREEN),
                   txt('g ist vertikal: Drehung um die Vertikale ändert die Projektion nicht', 27, Y), txt('→ Nick- und Rollfehler ja, Heading nein', 30)], ORIGIN, .42, 12.4)
        self.c4reveal(g, [.04, .13, .26, .38, .52, .7, .86])

    # ============================================================ 22 · ECEF, NED, geodätisch
    def v_ins_ecef_globe(self):
        c = LEFT*3.35; r = 2.2
        self.a(Create(earth(c, r)), t=2.0)
        axes = VGroup()
        for v, n, col in [(np.array([0, 0, 1.]), 'Z', Z), (np.array([1., 0, 0]), 'X', X), (np.array([0, 1., 0]), 'Y', Y)]:
            p = gp(v*1.2, c, r); axes.add(VGroup(ar(c, p, col), MathTex(n, font_size=32, color=col).move_to(p+normalize(p-c)*.28)))
        g = stack([txt('ECEF: Earth-Centered, Earth-Fixed', 28, X), txt('Ursprung im Erdmittelpunkt, dreht mit', 26), txt('Z → Nordpol  ·  X → Greenwich/Äquator', 26),
                   txt('Y ergänzt rechtshändig', 24, MUTED), txt('Skizze: feststehende, nicht drehende Kugel', 24, MUTED), txt('NED: lokal am Flugzeug', 28, GREEN)], RIGHT*3.4, .4, 6.0)
        self.c4reveal(g[:2], [.06, .14])
        self.c4at(.22, *[GrowArrow(a[0]) for a in axes], *[FadeIn(a[1]) for a in axes], FadeIn(g[2]))
        self.c4reveal(g[3:4], [.3])
        names = VGroup(txt('Nordpol', 20, MUTED).move_to(gp(latlon(90, 0), c, r)+point(.75, .1)), txt('Greenwich', 20, GREEN).move_to(gp(latlon(42, 0), c, r)+LEFT*.85),
                       txt('Äquator', 20, X).move_to(gp(latlon(0, -45), c, r)+DOWN*.3))
        self.c4at(.42, FadeIn(names), FadeIn(g[4]))
        P = latlon(40, 40); p = gp(P, c, r)
        arcs = VGroup(geo_curve([(a, 40) for a in np.linspace(0, 40, 40)], c, r, Y, 5), geo_curve([(0, b) for b in np.linspace(0, 40, 40)], c, r, Z, 5),
                      MathTex(r'\varphi', font_size=30, color=Y).move_to(gp(latlon(20, 40), c, r)+RIGHT*.3), MathTex(r'\lambda', font_size=30, color=Z).move_to(gp(latlon(0, 20), c, r)+DOWN*.3))
        self.c4at(.5, Create(arcs[:2]), FadeIn(arcs[2:]), FadeIn(Dot(p, color=Y, radius=.1)), t=1.4)
        phi, lam = np.radians(40), np.radians(40)
        tn = np.array([-np.sin(phi)*np.cos(lam), -np.sin(phi)*np.sin(lam), np.cos(phi)]); te = np.array([-np.sin(lam), np.cos(lam), 0])
        pn, pe = gp(P+.42*tn, c, r), gp(P+.42*te, c, r)
        loc = VGroup(ar(p, pn, FG), ar(p, pe, FG), txt('N', 20).move_to(pn+normalize(pn-p)*.2), txt('E', 20).move_to(pe+normalize(pe-p)*.2))
        self.c4at(.62, GrowArrow(loc[0]), GrowArrow(loc[1]), FadeIn(loc[2:]))
        self.c4reveal(g[5:], [.84])

    def v_ins_ecef_gravity(self):
        E = point(-3.7, -1.2); ang = 115*DEGREES; u = point(np.cos(ang), np.sin(ang))
        self.a(Create(Circle(radius=1.2, color=X, stroke_width=4).move_to(E)), FadeIn(txt('Erde', 22, X).move_to(E)), t=1.0)
        shells = VGroup(*[Arc(radius=rr, start_angle=20*DEGREES, angle=140*DEGREES, arc_center=E, color=GRID, stroke_width=2) for rr in (1.6, 2.3, 3.0)])
        arrs = VGroup(*[ar(E+u*rr, E+u*(rr-.95*(1.6/rr)**2), GREEN) for rr in (1.6, 2.3, 3.0)])
        self.c4at(.06, Create(shells), t=1); self.a(*[GrowArrow(a) for a in arrs], FadeIn(eq(r'g(h)', 30, GREEN).move_to(E+u*3.0+point(-.2, .35))), t=1)
        rr = ValueTracker(1.6); v = point(np.cos(60*DEGREES), np.sin(60*DEGREES))
        cr = always_redraw(lambda: VGroup(Dot(E+v*rr.get_value(), color=Y, radius=.1), ar(E+v*rr.get_value(), E+v*(rr.get_value()-.95*(1.6/rr.get_value())**2), Y)))
        g = stack([eq(r'g=g(\text{altitude})', 40), txt('g nimmt mit dem Abstand vom Erdmittelpunkt ab', 24), txt('Höhe zu groß → g zu klein angesetzt', 24),
                   txt('→ Rest wirkt als Beschleunigung nach oben', 24), txt('→ Höhenfehler wächst weiter', 26, Z), txt('Externe Stabilisierung: barometrische Höhe', 26, GREEN),
                   txt('Keine Kompensation des Erdmagnetfelds', 22, MUTED)], RIGHT*3.4, .38, 6.0)
        self.c4reveal(g[:2], [.1, .17])
        self.c4at(.24, FadeIn(cr), t=.5); self.a(rr.animate.set_value(3.0), t=3); cr.clear_updaters()
        self.c4reveal(g[2:], [.42, .5, .58, .75, .9])

    def v_ins_ecef_forward(self):
        c = point(-3.7, -.5); a, b = 2.4, 1.75; phi = 50*DEGREES
        beta = np.arctan(b/a*np.tan(phi)); P = c+point(a*np.cos(beta), b*np.sin(beta)); n = point(np.cos(phi), np.sin(phi))
        N = (P-c)[0]/np.cos(phi); Q = P-n*N; Eq = c+RIGHT*((P-c)[0]-(P-c)[1]/np.tan(phi)); Ph = P+n*.6
        self.a(Create(Ellipse(width=2*a, height=2*b, color=X, stroke_width=4).move_to(c)), Create(line(c+DOWN*2.0, c+UP*2.1, MUTED, 2)),
               Create(line(c+LEFT*2.7, c+RIGHT*2.8, MUTED, 2)), FadeIn(MathTex('Z', font_size=30, color=MUTED).move_to(c+UP*2.35)),
               FadeIn(txt('Äquatorebene', 18, MUTED).move_to(c+point(-1.45, -.22))), t=1.4)
        self.c4at(.1, Create(line(Q, P, Y, 4)), FadeIn(Dot(P, color=FG, radius=.08)), FadeIn(Dot(Q, color=Y, radius=.06)), t=1)
        self.a(Create(line(P, Ph, GREEN, 5)), FadeIn(MathTex('h', font_size=30, color=GREEN).move_to((P+Ph)/2+point(.25, -.15))),
               Create(Arc(radius=.45, start_angle=0, angle=phi, arc_center=Eq, color=Z)), FadeIn(MathTex(r'\varphi', font_size=28, color=Z).move_to(Eq+.68*point(np.cos(phi/2), np.sin(phi/2)))), t=1)
        nlab = eq(r'N(\varphi)', 28, Y).move_to((Q+P)/2+point(-.766, .643)*.5)
        g = stack([eq(r'X=(N(\varphi)+h)\cos\varphi\cos\lambda', 36), eq(r'Y=(N(\varphi)+h)\cos\varphi\sin\lambda', 36), eq(r'Z=(N(\varphi)(1-e^2)+h)\sin\varphi', 36),
                   eq(r'N(\varphi)=\frac{a}{\sqrt{1-e^2\sin^2\varphi}}', 36, Y), eq(r'e^2=2f-f^2', 36), txt('nicht prüfungsrelevant', 26, Z), txt('Abplattung stark übertrieben', 22, MUTED)], RIGHT*3.3, .32, 6.2)
        self.c4reveal(g[:3], [.28, .36, .43])
        self.c4at(.52, FadeIn(g[3]), FadeIn(nlab))
        self.c4at(.6, Indicate(nlab, color=Y, scale_factor=1.3), t=1.2)
        self.c4reveal(g[4:], [.7, .82, .92])

    def v_ins_ecef_check(self):
        c = point(-3.7, -.4); a, b = 2.4, 1.75
        ell = Ellipse(width=2*a, height=2*b, color=X, stroke_width=4).move_to(c)
        self.a(Create(ell), Create(line(c+LEFT*2.7, c+RIGHT*2.8, MUTED, 2)), Create(line(c+DOWN*2.0, c+UP*2.1, MUTED, 2)), t=1.2)
        self.a(GrowArrow(ar(c, c+RIGHT*a, GREEN)), GrowArrow(ar(c, c+UP*b, Y)), FadeIn(MathTex('a', font_size=30, color=GREEN).move_to(c+point(1.2, -.25))),
               FadeIn(MathTex('b', font_size=30, color=Y).move_to(c+point(-.25, .85))), t=1)
        A, B = c+RIGHT*a, c+UP*b
        g = stack([eq(r'\varphi=\lambda=h=0:\quad N=a', 38), eq(r'X=a,\qquad Y=Z=0', 40, X), eq(r'\varphi=90^\circ:\quad X=Y=0', 38),
                   eq(r'Z=N(1-e^2)=a\sqrt{1-e^2}', 38), eq(r'1-e^2=1-2f+f^2=(1-f)^2', 38), eq(r'Z=a\,(1-f)=b', 44, GREEN)], RIGHT*3.3, .45, 6.0)
        self.c4reveal(g[:1], [.08])
        dot = Dot(A, color=Z, radius=.11)
        self.c4at(.17, FadeIn(dot), FadeIn(g[1]), FadeIn(eq('X=a', 28, X).move_to(A+point(.55, .35))))
        quarter = ParametricFunction(lambda t: c+point(a*np.cos(t), b*np.sin(t)), t_range=[0, PI/2], color=Z)
        self.c4at(.32, MoveAlongPath(dot, quarter), FadeIn(g[2]), t=2)
        self.c4reveal(g[3:5], [.48, .66])
        self.c4at(.82, FadeIn(g[5]), FadeIn(eq('Z=b', 28, GREEN).move_to(B+point(.75, .3))), Flash(B, color=GREEN), t=1.2)

    def v_ins_ecef_inverse(self):
        tag = VGroup(txt('nicht prüfungsrelevant', 24, Z)); tag.add(SurroundingRectangle(tag[0], color=Z, buff=.12)); tag.move_to(point(4.9, 2.65))
        self.c4at(.08, FadeIn(tag[0]), Create(tag[1]), t=1)
        rows = [eq(r'P=\sqrt{X^2+Y^2},\qquad\vartheta=\arctan\frac{Z\,a}{P\,b}', 38),
                eq(r"\varphi=\arctan\!\left(\frac{Z+e'^2\,b\sin^3\vartheta}{P-e^2\,a\cos^3\vartheta}\right)", 38, Y),
                eq(r'\lambda=\operatorname{atan2}(Y,X)', 38),
                eq(r'N(\varphi)=\frac{a}{\sqrt{1-e^2\sin^2\varphi}},\qquad h=\frac{P}{\cos\varphi}-N(\varphi)', 36, GREEN),
                eq(r"e^2=2f-f^2,\qquad e'^2=\frac{a^2-b^2}{b^2}", 32, MUTED),
                txt('Näherung für Höhen unter 1000 km  ·  h über dem Ellipsoid, nicht unbedingt über MSL', 24, Y)]
        g = stack(rows, point(0, -.3), .28, 12.4)
        self.c4reveal([g[0]], [.2]); self.c4reveal([g[1], g[4], g[2], g[3], g[5]], [.36, .46, .53, .62, .8])
        self.c4at(.9, Indicate(tag, color=Z, scale_factor=1.08), t=1)

    def v_ins_ecef_chains(self):
        y1, y2 = 1.55, -1.35; L = lambda s, x, y: eq(s, 26).move_to(point(x, y+(.3 if y > 0 else -.32)))
        note = txt('Beide Blockschaltbilder: nicht prüfungsrelevant', 24, Z).move_to(point(0, -3.1))
        self.c4at(.06, FadeIn(note), FadeIn(txt('ECEF', 24, X).move_to(point(-5.9, 2.65))))
        fB = eq(r'\boldsymbol f^B', 30).move_to(point(-6.35, y1)); C1 = box(r'\boldsymbol C^E_B', point(-5.05, y1), 1.1, .7, X, 30, True); S1 = node(point(-3.55, y1))
        I1 = box(r'\int', point(-2.25, y1), .75, .7, Y, 30, True); I2 = box(r'\int', point(-.75, y1), .75, .7, Y, 30, True)
        CR = box('Conversion\nRoutine', point(1.35, y1), 1.9, .8, GREEN, 22); o1 = eq(r'\varphi,\lambda,h', 30, GREEN).move_to(point(3.4, y1))
        GR = box('Gravity Routine', point(-2.0, 2.65), 2.2, .5, FG, 22)
        self.c4at(.15, FadeIn(fB), GrowArrow(ar(point(-6.05, y1), point(-5.6, y1))), FadeIn(C1))
        self.c4at(.2, GrowArrow(link(C1, S1)), FadeIn(S1), FadeIn(L(r'\boldsymbol f^E', -4.17, y1)))
        self.c4at(.25, FadeIn(GR), Create(elbow([point(-3.1, 2.65), point(-3.55, 2.65), point(-3.55, y1+.28)])), FadeIn(eq(r'\boldsymbol g^E', 26).move_to(point(-3.25, 2.25))))
        self.c4at(.31, GrowArrow(link(S1, I1)), FadeIn(I1), FadeIn(L(r'\boldsymbol a^E', -2.95, y1)), t=.7); self.a(GrowArrow(link(I1, I2)), FadeIn(I2), FadeIn(L(r'\boldsymbol v^E', -1.5, y1)), t=.7)
        self.a(GrowArrow(link(I2, CR)), FadeIn(CR), FadeIn(L(r'\boldsymbol R^E', -.08, y1)), Create(elbow([point(.25, y1), point(.25, 2.65), point(-.9, 2.65)])), t=.9)
        self.c4at(.45, GrowArrow(ar(point(2.3, y1), point(2.85, y1))), FadeIn(o1))
        CN = box(r'\boldsymbol C^N_E', point(1.35, .5), 1.0, .5, FG, 28, True)
        self.c4at(.53, GrowArrow(ar(point(1.35, y1-.4), point(1.35, .75))), FadeIn(CN), t=.8)
        self.a(GrowArrow(ar(point(1.85, .5), point(2.6, .5))), FadeIn(eq(r'\boldsymbol v^N\ \to\ \boldsymbol C^N_B', 28).move_to(point(3.75, .5))), t=.8)
        dot = Dot(point(-6.05, y1), color=Y, radius=.09); self.a(MoveAlongPath(dot, Line(point(-6.05, y1), point(2.85, y1))), t=2); self.remove(dot)
        self.c4at(.66, FadeIn(txt('Inertialraum I', 22, Z).move_to(point(-5.9, -.35))))
        fB2 = eq(r'\boldsymbol f^B', 30).move_to(point(-6.35, y2)); C2 = box(r'\boldsymbol C^I_B', point(-5.15, y2), 1.0, .7, X, 30, True); S2 = node(point(-3.85, y2))
        J1 = box(r'\int', point(-2.75, y2), .7, .7, Y, 30, True); J2 = box(r'\int', point(-1.55, y2), .7, .7, Y, 30, True)
        CE = box(r'\boldsymbol C^E_I', point(-.15, y2), 1.0, .7, FG, 30, True); CR2 = box('Conversion\nRoutine', point(1.85, y2), 1.9, .8, GREEN, 22)
        o2 = eq(r'\varphi,\lambda,h', 30, GREEN).move_to(point(3.85, y2)); GM = box('Gravity Model', point(-3.85, -.35), 1.9, .5, FG, 22)
        self.c4at(.7, FadeIn(fB2), GrowArrow(ar(point(-6.05, y2), point(-5.65, y2))), FadeIn(C2), GrowArrow(link(C2, S2)), FadeIn(S2), FadeIn(L(r'\boldsymbol f^I', -4.39, y2)),
                  FadeIn(GM), GrowArrow(ar(point(-3.85, -.6), point(-3.85, y2+.28))), FadeIn(eq(r'\boldsymbol g^I', 26).move_to(point(-3.55, -.85))), t=1)
        self.a(GrowArrow(link(S2, J1)), FadeIn(J1), FadeIn(L(r'\boldsymbol a^I', -3.33, y2)), GrowArrow(link(J1, J2)), FadeIn(J2), FadeIn(L(r'\dot{\boldsymbol R}^I', -2.15, y2)), t=.9)
        self.a(GrowArrow(link(J2, CE)), FadeIn(CE), FadeIn(L(r'\boldsymbol R^I', -.92, y2)), GrowArrow(link(CE, CR2)), FadeIn(CR2), FadeIn(L(r'\boldsymbol R^E', .62, y2)),
               GrowArrow(ar(point(2.8, y2), point(3.35, y2))), FadeIn(o2), t=.9)
        OM = box(r'\boldsymbol\Omega^I\times\boldsymbol R^I', point(-1.55, -2.45), 2.2, .6, Z, 30, True)
        self.c4at(.84, Create(DashedLine(point(-1.55, y2-.35), point(-1.55, -2.15), color=Z)), FadeIn(OM), FadeIn(txt('Erdrotation', 22, Z).move_to(point(.55, -2.45))))
        self.c4at(.93, Indicate(note, color=Z, scale_factor=1.06), t=1)

    def v_ins_ecef_inu(self):
        REF = box('Inertial references\nBeschleunigung / Gyros', point(-.8, 2.15), 3.4, .95, X, 24); CPU = box('Navigation processor', point(-.8, .3), 3.4, .8, Y, 26)
        MEM = box('Memory', point(-.8, -1.6), 3.0, .7, FG, 26); BAT = box('Battery', point(3.6, -1.6), 2.0, .7, FG, 24)
        ADC = box('Air data computer\nTAS', point(3.9, -.45), 2.6, .9, GREEN, 22)
        CDU = box('CDU\nAnzeige / Eingabe', point(-5.0, 1.25), 2.6, .95, Z, 22); MSU = box('MSU\nBetriebsart', point(-5.0, -.75), 2.6, .95, Z, 22)
        self.c4at(.12, FadeIn(REF))
        self.c4at(.2, FadeIn(CPU), GrowArrow(dar(point(-.8, 1.675), point(-.8, .7))))
        self.c4at(.3, FadeIn(MEM), GrowArrow(dar(point(-.8, -.1), point(-.8, -1.25))), FadeIn(BAT), GrowArrow(ar(point(2.6, -1.6), point(.7, -1.6))))
        self.c4at(.4, FadeIn(ADC), GrowArrow(link(ADC, CPU)))
        self.c4at(.5, FadeIn(CDU), GrowArrow(link(CDU, CPU, double=True)))
        self.c4at(.58, FadeIn(MSU), GrowArrow(link(MSU, CPU)))
        self.c4at(.68, GrowArrow(ar(point(.9, 2.15), point(2.2, 2.15), X)), FadeIn(txt('Attitude display', 24, X).next_to(point(2.2, 2.15), RIGHT, .12)))
        self.a(GrowArrow(ar(point(.9, .5), point(2.2, .5), Y)), FadeIn(txt('Autopilot references', 24, Y).next_to(point(2.2, .5), RIGHT, .12)))
        self.c4at(.86, FadeIn(txt('Fehler: Sensor-Bias · Ausrichtung · Erddrehung · Referenzmodell', 24, MUTED).move_to(point(0, -2.8))))

    def v_ins_ecef_quiz(self):
        q = txt('Wie unterscheiden sich ECEF und NED?', 36).move_to(UP*2.4); p = txt('Pause', 30, Y).move_to(UP*1.8)
        self.c4at(.03, FadeIn(q)); self.c4at(.1, FadeIn(p))
        colL = [txt('ECEF', 32, X), txt('erdzentriert und erdfest', 26), txt('Ursprung im Erdmittelpunkt', 26), txt('globaler Vektor X, Y, Z', 26)]
        colR = [txt('NED', 32, GREEN), txt('lokal am Flugzeug', 26), txt('Nord, Ost, Unten', 26), txt('Richtung ändert sich mit dem Ort', 26)]
        for i, (l, r_) in enumerate(zip(colL, colR)): l.move_to(point(-3.3, 1.1-.58*i)); r_.move_to(point(3.3, 1.1-.58*i))
        self.c4reveal(colL, [.2, .24, .29, .33], t=.7); self.c4reveal(colR, [.4, .44, .49, .53], t=.7)
        names = ['6 Messgrößen', 'Drehmatrix', 'Schwere', '2 × Integration', 'φ, λ, h']; cols = [X, Y, Z, GREEN, FG]
        B = [box(n, point(-5.2+2.6*i, -1.9), 2.1, .7, col, 24) for i, (n, col) in enumerate(zip(names, cols))]
        for i, b in enumerate(B):
            anims = [FadeIn(b)] + ([GrowArrow(link(B[i-1], b))] if i else [])
            self.c4at(.64+.04*i, *anims, t=.7)
        self.c4at(.9, FadeIn(txt('Kleine Fehler wachsen mit der Zeit', 28, Z).move_to(point(0, -2.95))))
