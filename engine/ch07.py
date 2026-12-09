"""Chapter 7: Radar. Visual methods v_<visual> for the scenes in videos/07_*/."""
from common import *

# ---------------------------------------------------------------- helpers (chapter 7 only)

def c7_box(label, p, w=2.4, h=.8, color=X, size=26, tcolor=None):
    b = RoundedRectangle(width=w, height=h, corner_radius=.14, color=color, stroke_width=3).move_to(p)
    return VGroup(b, fit(txt(label, size, tcolor or color), w - .3).move_to(p))

def c7_mix(*parts, buff=.15):
    """Row of text/equation parts: strings become txt, ('tex', s) tuples become eq."""
    ms = [eq(p[1], p[2] if len(p) > 2 else 34, p[3] if len(p) > 3 else FG) if isinstance(p, tuple) else p for p in parts]
    return VGroup(*ms).arrange(RIGHT, buff=buff)

def c7_radar(p, facing=RIGHT, color=X, s=1.):
    """Ground radar: pedestal standing on p, parabolic dish whose concave side faces `facing`."""
    f = normalize(np.array(facing, dtype=float)); a = np.arctan2(f[1], f[0]); c = p + UP * .62 * s
    base = Polygon(p + point(-.28, 0) * s, p + point(.28, 0) * s, p + point(0, .5) * s, color=MUTED, fill_color=MUTED, fill_opacity=.3, stroke_width=3)
    dish = Arc(radius=.42 * s, start_angle=a + PI - 1.0, angle=2.0, arc_center=c + f * .42 * s, color=color, stroke_width=5)
    feed = line(c, c + f * .32 * s, color, 2)
    return VGroup(base, dish, feed, Dot(c + f * .32 * s, radius=.04, color=color))

def c7_dish_center(p, s=1.): return p + UP * .62 * s

def c7_side_plane(p=ORIGIN, s=1., left=False, color=FG):
    """Side view, nose to the right (or left)."""
    k = -1 if left else 1
    def P(x, y): return p + point(k * x * s, y * s)
    body = Polygon(P(-1, .06), P(-.8, .17), P(.62, .17), P(1, 0), P(.62, -.14), P(-.8, -.1), color=color, fill_color=color, fill_opacity=.2, stroke_width=3)
    fin = Polygon(P(-.78, .15), P(-1.02, .56), P(-.86, .56), P(-.5, .16), color=Y, fill_color=Y, fill_opacity=.3, stroke_width=3)
    wing = Polygon(P(.05, -.02), P(.35, -.02), P(-.15, -.34), P(-.32, -.34), color=X, fill_color=X, fill_opacity=.3, stroke_width=3)
    return VGroup(body, fin, wing)

def c7_front_plane(p, s=1.):
    """Front view (flight direction into the screen)."""
    wing = path([p + point(-.95, .08) * s, p + point(0, -.02) * s, p + point(.95, .08) * s], X, 4)
    fin = Polygon(p + point(-.05, .1) * s, p + point(-.03, .5) * s, p + point(.03, .5) * s, p + point(.05, .1) * s, color=Y, fill_color=Y, fill_opacity=.3, stroke_width=3)
    fus = Circle(radius=.17 * s, color=FG, fill_color=GRID, fill_opacity=1, stroke_width=3).move_to(p)
    return VGroup(wing, fin, fus)

def c7_taxis(x0, x1, y, label='t', color=MUTED, size=30):
    ax = Arrow(point(x0, y), point(x1, y), buff=0, color=color, stroke_width=3, tip_length=.2, max_tip_length_to_length_ratio=.1)
    return VGroup(ax, eq(label, size, color).next_to(point(x1, y), RIGHT, buff=.1))

def c7_pulse(x, y, h=.9, w=.14, color=X, dashed=False, fill=.35):
    r = Rectangle(width=w, height=h, color=color, fill_color=color, fill_opacity=0 if dashed else fill, stroke_width=3).move_to(point(x, y + h / 2))
    return DashedVMobject(r, num_dashes=10) if dashed else r

def c7_span(a, b, label, color=FG, size=28, side=DOWN, buff=.1):
    d = DoubleArrow(a, b, buff=0, color=color, stroke_width=3, tip_length=.15, max_tip_length_to_length_ratio=.3)
    lab = label if isinstance(label, Mobject) else eq(label, size, color)
    lab.next_to(d, side, buff=buff)
    return VGroup(d, lab)

def c7_lobe(o, a, L, n=30, color=X, fill=.15, sw=3):
    """Polar antenna lobe r = L cos^n(theta) around direction a, apex at o."""
    pts = [o + L * np.cos(t) ** n * point(np.cos(a + t), np.sin(a + t)) for t in np.linspace(-PI / 2, PI / 2, 160)]
    return Polygon(*pts, color=color, fill_color=color, fill_opacity=fill, stroke_width=sw)

def c7_wedge(o, a, half, L, color=X, fill=.15, sw=3):
    pts = [o] + [o + L * point(np.cos(t), np.sin(t)) for t in np.linspace(a - half, a + half, 40)]
    return Polygon(*pts, color=color, fill_color=color, fill_opacity=fill, stroke_width=sw)

def c7_stack_at(items, pos, gap=.35, width=6): return stack(items, pos, gap, width)


class Ch07:
    # ------------------------------------------------------------ shared animation helpers
    def _c7_in(self, m, f, t=1.0, shift=UP * .1):
        self.cue(f); self.a(FadeIn(m, shift=shift), t=t)

    def _c7_wave(self, src, dst, color=X, t=1.3, half=.2, n=3, gap=.15, sw=4, op=1.):
        """Wavefront arcs (centred on src) travelling to dst; removed afterwards."""
        d = dst - src; L = np.linalg.norm(d); a = np.arctan2(d[1], d[0])
        g = VGroup(*[VMobject() for _ in range(n)])
        def upd(m, al):
            for i, arc in enumerate(m):
                r = al * L - i * gap
                if r <= .03: arc.become(VMobject()); continue
                arc.become(Arc(radius=r, start_angle=a - half, angle=2 * half, arc_center=src, color=color, stroke_width=sw, stroke_opacity=op * (1 - .28 * i)))
        self.add(g); self.a(UpdateFromAlphaFunc(g, upd, rate_func=linear), t=t); self.remove(g)

    def _c7_quiz(self, items, cues, width=12, gap=.38, pos=ORIGIN):
        g = stack(items, pos, gap, width)
        for m, f in zip(g, cues): self._c7_in(m, f)
        return g

    # ============================================================ 35 Primärradar
    def v_e35_echo(self):
        gy = -2.3; r = point(-5.4, gy); pl = point(-1.8, 1.5)
        self.a(Create(line(point(-6.6, gy), point(-.3, gy), MUTED)), FadeIn(c7_radar(r, pl - c7_dish_center(r, 1.5), s=1.5)), t=1.2)
        self.a(FadeIn(c7_side_plane(pl, 1.05, left=True)), t=.8)
        src = c7_dish_center(r, 1.5) + .4 * normalize(pl - c7_dish_center(r, 1.5)); dst = pl + point(-.1, -.2)
        g = stack([txt('Primärradar', 42, X), txt('Ziel sendet selbst nichts', 30), txt('Reflexion → passives Verfahren', 30),
                   txt('keine codierte Antwort', 30), txt('autonom: kein Transponder nötig', 30, GREEN)], RIGHT * 3.3, .4)
        self._c7_in(g[0], .06)
        self.cue(.12); self._c7_wave(src, dst, X, 1.6, .16); self.add(DashedLine(src, dst, color=GRID, stroke_width=2))
        self._c7_in(g[1], .23)
        self.cue(.30); self._c7_wave(dst, src, Y, 1.6, .55, sw=3, op=.75)
        self._c7_in(g[2], .43)
        self.cue(.50); self._c7_wave(src, dst, X, 1.4, .16); self._c7_wave(dst, src, Y, 1.4, .55, sw=3, op=.75)
        self._c7_in(g[3], .59)
        self._c7_in(g[4], .77)
        self.cue(.86); self.a(Indicate(g[4], color=GREEN, scale_factor=1.05), t=1.2)

    def v_e35_waves(self):
        r = point(-5.8, -1.3); src = c7_dish_center(r); self.a(FadeIn(c7_radar(r, RIGHT)), t=.9)
        g = stack([txt('Elektromagnetische Wellen …', 32, MUTED), txt('1  breiten sich geradlinig aus', 30), txt('2  lassen sich als kurze Impulse senden', 30),
                   txt('3  lassen sich mit Antennen bündeln', 30), txt('Hindernis: Teil wird zurückgestreut', 30, Y)], RIGHT * 3.3, .42)
        self._c7_in(g[0], .04)
        self.cue(.14); ray = arrow(src + RIGHT * .35, point(-.6, src[1]), X); self.a(GrowArrow(ray), t=1.2); self._c7_in(g[1], .15)
        # short pulse on a small time axis
        self.cue(.32); ax = c7_taxis(-6.4, -.8, 1.3); p1 = c7_pulse(-5.4, 1.3, .9, .16, X)
        self.a(FadeIn(ax), FadeIn(p1), FadeIn(txt('Sendezeitpunkt', 22, X).next_to(p1, UP, buff=.08)), t=1.0); self._c7_in(g[2], .36)
        self.cue(.45); p2 = c7_pulse(-2.4, 1.3, .5, .16, Y); self.a(FadeIn(p2), FadeIn(txt('Echo', 22, Y).next_to(p2, UP, buff=.08)), t=.8)
        self.cue(.56); lobe = c7_lobe(src + RIGHT * .3, 0, 5.2, 40); self.a(FadeOut(ray), Create(lobe), t=1.6); self._c7_in(g[3], .58)
        self.cue(.77); pl = c7_side_plane(point(-1.6, src[1]), .6, left=True); self.a(FadeIn(pl), t=.7)
        self._c7_wave(src + RIGHT * .35, point(-2.2, src[1]), X, 1.2, .08)
        self.a(FadeIn(g[4], shift=UP * .1), t=.6)
        self._c7_wave(point(-2.1, src[1]), src + RIGHT * .35, Y, 1.4, .7, sw=2, op=.6)
        self.cue(.88); self._c7_wave(src + RIGHT * .35, point(-2.2, src[1]), X, 1.0, .08); self._c7_wave(point(-2.1, src[1]), src + RIGHT * .35, Y, 1.2, .7, sw=2, op=.6)

    def v_e35_range(self):
        r = point(-5.95, .75); src = c7_dish_center(r, .8); pl = point(-1.3, 1.37)
        self.add(c7_radar(r, RIGHT, s=.8), c7_side_plane(pl, .55, left=True))
        ax = c7_taxis(-6.4, -.5, -2.0)
        self.cue(.02); sp = c7_pulse(-5.6, -2.0, 1.0, .16, X); self.a(FadeIn(ax), FadeIn(sp), FadeIn(txt('Sendeimpuls', 22, X).next_to(sp, UP, buff=.08)), t=1.0)
        self._c7_wave(src, pl + LEFT * .45, X, 1.1, .12); self._c7_wave(pl + LEFT * .45, src, Y, 1.1, .45, sw=3, op=.7)
        ep = c7_pulse(-2.4, -2.0, .55, .16, Y); self.a(FadeIn(ep), FadeIn(txt('Echo', 22, Y).next_to(ep, UP, buff=.08)), t=.8)
        self.cue(.13); dt = c7_span(point(-5.6, -2.35), point(-2.4, -2.35), r'\Delta t', GREEN, 32); self.a(GrowFromCenter(dt), t=.9)
        g = stack([c7_mix(('t', r'c\,\Delta t', 38), txt('= Hinweg + Rückweg', 30)), eq(r'D=\frac{c\,\Delta t}{2}', 58, GREEN),
                   txt('Δt: gesamte Laufzeit', 30), txt('D: einfache Entfernung', 30),
                   eq(r'1\,\mu\mathrm{s}\ \hat{=}\ 300\,\mathrm{m}\ \text{Weg}\ \Rightarrow\ D\approx150\,\mathrm{m}', 34, Y)], RIGHT * 3.3, .45)
        self.cue(.23); hin = arrow(point(-5.3, 1.8), point(-1.95, 1.8), X); back = arrow(point(-1.95, 1.0), point(-5.3, 1.0), Y)
        self.a(GrowArrow(hin), FadeIn(txt('Hinweg', 22, X).next_to(hin, UP, buff=.06)), t=.9)
        self.a(GrowArrow(back), FadeIn(txt('Rückweg', 22, Y).next_to(back, DOWN, buff=.06)), t=.9)
        self.a(FadeIn(g[0], shift=UP * .1))
        self.cue(.48); d = c7_span(point(-5.95, .3), point(-1.3, .3), 'D', GREEN, 32); self.a(GrowFromCenter(d), t=.9)
        self._c7_in(g[1], .53)
        self._c7_in(g[2], .72); self._c7_in(g[3], .80); self._c7_in(g[4], .90)

    def v_e35_chain(self):
        fe = c7_box('Front-End', point(-5.0, 1.1), 2.6, 1.0, X, 30); rk = c7_box('Radarkopf', point(-1.6, 1.1), 2.4, 1.0, X, 30)
        rr = point(.3, .55); src = c7_dish_center(rr, .9) + RIGHT * .3; pl = point(5.4, 1.1)
        self.add(c7_radar(rr, RIGHT, s=.9), c7_side_plane(pl, .6, left=True))
        self._c7_in(fe, .15)
        self.cue(.32); self.a(GrowFromCenter(DoubleArrow(point(-3.68, 1.1), point(-2.82, 1.1), buff=0, color=MUTED, stroke_width=3, tip_length=.15)), FadeIn(rk), t=1.0)
        self.cue(.41); self._c7_wave(src, pl + LEFT * .55, X, 1.6, .14); out = arrow(point(1.3, 1.4), point(4.5, 1.4), X)
        self.a(GrowArrow(out), FadeIn(txt('abgestrahlte Pulse', 24, X).next_to(out, UP, buff=.1)), t=.6)
        self._c7_wave(pl + LEFT * .55, src, Y, 1.6, .45, sw=3, op=.75); back = arrow(point(4.5, .8), point(1.3, .8), Y)
        self.a(GrowArrow(back), FadeIn(txt('Echopulse', 24, Y).next_to(back, DOWN, buff=.1)), t=.6)
        self.cue(.52); ev = VGroup(RoundedRectangle(width=4.6, height=1.15, corner_radius=.14, color=GREEN, stroke_width=3), eq(r'\Delta t\ \longrightarrow\ D=\frac{c\,\Delta t}{2}', 38, GREEN)).move_to(point(-5.0 + 1.0, -1.7))
        ev[1].move_to(ev[0])
        self.a(GrowArrow(arrow(point(-5.0, .6), point(-5.0, -1.12), MUTED)), t=.5); self.a(FadeIn(ev), t=1.0)
        self.cue(.66); note = fit(txt('Senden und Empfangen über dieselbe Antenne', 28), 6.2).move_to(point(3.3, -1.0))
        self.a(FadeIn(note), Indicate(rk, color=Y), t=1.2)
        self.cue(.75); self._c7_wave(src, pl + LEFT * .55, X, 1.2, .14); self._c7_wave(pl + LEFT * .55, src, Y, 1.2, .45, sw=3, op=.75)
        self._c7_in(txt('→ Annahme der Radargleichung', 26, MUTED).move_to(point(3.3, -1.75)), .87)

    def v_e35_elevation(self):
        C = point(-3.4, -1.6); A, B = 2.6, .85
        def disk(rho, az): return C + point(rho * np.sin(az), rho * np.cos(az) * B / A)
        ell = Ellipse(width=2 * A, height=2 * B, color=MUTED, stroke_width=3, fill_color=GRID, fill_opacity=.35).move_to(C)
        labs = VGroup(txt('N', 26, X).move_to(C + UP * (B + .25)), txt('S', 26).move_to(C + DOWN * (B + .25)), txt('O', 26).move_to(C + RIGHT * (A + .25)), txt('W', 26).move_to(C + LEFT * (A + .25)))
        self.a(Create(ell), FadeIn(labs), FadeIn(Dot(C, color=X)), t=1.4)
        az = 50 * DEGREES; G = disk(2.0, az); T = G + UP * 2.35
        g = stack([txt('Entfernung D', 30, GREEN), txt('Azimut: Kreisfläche N · O · S · W', 28, Y), txt('Höhenwinkel: Horizont = 0°', 28, Z),
                   txt('+ oberhalb  ·  − unterhalb', 28), txt('englisch: Elevation (El)', 28, MUTED), txt('D + Az + El → Position im Raum', 28, GREEN)], RIGHT * 3.3, .38)
        self.cue(.08); los = line(C, T, GREEN, 4); tgt = c7_side_plane(T + point(.2, .1), .35)
        self.a(Create(los), FadeIn(tgt), FadeIn(eq('D', 32, GREEN).move_to((C + T) / 2 + point(-.3, .2))), t=1.2); self.a(FadeIn(g[0], shift=UP * .1), t=.8)
        self.cue(.30); self.a(Rotate(los, -.5, about_point=C), t=1.0); self.a(Rotate(los, .5, about_point=C), t=1.0)
        self.cue(.42); north = line(C, disk(A, 0), X, 3); ground = line(C, G, Y, 4)
        azarc = path([disk(1.0, t) for t in np.linspace(0, az, 30)], Y, 4)
        self.a(Create(north), Create(ground), t=1.0); self.a(Create(azarc), FadeIn(txt('Az', 24, Y).move_to(disk(1.32, az / 2) + UP * .08)), t=.9); self.a(FadeIn(g[1], shift=UP * .1), t=.8)
        self.cue(.59); vert = DashedLine(G, T, color=MUTED, stroke_width=3); uG = normalize(G - C); uT = normalize(T - C)
        elarc = path([C + 1.15 * normalize((1 - s) * uG + s * uT) for s in np.linspace(0, 1, 30)], Z, 4)
        self.a(Create(vert), t=.8); self.a(Create(elarc), FadeIn(txt('El', 24, Z).move_to(C + 1.45 * normalize(uG + uT) + RIGHT * .1)), t=.9); self.a(FadeIn(g[2], shift=UP * .1), t=.8)
        self.cue(.70); o = point(-6.4, 1.5); hor = line(o, o + RIGHT * 2.3, MUTED, 3)
        up = arrow(o, o + 2.0 * point(np.cos(.42), np.sin(.42)), Z); dn = DashedLine(o, o + 1.9 * point(np.cos(-.32), np.sin(-.32)), color=Z, stroke_width=3)
        self.a(Create(hor), FadeIn(txt('Horizont', 20, MUTED).next_to(hor, RIGHT, buff=.1)), t=.6)
        self.a(GrowArrow(up), Create(dn), FadeIn(txt('+', 32, Z).move_to(o + point(2.0, 1.1))), FadeIn(txt('−', 32, Z).move_to(o + point(2.05, -.75))), t=1.0)
        self.a(FadeIn(g[3], shift=UP * .1), t=.8)
        self._c7_in(g[4], .78); self._c7_in(g[5], .86)
        self.a(Indicate(tgt, color=GREEN), t=1.0)

    def v_e35_track(self):
        P = point(-3.3, -.35); R = 2.6
        ppi = VGroup(*[Circle(radius=r, color=GRID if r < R else MUTED, stroke_width=2 if r < R else 3).move_to(P) for r in [.65, 1.3, 1.95, R]],
                     line(P + LEFT * R, P + RIGHT * R, GRID, 2), line(P + DOWN * R, P + UP * R, GRID, 2))
        pts = [P + point(-.15 + .25 * k, 1.95 - .3 * k) for k in range(6)]
        angs = [np.arctan2(*(q - P)[1::-1]) for q in pts]
        sweep = line(P, P + R * point(np.cos(PI / 2), np.sin(PI / 2)), GREEN, 4); cur = PI / 2
        self.a(Create(ppi), Create(sweep), t=1.4)
        g = stack([txt('Jeder Umlauf: neues Echo', 28), txt('Positionen → Flugspur (Track)', 28, Y), txt('Punkte → Bewegung mit Richtung', 28),
                   txt('+ Daten anderer Quellen (SSR)', 28, MUTED), txt('Laufzeit → Entfernung', 28, GREEN), txt('Echoenergie → Erkennung', 28, GREEN)], RIGHT * 3.4, .38)
        self.cue(.06); dots = []
        for k, (q, th) in enumerate(zip(pts, angs)):
            turn = -(TAU + (cur - th)); self.a(Rotate(sweep, turn, about_point=P), t=1.5, ); cur = th
            d = Dot(q, radius=.09, color=Y); anims = [FadeIn(d, scale=1.6)] + [o.animate.set_opacity(.35) for o in dots[-3:]]
            self.a(*anims, t=.35); dots.append(d)
            if k == 1: self.a(FadeIn(g[0], shift=UP * .1), t=.5)
        self.cue(.38); tr = path(pts, Y, 3); self.a(Create(tr), *[o.animate.set_opacity(1) for o in dots], t=1.2)
        self.a(GrowArrow(arrow(pts[-1], pts[-1] + .8 * normalize(pts[-1] - pts[-2]), Y)), FadeIn(g[1], shift=UP * .1), t=.8)
        self._c7_in(g[2], .45)
        self.cue(.55); tag = VGroup(txt('Kennung', 22, GREEN), txt('Höhe', 22, GREEN)).arrange(DOWN, buff=.05, aligned_edge=LEFT).move_to(pts[0] + point(1.15, -.05))
        self.a(FadeIn(tag), Create(line(tag.get_left() + LEFT * .05, pts[0] + RIGHT * .12, GREEN, 2)), FadeIn(g[3], shift=UP * .1), Rotate(sweep, -TAU, about_point=P), t=1.6)
        self._c7_in(g[4], .79); self._c7_in(g[5], .88)

    def v_e35_quiz(self):
        self._c7_quiz([eq(r'\Delta t=100\,\mu\mathrm{s}', 46), txt('Pause: Wie weit ist das Ziel entfernt?', 32, Y),
                       eq(r'c\,\Delta t=3\cdot10^{8}\,\tfrac{\mathrm{m}}{\mathrm{s}}\cdot100\cdot10^{-6}\,\mathrm{s}=30\,\mathrm{km}', 40),
                       eq(r'D=\frac{c\,\Delta t}{2}=15\,\mathrm{km}', 46, GREEN), txt('Ortung ohne Transponder möglich?', 32, Y),
                       txt('Ja: Reflexion genügt, Primärradar ist autonom.', 30, GREEN)], [.05, .16, .33, .65, .77, .87], gap=.42)

    # ============================================================ 36 Radarimpulse
    def v_e36_prf(self):
        y = .7; xs = [-6.0, -4.1, -2.2]; rr = point(-5.9, -2.3); src = c7_dish_center(rr, .9) + RIGHT * .3
        self.a(FadeIn(c7_taxis(-6.4, -.4, y)), FadeIn(c7_radar(rr, RIGHT, s=.9)), Create(line(point(-6.6, -2.3), point(-.4, -2.3), MUTED)), t=1.0)
        g = stack([c7_mix(('t', r'f_{\mathrm{PR}}', 40, X), txt('Pulsfolgefrequenz (PRF)', 28)), c7_mix(('t', r'T_{\mathrm{PR}}', 40, Y), txt('Wiederholintervall (PRI)', 28)),
                   eq(r'T_{\mathrm{PR}}=\frac{1}{f_{\mathrm{PR}}}', 50, GREEN), txt('Low-PRF: 0,1 … 10 kHz', 30),
                   eq(r'10\,\mathrm{kHz}\ \Rightarrow\ T_{\mathrm{PR}}=100\,\mu\mathrm{s}', 36), eq(r'0{,}1\,\mathrm{kHz}\ \Rightarrow\ T_{\mathrm{PR}}=10\,\mathrm{ms}', 36)], RIGHT * 3.3, .38)
        self.cue(.03)
        for i, x in enumerate(xs):
            p = c7_pulse(x, y, 1.0, .16, X); self.a(FadeIn(p), *( [FadeIn(txt('Sendepuls', 22, X).next_to(p, UP, buff=.08))] if i == 0 else []), t=.5)
            self._c7_wave(src, point(-.6, src[1]), X, 1.0, .12)
            e = c7_pulse(x + .8, y, .5, .16, Y); self.a(FadeIn(e), *( [FadeIn(txt('Echo', 22, Y).next_to(e, UP, buff=.08))] if i == 0 else []), t=.4)
        self._c7_in(g[0], .13)
        self.cue(.34); sp = c7_span(point(xs[0], 2.4), point(xs[1], 2.4), r'T_{\mathrm{PR}}', Y, 34, UP); self.a(GrowFromCenter(sp), t=.9)
        self.a(FadeIn(g[1], shift=UP * .1), t=.8)
        self._c7_in(g[2], .53); self._c7_in(g[3], .60); self._c7_in(g[4], .72); self._c7_in(g[5], .84)
        self.cue(.92); win = VGroup(*[Rectangle(width=1.62, height=1.0, stroke_width=0, fill_color=GREEN, fill_opacity=.13).move_to(point(x + .93, y + .5)) for x in xs])
        self.a(FadeIn(win), FadeIn(txt('Empfangsfenster', 22, GREEN).move_to(point(-3.2, y - .35))), t=1.0)

    def v_e36_unambiguous(self):
        y = .9; x0, x1 = -5.6, -2.0; self.a(FadeIn(c7_taxis(-6.4, -.4, y)), FadeIn(c7_pulse(x0, y, 1.0, .16, X)), FadeIn(c7_pulse(x1, y, 1.0, .16, X)), t=1.0)
        self.add(txt('Puls 1', 22, X).next_to(point(x0, y + 1.0), UP, buff=.08), txt('Puls 2', 22, X).next_to(point(x1, y + 1.0), UP, buff=.08))
        dy = -1.9; rr = point(-6.0, dy); self.a(FadeIn(c7_radar(rr, RIGHT, s=.8)), FadeIn(c7_taxis(-5.6, -.4, dy, r'R', size=30)), t=.8)
        k = ValueTracker(.3)
        echo = always_redraw(lambda: c7_pulse(x0 + .1 + k.get_value() * (x1 - x0 - .3), y, .55, .16, Y))
        tgt = always_redraw(lambda: Dot(point(-5.6 + k.get_value() * 4.6, dy + .25), radius=.1, color=Y))
        g = stack([txt('Echo vor dem nächsten Puls', 28), eq(r'\Delta t_{\max}=T_{\mathrm{PR}}', 40),
                   eq(r'R_{\mathrm{eindeutig}}=\frac{c\,T_{\mathrm{PR}}}{2}=\frac{c}{2f_{\mathrm{PR}}}', 42, GREEN), txt('hohe PRF → kleine Reichweite', 28, Z),
                   eq(r'10\,\mathrm{kHz}:\ 100\,\mu\mathrm{s}\ \Rightarrow\ 15\,\mathrm{km}', 36), eq(r'0{,}1\,\mathrm{kHz}:\ 10\,\mathrm{ms}\ \Rightarrow\ 1500\,\mathrm{km}', 36)], RIGHT * 3.3, .38)
        self.cue(.06); self.a(FadeIn(echo), FadeIn(tgt), t=.8)
        self.cue(.12); win = Rectangle(width=x1 - x0 - .1, height=1.25, stroke_width=0, fill_color=GREEN, fill_opacity=.13).move_to(point((x0 + x1) / 2 + .05, y + .62))
        self.a(FadeIn(win), FadeIn(g[0], shift=UP * .1), t=1.0); self.a(k.animate.set_value(1.0), t=3.0)
        self.cue(.21); sp = c7_span(point(x0, y - .3), point(x1, y - .3), r'\Delta t_{\max}=T_{\mathrm{PR}}', GREEN, 30); self.a(GrowFromCenter(sp), FadeIn(g[1], shift=UP * .1), t=1.0)
        self.cue(.33); rsp = c7_span(point(-5.6, dy - .35), point(-1.0, dy - .35), r'R_{\mathrm{eindeutig}}', GREEN, 30); self.a(GrowFromCenter(rsp), t=1.0)
        self._c7_in(g[2], .43)
        self.cue(.65); self.a(FadeIn(g[3], shift=UP * .1), t=.8)
        self._c7_in(g[4], .78); self._c7_in(g[5], .90)

    def v_e36_second_trip(self):
        y = .5; xs = [-5.9, -3.6, -1.3]; ex = -2.7
        self.a(FadeIn(c7_taxis(-6.4, -.3, y)), *[FadeIn(c7_pulse(x, y, 1.0, .16, X)) for x in xs], t=1.0)
        self.add(*[txt(f'Puls {i + 1}', 22, X).next_to(point(x, y), DOWN, buff=.12) for i, x in enumerate(xs)])
        dy = -1.9; rr = point(-6.2, dy); self.a(FadeIn(c7_radar(rr, RIGHT, s=.8)), FadeIn(c7_taxis(-5.9, -.3, dy, r'R', size=30)), t=.8)
        g = stack([txt('Echo kommt nach dem nächsten Puls', 28), txt('Überreichweitenecho', 34, Y), txt('Zuordnung zum letzten Puls', 28),
                   eq(r'R_{\mathrm{angezeigt}}=R-R_{\mathrm{eindeutig}}', 38, Z), txt('ohne Entfernungsentflechtung: falsch', 26, MUTED), txt('PRF und Reichweite abstimmen', 28, GREEN)], RIGHT * 3.4, .38)
        self.cue(.11); e = c7_pulse(ex, y, .55, .16, Y); true = ArcBetweenPoints(point(xs[0], y + 1.1), point(ex, y + .65), angle=-1.0, color=GREEN, stroke_width=3)
        self.a(Create(true), t=1.2); self.a(FadeIn(e), FadeIn(txt('Echo', 22, Y).next_to(point(ex, y), DOWN, buff=.12)), FadeIn(txt('wahre Laufzeit', 22, GREEN).move_to(point(-4.3, y + 1.75))), FadeIn(g[0], shift=UP * .1), t=.9)
        tx = -5.9 + 3.2 / 2.3 * 2.2; ax_ = -5.9 + .9 / 2.3 * 2.2
        real = c7_side_plane(point(tx, dy + .4), .35, left=True); self.a(FadeIn(real), t=.6)
        self._c7_in(g[1], .22)
        self.cue(.35); app = ArcBetweenPoints(point(xs[1], y + 1.1), point(ex, y + .65), angle=-1.2, color=Z, stroke_width=3)
        self.a(Create(app), FadeIn(txt('scheinbare Laufzeit', 22, Z).move_to(point(-1.9, y + 1.55))), FadeIn(g[2], shift=UP * .1), t=1.2)
        self.cue(.48); ghost = c7_side_plane(point(ax_, dy + .4), .35, left=True, color=Z).set_stroke(opacity=.6).set_fill(opacity=.08)
        self.a(FadeIn(ghost), FadeIn(txt('angezeigt', 22, Z).next_to(point(ax_, dy + .4), UP, buff=.25)), FadeIn(txt('wahr', 22, GREEN).next_to(point(tx, dy + .4), UP, buff=.25)), t=1.0)
        self.cue(.58); sp = c7_span(point(ax_, dy - .35), point(tx, dy - .35), r'R_{\mathrm{eindeutig}}', GREEN, 28); self.a(GrowFromCenter(sp), FadeIn(g[3], shift=UP * .1), t=1.0)
        self._c7_in(g[4], .77); self._c7_in(g[5], .87)

    def v_e36_radial(self):
        ty = 1.2; by = -1.8; u = ValueTracker(.4); w = 1.6; tx1 = -3.0; k = w / 2
        self.a(FadeIn(c7_taxis(-6.4, -.4, ty, r'R', size=28)), FadeIn(c7_taxis(-6.4, -.4, by)), t=.8)
        self.add(txt('Raum', 22, MUTED).move_to(point(-6.0, ty + 1.25)), txt('Echos', 22, MUTED).move_to(point(-6.0, by + 1.2)))
        g = stack([eq(r'l_i=c\,\tau_i', 44), eq(r'1\,\mu\mathrm{s}\ \Rightarrow\ l_i\approx300\,\mathrm{m}', 36), eq(r'\Delta t=\frac{2\,\Delta R}{c}', 42),
                   txt('Echos überlappen, solange Δt < τ', 26, Z), eq(r'2\,\Delta R\ \ge\ c\,\tau_i', 42), eq(r'R_{\min,\mathrm{radial}}=\frac{l_i}{2}=\frac{c\,\tau_i}{2}', 44, GREEN)], RIGHT * 3.4, .36)
        self.cue(.08); pulse = Rectangle(width=w, height=.5, color=X, fill_color=X, fill_opacity=.35, stroke_width=3).move_to(point(-5.5, ty + .25))
        self.a(FadeIn(pulse), t=.6); self.a(pulse.animate.shift(RIGHT * .9), t=1.2)
        self.add(c7_span(point(-4.6 - w / 2, ty - .3), point(-4.6 + w / 2, ty - .3), r'l_i=c\,\tau_i', X, 28)); self.a(FadeIn(g[0], shift=UP * .1), t=.8)
        self._c7_in(g[1], .26)
        self.cue(.32)
        t1 = line(point(tx1, ty), point(tx1, ty + 1.0), FG, 5)
        t2 = always_redraw(lambda: line(point(tx1 + u.get_value() * k, ty), point(tx1 + u.get_value() * k, ty + 1.0), GREEN, 5))
        dr = always_redraw(lambda: c7_span(point(tx1, ty + 1.2), point(tx1 + u.get_value() * k, ty + 1.2), r'\Delta R', GREEN, 26, UP, .05))
        self.a(FadeIn(t1), FadeIn(t2), FadeIn(dr), FadeIn(txt('Ziel 1', 20).next_to(t1, LEFT, buff=.1)), t=1.0)
        self.cue(.43); x0 = -5.4
        e1 = Rectangle(width=w, height=.7, color=Y, fill_color=Y, fill_opacity=.3, stroke_width=3).move_to(point(x0 + w / 2, by + .35))
        e2 = always_redraw(lambda: Rectangle(width=w, height=.55, color=GREEN, fill_color=GREEN, fill_opacity=.3, stroke_width=3).move_to(point(x0 + w / 2 + u.get_value() * w, by + .275)))
        ov = always_redraw(lambda: Rectangle(width=max(.001, w - u.get_value() * w), height=.55, stroke_width=0, fill_color=Z, fill_opacity=.55 if u.get_value() < 1 else 0).move_to(point(x0 + u.get_value() * w + max(.001, w - u.get_value() * w) / 2, by + .275)))
        self.a(FadeIn(e1), FadeIn(e2), FadeIn(ov), t=1.0)
        self.add(txt('Ziel 1', 20, Y).next_to(e1, DOWN, buff=.1))
        state = always_redraw(lambda: txt('überlappen' if u.get_value() < .99 else 'getrennt', 28, Z if u.get_value() < .99 else GREEN).move_to(point(-2.0, by - .65)))
        self.add(state); self.a(FadeIn(g[2], shift=UP * .1), t=.8)
        self.cue(.53); dts = always_redraw(lambda: c7_span(point(x0, by + 1.0), point(x0 + u.get_value() * w, by + 1.0), r'\Delta t', GREEN, 24, UP, .04))
        self.a(FadeIn(dts), t=.8)
        self.cue(.62); self.a(FadeIn(g[3], shift=UP * .1), t=.8); self.a(u.animate.set_value(1.0), t=3.5)
        self.cue(.73); self.a(FadeIn(g[4], shift=UP * .1), t=.8); self.a(u.animate.set_value(1.35), t=2.0)
        self._c7_in(g[5], .86)
        self.a(Indicate(g[5], color=GREEN, scale_factor=1.05), t=1.2)

    def v_e36_res_example(self):
        w = 1.5; x0 = -5.7
        g = stack([eq(r'\tau=1\,\mu\mathrm{s}', 42), eq(r'l=c\,\tau\approx300\,\mathrm{m}', 40), eq(r'\frac{c\,\tau}{2}\approx150\,\mathrm{m}', 44, Y),
                   txt('100 m < 150 m → ein Echo', 30, Z), txt('200 m > 150 m → zwei Echos', 30, GREEN), txt('gilt radial, nicht seitlich', 26, MUTED)], RIGHT * 3.4, .4)
        self._c7_in(g[0], .02)
        self._c7_in(g[1], .11); self._c7_in(g[2], .20)
        def row(yy, dr, col, lab, verdict):
            off = dr / 150 * w
            ax = c7_taxis(-6.4, -.4, yy)
            r1 = Rectangle(width=w, height=.8, color=Y, fill_color=Y, fill_opacity=.25, stroke_width=2).move_to(point(x0 + w / 2, yy + .4))
            r2 = Rectangle(width=w, height=.8, color=Y, fill_color=Y, fill_opacity=.25, stroke_width=2).move_to(point(x0 + w / 2 + off, yy + .4))
            head = txt(lab, 26).move_to(point(-3.5, yy + 1.35))
            if off < w: outl = path([point(x0, yy), point(x0, yy + .8), point(x0 + w + off, yy + .8), point(x0 + w + off, yy)], col, 5)
            else: outl = VGroup(*[path([point(a, yy), point(a, yy + .8), point(a + w, yy + .8), point(a + w, yy)], col, 5) for a in (x0, x0 + off)])
            return ax, r1, r2, head, outl, txt(verdict, 26, col).move_to(point(-2.0 if off < w else -1.3, yy + .4) + RIGHT * (0 if off < w else .4))
        a1 = row(.75, 100, Z, 'ΔR ≈ 100 m', 'ein verlängertes Echo')
        self.cue(.29); self.a(FadeIn(a1[0]), FadeIn(a1[3]), t=.8); self.a(FadeIn(a1[1]), t=.6); self.a(FadeIn(a1[2], shift=RIGHT * .3), t=.8); self.a(FadeIn(g[3], shift=UP * .1), t=.8)
        self.cue(.46); self.a(Create(a1[4]), t=1.2); self.a(FadeIn(a1[5].next_to(a1[4], RIGHT, buff=.3)), t=.8)
        a2 = row(-2.0, 200, GREEN, 'ΔR ≈ 200 m', 'zwei Echos')
        self.cue(.54); self.a(FadeIn(a2[0]), FadeIn(a2[3]), t=.8); self.a(FadeIn(a2[1]), t=.6); self.a(FadeIn(a2[2], shift=RIGHT * .3), t=.8)
        self.a(Create(a2[4]), FadeIn(g[4], shift=UP * .1), t=1.2); self.a(FadeIn(a2[5].next_to(a2[4], RIGHT, buff=.3)), t=.8)
        self._c7_in(g[5], .73)

    def v_e36_lateral(self):
        O = point(-6.2, -.4); half = 9 * DEGREES; L = 5.8; R1, R2 = 2.8, 5.5; sep = .6
        self.a(FadeIn(c7_radar(O + DOWN * .62 * .8, RIGHT, s=.8)), t=.6)
        wedge = c7_wedge(O, 0, half, L, X, .12)
        g = stack([txt('Θ: Halbwertsbreite', 30), txt('(mindestens halbe Leistung)', 24, MUTED), eq(r'R_{\min,\mathrm{lateral}}=2\pi R\,\frac{\Theta}{360^\circ}', 44, GREEN),
                   txt('enger → gleichzeitig im Strahl', 26, Z), txt('R ↑ oder Θ ↑ → Abstand ↑', 28), eq(r'2R\ \Rightarrow\ 2\,R_{\min,\mathrm{lateral}}', 38, Y)], RIGHT * 3.4, .38)
        self.cue(.11); self.a(Create(wedge), t=1.5)
        self.cue(.17); th = Arc(radius=1.0, start_angle=-half, angle=2 * half, arc_center=O, color=Y, stroke_width=4)
        self.a(Create(th), FadeIn(eq(r'\Theta', 30, Y).move_to(O + point(1.3, .0))), FadeIn(g[0], shift=UP * .1), t=1.0); self.a(FadeIn(g[1], shift=UP * .1), t=.6)
        self.cue(.34)
        for R, lab in [(R1, r'R'), (R2, r'2R')]:
            arc = Arc(radius=R, start_angle=-half, angle=2 * half, arc_center=O, color=GREEN, stroke_width=6)
            self.a(Create(arc), FadeIn(eq(lab, 28, MUTED).move_to(O + point(R, -R * np.tan(half) - .8))), t=1.0)
        self._c7_in(g[2], .42)
        self.cue(.56); self.a(Indicate(g[2], color=GREEN, scale_factor=1.04), t=1.0)
        self.cue(.64)
        near = VGroup(*[Dot(O + point(R1, s * sep), radius=.09, color=FG) for s in (-1, 1)]); far = VGroup(*[Dot(O + point(R2, s * sep), radius=.09, color=FG) for s in (-1, 1)])
        self.a(FadeIn(near), FadeIn(far), t=.8)
        self.a(near.animate.set_color(GREEN), FadeIn(txt('getrennt', 22, GREEN).move_to(O + point(R1, 1.05))), t=.8)
        self.a(far.animate.set_color(Z), FadeIn(txt('ein Echo', 22, Z).move_to(O + point(R2 - .2, 1.35))), FadeIn(g[3], shift=UP * .1), t=.8)
        self._c7_in(g[4], .78); self._c7_in(g[5], .92)

    def v_e36_hits(self):
        P = point(-3.4, -.4); Rr = 2.6; half = 8 * DEGREES; th = 35 * DEGREES; rt = 2.0; T = P + rt * point(np.cos(th), np.sin(th))
        self.a(Create(Circle(radius=Rr, color=GRID, stroke_width=2).move_to(P)), FadeIn(Dot(P, color=X)), t=.8)
        tg = plane().scale(.17).rotate(-60 * DEGREES).move_to(T); self.add(tg)
        a0 = 150 * DEGREES; wedge = c7_wedge(P, a0, half, Rr, X, .25)
        self.a(FadeIn(wedge), t=.5); self.a(Rotate(wedge, -TAU, about_point=P), t=3.0)
        g = stack([eq(r'T_{\mathrm{Umlauf}}=\frac{60\,\mathrm{s}}{n}', 38), eq(r'\text{Anteil im Strahl}=\frac{\Theta}{360^\circ}', 38), eq(r't_\Theta=\frac{60\,\mathrm{s}}{360^\circ\,n}\,\Theta=\frac{\Theta}{6n}\,\mathrm{s}', 38, GREEN),
                   eq(r'z_i=f_{\mathrm{PR}}\,\frac{\Theta}{6n}', 50, Y), txt('mehr Treffer → bessere Erkennung', 26), txt('schneller drehen → weniger Treffer', 26, MUTED)], RIGHT * 3.4, .3)
        self.add(txt('n Umdrehungen pro Minute', 22, MUTED).move_to(P + UP * (Rr + .3)))
        self._c7_in(g[0], .19)
        cur = [a0]
        def sweep_to(a, t, extra=()):
            self.a(Rotate(wedge, a - cur[0], about_point=P), *extra, t=t); cur[0] = a
        self.cue(.25); sweep_to(th + half, 2.0)
        ticks = VGroup(*[Dot(T + point(-.45 + .18 * i, -.45), radius=.05, color=Y) for i in range(6)])
        sweep_to(th - half, 2.6, [LaggedStart(*[FadeIn(d, scale=2) for d in ticks], lag_ratio=.5, run_time=2.6)])
        self.a(FadeIn(txt('Treffer', 20, Y).next_to(ticks, DOWN, buff=.08)), FadeIn(g[1], shift=UP * .1), t=.8)
        sweep_to(th - half - 1.2, 1.2)
        self._c7_in(g[2], .45)
        self.cue(.61); self.a(FadeOut(ticks), t=.4); sweep_to(th + half - TAU, 3.0)
        sweep_to(th - half - TAU, 2.6, [LaggedStart(*[FadeIn(d, scale=2) for d in ticks], lag_ratio=.5, run_time=2.6)])
        self._c7_in(g[3], .70)
        self._c7_in(g[4], .80); self._c7_in(g[5], .89)
        sweep_to(cur[0] - 2.0, 2.0)

    def v_e36_compression(self):
        by = -1.6
        chirp = ParametricFunction(lambda t: point(-6.2 + 3.8 * t, by + .45 * np.sin(TAU * (3 * t + 7 * t * t))), t_range=[0, 1, .002], color=X, stroke_width=3)
        self.a(Create(chirp), t=1.8)
        l1 = txt('langer Impuls → viel Energie', 24, X).move_to(point(-4.2, by + .85)); self.a(FadeIn(l1), t=.7)
        self.cue(.12); l2 = c7_mix(txt('aber', 24, Z), ('t', r'R_{\min}=\frac{c\,\tau}{2}', 30, Z), txt('groß', 24, Z)).move_to(point(-4.3, by - .95)); self.a(FadeIn(l2), t=.8)
        self.cue(.26); self.a(Indicate(chirp, color=GREEN, scale_factor=1.03), t=1.2)
        def axes(x0, lab):
            o = point(x0, .3)
            return VGroup(Arrow(o, o + RIGHT * 2.9, buff=0, color=MUTED, stroke_width=3, tip_length=.16), Arrow(o, o + UP * 2.0, buff=0, color=MUTED, stroke_width=3, tip_length=.16),
                          eq('t', 24, MUTED).next_to(o + RIGHT * 2.9, RIGHT, buff=.06), eq(lab, 24, MUTED).next_to(o + UP * 2.0, LEFT, buff=.06))
        xs = [-6.2, -1.6, 3.0]; names = [('Lineare FM (Chirp)', X), ('Nichtlineare FM', Y), ('Phasenmodulation', GREEN)]
        curves = [line(point(xs[0] + .3, .6), point(xs[0] + 2.5, 2.0), X, 5),
                  ParametricFunction(lambda t: point(xs[1] + .3 + 2.2 * t, .6 + 1.4 * (.5 + 4 * (t - .5) ** 3)), t_range=[0, 1, .01], color=Y, stroke_width=5),
                  path([point(xs[2] + .3, .8), point(xs[2] + .8, .8), point(xs[2] + .8, 1.9), point(xs[2] + 1.3, 1.9), point(xs[2] + 1.3, .8), point(xs[2] + 1.8, .8), point(xs[2] + 1.8, 1.9), point(xs[2] + 2.5, 1.9)], GREEN, 5)]
        for i, f in enumerate([.39, .52, .64]):
            self.cue(f); ax = axes(xs[i], ['f', 'f', r'\varphi'][i])
            self.a(FadeIn(ax), FadeIn(txt(names[i][0], 24, names[i][1]).move_to(point(xs[i] + 1.45, .0))), t=.7); self.a(Create(curves[i]), t=1.4)
            if i == 2: self.a(FadeIn(eq('+1', 24, GREEN).move_to(point(xs[2] + .55, 2.15))), FadeIn(eq('-1', 24, GREEN).move_to(point(xs[2] + 1.05, .55))), t=.6)
        self.cue(.79); box = c7_box('Empfangsfilter', point(-.4, by), 2.6, .9, FG, 26)
        self.a(GrowArrow(arrow(point(-2.25, by), point(-1.75, by), MUTED)), FadeIn(box), t=.8)
        spike = ParametricFunction(lambda t: point(2.6 + 1.2 * t, by + .9 * np.sinc(8 * (t - .5)) * np.cos(30 * (t - .5))), t_range=[0, 1, .002], color=GREEN, stroke_width=4)
        self.a(GrowArrow(arrow(point(.95, by), point(2.35, by), MUTED)), t=.5); self.a(Create(spike), FadeIn(txt('kurzes Echo', 24, GREEN).move_to(point(3.2, by + 1.2))), t=1.2)
        self.cue(.90); self.a(FadeIn(fit(txt('Energie des langen Impulses + gute Auflösung', 26, GREEN), 6.6).move_to(point(2.6, -2.85))), t=1.0)

    def v_e36_quiz(self):
        qs = [txt('1  PRF = 10 kHz: eindeutige Reichweite?', 28), txt('2  τ = 1 µs: radiale Auflösung?', 28), txt('3  doppelte Drehzahl: Trefferzahl?', 28)]
        ans = [eq(r'R_{\mathrm{eindeutig}}=\frac{c}{2f_{\mathrm{PR}}}=15\,\mathrm{km}', 36, GREEN), eq(r'R_{\min}=\frac{c\,\tau}{2}\approx150\,\mathrm{m}', 36, GREEN), eq(r'n\to2n:\ z_i\to\tfrac12\,z_i', 38, GREEN)]
        ys = [1.6, .1, -1.4]
        for q, yy, f in zip(qs, ys, [.05, .23, .37]): self._c7_in(fit(q, 6.4).move_to(point(-3.2, yy)), f)
        self._c7_in(txt('Pause: erst selbst rechnen', 30, Y).move_to(point(0, -2.7)), .51)
        for a, yy, f in zip(ans, ys, [.58, .72, .85]): self._c7_in(fit(a, 5.6).move_to(point(3.6, yy)), f)

    # ============================================================ 37 Radargleichung
    def _c7_rings(self, c, rmax, color, t, n=4, sw=3, start=0., span=TAU, cycles=1.):
        """Continuously emitted, fading circular wavefronts around c (removed afterwards)."""
        g = VGroup(*[VMobject() for _ in range(n)])
        def upd(m, al):
            for i, ring in enumerate(m):
                f = (al * cycles + i / n) % 1
                if al * cycles + i / n < 1 and al * cycles < i / n: ring.become(VMobject()); continue
                ring.become(Arc(radius=max(.02, f * rmax), start_angle=start, angle=span, arc_center=c, color=color, stroke_width=sw, stroke_opacity=max(0, 1 - f)))
        self.add(g); self.a(UpdateFromAlphaFunc(g, upd, rate_func=linear), t=t); self.remove(g)

    def v_e37_isotropic(self):
        S = point(-3.6, -.4); r1, r2 = 1.3, 2.6
        self.a(FadeIn(Dot(S, radius=.1, color=X)), FadeIn(eq(r'P_{\mathrm{TX}}', 30, X).next_to(S, DOWN, buff=.15)), t=.8)
        g = stack([txt('isotrop: gleichmäßig in alle Richtungen', 28), eq(r'A_{\mathrm{Kugel}}=4\pi R^2', 42), eq(r'S_{\mathrm{iso}}(R)=\frac{P_{\mathrm{TX}}}{4\pi R^2}', 50, GREEN),
                   eq(r'2R:\ A\times4\ \Rightarrow\ S\div4', 40, Y), txt('Abstandsquadratgesetz', 28, MUTED)], RIGHT * 3.4, .42)
        self.cue(.27); self.a(FadeIn(g[0], shift=UP * .1), t=.7); self._c7_rings(S, 2.9, X, 4.0, n=4, cycles=2)
        self.cue(.39); c1 = Circle(radius=r1, color=X, stroke_width=3).move_to(S); self.a(Create(c1), FadeIn(eq('R', 28, X).move_to(S + point(.35, r1 - .25))), t=1.2)
        self.cue(.51); self.a(FadeIn(g[1], shift=UP * .1), Indicate(c1, color=Y), t=1.0)
        self._c7_in(g[2], .58)
        self.cue(.78); c2 = DashedVMobject(Circle(radius=r2, color=X, stroke_width=3).move_to(S), num_dashes=60)
        self.a(Create(c2), FadeIn(eq('2R', 28, X).move_to(S + point(.5, r2 - .25))), t=1.2)
        a0, da = 20 * DEGREES, 22 * DEGREES
        cone = VGroup(DashedLine(S, S + r2 * point(np.cos(a0), np.sin(a0)), color=MUTED, stroke_width=2), DashedLine(S, S + r2 * point(np.cos(a0 + da), np.sin(a0 + da)), color=MUTED, stroke_width=2))
        p1 = Arc(radius=r1, start_angle=a0, angle=da, arc_center=S, color=Y, stroke_width=9); p2 = Arc(radius=r2, start_angle=a0, angle=da, arc_center=S, color=Y, stroke_width=9)
        self.a(Create(cone), Create(p1), t=.8); self.a(TransformFromCopy(p1, p2), FadeIn(g[3], shift=UP * .1), t=1.0)
        self._c7_in(g[4], .94)

    def v_e37_gain(self):
        O = point(-5.7, -.4); iso = DashedVMobject(Circle(radius=1.1, color=MUTED, stroke_width=3).move_to(O), num_dashes=40)
        self.a(FadeIn(c7_radar(O + DOWN * .62 * .7, RIGHT, s=.7)), Create(iso), t=1.0)
        tgt = c7_side_plane(point(-.9, -.4), .45, left=True); self.add(tgt)
        g = stack([txt('gerichtete Antenne bündelt', 28), c7_mix(txt('Antennengewinn', 28), ('t', r'G_S', 40, Y)), txt('Faktor gegenüber isotrop (gleiche Sendeleistung)', 26),
                   eq(r'S_{\mathrm{SRE}}(R)=\frac{G_S\,P_{\mathrm{TX}}}{4\pi R^2}', 48, GREEN), txt('weiterhin ∝ 1/R²', 30, Y), txt('Strahl wird mit R breiter', 26, MUTED)], RIGHT * 3.4, .4)
        self._c7_in(g[0], .02)
        self.cue(.10); lobe = c7_lobe(O, 0, 4.5, 14, X, .15); self.a(TransformFromCopy(iso, lobe), t=2.0)
        self._c7_in(g[1], .18); self.a(FadeIn(eq('G_S', 32, Y).move_to(O + point(2.2, 1.0))), t=.6)
        self._c7_in(g[2], .26)
        self.cue(.36); self._c7_wave(O + RIGHT * .2, point(-1.5, -.4), X, 1.5, .25, sw=4); self._c7_wave(O + RIGHT * .2, point(-1.5, -.4), X, 1.5, .25, sw=4)
        self._c7_in(g[3], .54)
        self.cue(.71); self.a(FadeIn(g[4], shift=UP * .1), t=.8)
        self.cue(.80)
        edges = VGroup(*[DashedLine(O, O + 4.3 * point(np.cos(a), np.sin(a)), color=Y, stroke_width=2) for a in (-.15, .15)]); self.a(Create(edges), t=.6)
        for R in (1.8, 3.6):
            h = R * np.tan(.15)
            self.a(Create(DoubleArrow(O + point(R, -h), O + point(R, h), buff=0, color=Y, stroke_width=3, tip_length=.12)), t=.6)
        self.a(FadeIn(g[5], shift=UP * .1), t=.8)

    def v_e37_rcs(self):
        C = point(-3.4, -.3); pl = c7_side_plane(C, 1.25, left=True)
        self.a(FadeIn(pl), t=.8)
        g = stack([txt('Radar-Rückstreuquerschnitt σ', 30, Y), txt('Fläche σ fängt auf und strahlt gleichmäßig ab', 25), eq(r'P_{\mathrm{Target}}=\sigma\,S_{\mathrm{SRE}}(R)', 46, GREEN),
                   txt('äquivalente Rückstrahlfläche', 28, Y), txt('≠ geometrische Silhouette', 28, Z), txt('Form und Ausrichtung zählen', 26, MUTED)], RIGHT * 3.4, .4)
        ins = VGroup(*[arrow(point(-6.6, C[1] + dy), point(-4.9, C[1] + dy), X) for dy in (-.6, 0, .6)])
        self.cue(.03); self.a(LaggedStart(*[GrowArrow(a) for a in ins], lag_ratio=.2), FadeIn(eq(r'S_{\mathrm{SRE}}', 30, X).move_to(point(-5.75, C[1] + 1.05))), t=1.2)
        self._c7_in(g[0], .15)
        self.cue(.23); sq = Square(side_length=1.0, color=Y, fill_color=Y, fill_opacity=.18, stroke_width=3).move_to(C + point(.2, 1.6))
        sq = DashedVMobject(sq, num_dashes=24); lab = eq(r'\sigma', 34, Y).next_to(sq, RIGHT, buff=.15)
        self.a(Create(sq), FadeIn(lab), t=1.0); self.a(FadeIn(g[1], shift=UP * .1), t=.7)
        self.cue(.34); self._c7_rings(sq.get_center(), 2.6, Y, 4.0, n=4, cycles=2, sw=3)
        self._c7_in(g[2], .48)
        self.cue(.66); self.a(FadeIn(g[3], shift=UP * .1), t=.7)
        self.cue(.72); sil = pl[0].copy().set_stroke(Z, 5).set_fill(opacity=0); self.a(ShowPassingFlash(sil, time_width=.6), FadeIn(g[4], shift=UP * .1), t=1.4)
        self.cue(.84)
        plate = Rectangle(width=.15, height=1.2, color=GREEN, fill_color=GREEN, fill_opacity=.3, stroke_width=3).move_to(point(-5.2, -2.45))
        plate2 = plate.copy().rotate(50 * DEGREES).move_to(point(-1.8, -2.45))
        self.a(FadeIn(plate), FadeIn(plate2), FadeIn(txt('stark', 22, GREEN).next_to(plate, RIGHT, buff=.2)), FadeIn(txt('schwach', 22, MUTED).next_to(plate2, RIGHT, buff=.2)), FadeIn(g[5], shift=UP * .1), t=1.0)

    def v_e37_rcs_table(self):
        def xv(v): return -3.4 + (np.log10(v) + 1) / 3 * 8.6
        sph = Circle(radius=.45, color=X, fill_color=X, fill_opacity=.25, stroke_width=3).move_to(point(-5.7, 1.75))
        plate = Polygon(point(-.2, 1.3), point(.6, 1.45), point(.6, 2.25), point(-.2, 2.1), color=GREEN, fill_color=GREEN, fill_opacity=.25, stroke_width=3)
        self.cue(.07); self.a(FadeIn(sph), FadeIn(eq(r'\text{Metallkugel: }\ \sigma=\pi a^2', 36).next_to(sph, RIGHT, buff=.3)), t=1.0)
        self.cue(.19); self.a(FadeIn(plate), t=.7)
        pe = VGroup(eq(r'\sigma_{\max}=\frac{4\pi A^2}{\lambda^2}', 36, GREEN), eq(r'\sigma_{\min}\approx0', 34, Z)).arrange(RIGHT, buff=.6).next_to(plate, RIGHT, buff=.35)
        self.cue(.33); self.a(FadeIn(pe[0]), t=.8); self.a(FadeIn(pe[1]), t=.8)
        self.add(txt('Ebene Platte (Fläche A)', 22, MUTED).next_to(plate, DOWN, buff=.12).shift(RIGHT * .2))
        ay = -2.3; ax = line(point(xv(.1), ay), point(xv(100) + .2, ay), MUTED, 3)
        ticks = VGroup(*[VGroup(line(point(xv(v), ay), point(xv(v), ay - .12), MUTED, 2), txt(s, 20, MUTED).move_to(point(xv(v), ay - .32))) for v, s in [(.1, '0,1'), (1, '1'), (10, '10'), (100, '100 m²')]])
        self.cue(.49); self.a(Create(ax), FadeIn(ticks), FadeIn(txt('σ (log)', 22, MUTED).move_to(point(xv(.1) - .55, ay))), t=1.0)
        rows = [('Sportflugzeug', 5, 10, X, '5–10'), ('Businessjet', 10, 20, Y, '10–20'), ('Großraumflugzeug', 20, 100, GREEN, '20–100'), ('Kampfflugzeug', .3, 5, Z, '0,3–5')]
        for i, (n, a, b, col, s) in enumerate(rows):
            yy = .55 - i * .66; self.cue(.55 + i * .065)
            bar = Rectangle(width=xv(b) - xv(a), height=.42, color=col, fill_color=col, fill_opacity=.35, stroke_width=3).move_to(point((xv(a) + xv(b)) / 2, yy))
            self.a(FadeIn(txt(n, 24, col).move_to(point(-5.1, yy))), GrowFromEdge(bar, LEFT), FadeIn(txt(s + ' m²', 20, col).next_to(bar, RIGHT, buff=.12)), t=.8)
        self.cue(.83); self.a(FadeIn(txt('historische Vergleichswerte', 26, Y).move_to(point(2.6, -3.15))), t=.8)
        self.cue(.89); self.a(FadeIn(txt('stark abhängig von Frequenz, Ausrichtung, Geometrie', 22, MUTED).move_to(point(-3.3, -3.15))), t=.8)

    def v_e37_return(self):
        rr = point(-6.0, -.2); src = c7_dish_center(rr, .8) + RIGHT * .25; T = point(-1.3, src[1])
        self.a(FadeIn(c7_radar(rr, RIGHT, s=.8)), FadeIn(c7_side_plane(T + RIGHT * .15, .5, left=True)), t=.8)
        self.add(c7_span(point(-6.0, -.8), point(-1.3, -.8), 'R', MUTED, 28))
        out = arrow(src + UP * .65, T + point(-.5, .65), X); self.add(out, eq(r'\frac{1}{4\pi R^2}', 30, X).next_to(out, UP, buff=.08))
        g = stack([eq(r'S_{\mathrm{r\ddot{u}ck}}=\frac{P_{\mathrm{Target}}}{4\pi R^2}', 40), eq(r'P_{\mathrm{Target}}=\sigma\,\frac{G_S\,P_{\mathrm{TX}}}{4\pi R^2}', 40), txt('L(f): zusätzlicher Verlustfaktor', 26),
                   eq(r'S_{\mathrm{r\ddot{u}ck}}(R)=\frac{\sigma\,G_S\,P_{\mathrm{TX}}}{(4\pi R^2)^2}\,\frac{1}{L(f)}', 42, GREEN), c7_mix(txt('Hin- und Rückweg: je', 28, Y), ('t', r'R^{-2}', 34, Y))], RIGHT * 3.4, .42)
        self.cue(.04); self._c7_wave(src, T + LEFT * .5, X, 1.4, .15)
        self._c7_rings(T + LEFT * .2, 4.8, Y, 3.0, n=4, cycles=1.5, sw=3)
        self.cue(.18); self._c7_rings(T + LEFT * .2, 4.8, Y, 2.5, n=4, cycles=1.3, sw=3)
        back = arrow(T + point(-.5, 1.85), src + UP * 1.85, Y); self.a(GrowArrow(back), FadeIn(eq(r'\frac{1}{4\pi R^2}', 30, Y).next_to(back, UP, buff=.08)), t=.8)
        self._c7_in(g[0], .32)
        self._c7_in(g[1], .42)
        self.cue(.47); prod = eq(r'\frac{1}{4\pi R^2}\cdot\frac{1}{4\pi R^2}=\frac{1}{(4\pi R^2)^2}', 40).move_to(point(-3.5, -2.2))
        self.a(FadeIn(prod), t=1.0)
        self._c7_in(g[2], .58); self._c7_in(g[3], .70)
        self.cue(.90); self.a(FadeIn(g[4], shift=UP * .1), Indicate(prod, color=Y, scale_factor=1.04), t=1.2)

    def v_e37_equation(self):
        D = point(-5.4, 1.0); dish = Arc(radius=1.0, start_angle=PI - .9, angle=1.8, arc_center=D + RIGHT * 1.0, color=X, stroke_width=6)
        ap = line(D + point(.38, -.78), D + point(.38, .78), GREEN, 6)
        ins = VGroup(*[arrow(point(-1.6, D[1] + dy), D + point(.55, dy), Y) for dy in (-.55, 0, .55)])
        self.a(Create(dish), t=.8); self.a(LaggedStart(*[GrowArrow(a) for a in ins], lag_ratio=.2), FadeIn(eq(r'S_{\mathrm{r\ddot{u}ck}}', 28, Y).move_to(point(-2.5, D[1] + .95))), t=1.0)
        self.cue(.07); self.a(Create(ap), FadeIn(eq(r'A_{\mathrm{eff}}', 30, GREEN).next_to(ap, DOWN, buff=.12)), t=.9)
        g = stack([eq(r'P_{\mathrm{RX}}=S_{\mathrm{r\ddot{u}ck}}\,A_{\mathrm{eff}}', 40), eq(r'A_{\mathrm{eff}}=\frac{G_E\,\lambda^2}{4\pi}', 40), eq(r'G_E=G_S=G', 40, Y),
                   c7_mix(txt('Zähler:', 26), ('t', r'P_{\mathrm{TX}}\,G^2\,\lambda^2\,\sigma', 36))], RIGHT * 3.4 + UP * 1.25, .35)
        self._c7_in(g[0], .12); self._c7_in(g[1], .29); self._c7_in(g[2], .37); self._c7_in(g[3], .53)
        self.cue(.61); fs = [(X, 'Hinweg'), (Y, 'Rückweg'), (GREEN, 'Apertur')]; row = VGroup()
        for i, (col, lab) in enumerate(fs):
            row.add(eq(r'4\pi', 40, col))
            if i < 2: row.add(eq(r'\cdot', 40))
        row.add(eq(r'=(4\pi)^3', 40)); row.arrange(RIGHT, buff=.42).move_to(point(-2.6, -.75))
        labs = VGroup(*[txt(lab, 20, col).next_to(row[2 * i], DOWN, buff=.12) for i, (col, lab) in enumerate(fs)])
        self.a(FadeIn(txt('Nenner:', 26).next_to(row, LEFT, buff=.25)), t=.5)
        for i in range(3): self.a(FadeIn(row[2 * i]), FadeIn(labs[i]), *( [FadeIn(row[2 * i + 1])] ), t=.7)
        self.a(FadeIn(eq(r'R^2\cdot R^2=R^4', 36).move_to(point(3.4, -.75))), t=.8)
        self.cue(.82); fin = eq(r'P_{\mathrm{RX}}=\frac{P_{\mathrm{TX}}\,G^2\,\lambda^2\,\sigma}{(4\pi)^3\,R^4\,L(f)}', 54, GREEN).move_to(point(0, -2.45))
        box = SurroundingRectangle(fin, color=GREEN, buff=.18, corner_radius=.12)
        self.a(Write(fin), t=1.8); self.a(Create(box), t=.8)

    def v_e37_r4(self):
        ax = Axes(x_range=[1, 4, 1], y_range=[0, 1, .25], x_length=5.4, y_length=4.2, tips=False, axis_config={'color': MUTED, 'stroke_width': 3}).move_to(point(-3.4, -.25))
        self.a(Create(ax), FadeIn(eq(r'R/R_0', 28, MUTED).next_to(ax.x_axis, RIGHT, buff=.1)), FadeIn(eq(r'P_{\mathrm{RX}}/P_0', 28, MUTED).next_to(ax.y_axis, UP, buff=.1)), t=1.0)
        self.add(*[eq(str(v), 24, MUTED).next_to(ax.c2p(v, 0), DOWN, buff=.12) for v in (1, 2, 3, 4)], *[eq(s, 22, MUTED).next_to(ax.c2p(1, v), LEFT, buff=.12) for v, s in [(1, '1'), (.5, r'\tfrac12'), (.25, r'\tfrac14')]])
        c4 = ax.plot(lambda x: x ** -4, x_range=[1, 4], color=Y, stroke_width=5); c2 = DashedVMobject(ax.plot(lambda x: x ** -2, x_range=[1, 4], color=MUTED, stroke_width=4), num_dashes=40)
        g = stack([eq(r'P_{\mathrm{RX}}\propto R^{-4}', 46, Y), eq(r'2R\ \Rightarrow\ \tfrac{1}{16}', 42), eq(r'10R\ \Rightarrow\ \tfrac{1}{10\,000}', 42), txt('2× Reichweite → 16× Sendeleistung', 28, GREEN),
                   c7_mix(txt('Vergleich:', 26, MUTED), ('t', r'R^{-2}', 32, MUTED), txt('bei einem Weg (Transponder)', 26, MUTED)), txt('Erkennung: Echo muss sich vom Rauschen abheben', 25)], RIGHT * 3.5, .4)
        self.cue(.04); self.a(Create(c4), t=2.0); self.a(FadeIn(g[0], shift=UP * .1), FadeIn(eq(r'R^{-4}', 30, Y).move_to(ax.c2p(1.45, .62))), t=.8)
        self.cue(.16); d = Dot(ax.c2p(2, 1 / 16), color=Y); gl = DashedLine(ax.c2p(2, 0), ax.c2p(2, .3), color=MUTED, stroke_width=2)
        self.a(Create(gl), FadeIn(d, scale=1.5), FadeIn(eq(r'\tfrac{1}{16}', 30, Y).move_to(ax.c2p(2.45, .2))), FadeIn(g[1], shift=UP * .1), t=1.0)
        self._c7_in(g[2], .27); self._c7_in(g[3], .33)
        self.cue(.45); self.a(Create(c2), t=1.6); d2 = Dot(ax.c2p(2, .25), color=MUTED)
        self.a(FadeIn(d2, scale=1.5), FadeIn(eq(r'\tfrac14', 30, MUTED).next_to(d2, LEFT, buff=.15)), FadeIn(eq(r'R^{-2}', 30, MUTED).move_to(ax.c2p(3.0, .32))), FadeIn(g[4], shift=UP * .1), t=1.0)
        self.cue(.76); self.a(Indicate(c4, color=Y), t=1.2)
        self.cue(.85); noise = ax.plot(lambda x: .04 + .015 * np.sin(23 * x) + .01 * np.sin(57 * x), x_range=[1, 4, .01], color=Z, stroke_width=2)
        self.a(Create(noise), FadeIn(txt('Rauschen', 22, Z).move_to(ax.c2p(3.5, .14))), FadeIn(g[5], shift=UP * .1), t=1.2)

    def v_e37_ecr90(self):
        # schematic radome in side view, nose to the right
        top = CubicBezier(point(-6.6, 1.6), point(-3.4, 1.6), point(-1.8, .6), point(-.6, -.2))
        bot = CubicBezier(point(-.6, -.2), point(-1.8, -.9), point(-3.4, -1.9), point(-6.6, -1.9))
        nose = VGroup(top.set_color(FG).set_stroke(width=3), bot.set_color(FG).set_stroke(width=3), DashedLine(point(-6.6, 1.6), point(-6.6, -1.9), color=MUTED, stroke_width=2))
        ant = Ellipse(width=.45, height=2.6, color=GREEN, fill_color=GREEN, fill_opacity=.25, stroke_width=4).move_to(point(-5.0, -.15))
        self.a(Create(nose), t=1.5); self.a(FadeIn(ant), FadeIn(txt('Antenne', 22, GREEN).move_to(point(-5.0, -1.65))), t=.8)
        g = stack([txt('ECR 90 · Eurofighter 2000', 32, X), txt('Multimode-Dopplerradar, 3. Generation', 26), txt('I/J-Band · Basis: Blue Vixen', 26),
                   eq(r'\lambda\approx3\,\mathrm{cm},\quad f\approx8\ldots12\,\mathrm{GHz}', 36), eq(r'\frac{c}{\lambda}=\frac{3\cdot10^8\,\mathrm{m/s}}{0{,}03\,\mathrm{m}}=10\,\mathrm{GHz}', 36, GREEN),
                   txt('Pulskompression: Reichweite + Auflösung', 26, Y), txt('große Apertur / λ → Winkelgenauigkeit', 26, Y), txt('schematisch, nicht maßstäblich', 22, MUTED)], RIGHT * 3.45, .3)
        self._c7_in(g[0], .02); self._c7_in(g[1], .13); self._c7_in(g[2], .22)
        self.cue(.30); wave = ParametricFunction(lambda t: point(-4.6 + 3.4 * t, -.15 + .18 * np.sin(TAU * 3.4 * t / .3)), t_range=[0, 1, .002], color=X, stroke_width=3)
        self.a(Create(wave), t=1.6); self.a(FadeIn(g[3], shift=UP * .1), FadeIn(c7_span(point(-3.7, .25), point(-3.4, .25), r'\lambda', X, 26, UP, .04)), t=.8)
        self._c7_in(g[4], .45)
        self._c7_in(g[5], .60)
        self.cue(.70); self._c7_wave(point(-4.75, -.15), point(-.2, -.15), X, 1.4, .3); self._c7_wave(point(-.6, -.15), point(-4.75, -.15), Y, 1.4, .3, sw=3, op=.7)
        self.cue(.77); dspan = c7_span(point(-5.55, -.15 - 1.3), point(-5.55, -.15 + 1.3), 'D', GREEN, 28, LEFT, .08)
        self.a(GrowFromCenter(dspan), FadeIn(g[6], shift=UP * .1), t=1.0)
        self._c7_in(g[7], .94)

    def v_e37_quiz(self):
        self._c7_quiz([txt('Entfernung R → 2R, alles andere gleich', 34), txt('Pause: Anteil der Empfangsleistung? Faktor für die Sendeleistung?', 30, Y),
                       eq(r'\left(\tfrac12\right)^{4}=\tfrac{1}{16}', 46, GREEN), eq(r'P_{\mathrm{RX}}\propto P_{\mathrm{TX}}\ \Rightarrow\ P_{\mathrm{TX}}\times16', 42, GREEN),
                       txt('Bonus: doppeltes σ?', 32, Y), eq(r'P_{\mathrm{RX}}\propto\sigma\ \Rightarrow\ \times2', 42, GREEN)], [.01, .24, .46, .59, .80, .89], gap=.45)

    # ============================================================ 38 Sekundärradar Mode A/C
    def v_e38_psr_vs_ssr(self):
        gy = -2.3; rr = point(-6.0, gy); src = c7_dish_center(rr, 1.1) + point(.25, .2); pl = point(-2.0, 1.7)
        cloud = Union(*[Circle(radius=r, color=MUTED).move_to(point(x, y)) for x, y, r in [(-4.0, .25, .42), (-3.5, .45, .5), (-3.0, .2, .4)]], color=MUTED, fill_color=MUTED, fill_opacity=.2, stroke_width=3)
        drops = VGroup(*[line(point(x, -.25), point(x - .08, -.55), X, 2) for x in (-4.0, -3.6, -3.2, -2.8)])
        hill = Polygon(point(-2.6, gy), point(-1.6, gy + 1.2), point(-.6, gy), color=MUTED, fill_color=MUTED, fill_opacity=.25, stroke_width=3)
        self.a(Create(line(point(-6.6, gy), point(-.3, gy), MUTED)), FadeIn(c7_radar(rr, RIGHT + UP * .8, s=1.1)), FadeIn(cloud), FadeIn(drops), FadeIn(hill), FadeIn(c7_side_plane(pl, .8, left=True)), t=1.2)
        self.a(FadeIn(txt('Primärradar: Echo von allem', 24, MUTED).move_to(point(-3.5, 2.75))), t=.6)
        self._c7_wave(src, pl + point(-.3, -.3), X, 1.5, .9, n=3)
        echoes = VGroup(*[Circle(radius=.35, color=Y, stroke_width=3).move_to(p) for p in (pl + LEFT * .2, point(-3.5, .3), point(-1.6, gy + .7))])
        self.a(LaggedStart(*[Create(e) for e in echoes], lag_ratio=.2), t=1.0); self.a(FadeOut(echoes, scale=1.6), t=.8)
        g = stack([txt('Transponder: aktive Antwort', 30, GREEN), c7_mix(txt('Rückweg nur', 28), ('t', r'\propto R^{-2}', 36)), txt('kein Clutter von Festzielen und Regen', 26),
                   txt('codiert: Kennung + barometrische Höhe', 26), txt('ohne Transponder: kein Ziel', 28, Z)], RIGHT * 3.4, .42)
        self.cue(.13); xp = Rectangle(width=.42, height=.26, color=GREEN, fill_color=GREEN, fill_opacity=.5, stroke_width=3).move_to(pl + point(.1, -.45))
        self.a(FadeIn(xp, scale=1.5), FadeIn(txt('Transponder', 22, GREEN).next_to(xp, DOWN, buff=.1)), FadeIn(g[0], shift=UP * .1), t=1.0)
        def reply():
            train = VGroup(*[Rectangle(width=.07, height=.3 if i not in (1, 4) else .0001, color=GREEN, fill_color=GREEN, fill_opacity=.8, stroke_width=1) for i in range(6)]).arrange(RIGHT, buff=.08).move_to(xp.get_center())
            self.add(train); self.a(train.animate.move_to(src), t=1.6); self.remove(train)
        self.cue(.24); self._c7_wave(src, pl + point(-.3, -.3), X, 1.2, .18); reply()
        self._c7_in(g[1], .29)
        self.cue(.52); self.a(cloud.animate.set_stroke(opacity=.3).set_fill(opacity=.06), drops.animate.set_stroke(opacity=.3), hill.animate.set_stroke(opacity=.3).set_fill(opacity=.06),
                              FadeIn(txt('kein Clutter', 24, Z).move_to(point(-3.5, -1.0))), FadeIn(g[2], shift=UP * .1), t=1.2)
        self.cue(.69); self._c7_wave(src, pl + point(-.3, -.3), X, 1.0, .18)
        tag = VGroup(txt('Kennung', 22, GREEN), txt('Höhe', 22, GREEN)).arrange(DOWN, buff=.05, aligned_edge=LEFT).move_to(pl + point(1.55, .1))
        reply(); self.a(FadeIn(tag), FadeIn(g[3], shift=UP * .1), t=.9)
        self.cue(.86); self.a(xp.animate.set_fill(opacity=0).set_stroke(Z), FadeIn(g[4], shift=UP * .1), t=1.0)

    def v_e38_system(self):
        def side(cx, title, top, bot, col):
            frame = RoundedRectangle(width=4.4, height=2.9, corner_radius=.2, color=col, stroke_width=3).move_to(point(cx, .7))
            return VGroup(frame, txt(title, 26, col).next_to(frame, UP, buff=.1), c7_box(top, point(cx, 1.4), 3.5, .7, FG, 24), c7_box(bot, point(cx, .0), 3.5, .7, FG, 24))
        gnd = side(-4.0, 'Boden: Interrogator', 'Codierer / Sender', 'Empfänger / Decoder', X); air = side(4.0, 'Flugzeug: Transponder', 'Empfänger / Decoder', 'Codierer / Sender', Y)
        self.a(FadeIn(gnd), t=1.0)
        self.cue(.05); up = arrow(point(-2.2, 1.4), point(2.2, 1.4), X); self.a(GrowArrow(up), FadeIn(txt('1030 MHz · Abfrage', 26, X).next_to(up, UP, buff=.1)), t=1.0)
        self.a(FadeIn(txt('1,5 … 2 kW', 22, X).next_to(up, DOWN, buff=.1)), t=.6)
        self.cue(.23); ant = VGroup(c7_radar(point(-6.2, -2.3), RIGHT, s=.75), line(point(-6.2 - .4, -1.55), point(-6.2 + .4, -1.55), GREEN, 6)); ant.add(txt('SSR-Antenne über PSR-Antenne, dreht mit', 22, MUTED).next_to(ant, RIGHT, buff=.25).shift(UP * .35))
        self.a(FadeIn(ant), Rotate(ant[1], PI, axis=UP, about_point=point(-6.2, -1.55)), t=1.4)
        self.cue(.35); self.a(FadeIn(air), t=1.0)
        down = arrow(point(2.2, .0), point(-2.2, .0), Y); self.a(GrowArrow(down), FadeIn(txt('1090 MHz · Antwort', 26, Y).next_to(down, DOWN, buff=.1)), t=1.0)
        self.cue(.46); self.a(Indicate(up, color=X), Indicate(down, color=Y), t=1.2)
        self.cue(.62); tr = txt('Decoder: Antwort ↔ Primärradar-Ziel → ein Radarbild', 26, GREEN).move_to(point(.9, -2.05)); self.a(FadeIn(tr), Indicate(gnd[3], color=GREEN), t=1.2)
        self.cue(.84); self.a(FadeIn(txt('Antenne · Duplexer · Empfänger · Decoder · Codierer · Sender · Display', 25).move_to(point(.4, -2.6))), t=1.0)
        self.cue(.92); self.a(FadeIn(txt('Duplexer: eine Antenne für Senden und Empfangen', 23, MUTED).move_to(point(.4, -3.1))), t=.8)

    def v_e38_interrogation(self):
        x0, k = -6.0, .22
        def row(yy, p3, name, us):
            ax = c7_taxis(-6.3, -.6, yy)
            ps = VGroup(*[c7_pulse(x0 + t * k, yy, .8, .8 * k, X if n != 'P_2' else GREEN) for t, n in [(0, 'P_1'), (2, 'P_2'), (p3, 'P_3')]])
            labs = VGroup(*[eq(n, 26, X if n != 'P_2' else GREEN).next_to(p, UP, buff=.08) for p, n in zip(ps, ['P_1', 'P_2', 'P_3'])])
            return ax, ps, labs, txt(name, 26).move_to(point(-3.3, yy + 1.45)), c7_span(point(x0, yy - .3), point(x0 + p3 * k, yy - .3), us, Y, 28)
        A = row(1.0, 8, 'Mode A', r'8\,\mu\mathrm{s}'); C = row(-1.7, 21, 'Mode C', r'21\,\mu\mathrm{s}')
        self.a(FadeIn(A[0]), FadeIn(C[0]), FadeIn(A[3]), FadeIn(C[3]), t=1.0)
        self.add(txt('ATCRBS', 34, X).move_to(point(3.4, 2.5)))
        self.cue(.21); self.a(*[FadeIn(m) for m in (A[1], A[2], C[1], C[2])], t=1.2)
        head = [txt('Modus', 24, MUTED), eq(r'P_1P_3', 28, MUTED), txt('Information', 24, MUTED)]
        rows = [('Mode A', '8 µs', 'zivile Identität (Squawk)', FG), ('Mode C', '21 µs', 'barometrische Höhe', FG), ('Mil. Mode 1', '3 µs', 'Einsatzcode', MUTED),
                ('Mil. Mode 2', '5 µs', 'Flugzeugcode', MUTED), ('Mil. Mode 3', '8 µs', 'militärische Identität', MUTED)]
        cx = [.9, 2.65, 3.6]
        def mk(cells, yy):
            return VGroup(*[c.move_to(point(cx[i], yy)) if i < 2 else c.move_to(point(cx[i], yy), aligned_edge=LEFT).shift(RIGHT * (cx[i] - c.get_left()[0])) for i, c in enumerate(cells)])
        tab = [mk(head, 1.75)] + [mk([txt(a, 24, c), txt(b, 24, Y), txt(d, 24, c)], 1.15 - .6 * i) for i, (a, b, d, c) in enumerate(rows)]
        self.a(FadeIn(tab[0]), Create(line(point(.1, 1.45), point(6.5, 1.45), GRID, 2)), t=.6)
        for i, f in enumerate([.35, .47, .62, .70, .76]):
            self.cue(f)
            if i == 0: self.a(GrowFromCenter(A[4]), t=.8)
            if i == 1: self.a(GrowFromCenter(C[4]), t=.8)
            self.a(FadeIn(tab[i + 1], shift=UP * .1), t=.7)
        self.cue(.82); self.a(Indicate(tab[1][1], color=Y), Indicate(tab[5][1], color=Y), t=1.2)
        self.cue(.89); s2 = c7_span(point(x0, 2.5), point(x0 + 2 * k, 2.5), r'2\,\mu\mathrm{s}', GREEN, 26, RIGHT, .1)
        self.a(GrowFromCenter(s2), Indicate(A[1][1], color=GREEN), t=1.0)

    def v_e38_sls(self):
        O = point(-6.3, -.6)
        main = c7_lobe(O, 0, 4.0, 70, X, .15); sides = VGroup(*[c7_lobe(O, a * DEGREES, 1.35, 90, X, .1, 2) for a in (32, -32, 62, -62)])
        self.a(FadeIn(c7_radar(O + DOWN * .62 * .7, RIGHT, s=.7)), t=.5); self.a(Create(main), Create(sides), t=1.6)
        self.add(txt('Hauptkeule', 22, X).move_to(O + point(3.0, .55)), txt('Nebenkeule', 22, X).move_to(O + point(1.6, -1.45)))
        g = stack([txt('Hauptkeule + Nebenkeulen', 28), txt('Antwort über Nebenkeule → falsche Richtung', 25, Z), txt('P2: Side-Lobe Suppression (SLS)', 28, GREEN),
                   txt('Hauptkeule: P1 deutlich stärker', 26), txt('Nebenkeule: P2 mindestens gleich stark', 26), txt('P1 stärker → Antwort', 28, GREEN), txt('P2 ≥ P1 → keine Antwort', 28, Z)], RIGHT * 3.45, .32)
        self._c7_in(g[0], .02)
        aB = 32 * DEGREES; B = O + 2.9 * point(np.cos(aB), np.sin(aB)); A = O + point(4.6, 0)
        pB = c7_side_plane(B, .4, left=True); pA = c7_side_plane(A, .4, left=True)
        self.cue(.11); self.a(FadeIn(pB), t=.6); self._c7_wave(O + RIGHT * .2, B, X, 1.2, .2, sw=3, op=.6)
        self.cue(.21); ghost = c7_side_plane(O + point(2.9, 0), .4, left=True, color=Z).set_stroke(opacity=.6).set_fill(opacity=.05)
        self.a(FadeIn(ghost), FadeIn(txt('angezeigt', 20, Z).next_to(ghost, DOWN, buff=.15)), FadeIn(g[1], shift=UP * .1), t=1.0)
        self.cue(.37); omni = DashedVMobject(Circle(radius=1.9, color=GREEN, stroke_width=3).move_to(O), num_dashes=50)
        self.a(Create(omni), FadeIn(eq('P_2', 28, GREEN).move_to(O + point(-.15, 2.1))), FadeIn(g[2], shift=UP * .1), t=1.2)
        def bars(c, h1, h2):
            ax = line(c + LEFT * .1, c + RIGHT * 1.0, MUTED, 2)
            return VGroup(ax, c7_pulse(c[0] + .2, c[1], h1, .16, X), c7_pulse(c[0] + .7, c[1], h2, .16, GREEN), eq('P_1', 20, X).move_to(c + point(.2, -.2)), eq('P_2', 20, GREEN).move_to(c + point(.7, -.2)))
        self.cue(.62); self.a(FadeOut(ghost), FadeIn(pA), t=.6); bA = bars(A + point(-.9, -1.9), .9, .3); self.a(FadeIn(bA), FadeIn(g[3], shift=UP * .1), t=1.0)
        self.cue(.70); bB = bars(B + point(-1.35, .55), .35, .6); self.a(FadeIn(bB), FadeIn(g[4], shift=UP * .1), t=1.0)
        self.cue(.87); self.a(FadeIn(txt('antwortet', 22, GREEN).next_to(bA, DOWN, buff=.12)), FadeIn(g[5], shift=UP * .1), t=.8)
        self.cue(.93); self.a(FadeIn(txt('schweigt', 22, Z).next_to(bB, UP, buff=.12)), FadeIn(g[6], shift=UP * .1), t=.8)

    def v_e38_reply(self):
        k = .46; y = .1; xP3 = -6.5; xF1 = xP3 + 3 * k; st = 1.45 * k; w = .45 * k
        names = ['F_1', 'C_1', 'A_1', 'C_2', 'A_2', 'C_4', 'A_4', 'X', 'B_1', 'D_1', 'B_2', 'D_2', 'B_4', 'D_4', 'F_2']
        xs = [xF1 + i * st for i in range(15)]; xSPI = xs[-1] + 4.35 * k
        on = {'F_1', 'A_1', 'A_4', 'B_2', 'D_1', 'D_2', 'D_4', 'F_2'}
        self.a(FadeIn(c7_taxis(-6.7, 6.6, y, 't', size=26)), FadeIn(c7_pulse(xP3, y, .9, .8 * k, X)), FadeIn(eq('P_3', 26, X).move_to(point(xP3, y + 1.15))), t=.8)
        self.add(c7_span(point(xP3, y - .4), point(xF1, y - .4), r'3\,\mu\mathrm{s}', MUTED, 24))
        self.cue(.09); F = [c7_pulse(xs[0], y, 1.1, w, Y), c7_pulse(xs[-1], y, 1.1, w, Y)]
        self.a(*[FadeIn(f) for f in F], FadeIn(eq('F_1', 26, Y).move_to(point(xs[0], y + 1.35))), FadeIn(eq('F_2', 26, Y).move_to(point(xs[-1], y + 1.35))), t=.9)
        self.a(GrowFromCenter(c7_span(point(xs[0], y - .4), point(xs[-1], y - .4), r'20{,}3\,\mu\mathrm{s}', Y, 28)), t=.9)
        self.cue(.24); slots = VGroup(*[c7_pulse(x, y, 1.1, w, MUTED, dashed=True) for x in xs[1:-1]])
        labs = VGroup(*[eq(n, 26).move_to(point(x, y + 1.35)) for n, x in zip(names[1:-1], xs[1:-1])])
        self.a(LaggedStart(*[FadeIn(s) for s in slots], lag_ratio=.1), t=1.4)
        self.cue(.34); iy = -2.45; ik = 1.6; ix = -4.6
        inset = VGroup(c7_pulse(ix, iy, .7, .45 * ik, Y), c7_pulse(ix + 1.45 * ik, iy, .7, .45 * ik, Y), line(point(ix - .5, iy), point(ix + 1.45 * ik + .7, iy), MUTED, 2))
        self.a(FadeIn(inset), t=.8)
        self.a(FadeIn(c7_span(point(ix - .225 * ik, iy + .82), point(ix + .225 * ik, iy + .82), r'0{,}45\,\mu\mathrm{s}', FG, 24, UP, .05)), FadeIn(c7_span(point(ix + .225 * ik, iy + .3), point(ix + 1.225 * ik, iy + .3), r'1\,\mu\mathrm{s}', FG, 24, UP, .05)),
               FadeIn(c7_span(point(ix, iy - .3), point(ix + 1.45 * ik, iy - .3), r'1{,}45\,\mu\mathrm{s}', GREEN, 24, DOWN, .05)), t=1.0)
        self.cue(.46); self.a(LaggedStart(*[FadeIn(l) for l in labs], lag_ratio=.12), t=3.0)
        self.a(Indicate(labs[6], color=Y), t=.8)
        self.cue(.66); fill = VGroup(*[c7_pulse(x, y, 1.1, w, Y) for n, x in zip(names[1:-1], xs[1:-1]) if n in on])
        self.a(LaggedStart(*[FadeIn(f) for f in fill], lag_ratio=.2), FadeIn(txt('Puls = 1 · kein Puls = 0', 28, Y).move_to(point(2.6, -1.95))), t=1.4)
        self.cue(.78); spi = c7_pulse(xSPI, y, 1.1, w, GREEN)
        self.a(FadeIn(spi), FadeIn(txt('SPI', 24, GREEN).move_to(point(xSPI, y + 1.35))), GrowFromCenter(c7_span(point(xs[-1], y - .4), point(xSPI, y - .4), r'4{,}35\,\mu\mathrm{s}', GREEN, 24)), t=1.0)
        self.cue(.93); self.a(FadeIn(txt('SPI: Flugzeug im Radarbild hervorgehoben', 26, GREEN).move_to(point(2.6, -2.65))), Indicate(spi, color=GREEN), t=1.0)

    def v_e38_squawk(self):
        digits = [('A', 5), ('B', 2), ('C', 0), ('D', 7)]; xs = [-4.8, -1.6, 1.6, 4.8]
        boxes = VGroup(*[c7_box('', point(x, 1.95), 2.4, .85, X) for x in xs]); lets = VGroup(*[txt(n, 30, X).next_to(b, LEFT, buff=.15) for (n, _), b in zip(digits, boxes)])
        self.a(FadeIn(boxes), FadeIn(lets), t=1.0)
        self.add(txt('Squawk: vier Oktalziffern', 26, MUTED).move_to(point(0, 2.75)))
        cells = []
        for (n, d), x in zip(digits, xs):
            row = VGroup(*[Square(side_length=.62, color=MUTED, stroke_width=3).move_to(point(x + (i - 1) * .72, .55)) for i in range(3)]); cells.append(row)
        self.cue(.20); self.a(*[Create(r) for r in cells], t=1.2)
        wts = VGroup(*[eq(str(v), 30).move_to(c) for r in cells for c, v in zip(r, (4, 2, 1))])
        self.cue(.30); self.a(FadeIn(wts), FadeIn(eq(r'2^2\ \ 2^1\ \ 2^0', 26, MUTED).next_to(cells[0], DOWN, buff=.15)), t=1.0)
        idx = VGroup(*[eq(f'{n}_{v}', 24, MUTED).next_to(c, DOWN, buff=.12) for (n, _), r in zip(digits, cells) for c, v in zip(r, (4, 2, 1))])
        self.cue(.45); self.a(FadeIn(idx[3:]), t=1.0)
        self.cue(.52); self.a(*[FadeIn(txt(str(d), 40, Y).move_to(b)) for (_, d), b in zip(digits, boxes)], t=1.0)
        sets = [(0, (0, 2), .60), (1, (1,), .72), (2, (), .76), (3, (0, 1, 2), .80)]
        for j, bits, f in sets:
            self.cue(f)
            if bits: self.a(*[cells[j][b].animate.set_fill(Y, .45).set_stroke(Y) for b in bits], t=.8)
            else: self.a(Indicate(cells[j], color=Z), t=.8)
        order = ['C_1', 'A_1', 'C_2', 'A_2', 'C_4', 'A_4', 'X', 'B_1', 'D_1', 'B_2', 'D_2', 'B_4', 'D_4']; on = {'A_1', 'A_4', 'B_2', 'D_1', 'D_2', 'D_4'}
        yy = -2.2; st = .62; x0 = -4.6
        allx = [x0] + [x0 + (i + 1) * st for i in range(13)] + [x0 + 14 * st]
        self.cue(.84)
        train = VGroup(line(point(x0 - .4, yy), point(allx[-1] + .4, yy), MUTED, 2), c7_pulse(allx[0], yy, .8, .14, Y), c7_pulse(allx[-1], yy, .8, .14, Y),
                       *[c7_pulse(x, yy, .8, .14, Y if n in on else MUTED, dashed=n not in on) for n, x in zip(order, allx[1:-1])])
        tl = VGroup(*[eq(n, 20, MUTED).move_to(point(x, yy - .25)) for n, x in zip(['F_1'] + order + ['F_2'], allx)])
        self.a(FadeIn(train), FadeIn(tl), t=1.2)
        self.cue(.93); self.a(FadeIn(eq(r'0000\ \ldots\ 7777:\quad 8^4=4096\ \text{Codes}', 34, GREEN).move_to(point(0, -3.05))), t=.9)

    def v_e38_modec(self):
        self.cue(.02); bar = line(point(-4.9, 2.35), point(4.9, 2.35), Y, 5)
        self.a(Create(bar), FadeIn(txt('−1000 ft', 24, Y).next_to(bar, LEFT, buff=.15).shift(DOWN * .0)), t=1.0)
        self.cue(.08); self.a(FadeIn(txt('126 700 ft', 24, Y).next_to(bar, RIGHT, buff=.15)), FadeIn(txt('barometrische Höhe in 100-ft-Schritten', 24).move_to(point(0, 2.0))), t=1.0)
        ticks = VGroup(*[line(point(x, 2.27), point(x, 2.43), Y, 2) for x in np.linspace(-4.9, 4.9, 41)]); self.a(Create(ticks), t=.8)
        cols = ['D_2', 'D_4', 'A_1', 'A_2', 'A_4', 'B_1', 'B_2', 'B_4', 'C_1', 'C_2', 'C_4']; bx = [-2.4 + .8 * i for i in range(11)]
        data = [('−250 … −150', '00000011001'), ('−150 … −50', '00000011011'), ('−50 … 50', '00000011010'), ('50 … 150', '00000011110'), ('150 … 250', '00000011100')]
        hy = 1.15; ry = [.5 - .62 * i for i in range(5)]
        self.cue(.20); self.a(FadeIn(txt('Codiertabelle statt Oktalzahl', 26, MUTED).move_to(point(-4.6, hy + .55))), t=.8)
        self.cue(.40)
        head = VGroup(txt('Höhe ft', 24, MUTED).move_to(point(-4.6, hy)), *[eq(c, 26, MUTED).move_to(point(x, hy)) for c, x in zip(cols, bx)])
        self.a(FadeIn(head), Create(line(point(-6.1, hy - .3), point(bx[-1] + .4, hy - .3), GRID, 2)), t=1.0)
        rows = []
        for i, (h, bits) in enumerate(data):
            r = VGroup(txt(h, 24).move_to(point(-4.6, ry[i])), *[eq(b, 28, Y if b == '1' else FG).move_to(point(x, ry[i])) for b, x in zip(bits, bx)]); rows.append(r)
            self.a(FadeIn(r, shift=UP * .08), t=.8)
        self.cue(.67); frame = SurroundingRectangle(VGroup(head[-3:], *[r[-3:] for r in rows]), color=GREEN, buff=.12, corner_radius=.1)
        self.a(Create(frame), t=1.0)
        self.cue(.72)
        for i in range(4):
            j = next(c for c in range(11) if data[i][1][c] != data[i + 1][1][c])
            self.a(Indicate(rows[i + 1][1 + j], color=Z, scale_factor=1.6), FadeIn(Circle(radius=.24, color=Z, stroke_width=3).move_to(rows[i + 1][1 + j])), t=.9)
        self.cue(.87); self.a(FadeIn(txt('Beim Stufenwechsel ändert sich hier nur ein Bit.', 26, GREEN).move_to(point(0, -2.95))), t=1.0)

    def v_e38_drawbacks(self):
        tx = ['Puls-\ngenerator', 'Puls-\nmodulation', 'Oszillator\n1090 MHz', 'Vor-/End-\nverstärker', 'S/E-\nSchalter', 'Antenne']
        rx = ['Mischer', 'ZF\n60 MHz', 'log.\nVerstärker', 'Puls-\ndecoder', 'Anzeige']
        xs = [-5.6 + 2.25 * i for i in range(6)]
        chain = VGroup()
        for i, s in enumerate(tx):
            b = c7_box(s, point(xs[i], 1.3), 1.8, .95, X, 22); chain.add(b)
            if i: chain.add(arrow(point(xs[i - 1] + .9, 1.3), point(xs[i] - .9, 1.3), MUTED))
        for i, s in enumerate(rx):
            x = xs[4] - 2.25 * i; b = c7_box(s, point(x, -.4), 1.8, .95, Y, 22); chain.add(b)
            if i: chain.add(arrow(point(x + 2.25 - .9, -.4), point(x + .9, -.4), MUTED))
        chain.add(arrow(point(xs[4], .82), point(xs[4], .08), MUTED))
        self.a(FadeIn(txt('Senden', 24, X).move_to(point(-5.6, 2.15))), t=.5)
        self.a(LaggedStart(*[FadeIn(m) for m in chain[:11]], lag_ratio=.25), t=3.5)
        self.cue(.21); self.a(FadeIn(txt('Empfangen', 24, Y).move_to(point(-5.6, -1.25))), LaggedStart(*[FadeIn(m) for m in chain[11:]], lag_ratio=.25), t=3.5)
        self.cue(.38); self.a(FadeOut(Group(*[m for m in self.mobjects if m not in (self.heading, self.footer) and not isinstance(m, NumberPlane)])), t=.8)
        g = stack([txt('1  nur Ziele mit Transponder', 28), txt('2  Garbling: Antworten überlagern sich', 28, Y), txt('3  Fruits: Antworten fremder Abfragen', 28, Z),
                   txt('4  begrenzte Codes, manuell eingestellt', 28)], RIGHT * 3.4 + UP * .3, .5)
        rr = point(-6.0, -2.6); src = c7_dish_center(rr, .8) + point(.2, .15); p1 = point(-2.9, 1.5); p2 = point(-2.2, 2.2)
        self.cue(.41); self.a(FadeIn(c7_radar(rr, RIGHT + UP, s=.8)), Create(line(point(-6.6, -2.6), point(-.3, -2.6), MUTED)), FadeIn(c7_side_plane(p1, .5, left=True)), FadeIn(c7_side_plane(p2, .5, left=True)), t=1.0)
        self._c7_in(g[0], .47)
        self.cue(.55); self._c7_wave(src, p1, X, 1.2, .3); self.a(FadeIn(g[1], shift=UP * .1), t=.6)
        ty = -1.3; ax = c7_taxis(-6.3, -.6, ty)
        tr1 = VGroup(*[c7_pulse(-5.4 + .5 * i, ty, .7, .12, GREEN) for i in (0, 1, 3, 5, 6)]); tr2 = VGroup(*[c7_pulse(-5.15 + .5 * i, ty, .5, .12, Y) for i in (0, 2, 3, 5, 6)])
        self.a(FadeIn(ax), FadeIn(tr1), FadeIn(tr2, shift=RIGHT * .3), t=1.0); self.a(FadeIn(txt('überlagerte Antworten', 22, Y).move_to(point(-3.6, ty + 1.0))), t=.6)
        self.cue(.67); st2 = c7_radar(point(-1.0, -2.6), LEFT + UP, Z, .8); self.a(FadeIn(st2), FadeIn(g[2], shift=UP * .1), t=.8)
        self._c7_wave(c7_dish_center(point(-1.0, -2.6), .8), p2, Z, 1.0, .25); self._c7_wave(p2, src, Z, 1.4, .6, sw=3, op=.7)
        self.a(FadeIn(txt('Fruit', 26, Z).move_to(point(-5.0, .9))), t=.6)
        self.cue(.82); self.a(FadeIn(g[3], shift=UP * .1), t=.8)
        self.a(FadeIn(eq(r'8^4=4096', 36, MUTED).move_to(point(3.4, -2.4))), t=.8)

    def v_e38_quiz(self):
        qs = [txt('1  Frequenzen von Abfrage und Antwort?', 28), txt('2  P1 bis P3 = 21 µs: was wird gefragt?', 28), txt('3  Code 5207: welche B-Pulse?', 28)]
        ans = [txt('1030 MHz  /  1090 MHz', 32, GREEN), txt('Mode C: barometrische Höhe', 30, GREEN), txt('B = 2  →  nur B2', 32, GREEN)]
        ys = [1.6, .1, -1.4]
        for q, yy, f in zip(qs, ys, [.05, .14, .38]): self._c7_in(fit(q, 6.4).move_to(point(-3.2, yy)), f)
        self._c7_in(txt('Pause: erst selbst überlegen', 30, Y).move_to(point(0, -2.7)), .54)
        for a, yy, f in zip(ans, ys, [.61, .73, .83]): self._c7_in(fit(a, 5.6).move_to(point(3.6, yy)), f)

    # ============================================================ 39 Mode S
    def v_e39_motivation(self):
        rr = point(-6.0, -2.4); src = c7_dish_center(rr, .9) + point(.2, .2)
        pls = [point(-2.9, 1.9), point(-1.3, .7), point(-3.6, -.2)]
        self.a(Create(line(point(-6.6, -2.4), point(-.3, -2.4), MUTED)), FadeIn(c7_radar(rr, RIGHT + UP, s=.9)), *[FadeIn(c7_side_plane(p, .45, left=True)) for p in pls], t=1.0)
        g = stack([txt('ATCRBS: 4096 Squawks, nicht selektiv', 26, Z), txt('kompatibel zu ATCRBS', 28), txt('1030 / 1090 MHz unverändert', 28), txt('selektive Abfragen', 30, GREEN),
                   txt('weltweit eindeutige 24-Bit-Adresse', 28, Y), txt('eigene Kennung der Bodenstation', 28)], RIGHT * 3.4, .4)
        lab = txt('ATCRBS: alle antworten', 24, Z).move_to(point(-3.6, 2.75)); self.a(FadeIn(lab), t=.6)
        self._c7_wave(src, point(-1.6, 1.4), X, 1.5, .75)
        for p in pls: self._c7_wave(p + LEFT * .3, src, Y, .6, .3, sw=3)
        self._c7_in(g[0], .14)
        self._c7_in(g[1], .40); self._c7_in(g[2], .46)
        self.cue(.65); lab2 = txt('Mode S: nur der Adressierte', 24, GREEN).move_to(lab); self.a(Transform(lab, lab2), FadeIn(g[3], shift=UP * .1), t=.9)
        tgt = pls[1]; self._c7_wave(src, tgt + LEFT * .35, X, 1.3, .08)
        self.a(FadeIn(txt('Adresse', 22, Y).next_to(tgt, DOWN, buff=.3)), t=.5); self._c7_wave(tgt + LEFT * .3, src, GREEN, 1.2, .25, sw=4)
        self._c7_in(g[4], .78)
        self.cue(.88); self.a(FadeIn(g[5], shift=UP * .1), FadeIn(txt('Stations-ID', 22, X).next_to(rr, UP, buff=1.0).shift(RIGHT * .6)), t=.9)

    def v_e39_address(self):
        cw, gap = .45, .15; x0 = -5.95
        def bx(i): return x0 + i * cw + (i // 3) * gap + cw / 2
        cells = VGroup(*[Square(side_length=cw * .92, color=X, stroke_width=2).move_to(point(bx(i), 1.6)) for i in range(24)])
        octs = VGroup(*[txt(c, 24, Y).move_to(point(bx(3 * j + 1), 2.2)) for j, c in enumerate('ABCDEFGH')])
        self.a(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=.05), t=1.6); self.a(FadeIn(octs), FadeIn(txt('8 Oktalstellen × 3 Bit = 24 Bit', 24, MUTED).move_to(point(0, .95))), t=1.0)
        self.cue(.17); self.a(FadeIn(eq(r'2^{24}=16\,777\,216\approx16{,}8\ \text{Mio.}', 36, GREEN).move_to(point(-2.6, .3))), t=1.0)
        self.cue(.28); self.a(FadeIn(eq(r'\text{Squawks: }8^4=2^{12}=4096', 34, Z).move_to(point(3.4, .3))), t=.9)
        self.cue(.34); self.a(*[cells[i].animate.set_fill(Z, .4) for i in range(6)], *[cells[i].animate.set_fill(GREEN, .25) for i in range(6, 24)], t=1.0)
        self.a(FadeIn(txt('Länderblock', 22, Z).move_to(point(bx(2), 2.65))), FadeIn(txt('individuelle Luftfahrzeugkennung', 22, GREEN).move_to(point(bx(15), 2.65))), t=.8)
        rows = [('USA', 20, '1\\,048\\,576', 4), ('Deutschland', 18, '262\\,144', 6), ('Österreich', 15, '32\\,768', 9)]
        sw = .29; sx = -2.1
        for i, (n, p, v, pre) in enumerate(rows):
            yy = -.55 - .8 * i; self.cue([.55, .62, .70][i])
            bar = VGroup(*[Square(side_length=sw * .9, color=Z if j < pre else GREEN, fill_color=Z if j < pre else GREEN, fill_opacity=.35, stroke_width=2).move_to(point(sx + j * sw, yy)) for j in range(24)])
            lab = c7_mix(txt(n, 24), ('t', rf'2^{{{p}}}={v}', 30)).move_to(point(-4.6, yy))
            self.a(FadeIn(lab), LaggedStart(*[FadeIn(c) for c in bar], lag_ratio=.03), t=1.2)
            self.add(VGroup(lab, bar)); setattr(self, f'_c7_bar{i}', bar)
        self.cue(.82)
        for i, (_, _, _, pre) in enumerate(rows):
            bar = getattr(self, f'_c7_bar{i}'); self.a(FadeIn(txt(f'{pre} Bit', 24, Z).next_to(bar, RIGHT, buff=.25)), Indicate(VGroup(*bar[:pre]), color=Z), t=.8)

    def v_e39_interrogations(self):
        k = .28; x0 = -6.0
        self.add(fit(txt('ATCRBS-kompatibel · A/C/S All-Call · A/C-only All-Call · selektiv', 24, MUTED), 12.4).move_to(point(0, 2.75)))
        def row(yy, name, col):
            return VGroup(c7_taxis(-6.3, -.5, yy), txt(name, 24, col).move_to(point(-6.3, yy + 1.05), aligned_edge=LEFT).shift(RIGHT * (-6.3 - txt(name, 24).get_left()[0]) * 0))
        def P(t, yy, h=.8, d=.8, col=X): return c7_pulse(x0 + (t + d / 2) * k, yy, h, d * k, col)
        ys = [1.35, -.45, -2.25]
        r1 = row(ys[0], 'A/C/S All-Call', X); r1[1].move_to(point(-6.3 + r1[1].width / 2, ys[0] + 1.05))
        r2 = row(ys[1], 'A/C-only All-Call', Y); r2[1].move_to(point(-6.3 + r2[1].width / 2, ys[1] + 1.05))
        r3 = row(ys[2], 'selektive Mode-S-Abfrage', GREEN); r3[1].move_to(point(-6.3 + r3[1].width / 2, ys[2] + 1.05))
        def base(yy): return VGroup(P(0, yy), P(2, yy, .45, col=GREEN), P(8, yy))
        self.cue(.18); self.a(FadeIn(r1), FadeIn(base(ys[0])), t=.8)
        self.a(FadeIn(P(10, ys[0], .8, 1.6, Y)), FadeIn(eq('P_4', 24, Y).move_to(point(x0 + 10.8 * k, ys[0] + 1.05))), t=.8)
        self.cue(.31); self.a(FadeIn(fit(VGroup(txt('langer P4 (1,6 µs):', 24), txt('herkömmliche Transponder ignorieren ihn', 24)).arrange(DOWN, buff=.12), 6).move_to(point(3.4, ys[0] + .4))), t=.9)
        self.cue(.50); self.a(FadeIn(r2), FadeIn(base(ys[1])), t=.8)
        self.a(FadeIn(P(10, ys[1], .8, .8, Y)), FadeIn(eq('P_4', 24, Y).move_to(point(x0 + 10.4 * k, ys[1] + 1.05))), t=.8)
        self.a(FadeIn(fit(txt('kurzer P4 (0,8 µs): keine Mode-S-Antwort', 24), 6).move_to(point(3.4, ys[1] + .4))), t=.9)
        self.cue(.66); self.a(FadeIn(r3), FadeIn(P(0, ys[2])), FadeIn(P(2, ys[2], .8, col=GREEN)), t=.8)
        p6 = Rectangle(width=(19.75 - 3.5) * k, height=.8, color=X, fill_color=X, fill_opacity=.2, stroke_width=3).move_to(point(x0 + (3.5 + 19.75) / 2 * k, ys[2] + .4))
        self.cue(.72); self.a(GrowFromEdge(p6, LEFT), t=1.0); self.a(FadeIn(txt('P6: Adresse + 56/112 Bit', 22, X).move_to(p6)), t=.6)
        self.a(FadeIn(fit(txt('selektiv: 24-Bit-Adresse + Datenblock P6', 24), 6).move_to(point(3.4, ys[2] + .65))), t=.8)
        self.cue(.86); self.a(FadeIn(fit(txt('P2 gleich stark: herkömmliche schweigen', 24, GREEN), 6).move_to(point(3.4, ys[2] + .15))), Indicate(VGroup(*self.mobjects[-6:-5]), color=GREEN), t=.9)
        self.cue(.95); self.a(FadeIn(txt('P5: Nebenkeulenkontrolle', 24, MUTED).move_to(point(3.4, ys[2] - .35))), t=.7)

    def v_e39_matrix(self):
        def chip(s, p, col, w=2.95): return c7_box(s, p, w, .7, col, 22)
        ac = c7_box('A/C-Transponder', point(-4.7, 1.3), 3.0, 1.0, X, 26); ms = c7_box('Mode-S-Transponder', point(-4.7, -1.1), 3.0, 1.0, Y, 26)
        self.add(txt('antwortet auf …', 24, MUTED).move_to(point(1.5, 2.45)))
        self._c7_in(ac, .03)
        xs = [-1.55, 1.5, 4.55]
        for (s, col, x, f) in [('Mode A/C', GREEN, xs[0], .08), ('A/C-only All-Call', GREEN, xs[1], .16)]: self._c7_in(chip(s, point(x, 1.3), col), f)
        self._c7_in(chip('selektiv (Roll-Call)', point(xs[2], 1.3), Z), .27)
        self.a(FadeIn(Cross(stroke_color=Z, stroke_width=4).scale(.18).move_to(point(xs[2] + 1.3, 1.75))), t=.4)
        self._c7_in(txt('Adresse nicht auswertbar · gleich starker P2 → schweigt', 22, MUTED).move_to(point(1.5, .5)), .34)
        self._c7_in(ms, .51)
        for (s, x, f) in [('Mode A/C', xs[0], .56), ('A/C/S All-Call', xs[1], .64), ('Roll-Call (eigene Adr.)', xs[2], .72)]: self._c7_in(chip(s, point(x, -.75), GREEN), f)
        self._c7_in(chip('A/C-only All-Call: keine Mode-S-Antwort (kurzer P4)', point(1.5, -1.8), Z, 8.6), .86)

    def v_e39_selective(self):
        k = .34; x0 = -6.0; y = -.1
        def X_(t): return x0 + t * k
        self.a(FadeIn(c7_taxis(-6.3, 6.3, y, r't\,[\mu\mathrm{s}]', size=24)), t=.6)
        def P(t, h, col, d=.8): return c7_pulse(X_(t + d / 2), y, h, d * k, col)
        self.cue(.09); self.a(FadeIn(P(0, .9, X)), FadeIn(eq('P_1', 24, X).move_to(point(X_(.4), y + 1.15))), t=.7)
        self.cue(.14); self.a(FadeIn(P(2, .9, GREEN)), FadeIn(eq('P_2', 24, GREEN).move_to(point(X_(2.4), y + 1.15))), t=.7)
        def tick(t, s, dy):
            return VGroup(line(point(X_(t), y), point(X_(t), y - dy + .15), MUTED, 1.5), eq(s, 22, MUTED).move_to(point(X_(t), y - dy)))
        self.a(FadeIn(tick(0, '0', .45)), FadeIn(tick(2, '2', .45)), t=.5)
        self.cue(.25); p6 = Rectangle(width=(19.75 - 3.5) * k, height=.9, color=X, fill_color=X, fill_opacity=.2, stroke_width=3).move_to(point((X_(3.5) + X_(19.75)) / 2, y + .45))
        self.a(GrowFromEdge(p6, LEFT), FadeIn(tick(3.5, '3{,}5', .45)), FadeIn(eq('P_6', 26, X).move_to(point(X_(11), y + .45))), t=1.4)
        self.cue(.36); mark = line(point(X_(4.75), y), point(X_(4.75), y + .9), Y, 4)
        lab = txt('Phasenumkehr', 22, Y).move_to(point(X_(4.75) - .7, y + 1.75))
        self.a(Create(mark), FadeIn(lab), Create(line(lab.get_bottom() + RIGHT * .55, point(X_(4.75), y + .95), Y, 1.5)), t=1.0)
        self._c7_in(txt('→ genauer Zeitbezug', 22, Y).next_to(lab, RIGHT, buff=.2), .44)
        self.cue(.51); p5 = c7_pulse(X_(4.55 + .4), y - 2.4, .5, .8 * k, GREEN)
        self.a(FadeIn(p5), FadeIn(tick(4.55, '4{,}55', .85)), FadeIn(txt('P5: Nebenkeulenkontrolle', 22, GREEN).next_to(p5, RIGHT, buff=.2)), Create(DashedLine(point(X_(4.95), y - 1.0), point(X_(4.95), y - 1.85), color=GREEN, stroke_width=2)), t=1.0)
        self.cue(.65); self.a(FadeIn(tick(5.25, '5{,}25', 1.25)), t=.6)
        br = c7_span(point(X_(5.25), y + 1.2), point(X_(19.75), y + 1.2), r'\text{Datenteil}', X, 24, UP, .05); self.a(GrowFromCenter(br), t=.8)
        self.cue(.77); ext = DashedVMobject(Rectangle(width=(33.25 - 19.75) * k, height=.9, color=X, stroke_width=3).move_to(point((X_(19.75) + X_(33.25)) / 2, y + .45)), num_dashes=30)
        self.a(FadeIn(tick(19.75, '19{,}75', .45)), FadeIn(txt('56 Bit', 22, X).move_to(point(X_(17.3), y - .45))), t=.8)
        self.a(Create(ext), FadeIn(tick(33.25, '33{,}25', .45)), FadeIn(txt('112 Bit', 22, X).move_to(point(X_(30.6), y - .45))), t=1.2)

    def v_e39_reply(self):
        k = .095; x0 = -6.0; y = 1.1
        pre = Rectangle(width=8 * k * 2.2, height=.9, color=X, fill_color=X, fill_opacity=.3, stroke_width=3).move_to(point(x0 + 8 * k * 1.1, y + .45))
        px = pre.get_right()[0]; dw = (120 - 8) * k * .93
        data56 = Rectangle(width=56 / 112 * dw, height=.9, color=Y, fill_color=Y, fill_opacity=.25, stroke_width=3).move_to(point(px + 56 / 112 * dw / 2, y + .45))
        data112 = DashedVMobject(Rectangle(width=dw / 2, height=.9, color=Y, stroke_width=3).move_to(point(px + .75 * dw, y + .45)), num_dashes=30)
        self.a(FadeIn(pre), FadeIn(txt('Präambel', 22, X).next_to(pre, UP, buff=.1)), FadeIn(eq(r'8\,\mu\mathrm{s}', 24, X).move_to(pre)), t=1.0)
        self.cue(.09); self.a(GrowFromEdge(data56, LEFT), FadeIn(txt('56 Datenbits', 22, Y).move_to(data56)), t=1.0)
        self.a(Create(data112), FadeIn(txt('… oder 112 Datenbits', 22, Y).move_to(data112)), t=1.0)
        grid = VGroup(*[line(point(px + i / 112 * dw, y + .05), point(px + i / 112 * dw, y + .25), Y, 1) for i in range(0, 113, 4)]); self.a(FadeIn(grid), t=.5)
        self.cue(.17)
        self.a(GrowFromCenter(c7_span(point(x0, y - .3), data56.get_right() * RIGHT + UP * (y - .3), r'64\,\mu\mathrm{s}', FG, 26)), t=.8)
        self.a(GrowFromCenter(c7_span(point(x0, y - .95), point(px + dw, y - .95), r'120\,\mu\mathrm{s}', FG, 26)), t=.8)
        self._c7_in(eq(r'\frac{64-8}{56}=\frac{120-8}{112}=1\,\mu\mathrm{s}\ \text{pro Bit}', 32, GREEN).move_to(point(2.6, 2.55)), .27)
        bits = [1, 0, 1, 1, 0]; bw = 1.15; bx = -6.0; by = -2.3
        self.cue(.38)
        frame = VGroup(line(point(bx, by), point(bx + 5 * bw, by), MUTED, 2), *[line(point(bx + i * bw, by), point(bx + i * bw, by + 1.0), MUTED, 2) for i in range(6)],
                       *[DashedLine(point(bx + (i + .5) * bw, by), point(bx + (i + .5) * bw, by + 1.0), color=GRID, stroke_width=2) for i in range(5)])
        self.a(Create(frame), FadeIn(txt('Manchester-Codierung', 26).move_to(point(bx + 2.5 * bw, by + 1.75))), t=1.0)
        self.cue(.51)
        for i, b in enumerate(bits):
            p = Rectangle(width=bw / 2, height=.7, color=GREEN, fill_color=GREEN, fill_opacity=.4, stroke_width=3).move_to(point(bx + (i + (.25 if b else .75)) * bw, by + .35))
            self.a(FadeIn(p), FadeIn(eq(str(b), 30, Y).move_to(point(bx + (i + .5) * bw, by + 1.3))), t=.6)
        g = stack([txt('1: Puls in der ersten Hälfte', 26), txt('0: Puls in der zweiten Hälfte', 26), txt('Wechsel in jeder Bitmitte → Takt', 26, GREEN), txt('gezielte Regelverletzung → Synchronisation', 26, Y)], point(3.3, -1.75), .3)
        self.a(FadeIn(g[0]), FadeIn(g[1]), t=.8)
        self._c7_in(g[2], .66); self._c7_in(g[3], .82)

    def v_e39_rollcall(self):
        rr = point(-6.0, -2.4); src = c7_dish_center(rr, .9) + point(.2, .2)
        pls = [point(-3.0, 2.0), point(-1.2, 1.1), point(-3.7, .2), point(-1.6, -.9)]
        self.a(Create(line(point(-6.6, -2.4), point(-.3, -2.4), MUTED)), FadeIn(c7_radar(rr, RIGHT + UP, s=.9)), *[FadeIn(c7_side_plane(p, .4, left=True)) for p in pls], t=1.0)
        g = stack([txt('1  All-Call: alle ins Lagebild', 28), txt('Mode S meldet seine Adresse', 26, Y), txt('2  Roll-Call: gezielt nacheinander', 28, GREEN), txt('nur der Adressierte antwortet', 26),
                   txt('weniger Garbling und Fruits', 28, GREEN), txt('Vorteil bei dichtem Verkehr', 26, MUTED)], RIGHT * 3.4, .4)
        self.cue(.13); self.a(FadeIn(g[0], shift=UP * .1), t=.6); self._c7_wave(src, point(-1.0, .8), X, 1.6, .9, n=4)
        self.cue(.26); tags = VGroup(*[txt(f'Adr. {i + 1}', 20, Y).next_to(p + UP * .25, UP, buff=.12) for i, p in enumerate(pls)])
        for p in pls: self._c7_wave(p + LEFT * .3, src, Y, .5, .3, sw=3)
        self.a(FadeIn(tags), FadeIn(g[1], shift=UP * .1), t=.8)
        self.cue(.36); self.a(FadeIn(g[2], shift=UP * .1), t=.6)
        for i, p in enumerate(pls):
            self._c7_wave(src, p + LEFT * .35, GREEN, .8, .06); self.a(Indicate(tags[i], color=GREEN), t=.4); self._c7_wave(p + LEFT * .3, src, GREEN, .7, .2, sw=3)
            if i == 1: self.a(FadeIn(g[3], shift=UP * .1), t=.5)
        self._c7_in(g[4], .68); self._c7_in(g[5], .76)

    def v_e39_squitter(self):
        C = point(-4.0, .4); pl = plane().scale(.42).rotate(-30 * DEGREES).move_to(C)
        self.a(FadeIn(pl), t=.8)
        self.cue(.03); self._c7_rings(C, 2.4, GREEN, 3.0, n=3, cycles=1.5)
        chips = [('GPS-Position', point(-4.0, 2.55)), ('Geschwindigkeit', point(-1.6, 1.3)), ('Kurs', point(-1.6, -.5)), ('Identität', point(-4.0, -1.75))]
        self.cue(.08)
        for s, p in chips: self.a(FadeIn(c7_box(s, p, 2.5, .6, GREEN, 22)), t=.6)
        self._c7_rings(C, 2.4, GREEN, 2.5, n=3, cycles=1.2)
        els = stack([txt('ELS', 34, X), txt('56-Bit-Datenfeld', 24, X), txt('ICAO-Adresse', 22), txt('Luftfahrzeug-ID', 22), txt('ATCRBS-Code', 22), txt('Druckhöhe in 25-ft-Schritten', 22), txt('TCAS-Ausweichempfehlung', 22)], point(1.75, .75), .22, 3.0)
        ehs = stack([txt('EHS', 34, Y), txt('112-Bit-Datenfeld', 24, Y), txt('zusätzlich z. B.:', 22, MUTED), txt('Indicated Airspeed', 22), txt('Magnetic Heading', 22), txt('Rollwinkel', 22)], point(5.0, .95), .22, 2.9)
        self.cue(.28); self.a(FadeIn(els[0]), FadeIn(els[1]), t=.8)
        self.cue(.38); self.a(LaggedStart(*[FadeIn(m) for m in els[2:]], lag_ratio=.6), t=5.0)
        self.cue(.54); self.a(FadeIn(ehs[0]), FadeIn(ehs[1]), t=.8)
        self.cue(.60); self.a(LaggedStart(*[FadeIn(m) for m in ehs[2:]], lag_ratio=.6), t=3.5)
        self.cue(.78); self.a(FadeIn(txt('Extended Squitter: Surveillance-Broadcast', 26, GREEN).move_to(point(3.3, -2.3))), t=.8); self._c7_rings(C, 2.4, GREEN, 2.0, n=3, cycles=1)
        self.cue(.85); self.a(FadeIn(txt('Höhe: 25 ft statt 100 ft (Mode C)', 26, Y).move_to(point(3.3, -2.9))), Indicate(els[5], color=Y), t=1.0)

    def v_e39_formats(self):
        up = arrow(point(-6.2, 2.35), point(-5.0, 2.35), X); dn = arrow(point(2.1, 2.35), point(.9, 2.35), Y)
        self.cue(.07); self.a(GrowArrow(up), FadeIn(txt('Uplink (UF): Boden → Flugzeug', 26, X).next_to(up, RIGHT, buff=.2)), t=.9)
        ufs = [('UF 0', 'ACAS kurz'), ('UF 4', 'Höhenabfrage'), ('UF 5', 'Identitätsabfrage'), ('UF 11', 'Mode-S-Only-All-Call')]
        dfs = [('DF 0', 'ACAS kurz'), ('DF 4', 'Höhenmeldung'), ('DF 5', 'Identitätsmeldung'), ('DF 11', 'Mode-S-Antwort'), ('DF 17', 'Extended Squitter')]
        def ent(a, b, col, x, yy): return VGroup(txt(a, 26, col).move_to(point(x, yy), aligned_edge=LEFT), txt(b, 24).move_to(point(x + 1.15, yy), aligned_edge=LEFT))
        self.cue(.18)
        for i, (a, b) in enumerate(ufs):
            e = ent(a, b, X, -6.2, 1.6 - .52 * i); e[0].move_to(point(-6.2 + e[0].width / 2, e[0].get_y())); e[1].move_to(point(-5.0 + e[1].width / 2, e[1].get_y())); self.a(FadeIn(e, shift=RIGHT * .1), t=.9)
        self.cue(.39); self.a(GrowArrow(dn), FadeIn(fit(txt('Downlink (DF): Flugzeug → Boden', 26, Y), 4.2).next_to(dn, RIGHT, buff=.2)), t=.9)
        self.cue(.49)
        for i, (a, b) in enumerate(dfs):
            e = ent(a, b, Y, .9, 1.6 - .52 * i); e[0].move_to(point(.9 + e[0].width / 2, e[0].get_y())); e[1].move_to(point(2.1 + e[1].width / 2, e[1].get_y())); self.a(FadeIn(e, shift=LEFT * .1), t=.9)
        self.cue(.74); self.a(FadeIn(txt('typische Felder in den Skizzen der Vorlesung', 24, MUTED).move_to(point(0, -1.35))), t=.7)
        fields = ['Link-Control', 'AP', 'II', 'Adressfeld', 'Nachricht / Datenteil', 'PI']
        row = VGroup(*[c7_box(f, ORIGIN, max(1.0, .19 * len(f) + .6), .7, GREEN, 22) for f in fields]).arrange(RIGHT, buff=.15).move_to(point(0, -2.1))
        self.cue(.79); self.a(LaggedStart(*[FadeIn(b) for b in row], lag_ratio=.3), t=2.2)
        self.cue(.91); self.a(FadeIn(txt('Formatnummer → wie der Rest zu lesen ist', 28, Y).move_to(point(0, -2.95))), t=.9)

    def v_e39_quiz(self):
        qs = [txt('1  Wie viele 24-Bit-Adressen? Mode-A-Codes?', 28), txt('2  Antwort mit 112 Datenbits: Dauer?', 28), txt('3  A/C-Transponder bei selektiver Abfrage?', 28)]
        ans = [eq(r'2^{24}=16\,777\,216\ \ \text{vs.}\ 4096', 36, GREEN), eq(r'8\,\mu\mathrm{s}+112\cdot1\,\mu\mathrm{s}=120\,\mu\mathrm{s}', 36, GREEN), txt('antwortet nicht', 32, GREEN)]
        ys = [1.6, .1, -1.4]
        for q, yy, f in zip(qs, ys, [.06, .24, .35]): self._c7_in(fit(q, 6.4).move_to(point(-3.2, yy)), f)
        self._c7_in(txt('Pause: erst selbst überlegen', 30, Y).move_to(point(0, -2.7)), .48)
        for a, yy, f in zip(ans, ys, [.55, .69, .87]): self._c7_in(fit(a, 5.6).move_to(point(3.6, yy)), f)

    # ============================================================ 40 SLAR und SAR
    def v_e40_geometry(self):
        gy = -1.5; A = point(-5.6, 2.1); fo = point(-5.6, gy); N = point(-4.3, gy); F = point(-1.0, gy); T = point(-2.3, gy)
        apex = A + point(.15, -.15)
        self.a(Create(line(point(-6.6, gy), point(-.2, gy), MUTED)), FadeIn(c7_front_plane(A, .8)), t=1.0)
        self.a(FadeIn(txt('Flugrichtung: in die Bildebene', 20, MUTED).move_to(point(-3.3, 2.8))), t=.6)
        g = stack([txt('SLAR: Side Looking Airborne Radar', 30, X), txt('blickt quer zur Flugrichtung', 28), txt('seitlich auf einen Bodenstreifen', 28),
                   txt('Einfallwinkel θ: gegen die Senkrechte', 26, Y), txt('Abbildungsstreifen: Nah- bis Fernbereich', 26, GREEN),
                   txt('Auslassungszone: nicht abgebildet', 26, Z), txt('schematisch, nicht maßstäblich', 22, MUTED)], RIGHT * 3.6, .38, 5.4)
        self._c7_in(g[0], .12)
        self.cue(.17); fan = Polygon(apex, N, F, color=X, fill_color=X, fill_opacity=.12, stroke_width=2); self.a(FadeIn(fan), FadeIn(g[1], shift=UP * .1), t=1.0)
        self._c7_in(g[2], .23)
        self.cue(.35); self.a(Create(DashedLine(A + DOWN * .25, fo, color=MUTED, stroke_width=2)), FadeIn(txt('Höhe', 22, MUTED).rotate(PI / 2).move_to(point(-6.0, .3))), t=.9)
        self.cue(.41); ang = np.arctan2(T[1] - apex[1], T[0] - apex[0])
        sll = txt('Schrägentfernung', 22, Y).rotate(ang).move_to((apex + T) / 2 + .32 * point(np.sin(ang), -np.cos(ang)))
        self.a(Create(line(apex, T, Y, 4)), FadeIn(Dot(T, radius=.07, color=Y)), FadeIn(sll), t=1.0)
        gr = c7_span(fo + DOWN * .45, T + DOWN * .45, txt('Bodenentfernung', 22, GREEN), GREEN); self.a(GrowFromCenter(gr), t=.9)
        self.cue(.56); a2 = np.arctan2(apex[1] - T[1], apex[0] - T[0]); am = (PI / 2 + a2) / 2
        self.a(Create(DashedLine(T, T + UP * 1.3, color=FG, stroke_width=2)), Create(Arc(radius=.75, start_angle=PI / 2, angle=a2 - PI / 2, arc_center=T, color=Y, stroke_width=3)),
               FadeIn(eq(r'\theta', 30, Y).move_to(T + 1.05 * point(np.cos(am), np.sin(am)))), t=1.0)
        self._c7_in(g[3], .63)
        self.cue(.73); sw = c7_span(N + DOWN * .45, F + DOWN * .45, txt('Streifenbreite', 22, GREEN), GREEN)
        self.a(FadeOut(gr), Create(line(N, F, GREEN, 7)), t=.8); self.a(GrowFromCenter(sw), FadeIn(g[4], shift=UP * .1), t=.9)
        self.cue(.81); self.a(FadeIn(Dot(N, radius=.08, color=Y)), FadeIn(Dot(F, radius=.08, color=Y)),
                              FadeIn(txt('Nahbereich', 22, Y).move_to(point(N[0], -2.75))), FadeIn(txt('Fernbereich', 22, Y).move_to(point(F[0], -2.75))), t=1.0)
        self.cue(.91); self.a(Create(line(fo, N, Z, 7)), FadeIn(txt('Auslassungszone', 22, Z).move_to(point(-5.0, -3.2))), FadeIn(g[5], shift=UP * .1), t=1.0)
        self._c7_in(g[6], .95)

    def v_e40_azimuth(self):
        x0 = -5.7; half = 8 * DEGREES; L = 5.0
        def beam(y): return c7_wedge(point(x0 + .4, y), 0, half, L, X, .15, 2)
        pl = plane().scale(.17).move_to(point(x0, -2.3)); b = beam(-2.3)
        fa = arrow(point(-6.4, -2.6), point(-6.4, -1.4), MUTED)
        self.a(FadeIn(pl), FadeIn(b), GrowArrow(fa), FadeIn(txt('Flug', 20, MUTED).next_to(fa, UP, buff=.1)), t=1.0)
        g = stack([txt('Jeder Puls: eine Bildzeile', 28), txt('Bild entsteht Zeile für Zeile', 28), txt('Strahl: Fächer mit Halbwertsbreite', 28, X),
                   txt('Nahbereich: Ziele getrennt', 28, GREEN), txt('Fernbereich: Ziele verschmelzen', 28, Z), txt('Auflösung in Flugrichtung hängt ab von', 26),
                   txt('Schrägentfernung und Halbwertsbreite', 26, Y), txt('begrenzt das reale Seitensichtradar', 24, MUTED)], RIGHT * 3.5, .32, 5.6)
        self._c7_in(g[0], .08)
        ys = np.arange(-2.3, 1.81, .2)
        rows = VGroup(*[line(point(-4.4, y), point(-.4, y), MUTED, 2).set_stroke(opacity=0) for y in ys]); self.add(rows)
        def upd(m, al):
            y = -2.3 + al * 4.1; pl.move_to(point(x0, y)); b.become(beam(y))
            for r, yy in zip(rows, ys): r.set_stroke(opacity=.45 if yy <= y + 1e-6 else 0)
        self.cue(.10); self.a(UpdateFromAlphaFunc(VGroup(pl, b, rows), upd, rate_func=linear), FadeIn(g[1], shift=UP * .1, run_time=1.0), t=9.0)
        self.cue(.28); self.a(FadeOut(rows), pl.animate.move_to(point(x0, .9)), Transform(b, beam(.9)), t=1.2)
        self.cue(.33); ap = point(x0 + .4, .9)
        hw = VGroup(Arc(radius=1.0, start_angle=-half, angle=2 * half, arc_center=ap, color=Y, stroke_width=3), txt('Halbwertsbreite', 20, Y).move_to(ap + point(1.3, .55)))
        self.a(Create(hw[0]), FadeIn(hw[1]), FadeIn(g[2], shift=UP * .1), t=1.0)
        self.cue(.44)
        wl = VGroup()
        for xx in [-3.8, -.7]:
            w = (xx - ap[0]) * np.tan(half); wl.add(line(point(xx, .9 - w), point(xx, .9 + w), Y, 3)); self.a(Create(wl[-1]), t=.6)
        tg = [point(-3.8, -.3), point(-3.8, -.9), point(-.7, -.3), point(-.7, -.9)]
        dots = VGroup(*[Dot(p, radius=.09, color=MUTED) for p in tg])
        def sweep(y0, y1, t):
            def f(m, al):
                y = y0 + (y1 - y0) * al; pl.move_to(point(x0, y)); b.become(beam(y))
                for d, p in zip(dots, tg):
                    v = p - point(x0 + .4, y); d.set_color(Y if abs(np.arctan2(v[1], v[0])) <= half else MUTED)
            self.a(UpdateFromAlphaFunc(VGroup(pl, b, dots), f, rate_func=smooth), t=t)
        self.cue(.50); self.a(FadeOut(wl), FadeOut(hw), FadeIn(dots[0]), FadeIn(dots[1]), t=.6); sweep(.9, -1.4, 3.5)
        self.a(FadeIn(txt('getrennt', 22, GREEN).move_to(point(-3.8, -1.55))), FadeIn(g[3], shift=UP * .1), t=.8)
        self.cue(.62); self.a(FadeIn(dots[2]), FadeIn(dots[3]), t=.6); sweep(-1.4, .3, 2.5); sweep(.3, -.6, 2.0)
        self.a(Create(Ellipse(width=.55, height=1.05, color=Z, stroke_width=3).move_to(point(-.7, -.6))), FadeIn(txt('verschmelzen', 22, Z).move_to(point(-.9, -1.55))), FadeIn(g[4], shift=UP * .1), t=.9)
        self._c7_in(g[5], .76); self._c7_in(g[6], .80); self._c7_in(g[7], .93)

    def v_e40_sar(self):
        gy = -.5; py = 1.9; T = point(-3.6, gy); xs = [-5.4, -4.5, -3.6, -2.7, -1.8]
        left = VGroup(line(point(-6.4, gy), point(-.6, gy), MUTED), DashedLine(point(-6.4, py), point(-.6, py), color=GRID, stroke_width=2),
                      Dot(T, radius=.1, color=Z), txt('Ziel', 22, Z).next_to(T, DOWN, buff=.15), txt('Flugweg', 20, MUTED).move_to(point(-5.9, py - .4)))
        pl = plane().scale(.13).rotate(-PI / 2).move_to(point(-6.2, py))
        self.a(FadeIn(left), FadeIn(pl), t=1.0)
        g = stack([txt('Ziel: feinere Auflösung in Flugrichtung', 24, MUTED), txt('SAR: Synthetic Aperture Radar', 30, X), txt('Ziel bleibt lange im Strahl', 28),
                   txt('Mehrfachmessungen entlang des Flugwegs', 26), txt('kohärent ausgewertet, mit Phase', 28, GREEN), txt('Antenne künstlich vergrößert', 28),
                   txt('Apertur: Weg von erster bis letzter Beobachtung', 24, Y), txt('zwei Empfänger, Abstand: Baseline', 26), txt('Prinzipbild, kein exaktes Rechenmodell', 22, MUTED)], RIGHT * 3.6, .3, 5.6)
        self._c7_in(g[0], .02); self._c7_in(g[1], .12)
        self.cue(.19); self.a(pl.animate.move_to(point(xs[0], py)), FadeIn(g[2], shift=UP * .1), t=1.0)
        rays = VGroup(); ghosts = VGroup()
        for i, x in enumerate(xs):
            P = point(x, py)
            if i: self.a(pl.animate(rate_func=linear).move_to(P), t=1.1)
            w = c7_wedge(P + DOWN * .2, -PI / 2, 40 * DEGREES, 3.0, X, .12, 2); ray = line(P + DOWN * .2, T, X, 2)
            self.a(FadeIn(w), Create(ray), t=.7); self.a(FadeOut(w), t=.4)
            gh = pl.copy().set_opacity(.3); ghosts.add(gh); self.add(gh); rays.add(ray)
            if i == 2: self.a(FadeIn(g[3], shift=UP * .1), t=.6)
        self.a(pl.animate(rate_func=linear).move_to(point(-.9, py)), t=1.0)
        self.cue(.39); self.a(Indicate(rays, color=GREEN, scale_factor=1.0), FadeIn(g[4], shift=UP * .1), t=1.2)
        self._c7_in(g[5], .47)
        self.cue(.53); ap = c7_span(point(xs[0], 2.4), point(xs[-1], 2.4), txt('synthetische Apertur', 22, Y), Y, side=UP)
        self.a(GrowFromCenter(ap), FadeIn(g[6], shift=UP * .1), t=1.0)
        self.cue(.69); self.a(FadeOut(VGroup(left, pl, rays, ghosts, ap)), t=1.0)
        sp = c7_side_plane(point(-3.6, 1.6), 1.0); R1 = point(-4.3, 1.62); R2 = point(-2.9, 1.62)
        terr = path([point(-6.4, -2.4), point(-5.2, -2.2), point(-4.3, -2.5), point(-3.2, -2.0), point(-2.2, -2.45), point(-1.3, -2.2), point(-.6, -2.4)], MUTED, 3)
        G = point(-2.2, -2.45)
        self.a(FadeIn(sp), Create(terr), t=1.0)
        tw = Arrow(point(-3.6, 1.3), G + point(-.1, .15), buff=0, color=X, stroke_width=4, max_tip_length_to_length_ratio=.08)
        self.a(GrowArrow(tw), FadeIn(txt('Sendewelle', 22, X).move_to(point(-4.6, -.6))), t=1.0)
        rw = [Arrow(G + point(0, .15), R + DOWN * .1, buff=0, color=GREEN, stroke_width=3, max_tip_length_to_length_ratio=.07) for R in (R1, R2)]
        self.a(*[GrowArrow(a) for a in rw], *[FadeIn(Dot(R, radius=.09, color=Y)) for R in (R1, R2)], FadeIn(txt('Empfangswellen', 22, GREEN).move_to(point(-1.3, -.4))), t=1.0)
        self.cue(.80); bl = c7_span(point(R1[0], 2.45), point(R2[0], 2.45), txt('Baseline', 22, Y), Y, side=UP); self.a(GrowFromCenter(bl), FadeIn(g[7], shift=UP * .1), t=1.0)
        self._c7_in(g[8], .92)

    def v_e40_doppler(self):
        x0 = -5.0; T = point(-1.6, 0.); y0, y1 = -2.6, 2.4; zy = 1.7
        def X2(y): return y + 3.6
        def k(y): d = T - point(x0, y); return d[1] / np.linalg.norm(d)
        fa = arrow(point(-6.4, -2.6), point(-6.4, -1.4), MUTED)
        self.a(FadeIn(Dot(T, radius=.11, color=Y)), FadeIn(txt('Bodenziel', 22, Y).next_to(T, DOWN, buff=.2)), GrowArrow(fa), FadeIn(txt('Flug', 20, MUTED).next_to(fa, UP, buff=.1)), t=1.0)
        ax = VGroup(line(point(X2(y0), zy), point(X2(y1) + .15, zy), MUTED, 2), line(point(X2(y0), zy - 1.0), point(X2(y0), zy + 1.0), MUTED, 2),
                    txt('+', 26, GREEN).move_to(point(X2(y0) - .25, zy + .6)), txt('−', 26, Z).move_to(point(X2(y0) - .25, zy - .6)),
                    txt('Dopplerfrequenz', 22).move_to(point(3.5, 2.85)), txt('Zeit', 20, MUTED).move_to(point(X2(y1) + .15, zy - .25)))
        self.a(FadeIn(ax), t=.8)
        self._c7_in(txt('Doppler → Einzelmessungen korrelieren', 24, MUTED).move_to(point(3.5, .25)), .05)
        pl = plane().scale(.17).move_to(point(x0, y0)); los = DashedLine(point(x0, y0), T, color=GRID, stroke_width=2)
        vr = Arrow(ORIGIN, RIGHT, buff=0); vl = eq('v', 28); curve = VMobject(color=Y, stroke_width=4)
        def build(y):
            P = point(x0, y); u = normalize(T - P); kk = k(y); s = 1 if kk >= 0 else -1; Lr = max(abs(1.4 * kk), .06); col = GREEN if kk >= 0 else Z
            pl.move_to(P); los.become(DashedLine(P, T, color=GRID, stroke_width=2))
            vr.become(Arrow(P, P + u * Lr * s, buff=0, color=col, stroke_width=5, max_tip_length_to_length_ratio=.3)).set_opacity(0 if abs(kk) < .04 else 1)
            vl.become(eq('v', 28, col).move_to(P + u * (Lr + .3) * s + point(0, .0))).set_opacity(0 if abs(kk) < .04 else 1)
            ys = np.linspace(y0, y, max(2, int((y - y0) * 30)))
            curve.set_points_as_corners([point(X2(q), zy + k(q)) for q in ys])
        build(y0)
        def move(ya, yb, t): self.a(UpdateFromAlphaFunc(VGroup(pl, los, vr, vl, curve), lambda m, al: build(ya + (yb - ya) * al), rate_func=linear), t=t)
        self.cue(.12); self.a(FadeIn(pl), Create(los), t=.8); self.add(curve)
        self.cue(.18); self.add(vr, vl); move(y0, -1.4, 6.0)
        self._c7_in(eq(r"f'_{\mathrm{an}}=f\,\frac{c}{c-v}", 38, GREEN).move_to(point(2.0, -.65)), .29)
        self.a(FadeIn(txt('Annäherung', 22, GREEN).move_to(point(2.0, -1.45))), t=.6)
        self.cue(.37); move(-1.4, 1.2, 5.5)
        self._c7_in(eq(r"f'_{\mathrm{ab}}=f\,\frac{c}{c+v}", 38, Z).move_to(point(5.0, -.65)), .45)
        self.a(FadeIn(txt('Entfernung', 22, Z).move_to(point(5.0, -1.45))), t=.6)
        self.cue(.53); move(1.2, y1, 4.0)
        self.cue(.61); qa = VGroup(Dot(point(X2(0), zy), radius=.08, color=Y), txt('querab', 20, Y).move_to(point(X2(0), zy - .35)))
        self.a(FadeIn(qa), Create(DashedLine(point(-6.0, 0), point(-2.0, 0), color=Y, stroke_width=2)), FadeIn(txt('querab: radiale Geschwindigkeit null', 24).move_to(point(3.5, -2.0))), t=1.0)
        self._c7_in(txt('Verlauf verrät die Lage entlang der Flugrichtung', 24, Y).move_to(point(3.5, -2.5)), .67)
        self._c7_in(fit(txt('vereinfachte Näherung · Beispiel: AN/UPD-6, Goodyear 1971', 20, MUTED), 6).move_to(point(3.5, -2.95)), .80)

    def v_e40_slant_ground(self):
        R = point(-6.0, 1.6); gy = -1.0; h = R[1] - gy; xs = [-5.0, -4.1, -3.2, -2.3, -1.4]
        rs = [np.hypot(x - R[0], h) for x in xs]
        self.a(Create(line(point(-6.6, gy), point(-.3, gy), MUTED)), FadeIn(c7_front_plane(R, .6)), t=1.0)
        sax = line(point(-5.4, R[1]), point(-.4, R[1]), Y, 2); gax = line(point(-6.0, -1.9), point(-.4, -1.9), GREEN, 2)
        g = stack([txt('Radar misst Schrägentfernungen', 28), txt('Slant Range Image: direkt gemessen', 26, Y), txt('Ground Range Image: auf Boden umgerechnet', 26, GREEN),
                   txt('fünf Ziele, gleicher Bodenabstand', 26), txt('Nahbereich: Schrägentfernung ändert sich wenig', 24, Z), txt('Fernbereich: fast wie die Bodenentfernung', 24),
                   txt('Schrägbild staucht den Nahbereich', 28, Y), txt('steiler Blick → radiale Bodenauflösung schlechter', 24, Z)], RIGHT * 3.6, .32, 5.6)
        self._c7_in(g[0], .02)
        self.cue(.08); self.a(Create(sax), FadeIn(txt('Slant Range Image', 22, Y).move_to(point(-4.3, R[1] - .35))), FadeIn(g[1], shift=UP * .1), t=1.0)
        self.cue(.18); self.a(Create(gax), FadeIn(txt('Ground Range Image', 22, GREEN).move_to(point(-3.2, -2.75))), FadeIn(g[2], shift=UP * .1), t=1.0)
        self.cue(.35); tg = VGroup(*[Dot(point(x, gy), radius=.09, color=FG) for x in xs]); self.a(LaggedStart(*[FadeIn(d, scale=1.5) for d in tg], lag_ratio=.3), FadeIn(g[3], shift=UP * .1), t=1.6)
        self.a(*[FadeIn(line(point(x, -1.75), point(x, -2.05), GREEN, 3)) for x in xs], t=.8)
        rays = VGroup(*[line(R + DOWN * .1, point(x, gy), X, 1.5).set_stroke(opacity=.5) for x in xs]); self.a(Create(rays), t=1.0)
        self.cue(.41); arcs = VGroup(); ticks = VGroup()
        for x, r in zip(xs, rs):
            a0 = np.arctan2(gy - R[1], x - R[0]); arcs.add(DashedVMobject(Arc(radius=r, start_angle=a0, angle=-a0, arc_center=R, color=Y, stroke_width=2), num_dashes=24))
            ticks.add(line(point(R[0] + r, R[1] - .15), point(R[0] + r, R[1] + .15), Y, 3))
        for a, tk in zip(arcs, ticks): self.a(Create(a), FadeIn(tk), t=.9)
        self.cue(.46); nr = c7_span(point(R[0] + rs[0], R[1] + .35), point(R[0] + rs[1], R[1] + .35), txt('klein', 20, Z), Z, UP, .05)
        self.a(GrowFromCenter(nr), FadeIn(g[4], shift=UP * .1), t=1.0)
        self.cue(.60); fr = c7_span(point(R[0] + rs[3], R[1] + .35), point(R[0] + rs[4], R[1] + .35), txt('fast gleich', 20, GREEN), GREEN, UP, .05)
        self.a(GrowFromCenter(fr), FadeIn(g[5], shift=UP * .1), t=1.0)
        self.cue(.73); self.a(Indicate(VGroup(ticks[0], ticks[1], ticks[2]), color=Z), FadeIn(g[6], shift=UP * .1), t=1.2)
        self._c7_in(g[7], .83)

    def _c7_shadow_parts(self, R, gy, f, p, b):
        """Mountain (front foot f, peak p, back foot b), lit flank and shadow region behind the peak."""
        d = p - R; hit = p + d * ((gy - p[1]) / d[1])
        mtn = Polygon(point(f, gy), p, point(b, gy), color=MUTED, fill_color=MUTED, fill_opacity=.3, stroke_width=3)
        lit = line(point(f, gy), p, Y, 6)
        sh = Polygon(p, point(b, gy), hit, color=GRID, fill_color=BG, fill_opacity=.9, stroke_width=0)
        graze = DashedLine(R, hit, color=Z, stroke_width=2)
        span = c7_span(point(b, gy - .3), point(hit[0], gy - .3), txt('Schatten', 20, Z), Z, buff=.05)
        return mtn, lit, sh, graze, span, hit
    def v_e40_shadow(self):
        R = point(-6.2, 2.6); gy = -2.0
        self.a(Create(line(point(-6.6, gy), point(-.3, gy), MUTED)), FadeIn(c7_front_plane(R, .55)), t=1.0)
        g = stack([txt('Höhenunterschiede → geometrische Verzerrungen', 24, MUTED), txt('1  Radarschatten', 32, Z), txt('zugewandte Seite: beleuchtet', 26, Y),
                   txt('hinter dem Gipfel: kein Echo', 26), txt('im Bild dunkel', 26, MUTED), txt('Länge: Berghöhe und Blickwinkel', 26),
                   txt('Fernbereich: flacher → längere Schatten', 26, GREEN), txt('Schattenmodell: Beleuchtung · Wellenfront ·', 22, MUTED),
                   txt('Verzerrung · Schatten, lokaler Einfallwinkel', 22, MUTED)], RIGHT * 3.6, .3, 5.6)
        self._c7_in(g[0], .02); self._c7_in(g[1], .10)
        mtn, lit, sh, graze, span, hit = self._c7_shadow_parts(R, gy, -5.0, point(-4.5, -.8), -4.0)
        self.cue(.15); self.a(FadeIn(mtn), t=.8)
        rays = VGroup(*[line(R + DOWN * .1, q, X, 1.5).set_stroke(opacity=.6) for q in [point(-5.3, gy), point(-4.85, -1.55), point(-4.6, -1.0)]])
        self.a(Create(rays), Create(lit), FadeIn(g[2], shift=UP * .1), t=1.2)
        self.cue(.26); self.a(Create(graze), FadeIn(sh), t=1.2); self.a(GrowFromCenter(span), FadeIn(g[3], shift=UP * .1), t=.9)
        strip_y = -2.85
        def strip(parts):
            segs = VGroup(Rectangle(width=6.0, height=.3, color=MUTED, fill_color=MUTED, fill_opacity=.35, stroke_width=1).move_to(point(-3.4, strip_y)))
            for f, p, b, hx in parts:
                segs.add(Rectangle(width=p[0] - f, height=.3, color=Y, fill_color=Y, fill_opacity=.8, stroke_width=0).move_to(point((f + p[0]) / 2, strip_y)))
                segs.add(Rectangle(width=hx - p[0], height=.3, color=BG, fill_color=BG, fill_opacity=1, stroke_width=0).move_to(point((p[0] + hx) / 2, strip_y)))
            return segs
        self.cue(.39); st = strip([(-5.0, point(-4.5, -.8), -4.0, hit[0])])
        self.a(FadeIn(st), FadeIn(txt('Bild', 20, MUTED).move_to(point(-6.4 + .05, strip_y + .4))), FadeIn(g[4], shift=UP * .1), t=1.0)
        self._c7_in(g[5], .51)
        m2, l2, s2, gr2, sp2, hit2 = self._c7_shadow_parts(R, gy, -2.6, point(-2.1, -.8), -1.6)
        self.cue(.67); self.a(FadeIn(m2), t=.8); self.a(Create(l2), Create(gr2), FadeIn(s2), t=1.2)
        self.a(GrowFromCenter(sp2), Transform(st, strip([(-5.0, point(-4.5, -.8), -4.0, hit[0]), (-2.6, point(-2.1, -.8), -1.6, hit2[0])])), FadeIn(g[6], shift=UP * .1), t=1.0)
        self.cue(.78); self.a(FadeIn(g[7], shift=UP * .1), FadeIn(g[8], shift=UP * .1), t=1.0)

    def v_e40_layover(self):
        R = point(-6.3, 1.2); gy = -1.8; h = R[1] - gy; iy = -2.6
        def img(q): return R[0] + np.sqrt(max(0, np.linalg.norm(q - R) ** 2 - h ** 2))
        def arc_to_ground(q, col):
            a0 = np.arctan2(q[1] - R[1], q[0] - R[0]); xg = img(q); a1 = np.arctan2(gy - R[1], xg - R[0])
            return DashedVMobject(Arc(radius=np.linalg.norm(q - R), start_angle=a0, angle=a1 - a0, arc_center=R, color=col, stroke_width=2), num_dashes=10)
        def tick(x, s, col, dx=0.):
            return VGroup(line(point(x, iy - .15), point(x, iy + .15), col, 3), txt(s, 20, col).move_to(point(x + dx, iy - .4)))
        self.a(Create(line(point(-6.6, gy), point(-.3, gy), MUTED)), FadeIn(c7_front_plane(R, .55)), Create(line(point(-6.0, iy), point(-.4, iy), MUTED, 2)),
               FadeIn(txt('Bildachse', 20, MUTED).move_to(point(-5.5, iy + .3))), t=1.0)
        g = stack([txt('2  Verlagerung des Gipfels', 30, Y), txt('Radar sortiert nach Schrägentfernung', 26), txt('Gipfel erscheint zum Radar hin verschoben', 26),
                   txt('abhängig von Geländehöhe und Blickwinkel', 24, MUTED), txt('3  Layover: steile, zugewandte Flanke', 30, Z), txt('Weg zur Spitze kürzer als zum Fuß', 26),
                   txt('Spitze erscheint vor dem Fuß', 26, Z), txt('Schatten · Verlagerung · Layover', 28, GREEN), txt('sind zu unterscheiden', 24, MUTED)], RIGHT * 3.6, .3, 5.6)
        self._c7_in(g[0], .02)
        F1 = point(-3.4, gy); P1 = point(-2.2, -1.0); B1 = point(-1.0, gy)
        m1 = Polygon(F1, P1, B1, color=MUTED, fill_color=MUTED, fill_opacity=.3, stroke_width=3); self.a(FadeIn(m1), t=.8)
        self.cue(.08); r1 = VGroup(line(R + DOWN * .1, F1, X, 1.5), line(R + DOWN * .1, P1, X, 1.5)).set_stroke(opacity=.6); self.a(Create(r1), FadeIn(g[1], shift=UP * .1), t=1.0)
        self.cue(.14); a1 = VGroup(arc_to_ground(F1, GREEN), arc_to_ground(P1, Y)); self.a(Create(a1), t=1.4)
        t1 = VGroup(tick(img(F1), 'Fuß', GREEN, -.2), tick(img(P1), 'Gipfel', Y, .25)); true1 = DashedLine(P1, point(P1[0], iy), color=MUTED, stroke_width=2)
        self.a(FadeIn(t1), Create(true1), t=1.0)
        sh = Arrow(point(P1[0], iy + .45), point(img(P1), iy + .45), buff=0, color=Z, stroke_width=4, max_tip_length_to_length_ratio=.35)
        vl = txt('verlagert', 20, Z).next_to(sh, RIGHT, buff=.15); self.a(GrowArrow(sh), FadeIn(vl), FadeIn(g[2], shift=UP * .1), t=1.0)
        self._c7_in(g[3], .31)
        self.cue(.42); self.a(FadeOut(VGroup(m1, r1, a1, t1, true1, sh, vl)), t=.8)
        F2 = point(-3.2, gy); P2 = point(-2.9, .2); B2 = point(-1.6, gy)
        m2 = Polygon(F2, P2, B2, color=MUTED, fill_color=MUTED, fill_opacity=.3, stroke_width=3)
        self.a(FadeIn(m2), Create(line(F2, P2, Z, 5)), FadeIn(g[4], shift=UP * .1), t=1.0)
        self.cue(.52); r2 = VGroup(line(R + DOWN * .1, F2, GREEN, 2.5), line(R + DOWN * .1, P2, Y, 2.5)); self.a(Create(r2), t=1.0)
        self.a(FadeIn(c7_mix(('t', r'r_{\mathrm{Spitze}}<r_{\mathrm{Fu\ss}}', 30, Y)).move_to(point(-4.3, 2.4))), FadeIn(g[5], shift=UP * .1), t=.9)
        self.cue(.65); a2 = VGroup(arc_to_ground(F2, GREEN), arc_to_ground(P2, Y)); self.a(Create(a2), t=1.4)
        self.a(FadeIn(tick(img(F2), 'Fuß', GREEN)), FadeIn(tick(img(P2), 'Spitze', Y)), FadeIn(g[6], shift=UP * .1), t=1.0)
        self.cue(.74); lo = txt('Layover', 40, Z).move_to(point(-1.6, .9)); self.a(Write(lo), t=1.0)
        self.cue(.83); self.a(FadeIn(g[7], shift=UP * .1), t=.8)
        self._c7_in(g[8], .95)

    def v_e40_incidence(self):
        d = normalize(point(1, -1)); back = -d
        pts = [point(-6.4, -1.3), point(-5.0, -1.3), point(-3.7, 0.), point(-2.7, 0.), point(-.5, -1.4)]
        self.a(Create(path(pts, MUTED, 4)), t=1.2)
        segs = [(pts[0], pts[1]), (pts[1], pts[2]), (pts[2], pts[3]), (pts[3], pts[4])]
        def nrm(a, b): v = b - a; return normalize(point(-v[1], v[0]))
        cosv = [max(0., float(np.dot(nrm(a, b), back))) for a, b in segs]
        g = stack([txt('Helligkeit: Material und lokaler Auftreffwinkel', 24), txt('lokaler Einfallwinkel: Strahl ↔ Flächennormale', 24, Y),
                   txt('zugewandter Hang: klein → hell', 26), txt('ebener Boden: nominal, mittel', 26), txt('abgewandter Hang: groß → dunkel', 26),
                   txt('gleiches Material, andere Neigung', 26, GREEN), txt('→ unterschiedlich starke Rückstreuung', 26, GREEN), txt('heller ≠ automatisch anderes Material', 26, Z)], RIGHT * 3.6, .32, 5.6)
        self._c7_in(g[0], .02)
        hits = [(a + b) / 2 for a, b in segs]
        rays = VGroup(*[Arrow(hp - d * 1.6, hp, buff=0, color=X, stroke_width=3, max_tip_length_to_length_ratio=.15) for hp in hits])
        self.cue(.06); self.a(LaggedStart(*[GrowArrow(r) for r in rays], lag_ratio=.25), FadeIn(txt('Radarstrahlen', 20, X).move_to(point(-5.4, 1.1))), t=1.6)
        def mark(i, col):
            a, b = segs[i]; hp = hits[i]; n = nrm(a, b)
            an = np.arctan2(n[1], n[0]); ab = np.arctan2(back[1], back[0])
            return VGroup(DashedLine(hp, hp + n * 1.0, color=FG, stroke_width=2), Arc(radius=.5, start_angle=an, angle=ab - an, arc_center=hp, color=col, stroke_width=3))
        self.cue(.18); self.a(Create(mark(0, Y)), FadeIn(g[1], shift=UP * .1), t=1.0)
        sy = -2.45
        def cell(i, lab, col):
            a, b = segs[i]; w = b[0] - a[0]
            r = Rectangle(width=w, height=.4, color=MUTED, fill_color=FG, fill_opacity=.85 * cosv[i] ** 1.5, stroke_width=1).move_to(point((a[0] + b[0]) / 2, sy))
            return VGroup(r, txt(lab, 20, col).move_to(point((a[0] + b[0]) / 2, sy - .45)))
        self.cue(.33); self.a(Create(mark(1, Y)), Indicate(rays[1], color=Y), FadeIn(g[2], shift=UP * .1), t=1.0)
        self.cue(.43); self.a(FadeIn(cell(1, 'hell', Y)), FadeIn(txt('Radarbild', 20, MUTED).move_to(point(-5.7, sy + .45))), t=.9)
        self.cue(.52); self.a(FadeIn(cell(0, 'nominal', MUTED)), FadeIn(cell(2, 'nominal', MUTED)), Create(mark(2, MUTED)), FadeIn(g[3], shift=UP * .1), t=1.0)
        self.cue(.59); self.a(Create(mark(3, Z)), FadeIn(cell(3, 'dunkel', Z)), FadeIn(g[4], shift=UP * .1), t=1.0)
        self._c7_in(g[5], .76); self._c7_in(g[6], .80); self._c7_in(g[7], .87)

    def v_e40_curvature_snr(self):
        C = point(-3.5, -9.0); Re = 7.5; R = point(-5.6, .9)
        earth_arc = Arc(radius=Re, start_angle=PI / 2 + 23 * DEGREES, angle=-46 * DEGREES, arc_center=C, color=MUTED, stroke_width=4)
        self.a(Create(earth_arc), FadeIn(c7_front_plane(R, .55)), t=1.2)
        g = stack([txt('1  Erdkrümmung', 30, X), txt('große Entfernung: keine Ebene', 26), txt('Normale und Einfallwinkel ändern sich', 26),
                   txt('flacher Boden angenommen → Abbildungsfehler', 24, Z), txt('2  Signalstärke', 30, Y)], point(3.6, 1.45), .3, 5.6)
        self._c7_in(g[0], .06); self._c7_in(g[1], .09)
        def sp(deg): return C + Re * point(np.cos(deg * DEGREES), np.sin(deg * DEGREES))
        Pn, Pf = sp(100), sp(74)
        flat = DashedLine(point(-6.4, Pn[1]), point(-.4, Pn[1]), color=GRID, stroke_width=2)
        self.cue(.12); self.a(Create(flat), FadeIn(txt('Ebene?', 20, MUTED).move_to(point(-6.1, Pn[1] + .25))), t=.9)
        rays = VGroup(line(R + DOWN * .1, Pn, X, 2), line(R + DOWN * .1, Pf, X, 2))
        self.cue(.21); self.a(Create(rays), *[FadeIn(Dot(p, radius=.08, color=Y)) for p in (Pn, Pf)], t=1.0)
        nn = VGroup(*[Arrow(p, p + normalize(p - C) * 1.0, buff=0, color=GREEN, stroke_width=3, max_tip_length_to_length_ratio=.2) for p in (Pn, Pf)])
        self.a(*[GrowArrow(a) for a in nn], FadeIn(g[2], shift=UP * .1), t=1.0)
        self.cue(.30); vf = DashedLine(Pf, Pf + UP * 1.0, color=Z, stroke_width=2)
        an = np.arctan2(*(normalize(Pf - C)[[1, 0]])); arc = Arc(radius=.6, start_angle=an, angle=PI / 2 - an, arc_center=Pf, color=Z, stroke_width=3)
        self.a(Create(vf), Create(arc), t=1.0)
        self.cue(.37); self.a(FadeIn(g[3], shift=UP * .1), FadeIn(txt('Normale bei flacher Annahme', 20, Z).move_to(point(-1.1, Pf[1] + 1.55))), t=.9)
        self._c7_in(g[4], .46)
        src = R + DOWN * .1
        self.cue(.49); self._c7_wave(Pn, src, Y, 1.4, .25, sw=4); self._c7_wave(Pf, src, Y, 1.8, .2, sw=2, op=.35)
        ox, oy = .9, -3.0
        axs = VGroup(Arrow(point(ox, oy), point(6.1, oy), buff=0, color=MUTED, stroke_width=3, max_tip_length_to_length_ratio=.04),
                     Arrow(point(ox, oy), point(ox, -.55), buff=0, color=MUTED, stroke_width=3, max_tip_length_to_length_ratio=.1),
                     txt('SNR', 22, Y).move_to(point(ox - .45, -.75)), txt('Entfernung', 20, MUTED).move_to(point(5.3, oy - .25)))
        self.cue(.57); self.a(FadeIn(axs), t=.8)
        def snr(x): return oy + .25 + 2.1 / (1 + ((x - 1.2) / 1.7) ** 2)
        cv = FunctionGraph(snr, x_range=[1.2, 5.8], color=Y, stroke_width=4)
        self.a(Create(cv), t=1.6)
        self.a(FadeIn(Dot(point(1.6, snr(1.6)), radius=.08, color=Y)), FadeIn(txt('nah', 20, Y).move_to(point(1.95, snr(1.6) + .2))),
               FadeIn(Dot(point(5.2, snr(5.2)), radius=.08, color=Y)), FadeIn(txt('fern', 20, Y).move_to(point(5.2, snr(5.2) + .3))), t=.9)
        self.cue(.76); self.a(FadeIn(txt('Signal-to-Noise Ratio', 22).move_to(point(4.1, -.85))), t=.8)
        self.a(FadeIn(txt('Signal- / Rauschleistung', 20, MUTED).move_to(point(4.1, -1.25))), t=.7)
        self.cue(.94); self.a(Indicate(cv, color=Z, scale_factor=1.0), t=1.2)

    def v_e40_quiz(self):
        qs = [txt('1  Bergspitze vor dem Fuß: welcher Effekt?', 28), txt('2  Warum verbessert SAR die Auflösung?', 28), txt('3  Radiale Bodenauflösung: wo schlechter?', 28)]
        ans = [txt('Layover: steile, zugewandte Hänge', 30, GREEN), txt('kohärent: lange synthetische Apertur', 30, GREEN), txt('im Nahbereich (steiler Blick)', 30, GREEN)]
        ys = [1.6, .1, -1.4]
        for q, yy, f in zip(qs, ys, [.04, .24, .34]): self._c7_in(fit(q, 6.4).move_to(point(-3.2, yy)), f)
        self._c7_in(txt('Pause: erst selbst überlegen', 30, Y).move_to(point(0, -2.7)), .46)
        for a, yy, f in zip(ans, ys, [.53, .66, .86]): self._c7_in(fit(a, 5.6).move_to(point(3.6, yy)), f)

    def v_e40_finale(self):
        names = ['Grundlagen', 'Barometrie', 'Kreisel', 'INS', 'Flugnavigation', 'Funk / GNSS', 'Radar']
        pos = [point(-4.65, 1.6), point(-1.55, 1.6), point(1.55, 1.6), point(4.65, 1.6), point(-3.1, .1), point(0, .1), point(3.1, .1)]
        cols = [X, X, X, X, X, X, Y]
        boxes = [c7_box(f'{i + 1}  {n}', p, 2.6, .8, c, 26) for i, (n, p, c) in enumerate(zip(names, pos, cols))]
        links = [arrow(pos[i] + RIGHT * 1.32, pos[i + 1] + LEFT * 1.32, MUTED) for i in (0, 1, 2, 4, 5)]
        elbow = VGroup(path([pos[3] + DOWN * .42, point(4.65, .85), point(-3.1, .85)], MUTED, 4), arrow(point(-3.1, .85), pos[4] + UP * .42, MUTED))
        self._c7_in(boxes[0], .22, .8)
        cues = [.31, .33, .37, .40, .48, .58]
        steps = [links[0], links[1], links[2], elbow, links[3], links[4]]
        for i, (f, st) in enumerate(zip(cues, steps)):
            self.cue(f); self.a(Create(st) if st is elbow else GrowArrow(st), FadeIn(boxes[i + 1], shift=UP * .1), t=.7)
        self.cue(.61); self.a(boxes[6][0].animate.set_fill(Y, .25), Indicate(boxes[6], color=Y, scale_factor=1.12), t=1.2)
        self.cue(.70); self.a(FadeIn(txt('Messen · Modellieren · Navigieren', 40, Y).move_to(point(0, -1.3)), shift=UP * .1), t=1.2)
        self.cue(.80); self.a(Write(txt('Danke fürs Zuschauen!', 50, GREEN).move_to(point(0, -2.35))), t=1.5)
        self._c7_in(txt('Viel Erfolg bei der Prüfung!', 28, MUTED).move_to(point(0, -3.05)), .88)
