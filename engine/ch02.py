"""Chapter 2: Barometrie. Visual methods v_<visual> for the scenes in videos/02_*/."""
from common import *

# ---------- chapter helpers (module level, so they never clash with other chapter mixins) ----------
def isa_p(h): return 1013.25*((288-6.5*h)/288)**5.255      # h in km -> hPa (lecture notes)
def isa_rho(h): return 1.2255*((288-6.5*h)/288)**4.255     # h in km -> kg/m^3
def dv(a): return point(np.cos(a),np.sin(a))
def frac_dir(f): return dv(PI/2-f*TAU)                     # clockwise fraction of a turn from 12 o'clock

def dial(c,r=1.,col=X,n=12,sw=3):
    g=VGroup(Circle(radius=r,color=col,stroke_width=sw).move_to(c))
    for a in np.linspace(0,TAU,n,endpoint=False): g.add(line(c+.80*r*dv(a),c+.93*r*dv(a),MUTED,2))
    return g
def hand(c,f,l,col=Y,sw=5): return Line(c,c+l*frac_dir(f),color=col,stroke_width=sw)

def capsule(c,w,h,col=Y,waves=5,amp=.07):
    xs=np.linspace(-w/2,w/2,70); s=lambda x:amp*np.sin(waves*TAU*(x+w/2)/w)
    return Polygon(*[c+point(x,h/2+s(x)) for x in xs],*[c+point(x,-h/2-s(x)) for x in xs[::-1]],color=col,fill_color=col,fill_opacity=.25,stroke_width=3)

def side_plane(c,s=1.,col=FG):
    p=lambda x,y:c+s*point(x,y)
    body=Polygon(p(-1,.02),p(-.78,.14),p(.6,.14),p(.95,.02),p(.62,-.12),p(-.78,-.1),color=col,fill_color=col,fill_opacity=.25,stroke_width=3)
    fin=Polygon(p(-.95,.07),p(-1.1,.5),p(-.9,.5),p(-.62,.14),color=Y,fill_color=Y,fill_opacity=.3,stroke_width=3)
    wing=Polygon(p(-.2,-.02),p(.25,-.02),p(.02,-.32),p(-.14,-.32),color=X,fill_color=X,fill_opacity=.3,stroke_width=3)
    return VGroup(fin,body,wing)

def gas(box,n,seed=1,speed=1.,cols=None,r=.05):
    """Dots bouncing inside the (possibly animated) rectangle box."""
    rng=np.random.default_rng(seed); cols=cols or [X]*n; dots=VGroup()
    for i in range(n):
        d=Dot(radius=r,color=cols[i]).move_to(box.get_center()+point(rng.uniform(-.42,.42)*box.width,rng.uniform(-.42,.42)*box.height))
        a=rng.uniform(0,TAU); d.vel=np.array([np.cos(a),np.sin(a)])*rng.uniform(.6,1.2); dots.add(d)
    dots.speed=speed
    def upd(m,dt):
        l,rr=box.get_left()[0]+2*r,box.get_right()[0]-2*r; b,t=box.get_bottom()[1]+2*r,box.get_top()[1]-2*r
        for d in m:
            q=d.get_center()+np.array([d.vel[0],d.vel[1],0])*dt*m.speed
            if q[0]<l or q[0]>rr: d.vel[0]*=-1; q[0]=min(max(q[0],l),rr)
            if q[1]<b or q[1]>t: d.vel[1]*=-1; q[1]=min(max(q[1],b),t)
            d.move_to(q)
    dots.add_updater(upd); return dots

def tm(s,size=26,color=FG):
    """Text with inline LaTeX between $...$ (plain Text shows underscores literally)."""
    g=VGroup()
    for i,part in enumerate(s.split('$')):
        if part.strip(): g.add(MathTex(part,font_size=size*1.25,color=color) if i%2 else Text(part.strip(),font_size=size,color=color))
    return g.arrange(RIGHT,buff=.12)
def axes(c,xr,yr,xl,yl):
    return Axes(x_range=xr,y_range=yr,x_length=xl,y_length=yl,tips=False,axis_config={'color':MUTED,'stroke_width':2,'include_ticks':True,'tick_size':.05}).move_to(c)
def xlabels(ax,vals,size=19,fmt=str):
    return VGroup(*[txt(fmt(v),size,MUTED).next_to(ax.c2p(v,ax.y_range[0]),DOWN,buff=.12) for v in vals])
def ylabels(ax,vals,size=19,fmt=str):
    return VGroup(*[txt(fmt(v),size,MUTED).next_to(ax.c2p(ax.x_range[0],v),LEFT,buff=.12) for v in vals])
def lookup(ax,x,y,col=Y):
    """Dashed path x-axis -> curve point -> y-axis (reading a value off a curve)."""
    x0,y0=ax.x_range[0],ax.y_range[0]
    return VGroup(DashedLine(ax.c2p(x,y0),ax.c2p(x,y),color=col,dash_length=.09),DashedLine(ax.c2p(x,y),ax.c2p(x0,y),color=col,dash_length=.09),Dot(ax.c2p(x,y),color=col,radius=.07))

def ps_parts():
    """Pitot-static schematic after the lecture figure: pitot -> ASI, static port -> ASI, VSI, altimeter."""
    A,V,H=point(-3.4,1.45),point(0,1.45),point(3.4,1.45); r=.72
    yA=1.45-np.sqrt(r*r-.35**2)
    d=dict(A=A,V=V,H=H,r=r)
    d['dials']=VGroup(dial(A,r,Z),dial(V,r,GREEN),dial(H,r,Y))
    d['needles']=VGroup(hand(A,.32,.55,FG,4),hand(V,.85,.55,FG,4),hand(H,.12,.55,FG,4))
    d['names']=VGroup(*[txt(s,22).move_to(c+UP*1.0) for s,c in zip(['Fahrtmesser','Variometer','Höhenmesser'],[A,V,H])])
    tube=Polygon(point(-6.75,-.19),point(-5.2,-.19),point(-5.2,-.41),point(-6.75,-.41),color=Z,fill_color=Z,fill_opacity=.2,stroke_width=3)
    heat=path([point(-6.45+.12*i,-.24 if i%2 else -.36) for i in range(9)],Y,2)
    drain=Dot(point(-5.5,-.41),radius=.05,color=FG)
    d['probe']=VGroup(tube,heat,drain,txt('Pitotrohr',20,Z).move_to(point(-5.95,.15)),txt('Heizung · Ablauf',17,MUTED).move_to(point(-5.95,-.78)))
    d['pitot_line']=path([point(-5.2,-.3),point(-3.75,-.3),point(-3.75,yA)],Z,6)
    d['port']=VGroup(Square(.5,color=X,fill_color=X,fill_opacity=.2).move_to(point(6.1,-1.5)),Dot(point(6.1,-1.5),radius=.08,color=FG),txt('Static Port',20,X).move_to(point(6.1,-2.05)))
    d['static_main']=path([point(5.85,-1.5),point(-3.05,-1.5),point(-3.05,yA)],X,6)
    d['static_v']=path([point(0,-1.5),point(0,1.45-r)],X,6)
    d['static_h']=path([point(3.4,-1.5),point(3.4,1.45-r)],X,6)
    d['alt']=VGroup(Circle(radius=.33,color=X,stroke_width=3).move_to(point(5.2,-.35)),DashedLine(point(5.2,-.68),point(5.2,-1.5),color=X,dash_length=.08),txt('alternative statische Quelle',17,MUTED).move_to(point(5.05,.22)))
    return d

class Ch02:
    def _b2_show(self,m,f,t=.9):
        self.cue(f); self.a(FadeIn(m,shift=UP*.1),t=t)

    # ================= 07 Normalatmosphäre =================
    def v_baro_air_column(self):
        g0,c=-2.7,-3.5; rng=np.random.default_rng(4)
        ground=line(point(-6.3,g0),point(-.7,g0),MUTED,4); col=Rectangle(width=3.4,height=5.5,color=GRID,stroke_width=2).move_to(point(c,g0+2.75))
        dots=VGroup()
        for k in range(11):
            n=int(round(26*np.exp(-.32*k)))
            for _ in range(n): dots.add(Dot(point(c+rng.uniform(-1.6,1.6),g0+.05+k*.5+rng.uniform(0,.45)),radius=.04,color=X))
        self.a(Create(ground),Create(col),t=.9); self.a(LaggedStart(*[FadeIn(d) for d in dots],lag_ratio=.01),t=1.8)
        self.add(txt('Luftsäule (schematisch)',21,MUTED).next_to(col,UP,buff=.08))
        h=ValueTracker(0.); pl=side_plane(point(c,g0+.5),.55)
        def y_of(v): return g0+.5+v*.55
        pl.add_updater(lambda m:m.move_to(point(c,y_of(h.get_value()))))
        read=always_redraw(lambda:txt(f'p ≈ {isa_p(h.get_value()):.0f} hPa',24,Y).next_to(pl,RIGHT,buff=.25))
        self.cue(.12); self.a(FadeIn(pl),FadeIn(read))
        self.cue(.22); self.play(h.animate.set_value(8),run_time=5); self.elapsed+=5
        self.steps([txt('Instrument misst: Druck',31),txt('höher → weniger Luft darüber',27),txt('Druck → Höhe braucht ein Modell',27,Y),txt('gleiches Modell für alle',27),txt('ICAO-Normalatmosphäre',33,GREEN)],pos=RIGHT*3.3,start=.30,end=.86)

    def v_baro_gas_law(self):
        box=Rectangle(width=2.6,height=2.6,color=X,stroke_width=4).move_to(point(-4.3,-.4))
        self.a(Create(box),t=.8); dots=gas(box,36,2,1.0); self.a(FadeIn(dots),t=.6)
        lab=txt('Luft',24,X).next_to(box,UP,buff=.15); self.add(lab)
        self.steps([eq(r'p=\rho R T',58),txt('p: absoluter Druck',26),txt('ρ: Dichte',26),txt('T: absolute Temperatur [K]',26),eq(r'R_{\rm Luft}=287{,}058\ \mathrm{J\,kg^{-1}K^{-1}}',32,MUTED)],pos=RIGHT*3.3,start=.08,end=.55)
        self.cue(.66); warm=txt('wärmer, gleicher Druck',24,Z).next_to(box,DOWN,buff=.25); self.a(FadeIn(warm),FadeOut(lab),t=.6)
        tgt=Rectangle(width=4.0,height=2.6,color=Z,stroke_width=4).move_to(point(-3.6,-.4)); dots.speed=1.6
        for d in dots: d.set_color(Z)
        self.play(Transform(box,tgt),warm.animate.next_to(tgt,DOWN,buff=.25),run_time=2.2); self.elapsed+=2.2
        self.a(FadeIn(txt('gleiche Teilchenzahl → ρ kleiner',26,Y).move_to(point(-3.6,1.55))),t=.8)

    def v_baro_air_parcel(self):
        c=point(-3.6,-.3); slab=Rectangle(width=3.0,height=1.0,color=X,fill_color=X,fill_opacity=.25).move_to(c)
        self.a(Create(slab)); S=txt('Fläche S',22,X).next_to(slab,UP,buff=.08).shift(RIGHT*.8)
        br=Brace(slab,RIGHT,color=MUTED); dh=eq(r'\mathrm dH',30).next_to(br,RIGHT,buff=.1); self.a(FadeIn(S),GrowFromCenter(br),FadeIn(dh))
        xl=c[0]-.85; bot=slab.get_bottom()[1]; top=slab.get_top()[1]
        up=arrow(point(xl,bot-1.4),point(xl,bot),GREEN); dn=arrow(point(xl,top+1.4),point(xl,top),Z); cm=Dot(c,color=FG); wt=arrow(c,c+DOWN*1.55,Y)
        self.cue(.15); self.a(GrowArrow(up),FadeIn(eq(r'pS',32,GREEN).next_to(up,LEFT,buff=.12)),t=.8)
        self.cue(.22); self.a(GrowArrow(dn),FadeIn(eq(r'(p+\mathrm dp)S',32,Z).next_to(dn,LEFT,buff=.12)),t=.8)
        self.cue(.30); self.a(FadeIn(cm),GrowArrow(wt),FadeIn(eq(r'g\,\mathrm dm',32,Y).next_to(wt.get_end(),RIGHT,buff=.12)),t=.8)
        g=self.steps([eq(r'pS=(p+\mathrm dp)S+g\,\mathrm dm',38),eq(r'\mathrm dm=\rho S\,\mathrm dH',40),txt('S kürzt sich heraus',26,MUTED),eq(r'\mathrm dp=-\rho g\,\mathrm dH',48,GREEN),txt('Höhe ↑  →  Druck ↓',30,Y)],pos=RIGHT*3.3,start=.38,end=.86)
        self.a(Create(SurroundingRectangle(g[3],color=GREEN,buff=.12)),t=.6)

    def v_baro_exp_decay(self):
        ax=axes(point(-3.8,-.3),[0,1.1,.5],[0,4.2,1],4.4,4.8); self.a(Create(ax),t=1)
        self.add(eq('p',30).next_to(ax.x_axis,RIGHT,buff=.1),eq('H',30).next_to(ax.y_axis,UP,buff=.1))
        g=self.steps([eq(r'\rho=\frac{p}{RT}',40),eq(r'\mathrm dp=-\frac{p}{RT}\,g\,\mathrm dH',38),eq(r'\frac{\mathrm dp}{p}=-\frac{g}{RT}\,\mathrm dH',42,GREEN),eq(r'p(H)=p_A\exp\!\left(-\frac{g(H-H_A)}{RT_A}\right)',34,Y),txt('gleiche Stufe → gleicher Faktor',26,MUTED)],pos=RIGHT*3.2,start=.08,end=.80)
        self.cue(.84); k=.36
        curve=ax.plot_parametric_curve(lambda t:np.array([np.exp(-k*t),t,0]),t_range=[0,4.2],color=Y,stroke_width=5); self.a(Create(curve),t=1.6)
        for i in range(4):
            p0=ax.c2p(np.exp(-k*i),i); p1=ax.c2p(np.exp(-k*(i+1)),i+1)
            self.a(Create(DashedLine(p0,ax.c2p(np.exp(-k*i),i+1),color=MUTED,dash_length=.06)),Create(DashedLine(ax.c2p(np.exp(-k*i),i+1),p1,color=GREEN,dash_length=.06)),t=.35)

    def v_baro_lapse_rate(self):
        ax=axes(point(-3.8,-.3),[0,10,2],[0,8,2],4.4,4.8); self.a(Create(ax),t=1)
        self.add(eq('T',30).next_to(ax.x_axis,RIGHT,buff=.1),eq('H',30).next_to(ax.y_axis,UP,buff=.1))
        A=ax.c2p(8,1); B=ax.c2p(3,7); ln=line(A,B,X,5)
        self.cue(.20); self.a(Create(ln),FadeIn(Dot(A,color=Y)),FadeIn(eq(r'(T_A,H_A)',28,Y).next_to(A,RIGHT,buff=.1)),t=1.2)
        p=ax.c2p(6,3.4); q=ax.c2p(4.5,3.4); r_=ax.c2p(4.5,5.2)
        self.a(Create(line(p,q,MUTED,2)),Create(line(q,r_,MUTED,2)),FadeIn(eq(r'\nu<0',30,GREEN).next_to(q,LEFT,buff=.1)),t=.8)
        g=self.steps([eq(r'p(H)=p_A\exp\!\left(-\frac{g}{R}\int_{H_A}^{H}\frac{\mathrm dh}{T(h)}\right)',32),eq(r'T(H)=T_A+\nu(H-H_A)',38,X),eq(r'p(H)=p_A\left(1+\frac{\nu(H-H_A)}{T_A}\right)^{-g/(R\nu)}',34,GREEN),txt('ν in K/m · Troposphäre: ν < 0',25),txt('g ≈ konstant · passender T-Verlauf',23,MUTED)],pos=RIGHT*3.2,start=.10,end=.86)
        self.a(Create(SurroundingRectangle(g[2],color=GREEN,buff=.1)),t=.6)

    def v_baro_isa_values(self):
        rows=[('Temperatur am Meeresspiegel',r'15\,^\circ\mathrm C=288{,}15\ \mathrm K'),('Luftdruck am Meeresspiegel',r'1013{,}25\ \mathrm{hPa}'),('Luftdichte am Meeresspiegel',r'1{,}2255\ \mathrm{kg/m^3}'),('Temperaturgradient (Troposphäre)',r'-6{,}5\ \mathrm{K/km}'),('Fallbeschleunigung',r'9{,}80665\ \mathrm{m/s^2}'),('Relative Feuchte',r'0\,\%'),('Sauerstoffanteil',r'20{,}9\,\%')]
        ys=[1.98-.63*i for i in range(7)]
        self.a(FadeIn(txt('Größe',26,MUTED).move_to(point(-3.2,2.6))),FadeIn(txt('Referenzwert',26,MUTED).move_to(point(3.0,2.6))),Create(line(point(-6.3,2.37),point(6.3,2.37),MUTED,2)),t=.7)
        bar=RoundedRectangle(width=12.7,height=.55,corner_radius=.1,stroke_width=0,fill_color=X,fill_opacity=.18).move_to(point(0,ys[0])); self.add(bar)
        for i,(a,b) in enumerate(rows):
            self.cue(.12+.085*i); col=[Y,X,GREEN,Z,FG,MUTED,MUTED][i]
            self.a(bar.animate.move_to(point(0,ys[i])),FadeIn(fit(txt(a,25),5.8).move_to(point(-6.1,ys[i]),aligned_edge=LEFT)),FadeIn(eq(b,34,col).move_to(point(1.0,ys[i]),aligned_edge=LEFT)),t=.75)
        self.cue(.84); self.a(FadeOut(bar),FadeIn(txt('Vereinbartes Modell · die reale Atmosphäre kann abweichen',27,Y).move_to(point(0,-2.85))),t=.9)

    def v_baro_isa_curve(self):
        ax=self._b2_ph()
        g=self.steps([eq(r't(h)=15-6{,}5\,h\quad[^\circ\mathrm C]',36),eq(r'p(h)=1013{,}25\left(\frac{288-6{,}5h}{288}\right)^{5{,}255}',33,X),eq(r'\rho(h)=1{,}2255\left(\frac{288-6{,}5h}{288}\right)^{4{,}255}',33,GREEN),txt('h in km · 288 K und Exponenten gerundet',22,MUTED)],pos=RIGHT*3.3+UP*.55,start=.06,end=.45)
        self.cue(.48); cur=ax.plot_parametric_curve(lambda h:np.array([isa_p(h),h,0]),t_range=[0,11],color=X,stroke_width=5)
        self.a(Create(cur),t=2.6); self.a(FadeIn(Dot(ax.c2p(1013.25,0),color=X)),FadeIn(Dot(ax.c2p(226.17,11),color=Y)),FadeIn(txt('1013,25 hPa',19,X).next_to(ax.c2p(1013.25,0),UP,buff=.3).shift(RIGHT*.45)),t=.6)
        self.cue(.58); self.a(Create(DashedLine(ax.c2p(1013.25,0),ax.c2p(226.17,11),color=MUTED,dash_length=.1)),FadeIn(txt('linear wäre so',19,MUTED).move_to(ax.c2p(780,6.6))),t=1)
        self.cue(.70); self.a(FadeIn(txt('≈ 226 hPa',20,Y).next_to(ax.c2p(226.17,11),RIGHT,buff=.15).shift(DOWN*.32)),t=.6)
        g2=eq(r'h=11\ \mathrm{km}:\ t\approx-56{,}5\,^\circ\mathrm C,\ p\approx226{,}17\ \mathrm{hPa}',29,Y).next_to(g,DOWN,aligned_edge=LEFT,buff=.4); self.a(FadeIn(g2),t=.8)
        self.cue(.80); self.a(Create(DashedLine(ax.c2p(0,11),ax.c2p(1100,11),color=Z,dash_length=.08)),FadeIn(txt('Tropopause ≈ 11 km',19,Z).move_to(ax.c2p(780,11.45))),t=.8)
        self.cue(.90); self.a(FadeIn(txt('Tabelle bis 12 km: nur fortgesetzt',22,MUTED).next_to(g2,DOWN,aligned_edge=LEFT,buff=.3)),t=.7)

    def v_baro_exponents(self):
        ax=axes(point(-3.6,-.05),[0,1,.25],[0,11,1],4.6,4.6); self.a(Create(ax),t=1)
        self.add(xlabels(ax,[0,.5,1],17,lambda v:str(v).replace('.',',')),ylabels(ax,[0,5,10],17),txt('Verhältnis zum Bodenwert',19,MUTED).next_to(ax.x_axis,DOWN,buff=.42),txt('h [km]',19,MUTED).next_to(ax.c2p(0,11),UP,buff=.1))
        g=self.steps([eq(r'-\frac{g}{R\nu}=\frac{9{,}80665}{287{,}058\cdot0{,}0065}',36),eq(r'\approx5{,}256\ \to\ 5{,}255',40,Y),eq(r'\frac{288-6{,}5h}{288}=\frac{T}{T_0}',36),eq(r'\rho=\frac{p}{RT}\ \propto\ \frac{(T/T_0)^{5{,}255}}{(T/T_0)^{1}}=(T/T_0)^{4{,}255}',30,GREEN),txt('Dichte sinkt langsamer: Luft wird kälter',24,MUTED)],pos=RIGHT*3.3,start=.08,end=.74)
        self.cue(.76); cp=ax.plot_parametric_curve(lambda h:np.array([isa_p(h)/1013.25,h,0]),t_range=[0,11],color=X,stroke_width=5); cr=ax.plot_parametric_curve(lambda h:np.array([isa_rho(h)/1.2255,h,0]),t_range=[0,11],color=GREEN,stroke_width=5)
        self.a(Create(cp),FadeIn(eq(r'p/p_0',28,X).move_to(ax.c2p(.13,9.6))),t=1.4); self.a(Create(cr),FadeIn(eq(r'\rho/\rho_0',28,GREEN).move_to(ax.c2p(.55,9.6))),t=1.4)

    def v_baro_isa_quiz(self):
        g=self.steps([eq(r'h=2\ \mathrm{km}:\quad t=\,?\qquad p=\,?',46),txt('Pause: selbst rechnen',30,Y),eq(r't=15-6{,}5\cdot2=2\,^\circ\mathrm C',42,GREEN),eq(r'\frac{288-13}{288}=\frac{275}{288}\approx0{,}9549',40),eq(r'p\approx1013{,}25\cdot0{,}9549^{5{,}255}\approx1013{,}25\cdot0{,}7845\approx795\ \mathrm{hPa}',34,GREEN),txt('ISA-Tabelle: 794,88 hPa · rund ein Fünftel weniger als am Boden',26,MUTED)],pos=ORIGIN+UP*.2,width=12,gap=.38,start=.07,end=.84)
        self.a(Create(SurroundingRectangle(g[4],color=GREEN,buff=.12)),t=.6)

    # ================= 08 Druckhöhe und Dichtehöhe =================
    def _b2_ph(self,c=point(-3.6,-.15),xl=4.8,yl=4.9,nums=True):
        ax=axes(c,[0,1100,250],[0,12,1],xl,yl); self.a(Create(ax),t=1)
        lab=[txt('p [hPa]',19,MUTED).next_to(ax.c2p(1100,0),RIGHT,buff=.12),txt('h [km]',20,MUTED).next_to(ax.c2p(0,12),UP,buff=.1)]
        if nums: lab+=[xlabels(ax,[250,500,750,1000],17),ylabels(ax,[0,5,10],17)]
        self.add(*lab); return ax

    def v_baro_real_vs_isa(self):
        ax=self._b2_ph(nums=False)
        isa=ax.plot_parametric_curve(lambda h:np.array([isa_p(h),h,0]),t_range=[0,11.5],color=X,stroke_width=5)
        real=ax.plot_parametric_curve(lambda h:np.array([isa_p(.82*h)*1.02,h,0]),t_range=[0,11.5],color=GREEN,stroke_width=5)
        self.cue(.10); self.a(Create(isa),FadeIn(txt('ISA',22,X).move_to(ax.c2p(330,10.8))),t=1.4)
        self.cue(.40); self.a(Create(real),FadeIn(txt('Tageskurve (schematisch)',20,GREEN).move_to(ax.c2p(800,9.2))),t=1.6)
        def inv(f,p):
            lo,hi=0,12
            for _ in range(40):
                m=(lo+hi)/2; lo,hi=(m,hi) if f(m)>p else (lo,m)
            return lo
        pm=600; h1=inv(isa_p,pm); h2=inv(lambda h:isa_p(.82*h)*1.02,pm)
        self.cue(.55); self.a(Create(DashedLine(ax.c2p(pm,0),ax.c2p(pm,h2),color=Y,dash_length=.09)),FadeIn(txt('gemessener Druck',19,Y).next_to(ax.c2p(pm,0),DOWN,buff=.12)),t=.9)
        for h,col in [(h1,X),(h2,GREEN)]: self.a(FadeIn(Dot(ax.c2p(pm,h),color=col)),Create(DashedLine(ax.c2p(pm,h),ax.c2p(0,h),color=col,dash_length=.09)),t=.6)
        self.steps([txt('kalibriert: ICAO-Normalatmosphäre',27),txt('real: wärmer oder kälter,',26),txt('anderer Bodendruck',26),txt('gleicher Druck → andere Höhe',28,Y),txt('Druckhöhe  ·  Dichtehöhe',32,GREEN)],pos=RIGHT*3.4,start=.62,end=.88)

    def v_baro_pa_lookup(self):
        ax=self._b2_ph(); cur=ax.plot_parametric_curve(lambda h:np.array([isa_p(h),h,0]),t_range=[0,12],color=X,stroke_width=5); self.a(Create(cur),t=1.4)
        self.steps([txt('Pressure Altitude (PA)',33,X),txt('ISA-Höhe, deren Druck dem',26),txt('gemessenen statischen Druck entspricht',26)],pos=RIGHT*3.35+UP*1.4,start=.06,end=.22)
        self.cue(.28); x=700.99; pt=Dot(ax.c2p(x,0),color=Y,radius=.09); self.a(FadeIn(pt),FadeIn(txt('700,99 hPa',19,Y).next_to(ax.c2p(x,1.2),RIGHT,buff=.1)),t=.7)
        self.a(pt.animate.move_to(ax.c2p(x,3)),Create(DashedLine(ax.c2p(x,0),ax.c2p(x,3),color=Y,dash_length=.09)),t=1.3)
        self.a(pt.animate.move_to(ax.c2p(0,3)),Create(DashedLine(ax.c2p(x,3),ax.c2p(0,3),color=Y,dash_length=.09)),t=1.3)
        self.a(FadeIn(txt('PA = 3 km',24,Y).next_to(ax.c2p(0,3),RIGHT,buff=.15).shift(UP*.25)),t=.6)
        self.steps([eq(r'700{,}99\ \mathrm{hPa}\ \to\ 3000\ \mathrm m',36,Y),txt('keine geometrische Höhe',25,MUTED),txt('Höhenmesser auf 1013,25 hPa → PA',25,GREEN)],pos=RIGHT*3.35+DOWN*1.4,start=.45,end=.85)

    def v_baro_pa_formula(self):
        g=self.steps([eq(r'\frac{p}{1013{,}25}=\left(1-\frac{0{,}0065\,h}{288}\right)^{5{,}255}\qquad h\ \text{in m}',33),eq(r'\left(\frac{p}{1013{,}25}\right)^{1/5{,}255}=1-\frac{0{,}0065\,h}{288},\qquad\frac{1}{5{,}255}\approx0{,}1903',32),eq(r'\frac{288}{0{,}0065}\approx44308\ \mathrm m',34,Y),eq(r'H_{\rm PA}\approx44308\left[1-\left(\frac{p}{1013{,}25\ \mathrm{hPa}}\right)^{0{,}1903}\right]\ \mathrm m',36,GREEN),txt('Faktor 44,308 → Ergebnis in km   ·   1 m ≈ 3,28083 ft',25,MUTED)],pos=DOWN*.25,width=12.2,gap=.3,start=.08,end=.82)
        self.a(Create(SurroundingRectangle(g[3],color=GREEN,buff=.14)),t=.7); self.cue(.9); self.a(Indicate(g[4],color=Y,scale_factor=1.06),t=1)

    def v_baro_pa_example(self):
        ax=axes(point(-3.5,-.3),[850,1050,50],[0,1.2,.2],4.8,4.8); self.a(Create(ax),t=1)
        self.add(xlabels(ax,[900,1000],17),ylabels(ax,[0,.5,1],17,lambda v:str(v).replace('.',',')),txt('p [hPa]',19,MUTED).next_to(ax.c2p(1050,0),RIGHT,buff=.12),txt('h [km]',20,MUTED).next_to(ax.c2p(850,1.2),UP,buff=.1))
        cur=ax.plot_parametric_curve(lambda h:np.array([isa_p(h),h,0]),t_range=[0,1.2],color=X,stroke_width=5); self.a(Create(cur),t=1.2)
        self.cue(.12); lk=lookup(ax,933,.6903); self.a(Create(lk[0]),FadeIn(txt('933 hPa',19,Y).next_to(ax.c2p(933,0),DOWN,buff=.12)),t=.9); self.a(FadeIn(lk[2]),Create(lk[1]),t=.9)
        self.steps([eq(r'\frac{933}{1013{,}25}\approx0{,}9208',38),eq(r'0{,}9208^{0{,}1903}\approx0{,}9844',38),eq(r'h=44{,}308\,(1-0{,}9844)\ \mathrm{km}',36),eq(r'h\approx0{,}6903\ \mathrm{km}=690{,}3\ \mathrm m',36,Y),eq(r'\approx2265\ \mathrm{ft}',46,GREEN),txt('Standardbedingungen angenommen',24,MUTED)],pos=RIGHT*3.3,start=.22,end=.80)
        self.cue(.84); self.a(FadeIn(txt('≈ 2265 ft',22,GREEN).next_to(ax.c2p(850,.6903),RIGHT,buff=.15).shift(UP*.22)),t=.7)

    def v_baro_da_lookup(self):
        ax=axes(point(-3.6,-.15),[.3,1.3,.25],[0,12,1],4.8,4.9); self.a(Create(ax),t=1)
        self.add(xlabels(ax,[.5,1.0],17,lambda v:f'{v:.1f}'.replace('.',',')),ylabels(ax,[0,5,10],17),eq(r'\rho\ [\mathrm{kg/m^3}]',22,MUTED).next_to(ax.c2p(1.3,0),RIGHT,buff=.1),txt('h [km]',20,MUTED).next_to(ax.c2p(.3,12),UP,buff=.1))
        cur=ax.plot_parametric_curve(lambda h:np.array([isa_rho(h),h,0]),t_range=[0,12],color=GREEN,stroke_width=5); self.a(Create(cur),FadeIn(txt('ISA-Dichte',21,GREEN).move_to(ax.c2p(.62,10.5))),t=1.4)
        self.steps([txt('Density Altitude (DA)',33,GREEN),eq(r'\rho_{\rm ISA}(H_{\rm DA})=\rho_{\rm real}',40),txt('nach der Höhe auflösen',25,MUTED)],pos=RIGHT*3.35+UP*1.5,start=.06,end=.30)
        self.cue(.38); r=isa_rho(3.6); lk=lookup(ax,r,3.6); self.a(Create(lk[0]),FadeIn(eq(r'\rho_{\rm real}',26,Y).next_to(ax.c2p(r,0),DOWN,buff=.12)),t=.9); self.a(FadeIn(lk[2]),Create(lk[1]),FadeIn(eq(r'H_{\rm DA}',26,Y).next_to(ax.c2p(.3,3.6),RIGHT,buff=.12).shift(UP*.25)),t=.9)
        self.steps([txt('Auftrieb · Widerstand',27),txt('Triebwerksleistung · Steigfähigkeit',26),txt('hohe DA: wie in größerer ISA-Höhe',25,Y)],pos=RIGHT*3.35+DOWN*1.4,start=.62,end=.86)

    def v_baro_da_temperature(self):
        bc=Rectangle(width=1.7,height=1.8,color=X,stroke_width=4).move_to(point(-5.1,1.15)); bw=Rectangle(width=2.6,height=1.8,color=Z,stroke_width=4).move_to(point(-2.25,1.15))
        self.a(Create(bc),Create(bw),t=.9); dc=gas(bc,30,5,.8,[X]*30); dw=gas(bw,30,6,1.4,[Z]*30); self.a(FadeIn(dc),FadeIn(dw),t=.6)
        self.add(txt('kalt',23,X).next_to(bc,UP,buff=.1),txt('warm',23,Z).next_to(bw,UP,buff=.1),txt('gleiches p · gleiche Teilchenzahl',20,MUTED).move_to(point(-3.6,-.05)))
        self.steps([eq(r'\rho=\frac{p}{RT}',46),txt('gleiches p, wärmer → ρ kleiner',27,Z),txt('warm: DA über PA',30,Z),txt('kalt: DA unter PA',30,X)],pos=RIGHT*3.3+UP*.9,start=.08,end=.45)
        rows=[('1800',r'1{,}0272'),('2000',r'1{,}0068'),('2200',r'0{,}9867')]
        hdr=VGroup(txt('h [m]',20,MUTED).move_to(point(-5.0,-.75)),txt('ρ [kg/m³]',20,MUTED).move_to(point(-2.4,-.75)))
        self.cue(.55); self.a(FadeIn(hdr),Create(line(point(-6.2,-1.0),point(-1.2,-1.0),MUTED,2)),t=.6); tab=VGroup()
        for i,(h,r) in enumerate(rows): tab.add(VGroup(txt(h,26).move_to(point(-5.0,-1.4-.55*i)),eq(r,32).move_to(point(-2.4,-1.4-.55*i))))
        self.a(LaggedStart(*[FadeIn(t) for t in tab],lag_ratio=.3),t=1.2)
        self.cue(.70); hl=SurroundingRectangle(tab[1],color=GREEN,buff=.12); self.a(Create(hl),tab[1].animate.set_color(GREEN),t=.8)
        self._b2_show(eq(r'\rho=1{,}0068\ \mathrm{kg/m^3}\ \Rightarrow\ \mathrm{DA}=2000\ \mathrm m',32,GREEN).move_to(point(3.3,-1.9)),.76)

    def v_baro_da_shortcut(self):
        f=eq(r'\mathrm{DA}=\mathrm{PA}\,\frac{\rho_h}{\rho_0}',60).move_to(point(-3.2,1.3)); self.a(Write(f),t=1.2)
        self._b2_show(txt('stark vereinfachte Lehrnotation',25,MUTED).next_to(f,DOWN,buff=.3),.10)
        self._b2_show(txt('dimensionsrichtig: liefert eine Höhe',25).move_to(point(-3.2,-.45)),.22)
        self._b2_show(eq(r'\mathrm{PA}=0\ \Rightarrow\ \mathrm{DA}=0\ \ \text{(immer?)}',38,Z).move_to(point(-3.2,-1.35)),.42)
        self.cue(.60); cr=Cross(f,stroke_color=Z,stroke_width=6,scale_factor=1.1); self.a(Create(cr),t=.8)
        d=eq(r'\rho_{\rm ISA}(H_{\rm DA})=\rho_{\rm real}',50,GREEN).move_to(point(3.4,.9)); self.cue(.70); self.a(FadeIn(d),t=.9); self.a(Create(SurroundingRectangle(d,color=GREEN,buff=.18)),t=.6)
        self._b2_show(txt('Definition statt Abkürzung',30,GREEN).move_to(point(3.4,-.3)),.86)

    def v_baro_aneroid(self):
        c=point(-3.6,-1.6); D=point(-3.6,1.3); s=ValueTracker(0.)
        house=RoundedRectangle(width=4.6,height=5.4,corner_radius=.2,color=GRID,stroke_width=3).move_to(point(-3.6,-.15))
        sc=Arc(radius=1.25,start_angle=PI*.85,angle=-PI*.7,arc_center=D,color=MUTED,stroke_width=3)
        ticks=VGroup(*[line(D+1.12*dv(a),D+1.3*dv(a),MUTED,2) for a in np.linspace(PI*.85,PI*.15,8)])
        self.a(Create(house),Create(sc),Create(ticks),t=1)
        hh=lambda:.55+.5*s.get_value(); top=lambda:c[1]+hh()/2+.07; bot=lambda:c[1]-hh()/2-.07
        ang=lambda:PI*.78-PI*.56*s.get_value(); k=lambda:.5*(1-.6*s.get_value())
        cap=always_redraw(lambda:capsule(c,2.4,hh(),Y))
        rod=always_redraw(lambda:line(point(-3.6,top()),point(-3.6,top()+.9),FG,4))
        nd=always_redraw(lambda:Line(D,D+1.15*dv(ang()),color=GREEN,stroke_width=5))
        link=always_redraw(lambda:line(point(-3.6,top()+.9),D+.4*dv(ang()+PI),MUTED,3))
        arrs=always_redraw(lambda:VGroup(*[arrow(point(x,top()+.05+k()),point(x,top()),X) for x in [-4.45,-2.75]],*[arrow(point(x,bot()-.05-k()*.6),point(x,bot()),X) for x in [-4.45,-2.75]]))
        self.a(FadeIn(cap),t=.8); self.add(txt('Aneroiddose',21,Y).move_to(point(-3.6,-2.6)))
        self.cue(.15); self.a(Create(rod),Create(link),Create(nd),FadeIn(Dot(D,color=GREEN)),t=1)
        self.cue(.30); self.a(FadeIn(arrs),t=.6)
        self.steps([txt('Aneroiddose',34,Y),txt('weitgehend evakuiert, verformbar',26),txt('Membran: Kupfer-Beryllium',26),txt('Elastizität + Feder halten dagegen',25)],pos=RIGHT*3.3+UP*1.0,start=.12,end=.40)
        lab=txt('p außen ↓',26,X).move_to(point(-5.05,.05)); self.cue(.46); self.a(FadeIn(lab),t=.5)
        self.play(s.animate.set_value(1),run_time=3); self.elapsed+=3
        self._b2_show(txt('p außen ↓ → Dose dehnt sich → Zeiger',25,GREEN).move_to(point(3.3,-1.3)),.62)
        self.cue(.74); self.a(Transform(lab,txt('p außen ↑',26,X).move_to(point(-5.05,.05))),t=.5); self.play(s.animate.set_value(.2),run_time=2.5); self.elapsed+=2.5
        self._b2_show(txt('Höhenmesser · Fahrtmesser · Variometer',25,MUTED).move_to(point(3.3,-2.2)),.86)

    def v_baro_pa_quiz(self):
        g=self.steps([eq(r'p_s=954{,}59\ \mathrm{hPa}',48),txt('Welche Druckhöhe? Was zeigt der Höhenmesser mit 1013,25 hPa?',28,Y),txt('ISA-Tabelle: 500 m  ↔  954,59 hPa',31,GREEN),eq(r'44308\left[1-\left(\frac{954{,}59}{1013{,}25}\right)^{0{,}1903}\right]\ \mathrm m\approx500\ \mathrm m',38),eq(r'500\ \mathrm m\approx1640\ \mathrm{ft}',44,GREEN),txt('Wahre Höhe hängt von der realen Atmosphäre ab.',26,MUTED)],pos=ORIGIN+UP*.15,width=12,gap=.4,start=.07,end=.84)
        self.a(Create(SurroundingRectangle(g[4],color=GREEN,buff=.12)),t=.6)

    # ================= 09 Pitot-Statik-System =================
    def v_baro_pitot_tube(self):
        y0=.55; L,R=-5.3,-1.3
        body=VGroup(Line(point(L+.25,y0+.25),point(R,y0+.25),color=FG,stroke_width=4),Line(point(L+.25,y0-.25),point(R,y0-.25),color=FG,stroke_width=4),Arc(radius=.25,start_angle=PI/2,angle=PI,arc_center=point(L+.25,y0),color=FG,stroke_width=4))
        core=line(point(L,y0),point(R+.2,y0),Z,4); mouth=Dot(point(L,y0),radius=.07,color=Z)
        holes=VGroup(*[Dot(point(x,y0+s*.25),radius=.06,color=X) for x in [-3.6,-3.3] for s in [1,-1]])
        legs=VGroup(path([point(R+.2,y0),point(R+.6,y0),point(R+.6,-2.2)],Z,5),path([point(R,y0-.15),point(R+.25,y0-.15),point(R+.25,-2.2)],X,5))
        self.a(Create(body),t=1); self.a(Create(core),FadeIn(mouth),FadeIn(holes),t=.8)
        def stream(dy):
            xs=np.linspace(-6.8,-.6,60); return path([point(x,y0+dy+np.sign(dy)*.35*np.exp(-((x-L+.1)/.55)**2)*(1 if x>L-1.2 else 1)) for x in xs],GRID,2)
        lines=VGroup(*[stream(dy) for dy in [-1.2,-.7,.7,1.2]]); self.a(Create(lines),t=1)
        flow=VGroup(*[arrow(point(-6.8,y0+dy),point(-6.1,y0+dy),MUTED) for dy in [-.7,0,.7]])
        self.a(LaggedStart(*[GrowArrow(a) for a in flow],lag_ratio=.2),t=.8)
        self.play(*[a.animate.shift(RIGHT*.55) for a in flow],run_time=1.2,rate_func=linear); self.elapsed+=1.2
        self.steps([tm('statischer Druck $p_s$',31,X),txt('Bohrungen parallel zur Strömung',25)],pos=RIGHT*3.4+UP*1.6,start=.10,end=.20)
        self.cue(.20); self.a(Indicate(holes,color=X,scale_factor=1.6),Create(legs[1]),FadeIn(eq(r'p_s',30,X).next_to(legs[1].get_end(),LEFT,buff=.12)),t=1)
        self.cue(.33); self.a(Flash(mouth,color=Z,flash_radius=.35),FadeIn(txt('v = 0',22,Z).move_to(point(L+.05,y0+.45))),t=.9)
        self.a(Create(legs[0]),FadeIn(eq(r'p_{\rm ges}',30,Z).next_to(legs[0].get_end(),RIGHT,buff=.12)),t=.9)
        self.steps([tm(r'Gesamtdruck $p_{\rm ges}$',31,Z),txt('Pitotrohr: Luft bis v = 0 gestaut',25),txt('Prandtl-Rohr: beides in einer Sonde',26,GREEN),txt('→ Fahrt · Höhe · Steigrate',27,MUTED)],pos=RIGHT*3.4+DOWN*.9,start=.36,end=.86)

    def v_baro_ps_system(self):
        d=ps_parts()
        self.a(Create(d['dials']),FadeIn(d['names']),Create(d['needles']),t=1.2)
        self.cue(.08); self.a(FadeIn(d['probe']),t=.8); self.a(Create(d['pitot_line']),t=1.2)
        dot=Dot(color=Z,radius=.09); self.a(MoveAlongPath(dot,d['pitot_line']),t=1.0); self.remove(dot)
        self.cue(.22); self.a(FadeIn(d['port']),t=.6); self.a(Create(d['static_main']),t=1.4); self.a(Create(d['static_v']),Create(d['static_h']),t=.9)
        for p in ['static_main','static_v','static_h']:
            q=Dot(color=X,radius=.09); self.a(MoveAlongPath(q,d[p]),t=.7); self.remove(q)
        self.cue(.50); self.a(Indicate(d['dials'][0],color=Z),t=1)
        self.cue(.60); self.a(Indicate(d['dials'][1],color=X),Indicate(d['dials'][2],color=X),t=1)
        self.cue(.70); self.a(Indicate(d['probe'][1],color=Y,scale_factor=1.3),t=.8); self.a(FadeIn(d['alt']),t=.8)
        self._b2_show(tm(r'Fahrtmesser: $p_{\rm ges}$ und $p_s$ · Höhenmesser, Variometer: nur $p_s$',25,FG).move_to(point(0,-2.85)),.82)

    def v_baro_probe_layout(self):
        o=point(-6.4,.0); k=.6
        p=lambda x,y:o+point(k*x,k*y)
        fus=VMobject(color=FG,fill_color=GRID,fill_opacity=.6,stroke_width=3).set_points_smoothly([p(0,1.95),p(.5,2.4),p(1.6,2.62),p(5,2.68),p(9.4,2.68),p(9.4,1.25),p(5,1.22),p(1.6,1.3),p(.5,1.5),p(0,1.95)])
        win=Polygon(p(.75,2.3),p(1.5,2.5),p(1.75,2.25),p(1.0,2.12),color=MUTED,stroke_width=3)
        self.a(Create(fus),Create(win),t=1.4)
        st=[(2.3,2.01,'Capt'),(4.3,1.95,'Stby')]; pt=[(5.4,2.08,'F/O'),(6.6,1.90,'Capt')]
        self.cue(.10); sd=VGroup(*[Dot(p(x,y),color=X,radius=.09) for x,y,_ in st]); pd=VGroup(*[Dot(p(x,y),color=Z,radius=.09) for x,y,_ in pt])
        self.a(FadeIn(sd,scale=2),FadeIn(pd,scale=2),t=.8)
        labs=VGroup(txt('statisch',20,X).move_to(p(3.3,.75)),txt('Pitot',20,Z).move_to(p(6.0,.75)))
        self.a(FadeIn(labs),*[GrowArrow(arrow(labs[0].get_top()+UP*.05,s.get_center()+DOWN*.1,X)) for s in sd],*[GrowArrow(arrow(labs[1].get_top()+UP*.05,s.get_center()+DOWN*.1,Z)) for s in pd],t=.8)
        self.cue(.22); self.a(FadeIn(txt('Captain · F/O · Standby: getrennte Kanäle',21,MUTED).move_to(point(-3.5,2.45))),t=.7)
        c=point(-3.6,-2.0); r=.85; ring=Circle(radius=r,color=FG,stroke_width=3).move_to(c)
        self.cue(.40); self.a(Create(ring),FadeIn(txt('Querschnitt',20,MUTED).next_to(ring,UP,buff=.1)),t=.8)
        sp=VGroup(Dot(c+LEFT*r,color=X,radius=.1),Dot(c+RIGHT*r,color=X,radius=.1)); self.a(FadeIn(sp,scale=2),t=.6)
        self.cue(.50); fl=VGroup(*[arrow(c+point(-2.3,y)+point(0,0),c+point(-1.35,y+.35),MUTED) for y in [-.5,0,.5]])
        self.a(LaggedStart(*[GrowArrow(a) for a in fl],lag_ratio=.2),FadeIn(txt('Schiebeflug',20,Y).move_to(c+point(1.9,.45))),t=1)
        self.a(Indicate(sp[0],color=Y,scale_factor=1.8),Indicate(sp[1],color=Y,scale_factor=1.8),t=1)
        self.steps([txt('Redundanz',33,Y),txt('Captain · F/O · Standby',27),txt('statisch: beide Rumpfseiten',26,X),txt('symmetrisch → weniger Lagefehler',26,GREEN),txt('Strömung tangential, wenig gestört',25),txt('schematisch, keine reale Position',22,MUTED)],pos=RIGHT*3.5,start=.12,end=.86)

    def v_baro_dynamic_pressure(self):
        base=-2.4; v=ValueTracker(0.)
        ps=Rectangle(width=.75,height=3.0,color=X,fill_color=X,fill_opacity=.3).move_to(point(-5.6,base+1.5))
        pg=always_redraw(lambda:Rectangle(width=.75,height=3.0+1.3*v.get_value()**2,color=Z,fill_color=Z,fill_opacity=.3).move_to(point(-4.6,base+(3.0+1.3*v.get_value()**2)/2)))
        self.a(FadeIn(ps),FadeIn(pg),FadeIn(eq(r'p_s',28,X).next_to(ps,DOWN,buff=.1)),FadeIn(eq(r'p_{\rm ges}',28,Z).move_to(point(-4.6,base-.25))),t=.9)
        br=always_redraw(lambda:DashedLine(point(-5.98,base+3.0),point(-4.22,base+3.0),color=MUTED,dash_length=.06))
        dp=always_redraw(lambda:Line(point(-4.1,base+3.0),point(-4.1,base+3.0+1.3*v.get_value()**2),color=Y,stroke_width=6))
        self.add(br,dp)
        ax=axes(point(-2.1,-.6),[0,1.1,.5],[0,2,1],2.6,3.2); self.a(Create(ax),FadeIn(eq('v',26).next_to(ax.x_axis,RIGHT,buff=.08)),FadeIn(eq(r'\Delta p',26,Y).next_to(ax.y_axis,UP,buff=.08)),t=.8)
        par=ax.plot(lambda x:1.3*x*x,x_range=[0,1.1],color=Y,stroke_width=4)
        g=self.steps([eq(r'\Delta p=p_{\rm ges}-p_s=p_{\rm dyn}',38),eq(r'p_{\rm dyn}=\tfrac12\rho v^2',42,Y)],pos=RIGHT*3.4+UP*1.6,start=.06,end=.30)
        self.cue(.33); mv=always_redraw(lambda:Dot(ax.c2p(v.get_value(),1.3*v.get_value()**2),color=Y,radius=.08)); self.add(mv)
        self.play(v.animate.set_value(1.1),Create(par),run_time=3.5,rate_func=linear); self.elapsed+=3.5
        self.steps([eq(r'v=\sqrt{\frac{2\Delta p}{\rho}}',46,GREEN),txt('Δp in Pa, ρ in kg/m³ → v in m/s',25),txt('Skala bezogen auf ISA-Normdichte',24,MUTED)],pos=RIGHT*3.4+DOWN*1.1,start=.48,end=.86)

    def v_baro_q_example(self):
        sc=4.9/1013.25; x0=-6.3
        b1=Rectangle(width=1013.25*sc,height=.55,color=X,fill_color=X,fill_opacity=.3); b1.move_to(point(x0,.9),aligned_edge=LEFT)
        b2=Rectangle(width=61.275*sc,height=.55,color=Y,fill_color=Y,fill_opacity=.5); b2.move_to(point(x0,-.6),aligned_edge=LEFT)
        self.a(GrowFromEdge(b1,LEFT),FadeIn(txt('statischer Druck ≈ 1013 hPa',22,X).next_to(b1,UP,aligned_edge=LEFT,buff=.12)),t=1.3)
        self.steps([eq(r'\rho_0=1{,}2255\ \mathrm{kg/m^3},\quad v=100\ \mathrm{m/s}',32),eq(r'p_{\rm dyn}=\tfrac12\cdot1{,}2255\cdot100^2',38),eq(r'=6127{,}5\ \mathrm{Pa}\approx61{,}3\ \mathrm{hPa}',38,Y)],pos=RIGHT*3.3+UP*1.3,start=.06,end=.50)
        self.cue(.52); self.a(GrowFromEdge(b2,LEFT),FadeIn(txt('Staudruck ≈ 61 hPa',22,Y).next_to(b2,UP,aligned_edge=LEFT,buff=.12)),t=1.2)
        sixteenth=VGroup(*[Rectangle(width=1013.25*sc/16,height=.55,color=MUTED,stroke_width=1.5).move_to(point(x0+(i+.5)*1013.25*sc/16,.9)) for i in range(16)])
        self.cue(.60); self.a(Create(sixteenth),t=1.2); self.a(FadeIn(txt('≈ 1/16',24,Y).next_to(b2,RIGHT,buff=.2)),t=.6)
        self.steps([txt('kleine Differenz zweier großer Drücke',25,MUTED),eq(r'v=\sqrt{\frac{2\cdot6127{,}5}{1{,}2255}}=100\ \mathrm{m/s}',36,GREEN)],pos=RIGHT*3.3+DOWN*1.4,start=.68,end=.86)

    def v_baro_asi_arcs(self):
        c=point(-3.4,-.35); R=2.0
        ang=lambda s:(240-300*s)*DEGREES
        self.a(Create(Circle(radius=R,color=FG,stroke_width=3).move_to(c)),t=.8)
        self.a(Create(VGroup(*[line(c+(R-.22)*dv(ang(s)),c+(R-.05)*dv(ang(s)),MUTED,2) for s in np.linspace(0,1,21)])),t=.8)
        def arc(s0,s1,rad,col,w): return Arc(radius=rad,start_angle=ang(s0),angle=ang(s1)-ang(s0),arc_center=c,color=col,stroke_width=w)
        def mark(s,lab,col,dr=.42):
            return VGroup(line(c+(R-.42)*dv(ang(s)),c+(R+.08)*dv(ang(s)),col,4),eq(lab,26,col).move_to(c+(R+dr)*dv(ang(s))))
        self.cue(.10); self.a(Create(arc(.10,.35,R-.36,FG,9)),t=1)
        self.cue(.17); self.a(FadeIn(mark(.10,r'V_{S0}',FG)),t=.6); self.cue(.25); self.a(FadeIn(mark(.35,r'V_{FE}',FG)),t=.6)
        self.cue(.33); self.a(Create(arc(.15,.62,R-.18,GREEN,9)),t=1.1)
        self.cue(.40); self.a(FadeIn(mark(.15,r'V_{S1}',GREEN,.5).shift(DOWN*.05)),t=.6); self.cue(.48); self.a(FadeIn(mark(.62,r'V_{NO}',GREEN)),t=.6)
        self.cue(.56); self.a(Create(arc(.62,.80,R-.18,Y,9)),t=.9)
        self.cue(.66); vne=VGroup(line(c+(R-.42)*dv(ang(.80)),c+(R+.08)*dv(ang(.80)),Z,7),eq(r'V_{NE}',26,Z).move_to(c+(R+.45)*dv(ang(.80)))); self.a(FadeIn(vne),t=.7)
        self.steps([txt('weiß: Klappenbetrieb',28,FG),txt('grün: normaler Betrieb',28,GREEN),txt('gelb: Vorsichtsbereich',28,Y),tm('$V_{NE}$: nie überschreiten (Original rot)',25,Z),txt('keine Zahlen: Werte flugzeugspezifisch',23,MUTED)],pos=RIGHT*3.5,start=.12,end=.82)
        self.cue(.84); nd=Line(c,c+1.55*dv(ang(0)),color=FG,stroke_width=6); self.a(Create(nd),FadeIn(Dot(c,color=FG)),t=.5)
        self.a(Rotate(nd,ang(.72)-ang(0),about_point=c),t=1.8)

    def v_baro_port_quiz(self):
        cs=[point(-4.3,.75),point(0,.75),point(4.3,.75)]; names=['Fahrtmesser','Höhenmesser','Variometer']; cols=[Z,Y,GREEN]
        self.a(FadeIn(tm(r'Wer braucht $p_{\rm ges}$, wer nur $p_s$?',32,Y).move_to(point(0,2.55))),t=.8)
        for c,n,col in zip(cs,names,cols): self.a(Create(dial(c,.85,col)),FadeIn(txt(n,24).next_to(c,UP,buff=1.0)),t=.6)
        self.cue(.30)
        for i,c in enumerate(cs):
            self.cue(.32+.16*i); b=c[1]-.85
            if i==0:
                self.a(Create(line(c+point(-.3,-np.sqrt(.85**2-.09)+0),c+point(-.3,-1.9),Z,6)),Create(line(c+point(.3,-np.sqrt(.85**2-.09)),c+point(.3,-1.9),X,6)),t=.7)
                lab=VGroup(eq(r'p_{\rm ges}+p_s',32),txt('Differenz',22,MUTED)).arrange(DOWN,buff=.12).move_to(c+DOWN*2.55)
            else:
                self.a(Create(line(point(c[0],b),point(c[0],-1.15),X,6)),t=.7)
                lab=VGroup(eq(r'p_s',32,X),txt(['','Druck → Höhe','zeitliche Änderung'][i],22,MUTED)).arrange(DOWN,buff=.12).move_to(c+DOWN*2.55)
            self.a(FadeIn(lab),t=.6)
        self.cue(.86); self.a(FadeIn(txt('Messfehler-Folge: verstopfte Leitungen',22,MUTED).move_to(point(0,-2.95))),t=.6)

    # ================= 10 IAS, CAS, EAS, TAS, Mach =================
    def v_baro_speed_chain(self):
        names=[('IAS','Indicated'),('CAS','Calibrated'),('EAS','Equivalent'),('TAS','True')]; cols=[FG,Y,X,GREEN]; xs=[-4.95,-1.65,1.65,4.95]; y=1.0; boxes=[]
        for i,((n,s),col,x) in enumerate(zip(names,cols,xs)):
            self.cue(.10+.15*i); b=RoundedRectangle(width=2.4,height=1.25,corner_radius=.15,color=col).move_to(point(x,y)); boxes.append(b)
            self.a(Create(b),FadeIn(txt(n,38,col).move_to(point(x,y+.18))),FadeIn(txt(s+' Airspeed',17,MUTED).move_to(point(x,y-.35))),t=.8)
            if i:
                a=arrow(boxes[i-1].get_right()+RIGHT*.06,b.get_left()+LEFT*.06,MUTED); self.a(GrowArrow(a),t=.4)
                lab=['Instrument + Lage','Kompressibilität','Dichte'][i-1]
                self.a(FadeIn(fit(txt(lab,21,cols[i]),2.9).move_to(point((xs[i-1]+xs[i])/2,y-1.05))),t=.5)
        self.cue(.82); dot=Dot(point(xs[0],y-.85),color=Y,radius=.1); self.a(FadeIn(dot),t=.3)
        for x in xs[1:]: self.a(dot.animate.move_to(point(x,y-.85)),t=.6)
        self.a(FadeIn(txt('Jeder Pfeil entfernt eine Fehlerquelle.',28,MUTED).move_to(point(0,-2.3))),t=.7)

    def v_baro_speed_table(self):
        cx=[-1.75,-.5,.75,2.0]; ys=[2.35,1.45,.65,-.15,-.95,-2.0]
        self.a(Create(line(point(-6.6,2.0),point(6.6,2.0),MUTED,2)),*[FadeIn(txt(s,26,c).move_to(point(x,ys[0]))) for s,c,x in zip(['IAS','CAS','EAS','TAS'],[FG,Y,X,GREEN],cx)],FadeIn(txt('Berücksichtigung',22,MUTED).move_to(point(-4.6,ys[0]))),FadeIn(txt('Korrekturweg',22,MUTED).move_to(point(4.7,ys[0]))),t=.9)
        rows=[('Skalen-Kalibrierung','Instrumentenskala',0),('System-/Positionsfehler','Tabelle bzw. Diagramm',1),('Kompressibilität in Flughöhe','Messung oder Rechnung',2),('Dichteänderung / Dichtehöhe','Messung oder Rechnung',3)]
        for i,(a,b,k) in enumerate(rows):
            self.cue(.10+.13*i); y=ys[i+1]
            self.a(FadeIn(fit(txt(a,22),4.0).move_to(point(-6.6,y),aligned_edge=LEFT)),FadeIn(fit(txt(b,21,MUTED),3.6).move_to(point(4.7,y))),t=.6)
            self.a(LaggedStart(*[FadeIn(eq(r'\times',38,Y).move_to(point(x,y)),scale=1.6) for x in cx[k:]],lag_ratio=.25),t=.8)
        self.cue(.62); st=path([point(-2.4,2.0),point(-2.4,1.05),point(-1.1,1.05),point(-1.1,.25),point(.15,.25),point(.15,-.55),point(1.4,-.55),point(1.4,-1.35),point(2.65,-1.35)],GREEN,4); self.a(Create(st),t=1.2)
        self.cue(.70); self.a(Create(line(point(-6.6,-1.5),point(6.6,-1.5),MUTED,2)),FadeIn(txt('Messgrößen',22).move_to(point(-6.6,ys[5]),aligned_edge=LEFT)),t=.6)
        ms=[r'\Delta p',r'\Delta p',r'\Delta p,\,p_s',r'\Delta p,\,T,\,p_s']
        for x,m,i in zip(cx,ms,range(4)): self.cue(.74+.04*i); self.a(FadeIn(fit(eq(m,30,[FG,Y,X,GREEN][i]),1.22).move_to(point(x,ys[5]))),t=.5)
        self.a(FadeIn(txt('Druck und Temperatur',21,MUTED).move_to(point(4.7,ys[5]))),t=.5)

    def v_baro_ias_cas(self):
        ax=axes(point(-3.5,-.3),[0,10,2],[0,10,2],4.8,4.8); self.a(Create(ax),FadeIn(txt('IAS',22).next_to(ax.x_axis,RIGHT,buff=.1)),FadeIn(txt('CAS',22).next_to(ax.y_axis,UP,buff=.1)),t=1)
        self.a(Create(DashedLine(ax.c2p(0,0),ax.c2p(10,10),color=MUTED,dash_length=.08)),FadeIn(txt('CAS = IAS',18,MUTED).move_to(ax.c2p(8.4,6.2))),t=.8)
        f1=lambda x:x+.45*np.sin(x*.6)+.15; f2=lambda x:x-.35*np.cos(x*.45)-.2
        band=ax.get_area(ax.plot(lambda x:f1(x)+.55,x_range=[1,10]),x_range=[1,10],bounded_graph=ax.plot(lambda x:f1(x)-.55,x_range=[1,10]),color=GREEN,opacity=.18)
        c1=ax.plot(f1,x_range=[1,10],color=GREEN,stroke_width=4); c2=ax.plot(f2,x_range=[1,10],color=Y,stroke_width=4)
        self.steps([txt('Eich-/Temperaturgang-Restfehler',26),eq(r'\pm5\ \mathrm{kn},\ \text{nicht einzeln korrigiert}',32)],pos=RIGHT*3.3+UP*1.7,start=.08,end=.20)
        self.cue(.30); self.a(FadeIn(band),t=.8)
        self.steps([txt('Fehler der Statikdruckentnahme',26,X),eq(r'\approx\pm5\ \mathrm{kn}\ \text{oder}\ 3\,\%',34,X)],pos=RIGHT*3.3+UP*.05,start=.32,end=.44)
        self.cue(.48); self.a(Create(c1),FadeIn(txt('Klappen eingefahren',18,GREEN).move_to(ax.c2p(3.6,6.3))),t=1.2); self.a(Create(c2),FadeIn(txt('Klappen ausgefahren',18,Y).move_to(ax.c2p(6.6,3.2))),t=1.2)
        self.steps([txt('IAS → CAS: flugzeugspezifische',26,GREEN),txt('Tabelle oder Diagramm',26,GREEN),txt('Diagramm rein schematisch',22,MUTED)],pos=RIGHT*3.3+DOWN*1.75,start=.60,end=.86)

    def v_baro_compressibility(self):
        ax=axes(point(-3.6,-.3),[0,1,.25],[1,1.3,.1],4.8,4.6); self.a(Create(ax),t=1)
        self.add(xlabels(ax,[0,.5,1],17,lambda v:f'{v:g}'.replace('.',',')),ylabels(ax,[1,1.1,1.2,1.3],17,lambda v:f'{v:.1f}'.replace('.',',')),eq('M',28).next_to(ax.x_axis,RIGHT,buff=.1),eq('C',28).next_to(ax.y_axis,UP,buff=.1))
        self.steps([eq(r'C=1+\frac{M^2}{4}',46)],pos=RIGHT*3.3+UP*2.1,start=.20,end=.20)
        self.cue(.24); cur=ax.plot(lambda m:1+m*m/4,x_range=[0,1],color=X,stroke_width=5); self.a(Create(cur),t=2)
        self.steps([eq(r'v_{\rm Korr}=\sqrt{\frac{2\,p_{\rm dyn}}{\rho\,C}}',42)],pos=RIGHT*3.3+UP*.75,start=.30,end=.30)
        self.cue(.40); m=100/340.3; lk=lookup(ax,m,1+m*m/4); self.a(Create(lk[0]),FadeIn(lk[2]),Create(lk[1]),t=1.2)
        self.add(txt('100 m/s',18,Y).next_to(ax.c2p(m,1),DOWN,buff=.38))
        self.steps([eq(r'100\ \mathrm{m/s}:\ M\approx0{,}29,\ C\approx1{,}02',32,Y),txt('wächst mit M²',25),txt('Original nennt dies „EAS“',24,MUTED),eq(r'\mathrm{EAS}=\mathrm{TAS}\sqrt{\frac{\rho}{\rho_0}}',42,GREEN)],pos=RIGHT*3.3+DOWN*1.45,start=.44,end=.84)

    def v_baro_tas_density(self):
        ax=axes(point(-3.6,-.35),[0,11,1],[1,2,.2],4.8,4.6); self.a(Create(ax),t=1)
        self.add(xlabels(ax,[0,5,10],17),ylabels(ax,[1,1.5,2],17,lambda v:f'{v:.1f}'.replace('.',',')),txt('h [km]',19,MUTED).next_to(ax.c2p(11,1),DOWN,buff=.42),eq(r'\sqrt{\rho_0/\rho}',28).next_to(ax.c2p(0,2),UP,buff=.12))
        g=self.steps([eq(r'\mathrm{TAS}\approx\mathrm{EAS}\sqrt{\frac{\rho_0}{\rho}}',44,GREEN),eq(r'\tfrac12\rho_0\,\mathrm{EAS}^2=\tfrac12\rho\,\mathrm{TAS}^2',36),txt('dünne Luft → höhere TAS für gleichen Staudruck',23)],pos=RIGHT*3.35+UP*1.3,start=.08,end=.45)
        self.cue(.50); cur=ax.plot(lambda h:np.sqrt(1.2255/isa_rho(h)),x_range=[0,11],color=Y,stroke_width=5); self.a(Create(cur),t=2)
        for h,r,lab,col,f in [(2,1.0068,'1,10',Y,.58),(10,.4127,'1,72',Z,.70)]:
            self.cue(f); v=np.sqrt(1.2255/r); lk=lookup(ax,h,v,col); self.a(Create(lk[0]),FadeIn(lk[2]),Create(lk[1]),FadeIn(txt(lab,22,col).next_to(ax.c2p(h,v),UP+LEFT,buff=.08)),t=1)
        self.steps([eq(r'2\ \mathrm{km}:\ \sqrt{1{,}2255/1{,}0068}\approx1{,}10',30,Y),eq(r'10\ \mathrm{km}:\ \sqrt{1{,}2255/0{,}4127}\approx1{,}72',30,Z),txt('ρ = ρ₀  →  Faktor 1',24,MUTED)],pos=RIGHT*3.35+DOWN*1.45,start=.60,end=.88)

    def v_baro_compensated_asi(self):
        ins=[('Pitot',r'p_{\rm ges}',Z,1.5),('Static Port',r'p_s',X,0.),('Temperatursensor',r'T',Y,-1.5)]
        mid=RoundedRectangle(width=3.5,height=1.9,corner_radius=.15,color=GREEN).move_to(point(.6,0)); out=RoundedRectangle(width=2.6,height=1.5,corner_radius=.15,color=FG).move_to(point(4.95,0))
        boxes=[]
        for i,(n,s,col,y) in enumerate(ins):
            self.cue(.10+.09*i); b=RoundedRectangle(width=3.2,height=.95,corner_radius=.15,color=col).move_to(point(-4.6,y)); boxes.append(b)
            self.a(Create(b),FadeIn(VGroup(txt(n,23,col),eq(s,30,col)).arrange(RIGHT,buff=.25).move_to(b)),t=.7)
        self.cue(.38); self.a(Create(mid),FadeIn(VGroup(txt('Aneroiddose / Mechanik',23),txt('Druck- und Temperatur-',20,MUTED),txt('kompensation',20,MUTED)).arrange(DOWN,buff=.1).move_to(mid)),t=.9)
        arrs=[arrow(b.get_right()+RIGHT*.06,mid.get_left()+LEFT*.06+UP*(.55*(1-i)),c) for i,(b,(_,_,c,_)) in enumerate(zip(boxes,ins))]
        self.a(*[GrowArrow(a) for a in arrs],t=.7)
        self.cue(.62); self.a(Create(out),FadeIn(VGroup(txt('kompensierte',22),txt('Anzeige (TAS)',22,GREEN)).arrange(DOWN,buff=.1).move_to(out)),t=.8)
        ao=arrow(mid.get_right()+RIGHT*.06,out.get_left()+LEFT*.06,GREEN); self.a(GrowArrow(ao),t=.5)
        self._b2_show(eq(r'p,\ T\ \Rightarrow\ \rho=\frac{p}{RT}\ \Rightarrow\ \mathrm{TAS}',40,GREEN).move_to(point(0,-2.6)),.72)
        self.cue(.84); ds=[Dot(a.get_start(),color=a.get_color(),radius=.09) for a in arrs]
        self.a(*[MoveAlongPath(d,Line(a.get_start(),a.get_end())) for d,a in zip(ds,arrs)],t=1); self.remove(*ds); q=Dot(ao.get_start(),color=GREEN,radius=.09); self.a(MoveAlongPath(q,Line(ao.get_start(),ao.get_end())),t=.6); self.remove(q)
        self._b2_show(txt('Ausführung geräteabhängig',22,MUTED).move_to(point(4.95,-1.2)),.9)

    def v_baro_mach(self):
        a=lambda h:np.sqrt(1.4*287.058*(288.15-6.5*h))
        ax=axes(point(-3.6,-.35),[0,11,1],[280,350,10],4.6,4.6); self.a(Create(ax),t=1)
        self.add(xlabels(ax,[0,5,10],17),ylabels(ax,[300,340],17),txt('h [km]',19,MUTED).next_to(ax.c2p(11,280),DOWN,buff=.42),txt('a [m/s]',19,MUTED).next_to(ax.c2p(0,350),UP,buff=.1))
        g=stack([eq(r'M=\frac{v}{a}',40),eq(r'a=\sqrt{\kappa\frac{p_s}{\rho}}=\sqrt{\kappa RT},\quad\kappa\approx1{,}4',30),eq(r'M^2=\frac{2\Delta p/\rho}{\kappa\,p_s/\rho}',34),txt('ρ kürzt sich heraus',25,Y),eq(r'M\approx\sqrt{\frac{2\Delta p}{\kappa\,p_s}}',38,GREEN),txt('nur Näherung für kleine M · Definition: M = v/a',21,MUTED)],RIGHT*3.4+DOWN*.15,gap=.24,width=6.2)
        for i,f in enumerate([.07,.16]): self._b2_show(g[i],f)
        self.cue(.28); cur=ax.plot(a,x_range=[0,11],color=X,stroke_width=5); self.a(Create(cur),t=1.6)
        for h,lab,col in [(0,'≈ 340',X),(11,'≈ 295',Y)]: self.a(FadeIn(Dot(ax.c2p(h,a(h)),color=col)),FadeIn(txt(lab,20,col).next_to(ax.c2p(h,a(h)),UP if h==0 else DOWN,buff=.15).shift(RIGHT*(.35 if h==0 else -.3))),t=.6)
        for i,f in zip(range(2,6),[.50,.62,.72,.86]): self._b2_show(g[i],f)

    def v_baro_speed_quiz(self):
        g=self.steps([txt('Warum weicht TAS mit der Höhe von IAS ab?',34,Y),txt('Welche Messgrößen braucht TAS?',32,Y),txt('Höhe ↑  →  Luftdichte ρ ↓',34),txt('gleicher Staudruck (gleiche Anzeige) → höhere TAS',30,GREEN),eq(r'10\ \mathrm{km}:\ \mathrm{TAS}\approx1{,}72\cdot\mathrm{EAS}',40,GREEN),eq(r'\mathrm{TAS}:\ \Delta p,\ p_s,\ T',42,X)],pos=ORIGIN+UP*.1,width=12,gap=.4,start=.07,end=.86)

    # ================= 11 Höhenmesser =================
    def _b2_altimeter(self,c,r,window='1013'):
        g=dial(c,r,Y,n=50,sw=4)
        for k in range(10): g.add(txt(str(k),int(26*r/1.6),FG).move_to(c+.66*r*frac_dir(k/10)))
        win=Rectangle(width=.5*r,height=.22*r,color=MUTED,stroke_width=2).move_to(c+point(0,-.36*r))
        knob=VGroup(Circle(radius=.17*r,color=MUTED,stroke_width=3,fill_color=GRID,fill_opacity=1).move_to(c+1.3*r*dv(-PI*.75)))
        return g,win,knob

    def v_baro_altimeter(self):
        c=point(-3.4,.05); r=1.9; g,win,knob=self._b2_altimeter(c,r)
        wv=ValueTracker(1013); hv=ValueTracker(0.)
        self.a(Create(g),t=1.4); self.a(Create(win),FadeIn(knob),t=.6)
        wt=always_redraw(lambda:txt(f'{wv.get_value():.0f}',int(17*r/1.6)+2,Y).move_to(win))
        nd=always_redraw(lambda:hand(c,hv.get_value(),.85*r,FG,6)); self.add(wt,nd,Dot(c,color=FG))
        self.add(txt('Nebenskala',19,MUTED).next_to(g,RIGHT,buff=.15).shift(DOWN*.36*r),line(win.get_right(),c+point(r*.97,-.36*r),MUTED,1.5),txt('Stellknopf',19,MUTED).next_to(knob,DOWN,buff=.1))
        self.steps([tm('Aneroiddose · Gehäuse an $p_s$',26),txt('p ↓ → Dose dehnt sich → Zeiger',26),txt('Skala nach Normalatmosphäre',26)],pos=RIGHT*3.35+UP*1.3,start=.08,end=.40)
        self.cue(.30); self.play(hv.animate.set_value(.62),run_time=3); self.elapsed+=3
        self.steps([txt('Nebenskala + Stellknopf',29,Y),txt('Bezugsdruck einstellen',28,Y),txt('Höhe über der Bezugsdruckfläche',26,GREEN)],pos=RIGHT*3.35+DOWN*1.2,start=.52,end=.82)
        self.cue(.62); self.play(Rotate(knob,-PI,about_point=knob.get_center()),wv.animate.set_value(1030),hv.animate.set_value(.62+.454),run_time=3); self.elapsed+=3

    def v_baro_shifted_curve(self):
        o=point(-6.4,-2.35); sx,sy=.58,.76; P=lambda x,y:o+point(sx*x,sy*y)
        self.a(GrowArrow(arrow(P(0,0),P(10.65,0),MUTED)),GrowArrow(arrow(P(0,0),P(0,6.4),MUTED)),FadeIn(txt('p',22,MUTED).next_to(P(10.65,0),UP,buff=.1)),FadeIn(txt('H',22,MUTED).next_to(P(0,6.4),RIGHT,buff=.1)),t=.9)
        cur=lambda pts,col:VMobject(color=col,stroke_width=5).set_points_smoothly([P(*q) for q in pts])
        icao=cur([(8.22,0),(7.60,.8),(6.94,1.6),(6.31,2.5),(5.69,3.35),(5.13,4.18),(4.6,5.0)],X)
        real=cur([(6.84,0),(6.25,.8),(5.67,1.6),(5.02,2.5),(4.47,3.35),(3.98,4.18),(3.5,5.0)],GREEN)
        shif=DashedVMobject(cur([(7.03,0),(6.44,.8),(5.83,1.6),(5.20,2.5),(4.61,3.35),(4.1,4.18),(3.59,5.0)],Y),num_dashes=40)
        leg=[(X,'ICAO-Normalatmosphäre',False),(GREEN,'aktuelle Atmosphäre',False),(Y,'verschobene Normalatmosphäre',True)]
        L=VGroup(*[VGroup((DashedLine if d else Line)(ORIGIN,RIGHT*.6,color=c,stroke_width=5),txt(s,24,c)).arrange(RIGHT,buff=.2) for c,s,d in leg]).arrange(DOWN,aligned_edge=LEFT,buff=.3).move_to(point(3.6,1.9))
        self.cue(.08); self.a(Create(icao),FadeIn(L[0]),t=1.3)
        self.cue(.22); self.a(Create(real),FadeIn(L[1]),t=1.3)
        self.cue(.36); ghost=DashedVMobject(icao.copy().set_color(Y),num_dashes=40); self.add(ghost); self.a(FadeIn(L[2]),t=.4)
        self.a(Transform(ghost,shif),t=2.2)
        for x,n,s in [(5.20,'QFE','Platzdruck'),(7.03,'QNH','MSL-Bezug'),(8.22,'QNE','1013,25 hPa')]:
            self.add(line(P(x,-.08),P(x,.08),MUTED,2))
        self.cue(.50); ap=P(5.20,2.5)
        self.a(Create(DashedLine(P(5.20,0),ap,color=MUTED,dash_length=.07)),Create(DashedLine(ap,P(0,2.5),color=MUTED,dash_length=.07)),FadeIn(Dot(ap,color=Y)),FadeIn(txt('Flugplatzhöhe',19,MUTED).next_to(P(0,2.5),RIGHT,buff=.1).shift(UP*.18)),t=1)
        self.steps([txt('Bodennähe: passt zur aktuellen Luft',25,Y),txt('weiter oben: Abweichung möglich',25),txt('schematisch',22,MUTED)],pos=RIGHT*3.6+DOWN*.4,start=.55,end=.72)
        self.cue(.80)
        labs=VGroup(*[txt(n,20,c).next_to(P(x,0),DOWN,buff=.12) for x,n,c in [(5.20,'QFE',GREEN),(7.03,'QNH',Y),(8.22,'QNE',X)]])
        self.a(LaggedStart(*[FadeIn(l) for l in labs],lag_ratio=.3),t=1.2)
        self.a(FadeIn(txt('QFE: Platzdruck · QNH: MSL-Bezug · QNE: 1013,25 hPa',21,MUTED).move_to(point(3.4,-2.55))),t=.7)

    def v_baro_q_codes(self):
        specs=[('QFE','Platzdruck','0 ft am Boden',Y,0.),('QNH','auf MSL reduziert','Elevation',GREEN,.27),('1013,25','Standard (QNE)','Flugflächen',X,.81)]
        for i,(w,a,b,col,f) in enumerate(specs):
            self.cue(.08+.25*i); c=point(-4.3+4.3*i,.85)
            d=dial(c,1.05,col,n=10,sw=4); win=VGroup(Rectangle(width=1.0,height=.34,color=MUTED,stroke_width=2).move_to(c+DOWN*.45),txt(w,18,col).move_to(c+DOWN*.45))
            nd=hand(c,.5,.8,FG,5); self.a(Create(d),FadeIn(win),Create(nd),FadeIn(Dot(c,color=FG)),t=.8)
            self.a(Rotate(nd,-(f-.5)*TAU,about_point=c),t=1.2)
            self.a(FadeIn(txt(w if i<2 else 'QNE',30,col).move_to(c+DOWN*1.5)),FadeIn(txt(a,21,MUTED).move_to(c+DOWN*1.95)),FadeIn(txt(b,23).move_to(c+DOWN*2.35)),t=.7)
        self._b2_show(txt('QFE: über Bezugsfläche · QNH: über MSL · 1013,25 hPa: Flugflächen',24,Y).move_to(point(0,-2.95)),.84)

    def _b2_levels(self,ys,xs=(-6.3,6.3)):
        msl=path([point(x,ys[0]+.05*np.sin(x*5)) for x in np.linspace(xs[0],xs[1],120)],X,4)
        std=DashedLine(point(xs[0],ys[1]),point(xs[1],ys[1]),color=MUTED,dash_length=.12)
        apt=line(point(xs[0],ys[2]),point(xs[1],ys[2]),GREEN,4); rw=Rectangle(width=1.4,height=.12,color=GREEN,fill_opacity=.6,stroke_width=0).move_to(point(-4.8,ys[2]+.06))
        fl=DashedLine(point(xs[0],ys[3]),point(xs[1],ys[3]),color=GRID,dash_length=.12)
        return msl,std,VGroup(apt,rw),fl

    def v_baro_height_terms(self):
        ys=[-2.6,-1.8,-.5,1.9]; msl,std,apt,fl=self._b2_levels(ys); pl=side_plane(point(-4.8,ys[3]+.3),.75)
        self.a(Create(msl),FadeIn(txt('Meeresspiegel (MSL)',20,X).move_to(point(-5.2,ys[0]-.35))),t=.8)
        self.a(Create(apt),FadeIn(txt('Flugplatz',20,GREEN).move_to(point(-5.6,ys[2]+.32))),t=.7)
        self.a(Create(fl),FadeIn(pl),t=.7); self.a(Create(std),FadeIn(txt('Standarddruckfläche 1013,25 hPa',19,MUTED).move_to(point(-4.4,ys[1]+.25))),t=.8)
        arrs=[(-1.6,0,2,'Elevation','Flugplatz über MSL',FG,-1.15),(-3.3,2,3,'Height','über Bezugsfläche · QFE',Y,.7),(1.2,0,3,'Altitude','über MSL · QNH',GREEN,.75),(3.9,1,3,'Flight Level','über 1013,25 hPa · 100 ft',X,.05)]
        for i,(x,a,b,n,s,col,yy) in enumerate(arrs):
            self.cue(.12+.2*i); ar=DoubleArrow(point(x,ys[a]),point(x,ys[b]),buff=0,color=col,stroke_width=4,max_tip_length_to_length_ratio=.08,tip_length=.2)
            lab=VGroup(txt(n,24,col),txt(s,16,MUTED)).arrange(DOWN,aligned_edge=LEFT,buff=.06).next_to(point(x,yy),RIGHT,buff=.12)
            self.a(GrowFromCenter(ar),FadeIn(lab),t=.9)
        self._b2_show(txt('FL 50 = 5000 ft Anzeige mit Standardeinstellung',21,MUTED).move_to(point(2.6,2.5)),.86)

    def v_baro_levels_example(self):
        Y0=-2.6; k=.00085; ft=lambda f:Y0+k*f; ys=[ft(0),ft(454),ft(2265),ft(5454)]
        msl,std,apt,fl=self._b2_levels(ys); pl=side_plane(point(-4.8,ys[3]+.3),.7)
        self.a(Create(msl),FadeIn(txt('MSL · QNH 1030 hPa',20,X).move_to(point(-5.0,ys[0]-.33))),t=.8)
        self.cue(.10); self.a(Create(apt),FadeIn(txt('Flugplatz · QFE 933 hPa',20,GREEN).move_to(point(-4.8,ys[2]+.3))),t=.8)
        def dar(x,a,b,col): return DoubleArrow(point(x,a),point(x,b),buff=0,color=col,stroke_width=4,max_tip_length_to_length_ratio=.1,tip_length=.18)
        self.a(GrowFromCenter(dar(-2.6,ys[0],ys[2],FG)),FadeIn(txt('Elevation 2265 ft',22).next_to(point(-2.6,(ys[0]+ys[2])/2),RIGHT,buff=.12)),t=.8)
        self.cue(.24); self.a(Create(std),FadeIn(txt('1013,25 hPa',19,MUTED).move_to(point(-5.5,ys[1]+.2))),t=.8)
        self.a(GrowFromCenter(dar(3.4,ys[0],ys[1],MUTED)),FadeIn(txt('454 ft',20,MUTED).next_to(point(3.4,(ys[0]+ys[1])/2),RIGHT,buff=.12)),t=.7)
        self.cue(.38); self.a(Create(fl),FadeIn(pl),t=.8)
        self.a(GrowFromCenter(dar(3.4,ys[1],ys[3],X)),FadeIn(txt('FL 50 = 5000 ft',23,X).next_to(point(3.4,ys[3]-1.2),RIGHT,buff=.12)),t=.8)
        self.cue(.50); self.a(GrowFromCenter(dar(.3,ys[0],ys[3],GREEN)),FadeIn(txt('5454 ft über MSL',23,GREEN).next_to(point(.3,ys[3]-1.2),RIGHT,buff=.12)),t=.8)
        self.cue(.62); self.a(FadeIn(txt('948,7 hPa',20,Y).move_to(point(5.6,ys[2]+.28))),t=.7)
        self.cue(.82); self.a(FadeIn(txt('FL 50 ≠ 5000 ft über MSL  ·  vereinfachte Darstellung',23,Y).move_to(point(1.6,2.55))),t=.9)

    def v_baro_qnh_offset(self):
        def mini(cx,title,lo_lab,hi_lab,lo_col,hi_col,arr_txt,arr_col,up):
            base=-.9; top=.3
            l1=path([point(x,base+.04*np.sin(x*6)) for x in np.linspace(cx-1.3,cx+1.3,50)],X,4)
            l2=DashedLine(point(cx-1.3,top if up else base-1.2),point(cx+1.3,top if up else base-1.2),color=hi_col,dash_length=.1)
            a=arrow(point(cx+.9,base),point(cx+.9,top if up else base-1.2),arr_col)
            return VGroup(txt(title,22,MUTED).move_to(point(cx,1.0)),l1,txt('MSL',18,X).move_to(point(cx-.85,base+.22)),txt(lo_lab,18,lo_col).move_to(point(cx-.45,base-.28)),l2,txt(hi_lab,18,hi_col).move_to(point(cx-.45,(top if up else base-1.2)+.22)),a,txt(arr_txt,20,arr_col).next_to(a,LEFT,buff=.08).shift(RIGHT*.0))
        g=self.steps([eq(r'H=44308\left(1-\left(\frac{1030}{1013{,}25}\right)^{0{,}1903}\right)\ \mathrm m',32),eq(r'\approx-138\ \mathrm m\approx-454\ \mathrm{ft}',40,Y)],pos=RIGHT*3.3+UP*1.6,start=.07,end=.32)
        self.cue(.40); A=mini(-4.9,'feste ISA','1013,25 hPa','1030 hPa',MUTED,Y,'−454 ft',Y,False); A[3].set_color(MUTED); self.a(FadeIn(A),t=1.2)
        self.steps([txt('ISA-Bezug: 1030 hPa unter MSL',25,Y)],pos=RIGHT*3.3+DOWN*.1,start=.48,end=.48)
        self.cue(.58); B=mini(-1.9,'heute','1030 hPa','1013,25 hPa',X,GREEN,'+454 ft',GREEN,True); B[3].set_color(X); self.a(FadeIn(B),t=1.2)
        self.steps([txt('Heute: 1013,25 hPa über MSL',25,GREEN),txt('Vorzeichen nur mit Bezug!',30,Z)],pos=RIGHT*3.3+DOWN*1.25,start=.70,end=.88)

    def v_baro_airport_pressure(self):
        Y0=-2.6; k=.0017; ft=lambda f:Y0+k*f; x=-4.2
        self.a(Create(line(point(x-1.6,ft(0)),point(x+1.6,ft(0)),X,4)),FadeIn(txt('MSL',20,X).next_to(point(x-1.6,ft(0)),LEFT,buff=.1)),t=.7)
        self.a(Create(DashedLine(point(x-1.6,ft(454)),point(x+1.6,ft(454)),color=MUTED,dash_length=.1)),FadeIn(txt('1013,25 hPa · 454 ft',18,MUTED).next_to(point(x-1.6,ft(454)),UP,buff=.08,aligned_edge=LEFT)),t=.7)
        self.a(Create(line(point(x-1.6,ft(2265)),point(x+1.6,ft(2265)),GREEN,4)),FadeIn(txt('Flugplatz · 2265 ft',20,GREEN).next_to(point(x-1.6,ft(2265)),UP,buff=.08,aligned_edge=LEFT)),t=.7)
        self.cue(.12); br=BraceBetweenPoints(point(x+1.7,ft(2265)),point(x+1.7,ft(454)),RIGHT,color=Y); self.a(GrowFromCenter(br),FadeIn(VGroup(txt('1811 ft',22,Y),txt('= 0,552 km',20,Y)).arrange(DOWN,buff=.06).next_to(br,RIGHT,buff=.1)),t=.9)
        g=self.steps([eq(r'\Delta h=2265-454=1811\ \mathrm{ft}=0{,}552\ \mathrm{km}',32),eq(r'p_h=1013{,}25\left(\frac{288-6{,}5\cdot0{,}552}{288}\right)^{5{,}255}',32),eq(r'p_h\approx948{,}6\ \mathrm{hPa}',42,GREEN),txt('Standardbedingungen: 933 hPa',23,MUTED),txt('QNH 1030 hPa: 948,6 hPa',23,GREEN),txt('Anzeige mit 1013,25 am Boden: 1811 ft (QNE)',22,Y)],pos=RIGHT*3.1,width=6.4,start=.12,end=.86)
        self.cue(.46); self.a(Create(SurroundingRectangle(g[2],color=GREEN,buff=.1)),t=.6)

    def v_baro_overnight(self):
        c=point(-3.4,.4); r=1.75; g,win,knob=self._b2_altimeter(c,r); self.a(Create(g),Create(win),FadeIn(knob),t=1.2)
        fv=ValueTracker(2265.); pv=ValueTracker(1030.)
        self.add(txt('1030',int(17*r/1.6)+2,Y).move_to(win),Dot(c,color=FG))
        nd=always_redraw(lambda:hand(c,(fv.get_value()%1000)/1000,.85*r,FG,6)); self.a(Create(nd),t=.5)
        rd=always_redraw(lambda:txt(f'Anzeige ≈ {fv.get_value():.0f} ft',26,GREEN).move_to(point(-3.4,-1.75)))
        amb=always_redraw(lambda:txt(f'Umgebung: {pv.get_value():.2f} hPa'.replace('.',','),24,Z).move_to(point(-3.4,-2.35)))
        self.a(FadeIn(rd),FadeIn(amb),t=.6)
        self.steps([txt('QNH 1030 eingestellt: 2265 ft',26),txt('Über Nacht: 1013,25 hPa',26,Z),txt('Einstellung bleibt 1030',26,Y)],pos=RIGHT*3.35+UP*1.3,start=.10,end=.36)
        self.cue(.40); self.play(pv.animate.set_value(1013.25),fv.animate.set_value(2719),run_time=4,rate_func=smooth); self.elapsed+=4
        self.steps([eq(r'2265-(-454)\approx2719\ \mathrm{ft}',40,GREEN),txt('Flugzeug unbewegt – Anzeige +454 ft',24,MUTED)],pos=RIGHT*3.35+DOWN*1.3,start=.66,end=.84)

    def v_baro_altimeter_quiz(self):
        self.steps([txt('Platz aus dem Zahlenbeispiel · QNH 1030 hPa',32),txt('Anzeige am Boden mit QFE, QNH und 1013,25?',32,Y)],pos=UP*2.0,width=12,gap=.35,start=.05,end=.14)
        for i,(a,b,col) in enumerate([('QFE','0 ft',Y),('QNH','2265 ft',GREEN),('1013,25','1811 ft',X)]):
            self.cue(.38+.13*i); c=point(-4.3+4.3*i,-.3)
            box=RoundedRectangle(width=3.6,height=1.9,corner_radius=.15,color=col).move_to(c)
            self.a(Create(box),FadeIn(txt(a,30,col).move_to(c+UP*.45)),FadeIn(txt(b,38).move_to(c+DOWN*.35)),t=.8)
        self._b2_show(txt('Bezugsdruck ist Teil jeder Höhenangabe.',32,GREEN).move_to(point(0,-2.4)),.80)

    # ================= 12 Variometer und Messfehler =================
    def v_baro_vsi_principle(self):
        cl=ValueTracker(0.); hc=point(-3.6,.0)
        house=Rectangle(width=4.4,height=3.4,color=FG,stroke_width=4).move_to(hc)
        capc=point(-3.6,-.85)
        cap=always_redraw(lambda:capsule(capc,2.2,.5-.22*cl.get_value(),Y))
        inlet=path([point(-3.6,-3.1),point(-3.6,-1.1)],X,6)
        branch=path([point(-3.6,-2.6),point(-6.25,-2.6),point(-6.25,1.0),point(-5.8,1.0)],X,4)
        dros=VGroup(Square(.36,color=Z,fill_color=Z,fill_opacity=.35).move_to(point(-5.62,1.0)),*[line(point(-5.8+.09*i,.82),point(-5.8+.09*i,1.18),Z,1.5) for i in range(1,4)])
        D=point(-2.3,.45); sc=Arc(radius=.75,start_angle=PI*.8,angle=-PI*.6,arc_center=D,color=MUTED,stroke_width=3)
        sl=VGroup(txt('−',22,MUTED).move_to(D+.97*dv(PI*.8)),txt('0',20,MUTED).move_to(D+.97*dv(PI/2)),txt('+',22,MUTED).move_to(D+.97*dv(PI*.2)))
        nd=always_redraw(lambda:Line(D,D+.7*dv(PI/2-.9*cl.get_value()),color=GREEN,stroke_width=5))
        rod=always_redraw(lambda:path([capc+UP*(.32-.11*cl.get_value()),point(-3.6,.2),D+point(-.25,-.2)],MUTED,3))
        self.a(Create(house),t=.8); self.a(FadeIn(cap),Create(inlet),FadeIn(eq(r'p_s',30,X).next_to(point(-3.6,-3.1),RIGHT,buff=.12)),t=.9)
        self.add(txt('Membrandose',19,Y).move_to(point(-2.5,-1.45)),txt('Ausgleichskammer',19,MUTED).move_to(point(-3.85,1.35)))
        self.cue(.12); self.a(Create(branch),FadeIn(dros),FadeIn(txt('Drossel',19,Z).next_to(dros,UP,buff=.1)),t=1.1)
        self.a(Create(sc),FadeIn(sl),Create(rod),Create(nd),FadeIn(Dot(D,color=GREEN)),t=.9)
        self.steps([txt('Steig-/Sinkgeschwindigkeit',28,Y),tm('Dose direkt an $p_s$',26,GREEN),txt('Kammer nur über Drossel',26,Z)],pos=RIGHT*3.4+UP*1.5,start=.10,end=.34)
        self.cue(.44); lab=tm('Steigen: $p_s$ sinkt',24,X).move_to(point(-3.6,2.15)); self.a(FadeIn(lab),t=.5)
        self.play(cl.animate.set_value(1),run_time=2.5); self.elapsed+=2.5
        flow=VGroup(*[Dot(point(-5.5,1.0),radius=.05,color=Z) for _ in range(3)])
        self.play(LaggedStart(*[MoveAlongPath(d,path([point(-5.5,1.0),point(-6.25,1.0),point(-6.25,-2.6)],Z,1),rate_func=linear) for d in flow],lag_ratio=.3),run_time=1.6); self.elapsed+=1.6; self.remove(*flow)
        self.steps([txt('Kammerdruck hinkt nach → Δp',26,X),txt('konstantes Steigen → konstantes Δp',24)],pos=RIGHT*3.4+DOWN*.2,start=.62,end=.72)
        self.cue(.82); self.a(Transform(lab,txt('waagerecht: Ausgleich → 0',24,GREEN).move_to(point(-3.6,2.15))),t=.6); self.play(cl.animate.set_value(0),run_time=2.2); self.elapsed+=2.2

    def v_baro_vsi_lag(self):
        ax=axes(point(-3.1,-.2),[0,10,1],[-.3,1.2,.5],5.4,4.4); self.a(Create(ax),FadeIn(eq('t',28).next_to(ax.x_axis,RIGHT,buff=.1)),FadeIn(eq(r'\Delta p',28).next_to(ax.y_axis,UP,buff=.1)),t=1)
        tau=1.2; t0,t1=1,6.5; y1=1-np.exp(-(t1-t0)/tau)
        soll=DashedVMobject(path([ax.c2p(0,0),ax.c2p(t0,0),ax.c2p(t0,1),ax.c2p(t1,1),ax.c2p(t1,0),ax.c2p(10,0)],X,4),num_dashes=60)
        self.cue(.12); self.a(Create(soll),FadeIn(txt('Sollkurve',20,X).move_to(ax.c2p(3.2,1.12))),t=1.2)
        ist=ax.plot(lambda t:0 if t<t0 else (1-np.exp(-(t-t0)/tau) if t<t1 else y1*np.exp(-(t-t1)/tau)),x_range=[0,10,.02],color=Z,stroke_width=5)
        self.cue(.24); self.a(Create(ist),FadeIn(txt('Istkurve',20,Z).move_to(ax.c2p(8.6,.62))),t=2.2)
        self.cue(.40); m=1-np.exp(-1); self.a(Create(DashedLine(ax.c2p(0,m),ax.c2p(t0+tau,m),color=Y,dash_length=.07)),Create(DashedLine(ax.c2p(t0+tau,m),ax.c2p(t0+tau,0),color=Y,dash_length=.07)),FadeIn(txt('63 %',19,Y).next_to(ax.c2p(0,m),LEFT,buff=.1)),FadeIn(txt('100 %',19,X).next_to(ax.c2p(0,1),LEFT,buff=.1)),t=.9)
        ts=DoubleArrow(ax.c2p(t0,-.18),ax.c2p(t0+tau,-.18),buff=0,color=Y,stroke_width=3,tip_length=.14); self.a(GrowFromCenter(ts),FadeIn(eq(r't_s',26,Y).next_to(ts,DOWN,buff=.06)),t=.6)
        self.steps([txt('Ursache: Drosselbohrungen',25),eq(r'y(t)=y_\infty\left(1-e^{-t/\tau}\right)',38),eq(r'y(\tau)=y_\infty\left(1-e^{-1}\right)\approx0{,}632\,y_\infty',30,Y),tm('$t_s$: Vergleich der Instrumente',24),txt('Verzögerung bis ≈ 6 s',29,Z)],pos=RIGHT*3.55,width=5.9,start=.10,end=.88)

    def v_baro_accel_pump(self):
        ax=axes(point(-3.0,-.25),[0,10,1],[-1.2,1.2,.5],5.3,4.4); self.a(Create(ax),FadeIn(eq('t',28).next_to(ax.x_axis,RIGHT,buff=.1)),FadeIn(txt('Anzeige',20).next_to(ax.y_axis,UP,buff=.1)),t=1)
        self.add(txt('Steigen',19,MUTED).next_to(ax.c2p(0,1),LEFT,buff=.1),txt('Sinken',19,MUTED).next_to(ax.c2p(0,-1),LEFT,buff=.1))
        t1=2.5; soll=DashedVMobject(path([ax.c2p(0,1),ax.c2p(t1,1),ax.c2p(t1,-1),ax.c2p(10,-1)],X,4),num_dashes=50)
        self.cue(.10); self.a(Create(soll),FadeIn(txt('Soll',20,X).move_to(ax.c2p(1.2,1.15))),t=1)
        def resp(tau): return lambda t:1 if t<t1 else -1+2*np.exp(-(t-t1)/tau)
        a=ax.plot(resp(1.8),x_range=[0,10,.02],color=Z,stroke_width=5); b=ax.plot(resp(.6),x_range=[0,10,.02],color=GREEN,stroke_width=5)
        self.cue(.30); self.a(Create(a),FadeIn(txt('ohne Pumpe',20,Z).move_to(ax.c2p(7.0,-.15))),t=2)
        self.cue(.62); self.a(Create(b),FadeIn(txt('mit Beschleunigungspumpe',20,GREEN).move_to(ax.c2p(5.6,-1.35+.0)).shift(DOWN*.05)),t=2)
        self.steps([txt('Beschleunigungspumpe',30,Y),txt('Kapillaren: verschiedene Querschnitte',24),txt('ungleiche Volumina: Dose ≠ Gehäuse',24),txt('Dosendruck ändert sich schneller',24),txt('kurz größeres Δp → schnellerer Ausschlag',23,GREEN),txt('Kurven qualitativ',21,MUTED)],pos=RIGHT*3.55,width=5.9,start=.12,end=.86)

    def v_baro_blockage(self):
        d=ps_parts(); self.add(d['dials'],d['names'],d['needles'],d['probe'],d['pitot_line'],d['port'],d['static_main'],d['static_v'],d['static_h'],d['alt'])
        pz=txt('Pause: was passiert?',24,Y).move_to(point(0,-2.9)); self.a(FadeIn(pz),t=.6)
        self.cue(.22); self.remove(pz); blk=Cross(d['port'][0],stroke_color=Z,stroke_width=7,scale_factor=1.3); self.a(Create(blk),t=.6)
        self.a(*[d[k].animate.set_stroke(opacity=.35) for k in ['static_main','static_v','static_h']],t=.6)
        A,V,H=d['A'],d['V'],d['H']; n=d['needles']
        s1=VGroup(txt('falsch: Steigen zu wenig,',20,Z).move_to(point(A[0],-2.25)),txt('Sinken zu viel',20,Z).move_to(point(A[0],-2.6)),txt('zeigt 0',20,Z).move_to(point(V[0],-2.25)),txt('bleibt stehen',20,Z).move_to(point(H[0],-2.25)))
        self.cue(.30); self.a(FadeIn(s1[3]),Indicate(d['dials'][2],color=Z),t=.8)
        self.cue(.36); self.a(Rotate(n[1],.1*TAU,about_point=V),FadeIn(s1[2]),t=.9)
        self.cue(.42); self.a(Rotate(n[0],.35,about_point=A),FadeIn(s1[0]),FadeIn(s1[1]),t=.9)
        self.cue(.56); self.a(FadeOut(s1),FadeOut(blk),*[d[k].animate.set_stroke(opacity=1) for k in ['static_main','static_v','static_h']],Rotate(n[1],-.1*TAU,about_point=V),Rotate(n[0],-.35,about_point=A),t=.8)
        blk2=Cross(d['probe'][0],stroke_color=Z,stroke_width=7,scale_factor=1.2); self.a(Create(blk2),d['pitot_line'].animate.set_stroke(opacity=.35),t=.7)
        s2=VGroup(txt('nur Fahrtmesser betroffen',20,Z).move_to(point(A[0],-2.25)),txt('Steigen → Anzeige ↑',20,Z).move_to(point(A[0],-2.6)),txt('arbeitet weiter',20,GREEN).move_to(point(V[0],-2.25)),txt('arbeitet weiter',20,GREEN).move_to(point(H[0],-2.25)))
        self.cue(.62); self.a(FadeIn(s2[0]),FadeIn(s2[2]),FadeIn(s2[3]),t=.8)
        self.cue(.72); self.a(FadeIn(s2[1]),Rotate(n[0],-.6,about_point=A),t=1.2)
        self.cue(.88); self.a(Indicate(d['alt'],color=Y,scale_factor=1.15),t=1.2)

    def v_baro_error_groups(self):
        specs=[('1  Eich- und Kompensationsfehler',Y,'Gerät'),('2  Hysterese- und Elastizitätsfehler',Y,'Gerät'),('3  Statikdruckquellenfehler',X,'Druckabnahme'),('4  Atmosphärische Fehler',GREEN,'Atmosphäre')]
        pos=[point(-3.3,1.4),point(3.3,1.4),point(-3.3,-.8),point(3.3,-.8)]; boxes=[]
        for i,((t,col,cat),p) in enumerate(zip(specs,pos)):
            self.cue(.08+.12*i); b=RoundedRectangle(width=6.1,height=1.7,corner_radius=.15,color=FG).move_to(p); boxes.append(b)
            self.a(Create(b),FadeIn(fit(txt(t,25),5.7).move_to(p+UP*.42)),t=.8)
        self.a(FadeIn(txt('Temperatur · Luftdruck · Wasserdampf / dyn. Druck',18,MUTED).move_to(pos[3]+DOWN*.05)),t=.6)
        for i,((t,col,cat),p) in enumerate(zip(specs,pos)):
            self.cue(.62+.08*i); self.a(boxes[i].animate.set_color(col),FadeIn(txt(cat,22,col).move_to(p+DOWN*.5)),t=.6)
        self._b2_show(txt('geräteintern · Druckabnahme · Abweichung von der ISA',25,MUTED).move_to(point(0,-2.5)),.90)

    def v_baro_hysteresis(self):
        ax=axes(point(-3.5,-.35),[0,10,1],[0,10,1],5.0,5.0)
        grid=VGroup(*[line(ax.c2p(i,0),ax.c2p(i,10),GRID,1.5) for i in range(1,11)],*[line(ax.c2p(0,i),ax.c2p(10,i),GRID,1.5) for i in range(1,11)])
        self.a(Create(ax),Create(grid),FadeIn(txt('Druck (Ursache)',19,MUTED).next_to(ax.x_axis,DOWN,buff=.15)),FadeIn(txt('Hub (Wirkung)',19,MUTED).rotate(PI/2).next_to(ax.y_axis,LEFT,buff=.15)),t=1.1)
        self.steps([txt('Eich-/Kompensationsfehler',27,Y),txt('Boden: ca. ± 50 ft · Flughandbuch',24)],pos=RIGHT*3.4+UP*1.9,start=.05,end=.16)
        rise=VMobject(color=GREEN,stroke_width=5).set_points_smoothly([ax.c2p(*q) for q in [(.3,.5),(2,.7),(3.5,2.2),(6,4.8),(8,6.9),(9.6,8.6)]])
        e=line(ax.c2p(9.6,8.6),ax.c2p(9.6,9.4),Y,6)
        fall=VMobject(color=Z,stroke_width=5).set_points_smoothly([ax.c2p(*q) for q in [(9.6,9.4),(8,9.3),(6.5,8.4),(4,5.8),(2,3.6),(.3,1.6)]])
        self.cue(.40); self.a(Create(rise),FadeIn(txt('steigend',20,GREEN).move_to(ax.c2p(6.4,3.3))),t=1.6)
        self.cue(.52); self.a(Create(fall),FadeIn(txt('fallend',20,Z).move_to(ax.c2p(3.0,6.5))),t=1.6)
        self.cue(.58); h=DoubleArrow(ax.c2p(5,3.75),ax.c2p(5,7.0),buff=0,color=FG,stroke_width=3,tip_length=.14); self.a(GrowFromCenter(h),FadeIn(eq('h',28).next_to(h,RIGHT,buff=.08)),t=.7)
        self.steps([txt('Hysterese h: verlaufsabhängig',27,Z),txt('fallend → höhere Anzeige',25)],pos=RIGHT*3.4+UP*.1,start=.46,end=.64)
        self.cue(.80); self.a(Create(e),FadeIn(eq('e',28,Y).next_to(e,RIGHT,buff=.08)),t=1)
        self.steps([txt('Elastische Nachwirkung e',27,Y),txt('läuft nach Druckstopp weiter',24)],pos=RIGHT*3.4+DOWN*1.6,start=.80,end=.88)

    def v_baro_static_error(self):
        c=point(-3.4,.1); A,B=2.6,.55
        body=Ellipse(width=2*A,height=2*B,color=FG,fill_color=GRID,fill_opacity=.6,stroke_width=3).move_to(c)
        fin=Polygon(c+point(-A+.35,.3),c+point(-A-.05,1.05),c+point(-A+.35,1.05),c+point(-A+1.0,.4),color=Y,fill_color=Y,fill_opacity=.3,stroke_width=3)
        self.a(Create(body),Create(fin),t=1)
        def sl(d,sg):
            xs=np.linspace(-.3,-6.5,70)   # air flows from the nose (right) to the tail (left)
            return path([point(x,c[1]+sg*(d+(B+.12)*np.sqrt(max(0,1-((x-c[0])/(A+.25))**2))*np.exp(-d))) for x in xs],GRID,2)
        lines=VGroup(*[sl(d,sg) for d in [.25,.6,1.0] for sg in [1,-1]]); self.a(Create(lines),t=1.4)
        ds=VGroup(*[Dot(radius=.05,color=MUTED) for _ in lines])
        self.play(*[MoveAlongPath(dd,l) for dd,l in zip(ds,lines)],run_time=2,rate_func=linear); self.elapsed+=2; self.remove(ds)
        seg=lambda t0,t1,col:ParametricFunction(lambda t:c+point(A*np.cos(t),B*np.sin(t)),t_range=[t0,t1],color=col,stroke_width=9)
        self.cue(.30); self.a(Create(seg(-.22*PI,.22*PI,Z)),FadeIn(txt('+',32,Z).move_to(c+point(A+.35,.45))),t=.8)
        self.a(Create(seg(.3*PI,.55*PI,X)),FadeIn(txt('−',32,X).move_to(c+point(.55,.9))),t=.8)
        self.cue(.50); port=Dot(c+point(-.9,-B*np.sqrt(1-(.9/A)**2)+.0),color=GREEN,radius=.11)
        self.a(FadeIn(port,scale=2),FadeIn(txt('Static Port',21,GREEN).next_to(port,DOWN,buff=.55)),t=.8); self.a(Indicate(port,color=GREEN,scale_factor=2),t=.8)
        self.steps([txt('Oberflächendruck ≠ Umgebungsdruck',25),txt('aufgestaut: Druck ↑',26,Z),txt('beschleunigt: Druck ↓',26,X),txt('Port: günstige Strömung',26,GREEN),eq(r'\text{bis }\pm30\ \mathrm{ft}\ \text{je}\ 100\ \mathrm{kn}',36,Y),txt('flugzeugabhängig · schematisch',22,MUTED)],pos=RIGHT*3.4,start=.14,end=.86)

    def v_baro_temp_error(self):
        g0=-2.6; xs=[-5.3,-3.4,-1.5]; sp=[.8,1.0,1.2]; cols=[X,FG,Z]; names=['kalt','ISA','warm']
        self.a(Create(line(point(-6.3,g0),point(-.5,g0),MUTED,4)),t=.6)
        def levels(i,s): return VGroup(*[line(point(xs[i]-.75,g0+s*(k+1)),point(xs[i]+.75,g0+s*(k+1)),Y if k==2 else cols[i],5 if k==2 else 2) for k in range(4)])
        cols_g=VGroup(*[Rectangle(width=1.5,height=4.0,color=GRID,stroke_width=2).move_to(point(x,g0+2.0)) for x in xs])
        L=[levels(i,1.0) for i in range(3)]
        self.a(Create(cols_g),*[Create(l) for l in L],*[FadeIn(txt(n,22,c).move_to(point(x,g0-.3))) for n,c,x in zip(names,cols,xs)],t=1.2)
        planes=[side_plane(point(xs[i],g0+3.0+.17),.42) for i in range(3)]; self.a(*[FadeIn(p) for p in planes],t=.6)
        self.add(DashedLine(point(-6.3,g0+3.0),point(-.5,g0+3.0),color=MUTED,dash_length=.1),txt('Anzeige',18,MUTED).move_to(point(-6.0,g0+3.25)))
        self.steps([txt('Höhenmesser rechnet mit ISA',26)],pos=RIGHT*3.4+UP*2.1,start=.10,end=.10)
        self.cue(.18); self.a(Transform(cols_g[2],Rectangle(width=1.5,height=4.8,color=GRID,stroke_width=2).move_to(point(xs[2],g0+2.4))),Transform(L[2],levels(2,1.2)),planes[2].animate.shift(UP*.6),t=1.6)
        self.steps([txt('warm: Säule gedehnt → wahre Höhe größer',23,Z)],pos=RIGHT*3.4+UP*1.3,start=.30,end=.30)
        self.cue(.40); self.a(Transform(cols_g[0],Rectangle(width=1.5,height=3.2,color=GRID,stroke_width=2).move_to(point(xs[0],g0+1.6))),Transform(L[0],levels(0,.8)),planes[0].animate.shift(DOWN*.6),t=1.6)
        self.steps([txt('kalt: Säule gestaucht → wahre Höhe kleiner',23,X),txt('kalt = näher am Gelände!',28,Y),eq(r'\approx0{,}4\,\%\ \text{pro}\ 1\,^\circ\mathrm C',36),eq(r'5000\ \mathrm{ft}:\ \approx20\ \mathrm{ft}\ \text{pro}\ ^\circ\mathrm C',32,GREEN),txt('Faustregel, Näherung',22,MUTED)],pos=RIGHT*3.4+DOWN*1.1,start=.50,end=.88)

    def v_baro_pressure_error(self):
        c=point(-3.4,.75); r=1.45; g,win,knob=self._b2_altimeter(c,r); self.a(Create(g),Create(win),FadeIn(knob),t=1.1)
        self.add(txt('1030',int(17*r/1.6)+2,Y).move_to(win),Dot(c,color=FG)); fv=ValueTracker(0.)
        nd=always_redraw(lambda:hand(c,(fv.get_value()%1000)/1000,.85*r,FG,6)); self.a(Create(nd),t=.4)
        self.steps([txt('falscher Bezugsdruck verschiebt Anzeige',25),eq(r'\approx28\ \mathrm{ft}\ \text{pro}\ 1\ \mathrm{hPa}',40),txt('tatsächlich < eingestellt → Anzeige zu hoch',23,Z)],pos=RIGHT*3.35+UP*1.3,start=.08,end=.34)
        self.cue(.36); self.add(txt('tatsächlich 1013,25 hPa',20,Z).move_to(point(-3.4,-.95))); self.play(fv.animate.set_value(454),run_time=2.5); self.elapsed+=2.5
        self.steps([eq(r'(1030-1013{,}25)\cdot28\approx469\ \mathrm{ft}',34,Y),txt('Druckhöhenformel: 454 ft',27,GREEN),txt('Faustregel nah dran · Richtung stimmt',23,MUTED)],pos=RIGHT*3.35+DOWN*1.3,start=.50,end=.84)
        sc=.0072; x0=-6.2
        b1=Rectangle(width=469*sc,height=.38,color=Y,fill_color=Y,fill_opacity=.35); b1.move_to(point(x0,-1.75),aligned_edge=LEFT)
        b2=Rectangle(width=454*sc,height=.38,color=GREEN,fill_color=GREEN,fill_opacity=.35); b2.move_to(point(x0,-2.45),aligned_edge=LEFT)
        self.cue(.56); self.a(GrowFromEdge(b1,LEFT),FadeIn(txt('469 ft',20,Y).next_to(b1,RIGHT,buff=.12)),t=.9)
        self.cue(.66); self.a(GrowFromEdge(b2,LEFT),FadeIn(txt('454 ft',20,GREEN).next_to(b2,RIGHT,buff=.12)),t=.9)

    def v_baro_vapour(self):
        b1=Rectangle(width=2.5,height=2.5,color=X,stroke_width=4).move_to(point(-5.0,.6)); b2=Rectangle(width=2.5,height=2.5,color=GREEN,stroke_width=4).move_to(point(-2.0,.6))
        self.a(Create(b1),Create(b2),FadeIn(txt('trocken (ISA)',22,X).next_to(b1,UP,buff=.12)),FadeIn(txt('feucht',22,GREEN).next_to(b2,UP,buff=.12)),t=1)
        d1=gas(b1,50,7,.9,[X]*50); d2=gas(b2,50,8,.9,[X]*48+[GREEN]*2); self.a(FadeIn(d1),FadeIn(d2),t=.7)
        self.add(txt('gleiches p, gleiches T, gleiche Teilchenzahl',19,MUTED).move_to(point(-3.5,-1.0)))
        self.steps([txt('ISA: trocken (0 % Feuchte)',26),txt('real: bis ≈ 4 Vol.-% Wasserdampf',26,GREEN),txt('fast aller Wasserdampf: Troposphäre',24,MUTED)],pos=RIGHT*3.35+UP*1.4,start=.08,end=.30)
        self.cue(.38); self.a(*[Indicate(d,color=GREEN,scale_factor=2.5) for d in d2[48:]],t=1)
        h2o=Circle(radius=.22,color=GREEN,fill_opacity=.35).move_to(point(-4.6,-1.9)); air=Circle(radius=.32,color=X,fill_opacity=.35).move_to(point(-2.4,-1.9))
        self.a(FadeIn(h2o),FadeIn(air),FadeIn(eq(r'\mathrm{H_2O}',26,GREEN).next_to(h2o,DOWN,buff=.1)),FadeIn(txt('Luft',22,X).next_to(air,DOWN,buff=.1)),FadeIn(eq(r'\approx\tfrac58',34,Y).move_to(point(-3.5,-1.9))),t=1)
        self.steps([eq(r'\rho_{\rm Dampf}\approx\tfrac58\,\rho_{\rm Luft}',38),txt('feuchte Luft etwas leichter',26),txt('wahre Höhe bis ≈ 0,5 % größer',27,Y),txt('klein, eine Richtung → meist vernachlässigt',23,MUTED)],pos=RIGHT*3.35+DOWN*1.2,start=.44,end=.86)
        self.add(txt('Anteile schematisch',17,MUTED).move_to(point(-3.5,-2.95)))

    def v_baro_error_quiz(self):
        q=self.steps([txt('1  Deutlich kältere Luft als ISA: höher oder tiefer?',29),txt('2  Tatsächlicher Druck < Bezugsdruck: Anzeige?',29),txt('3  Anzeige hängt vom Druckverlauf ab: welcher Fehler?',29)],pos=UP*1.6,width=12.2,gap=.3,start=.07,end=.40)
        self.cue(.50); a=stack([txt('1  tiefer als angezeigt → Temperaturfehler',28,X),txt('2  zu hoch → Druckfehler',28,Z),txt('3  Hysterese (geräteintern)',28,Y)],pos=DOWN*1.15,gap=.3,width=12)
        for i,m in enumerate(a): self.cue(.52+.08*i); self.a(FadeIn(m,shift=UP*.1),t=.8)
        self.cue(.82); self.a(FadeIn(txt('ISA · PA/DA · Pitot-Statik · Fahrt · Höhe · Steigrate · Fehler',23,MUTED).move_to(point(0,-2.85))),t=.8)
