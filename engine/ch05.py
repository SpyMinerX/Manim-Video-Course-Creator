"""Chapter 5: Flugnavigation. Visual methods v_<visual> for the scenes in videos/05_*/."""
from common import *

# ---------- chapter helpers (module level, so they never clash with other mixins) ----------
def hv(psi):
    """Unit vector of a heading psi in degrees (clockwise from north, north = screen up)."""
    a=np.radians(psi); return point(np.sin(a),np.cos(a))
def harc(c,r,psi0,psi1,color=Y,sw=4):
    """Arc around c from heading psi0 clockwise to heading psi1."""
    return Arc(radius=r,start_angle=np.radians(90-psi0),angle=-np.radians(psi1-psi0),arc_center=c,color=color,stroke_width=sw)
def sarc(c,r,pa,pb,color=Y,sw=4):
    """Shorter arc between headings pa and pb (degrees), whatever their order."""
    d=(pb-pa+180)%360-180
    return harc(c,r,pa,pa+d,color,sw) if d>=0 else harc(c,r,pa+d,pa,color,sw)
def screen_heading(v):
    """Heading (deg, clockwise from screen up) of a screen vector."""
    return np.degrees(np.arctan2(v[0],v[1]))%360
def rose(c,r,color=GRID):
    g=VGroup(Circle(radius=r,color=color,stroke_width=2).move_to(c))
    for a in range(0,360,30): g.add(line(c+hv(a)*(r-.13),c+hv(a)*r,MUTED,2))
    return g
def mini_plane(pos,psi,s=.3):
    return plane().scale(s).rotate(-np.radians(psi)).move_to(pos)
def card(p,w,h,color,label,size=26,lcolor=None):
    b=RoundedRectangle(width=w,height=h,corner_radius=.14,color=color).move_to(p)
    return VGroup(b,fit(txt(label,size,lcolor or color),w-.25).move_to(p))
def card_arrow(p,q,w,h,color=MUTED,gap=.07):
    """Arrow from the edge of a w x h box centred at p to the edge of the same-sized box at q."""
    d=normalize(q-p); e=min(w/2/max(abs(d[0]),1e-9),h/2/max(abs(d[1]),1e-9))+gap
    return arrow(p+d*e,q-d*e,color)
def dim_line(a,b,color,label,size=24,side=DOWN,buff=.12):
    """Dimension line a-b with end ticks and a label."""
    n=normalize(np.cross(b-a,OUT)) if np.linalg.norm(b-a)>0 else UP
    g=VGroup(line(a,b,color,3),line(a+n*.1,a-n*.1,color,3),line(b+n*.1,b-n*.1,color,3))
    lab=txt(label,size,color).next_to((a+b)/2,side,buff=buff); return VGroup(g,lab)
def right_mark(p,u,v,s=.2,color=MUTED):
    """Right-angle marker at p between unit directions u and v."""
    return path([p+u*s,p+(u+v)*s,p+v*s],color,2)
def half_disc(c,r,a0,a1,color,op):
    pts=[c+r*point(np.cos(a),np.sin(a)) for a in np.linspace(a0,a1,60)]
    return Polygon(*pts,stroke_width=0,fill_color=color,fill_opacity=op)
def mercator_jfk(o=point(-3.4,-.35),s=4.0):
    """Schematic conformal Mercator sketch JFK-LHR: returns (grid, m, great-circle points, jfk, lhr)."""
    lonc=-36.6; yc=np.arcsinh(np.tan(np.radians(47.5)))
    def m(lat,lon): return o+point(s*np.radians(lon-lonc),s*(np.arcsinh(np.tan(np.radians(lat)))-yc))
    g=VGroup(*[line(m(35,lon),m(60,lon),GRID,1.5) for lon in [-75,-60,-45,-30,-15,0]],*[line(m(lat,-76),m(lat,3),GRID,1.5) for lat in [40,50,60]])
    g.add(*[txt(f'{lat}° N',18,MUTED).next_to(m(lat,-76),LEFT,buff=.08) for lat in [40,50,60]])
    a,b=latlon(40.644,-73.722),latlon(51.471,.453); ang=np.arccos(np.dot(a,b)); pts=[]
    for t in np.linspace(0,1,120):
        v=(np.sin((1-t)*ang)*a+np.sin(t*ang)*b)/np.sin(ang); pts.append(m(np.degrees(np.arcsin(v[2])),np.degrees(np.arctan2(v[1],v[0]))))
    return g,m,pts,m(40.644,-73.722),m(51.471,.453)

class Ch05:
    def _c5_reveal(self,items,times,pos=RIGHT*3.2,gap=.33,width=6):
        """Stack items on the right and fade each one in at its cue fraction."""
        g=stack(items,pos,gap,width)
        for m,t in zip(g,times): self.cue(t); self.a(FadeIn(m,shift=UP*.1),t=.8)
        return g

    # ======================= 23 · Luftfahrtkarten =======================
    def v_e23_methods(self):
        frame=RoundedRectangle(width=6.2,height=5.7,corner_radius=.2,color=MUTED,stroke_width=2).move_to(point(-3.5,-.25))
        self.a(Create(frame),FadeIn(txt('Karte (schematisch)',20,MUTED).next_to(frame,DOWN,buff=-.38).shift(RIGHT*1.6)))
        items=[txt('Sichtnavigation: Merkmale am Boden',27,X),txt('Funknavigation: Funksignale (Kap. 6)',27,GREEN),txt('Koppelnavigation (dead reckoning)',27,Y),
               eq(r'\Delta s=v\,\Delta t,\quad v\ \text{konstant je Intervall}',34),eq(r'120\ \mathrm{kt}\cdot\tfrac{10}{60}\ \mathrm h=20\ \mathrm{NM}',38,Y),txt('Position · Karte · Kursrechnung',26,MUTED)]
        g=stack(items,RIGHT*3.35,.42,6.1)
        river=VMobject(color=X,stroke_width=5).set_points_smoothly([point(-6.3,2.1),point(-5.5,1.5),point(-5.15,.7),point(-5.45,-.1),point(-5.0,-.9),point(-4.3,-1.6),point(-3.9,-2.95)])
        road=line(point(-6.5,-.6),point(-.5,.55),MUTED,4)
        town=VGroup(*[Square(.22,color=FG,fill_opacity=.3).move_to(point(x,y)) for x,y in [(-3.55,.15),(-3.25,.2),(-3.4,-.12),(-3.1,-.08)]])
        self.cue(.15); self.a(Create(river),Create(road),FadeIn(town),t=1.6)
        self.add(txt('Fluss',20,X).move_to(point(-6.1,.9)),txt('Ort',20).move_to(point(-3.3,.55)),txt('Straße',20,MUTED).move_to(point(-1.3,.85)))
        self.a(FadeIn(g[0],shift=UP*.1),t=.8)
        mast=VGroup(Polygon(point(-1.55,1.1),point(-1.25,1.1),point(-1.4,1.7),color=GREEN,fill_opacity=.3),Dot(point(-1.4,1.75),radius=.06,color=GREEN))
        waves=VGroup(*[Arc(radius=r,start_angle=-.2*PI,angle=1.4*PI,arc_center=point(-1.4,1.75),color=GREEN,stroke_width=2.5) for r in [.35,.6,.85]])
        self.cue(.32); self.a(FadeIn(mast),FadeIn(g[1],shift=UP*.1),t=.8); self.a(LaggedStart(*[Create(w) for w in waves],lag_ratio=.3),t=1.2)
        self.cue(.43); self.a(FadeIn(g[2],shift=UP*.1),t=.8)
        start=point(-5.9,-2.45); legs=[point(1.35,.85),point(1.35,.55),point(1.2,.9)]; p=start.copy()
        self.cue(.49); self.a(FadeIn(Dot(start,color=Y,radius=.09)),FadeIn(txt('Start',20,Y).next_to(start,UP,buff=.1)),t=.6)
        pl=mini_plane(start,screen_heading(legs[0]),.18)
        self.cue(.57); self.a(FadeIn(g[3],shift=UP*.1),FadeIn(pl),t=.8)
        for i,d in enumerate(legs):
            if i==0: self.cue(.63); self.a(FadeIn(g[4],shift=UP*.1),t=.8)
            if i==1: self.cue(.75)
            q=p+d; self.a(GrowArrow(arrow(p,q,Y)),pl.animate.rotate(0).move_to(q),t=1.3); self.add(Dot(q,color=Y,radius=.06)); p=q
        self.add(txt('Δs = v·Δt',20,Y).move_to(point(-3.0,-1.45)))
        self.cue(.87); self.a(FadeIn(g[5],shift=UP*.1),t=.8)

    def v_e23_sphere_triangle(self):
        self.a(Create(earth()),t=2)
        g=stack([txt('Flächentreue · Längentreue · Winkeltreue',27),txt('nicht alle zugleich exakt erreichbar',27,Z),eq(r'\text{Kugel: }3\cdot90^\circ=270^\circ',42,Y),eq(r'\text{Ebene: }180^\circ',42),txt('Karte = Kompromiss',30),txt('Kursabnahme → Winkeltreue',30,GREEN)],RIGHT*3.3,.42,6.1)
        self.cue(.11); self.a(FadeIn(g[0],shift=UP*.1),t=.8); self.cue(.14); self.a(FadeIn(g[1],shift=UP*.1),t=.8)
        segs=[[(a,0) for a in np.linspace(0,90,60)],[(a,90) for a in np.linspace(90,0,60)],[(0,b) for b in np.linspace(90,0,60)]]
        curves=[geo_curve(s,color=Y,sw=6) for s in segs]; dot=Dot(gp(latlon(0,0)),color=Y,radius=.1)
        self.cue(.29); self.add(dot); self.a(Create(curves[0]),MoveAlongPath(dot,curves[0]),t=2.5)
        self.cue(.39); self.a(Create(curves[1]),MoveAlongPath(dot,curves[1]),t=2.5); self.a(Create(curves[2]),MoveAlongPath(dot,curves[2]),t=2.5)
        marks=VGroup(*[txt('90°',22,Y).move_to(gp(latlon(*ll))) for ll in [(11,10),(70,45),(11,78)]])
        self.cue(.54); self.a(FadeIn(marks),FadeIn(g[2],shift=UP*.1),t=1)
        self.cue(.63); self.a(FadeIn(g[3],shift=UP*.1),t=.8)
        self.cue(.73); self.a(Indicate(VGroup(*curves),color=Z),t=1.2)
        self.cue(.84); self.a(FadeIn(g[4],shift=UP*.1),t=.8); self.cue(.95); self.a(FadeIn(g[5],shift=UP*.1),t=.8)

    def v_e23_lambert_cone(self):
        c=point(-3.3,-1.05); R=2.0
        def par(phi,color=GRID,sw=2): return Ellipse(width=2*R*np.cos(np.radians(phi)),height=.34*np.cos(np.radians(phi)),color=color,stroke_width=sw).move_to(c+UP*R*np.sin(np.radians(phi)))
        globe=VGroup(Circle(radius=R,color=X,fill_color=X,fill_opacity=.08).move_to(c),*[par(p) for p in [-60,-30,30,60]],par(0,X),DashedLine(c+DOWN*2.15,c+UP*3.25,color=MUTED,dash_length=.1))
        self.a(Create(globe),t=1.8)
        g=stack([txt('Lambert Conformal Conic',30,GREEN),txt('Beispiel: ICAO-Karte',26,MUTED),txt('Kegelspitze über dem Pol',27),txt('Schnitt auf zwei Standardparallelen',27,Y),txt('dort: Längenmaßstab korrekt',27,Y),txt('innen / außen: Maßstab weicht ab',27,Z),txt('konform = winkeltreu',29,GREEN),txt('nicht überall längen-/flächentreu',26,Z),txt('schematisch',22,MUTED)],RIGHT*3.3,.27,6.1)
        self.cue(.0); self.a(FadeIn(g[0],shift=UP*.1),t=.8); self.cue(.12); self.a(FadeIn(g[1],shift=UP*.1),t=.8)
        p1,p2=np.radians(25),np.radians(55); P1=point(R*np.cos(p1),R*np.sin(p1)); P2=point(R*np.cos(p2),R*np.sin(p2)); d=normalize(P2-P1)
        apex=c+P2+d*(P2[0]/-d[0]); base_y=-.45; t=(P1[1]-base_y)/d[1]; Bp=c+P1-d*t; Bm=Bp.copy(); Bm[0]=2*c[0]-Bp[0]
        cone=VGroup(Polygon(apex,Bm,Bp,color=GREEN,fill_color=GREEN,fill_opacity=.12,stroke_width=4),DashedLine(Bm,Bp,color=GREEN,dash_length=.1),
                    Ellipse(width=Bp[0]-Bm[0],height=.4,color=GREEN,stroke_width=2).move_to((Bm+Bp)/2))
        self.cue(.18); self.a(Create(cone),FadeIn(g[2],shift=UP*.1),t=2)
        sps=VGroup(par(25,Y,6),par(55,Y,6))
        self.cue(.31); self.a(Create(sps),t=1.5); self.cue(.42); self.a(FadeIn(g[3],shift=UP*.1),Indicate(sps,color=Y),t=1)
        self.cue(.46); self.a(FadeIn(g[4],shift=UP*.1),t=.8)
        inner=VGroup(*[line(c+point(s*P1[0],P1[1]),c+point(s*P2[0],P2[1]),Z,6) for s in [1,-1]])
        self.cue(.60); self.a(Create(inner),FadeIn(g[5],shift=UP*.1),t=1.2); self.add(txt('innen',20,Z).move_to(c+point(.6,1.25)))
        self.cue(.78); self.a(FadeIn(g[6],shift=UP*.1),t=.8); self.cue(.84); self.a(FadeIn(g[7],shift=UP*.1),t=.8); self.cue(.89); self.a(FadeIn(g[8],shift=UP*.1),t=.8)

    def v_e23_lambert_grid(self):
        S=point(-3.3,4.4); th=np.radians(24); radii=[2.3,3.22,4.14,5.06,5.98,6.9]
        def P(r,t): return S+r*point(np.sin(t),-np.cos(t))
        cone=Polygon(point(-3.3,2.3),point(-4.5,-.4),point(-2.1,-.4),color=GREEN,fill_color=GREEN,fill_opacity=.12)
        sector=Polygon(*[P(6.9,t) for t in np.linspace(-th,th,40)],*[P(2.3,t) for t in np.linspace(th,-th,40)],color=GREEN,fill_color=GREEN,fill_opacity=.08)
        self.a(Create(cone),t=1); self.a(Transform(cone,sector),t=2.2)
        g=stack([txt('Kegel aufschneiden und abrollen',27),txt('Meridiane: gerade, konvergent',27),txt('Breitenkreise: konzentrische Bögen',27,X),txt('Standardparallelen: Maßstab stimmt',27,Y),txt('rwN ≠ oberer Blattrand',29,GREEN),txt('Schnittwinkel 90° → winkeltreu',27,Z),txt('Konvergenz stark übertrieben',22,MUTED)],RIGHT*3.4,.38,5.9)
        self.cue(.05); self.a(FadeIn(g[0],shift=UP*.1),t=.8)
        mer=VGroup(*[line(P(2.3,t),P(6.9,t),FG,2) for t in np.radians([-24,-16,-8,0,8,16,24])])
        self.cue(.15); self.a(Create(mer),FadeIn(g[1],shift=UP*.1),t=1.6)
        arcs=VGroup(*[Arc(radius=r,start_angle=-PI/2-th,angle=2*th,arc_center=S,color=X,stroke_width=2) for r in radii])
        self.cue(.26); self.a(Create(arcs),FadeIn(g[2],shift=UP*.1),t=1.6)
        sps=VGroup(*[Arc(radius=r,start_angle=-PI/2-th,angle=2*th,arc_center=S,color=Y,stroke_width=6) for r in [3.22,5.98]])
        self.cue(.33); self.a(Create(sps),FadeIn(g[3],shift=UP*.1),t=1.4)
        self.cue(.44); self.a(FadeIn(g[4],shift=UP*.1),t=.8)
        self.cue(.55)
        for t in [-th,th]:
            q=P(5.5,t); n=normalize(S-q); side=RIGHT if t>0 else LEFT
            self.a(GrowArrow(arrow(q,q+n*1.15,GREEN)),Create(DashedLine(q,q+UP*1.15,color=MUTED,dash_length=.08)),Create(sarc(q,.55,0,screen_heading(n),Z,3)),t=1)
            self.add(txt('rwN',20,GREEN).next_to(q+n*.8,-side,buff=.12),txt('Blatt',18,MUTED).next_to(q+UP*.9,side,buff=.1))
        q=P(5.06,np.radians(8)); u=normalize(q-S); v=point(np.cos(np.radians(8)),np.sin(np.radians(8)))
        self.cue(.79); self.a(Create(right_mark(q,-u,v,.22,Z)),FadeIn(g[5],shift=UP*.1),Flash(q,color=Z,flash_radius=.4),t=1)
        self.cue(.94); self.a(FadeIn(g[6],shift=UP*.1),t=.8)

    def v_e23_icao_course(self):
        S=point(-3.4,11.0)
        def M(phi,lam):
            r=12.6-2.0*(phi-49); t=np.radians(8*(lam-11.5)); return S+r*point(np.sin(t),-np.cos(t))
        mer=VGroup(*[line(M(50.9,lam),M(48.45,lam),FG,2) for lam in [10,11,12,13]])
        pars=VGroup(*[Arc(radius=12.6-2*(phi-49),start_angle=-PI/2-np.radians(12),angle=np.radians(24),arc_center=S,color=X,stroke_width=2) for phi in [48.5,49,49.5,50,50.5]])
        self.a(Create(mer),Create(pars),t=1.8)
        g=stack([txt('ICAO-Karte, Bereich München',26),txt('Gradnetz: 11° E · 12° E · 49° N',26,MUTED),txt('Schema, keine echte Karte',22,MUTED),txt('Entfernung: Kartenlänge + Maßstab',26,X),txt('rwK: am Meridian durch A',27,GREEN),txt('nicht am Blattrand',27,Z),txt('Konvergenz: wichtig bei langen Strecken',25,Y),txt('Messung: aktuelle, maßstabsgerechte Karte',23,MUTED)],RIGHT*3.45,.33,5.9)
        self.cue(.07); self.a(FadeIn(g[0],shift=UP*.1),t=.8)
        labs=VGroup(txt('11° E',20,MUTED).next_to(M(48.45,11),DOWN,buff=.1),txt('12° E',20,MUTED).next_to(M(48.45,12),DOWN,buff=.1),txt('49° N',20,X).next_to(M(49,12.55),UP,buff=.08))
        self.cue(.16); self.a(FadeIn(labs),FadeIn(g[1],shift=UP*.1),Indicate(VGroup(mer[1],mer[2],pars[1]),color=Y),t=1.2)
        self.cue(.31); self.a(FadeIn(g[2],shift=UP*.1),t=.8)
        A,B=M(48.8,10.6),M(50.2,12.3)
        self.a(FadeIn(Dot(A,color=FG)),FadeIn(Dot(B,color=FG)),FadeIn(txt('A',24).next_to(A,DOWN+LEFT,buff=.06)),FadeIn(txt('B',24).next_to(B,UP+RIGHT,buff=.06)),t=.6)
        ab=line(A,B,Y,4); self.a(Create(ab),t=1)
        bar=VGroup(line(point(-6.2,2.4),point(-6.2+np.linalg.norm(B-A)+.3,2.4),MUTED,3),*[line(point(x,2.3),point(x,2.5),MUTED,2) for x in np.linspace(-6.2,-6.2+np.linalg.norm(B-A)+.3,6)])
        self.cue(.38); self.a(Create(bar),FadeIn(txt('Maßstabsleiste',18,MUTED).next_to(bar,UP,buff=.1).align_to(bar,LEFT)),FadeIn(g[3],shift=UP*.1),t=1)
        cp=ab.copy().set_color(X); self.a(cp.animate.put_start_and_end_on(point(-6.2,2.4),point(-6.2+np.linalg.norm(B-A),2.4)),t=1.6)
        n=normalize(S-A); crs=screen_heading(B-A); mh=screen_heading(n)
        self.cue(.52); self.a(GrowArrow(arrow(A,A+n*2.0,GREEN)),Create(harc(A,1.25,mh,crs,GREEN,4)),FadeIn(g[4],shift=UP*.1),t=1.1)
        self.add(txt('rwK',18,GREEN).move_to(A+hv((mh+crs)/2)*.9))
        self.cue(.59); self.a(Create(DashedLine(A,A+UP*2.0,color=Z,dash_length=.09)),Create(harc(A,1.75,0,crs,Z,3)),FadeIn(g[5],shift=UP*.1),t=1.1)
        self.add(txt('Blatt',20,Z).move_to(A+UP*2.2+LEFT*.15))
        self.cue(.74); self.a(Indicate(mer,color=GREEN),t=1.2)
        self.cue(.86); self.a(FadeIn(g[6],shift=UP*.1),t=.8); self.cue(.93); self.a(FadeIn(g[7],shift=UP*.1),t=.8)

    def v_e23_three_questions(self):
        qs=[('1','Welche Entfernung? Maßstab beachtet?',X,'Kartenmaßstab'),('2','Welcher Kurs? rechtweisend · magnetisch · Kompass',GREEN,'Meridian → rwK'),('3','Welche Einflüsse? Missweisung · Deviation · Wind',Y,'OM · dev · Wind')]
        times=[.10,.23,.41]
        for (n,q,col,tag),t,y in zip(qs,times,[2.05,.85,-.35]):
            self.cue(t); b=RoundedRectangle(width=8.4,height=.95,corner_radius=.14,color=col).move_to(point(-2.0,y))
            num=VGroup(Circle(radius=.28,color=col,fill_opacity=.25).move_to(point(-5.75,y)),txt(n,28,col).move_to(point(-5.75,y)))
            self.a(Create(b),FadeIn(num),FadeIn(fit(txt(q,26),6.9).move_to(point(-1.5,y))),t=1)
            tg=fit(txt(tag,24,col),3.4).move_to(point(4.55,y)); self.a(FadeIn(tg),t=.6)
            if n=='2': self.cue(.30); self.a(Indicate(tg,color=GREEN),t=.8)
        labels=['rwK','− OM','− dev','Wind','Steuerkurs · Track']; cols=[GREEN,FG,FG,Y,X]; xs=[-5.3,-3.1,-.9,1.3,4.4]; ws=[1.6,1.6,1.6,1.6,3.6]; yb=-1.85
        self.cue(.58)
        for i,(s,col,x,w) in enumerate(zip(labels,cols,xs,ws)):
            self.a(FadeIn(card(point(x,yb),w,.8,col,s,25)),t=.55)
            if i: self.a(GrowArrow(arrow(point(xs[i-1]+ws[i-1]/2+.07,yb),point(x-w/2-.07,yb),MUTED)),t=.35)
        self.cue(.76); self.a(FadeIn(txt('Folge 24',22,MUTED).move_to(point(-2.0,yb-.75))),FadeIn(txt('Folge 25',22,MUTED).move_to(point(1.3,yb-.75))),t=.8)
        self.add(Brace(VGroup(Dot(point(-3.9,yb-.45)),Dot(point(-.1,yb-.45))),DOWN,buff=0,color=MUTED).scale([1,.5,1]).move_to(point(-2.0,yb-.5)))
        self.cue(.90); self.a(Indicate(VGroup(*[m for m in self.mobjects if isinstance(m,RoundedRectangle)]),color=FG,scale_factor=1.02),t=1.2)

    def v_e23_daylength(self):
        c=point(-3.8,-.25); R=2.25; eps=np.radians(23.44)
        self.a(Create(Circle(radius=R,color=MUTED).move_to(c)),t=1.2)
        lats=[66.5,23.5,0,-23.5,-66.5]
        def chord(phi,e):
            u=point(np.sin(e),np.cos(e)); w=point(np.cos(e),-np.sin(e)); m=c+R*np.sin(np.radians(phi))*u; h=R*np.cos(np.radians(phi))
            return m-h*w,m+h*w
        axis=VGroup(line(c+DOWN*(R+.35),c+UP*(R+.35),Z,4),txt('N',26,Z).move_to(c+UP*(R+.6)),txt('S',26,Z).move_to(c+DOWN*(R+.6)))
        chords=VGroup(*[DashedLine(*chord(p,0),color=X if p==0 else GRID,dash_length=.08) for p in lats])
        self.a(Create(axis),Create(chords),t=1.4)
        self.cue(.19); self.a(Rotate(VGroup(axis,chords),-eps,about_point=c),t=2)
        self.add(DashedLine(c+UP*R,c+UP*(R+.6),color=MUTED,dash_length=.07),harc(c,R+.45,0,23.44,Z,3),txt('23,44°',20,Z).next_to(c+UP*(R+.45),LEFT,buff=.12))
        day=half_disc(c,R,-PI/2,PI/2,Y,.22); night=half_disc(c,R,PI/2,1.5*PI,GRID,.75)
        rays=VGroup(*[arrow(point(.25,c[1]+y),point(c[0]+np.sqrt(R**2-y**2)+.08,c[1]+y),Y) for y in [-1.6,-.8,.8,1.6]])
        self.cue(.29); self.a(FadeIn(day),FadeIn(night),t=1.2); self.bring_to_front(chords,axis)
        self.cue(.35); self.a(LaggedStart(*[GrowArrow(r) for r in rays],lag_ratio=.15),t=1.2)
        sub=arrow(point(.25,c[1]),c+RIGHT*R,Y); sub.set_stroke(width=7)
        head=fit(txt('21. Juni: mittags senkrecht über 23,5° N',25,Y),5.6).move_to(point(3.45,2.55))
        self.a(GrowArrow(sub),FadeIn(head),t=1)
        self.cue(.45); self.a(Create(DashedLine(c+DOWN*R,c+UP*R,color=FG,dash_length=.1)),t=1)
        lit=VGroup()
        for p in lats[:4]:
            a,b=chord(p,eps); t0=(c[0]-a[0])/(b[0]-a[0]); s=a+max(0,t0)*(b-a); lit.add(line(s,b,Y,6))
        self.cue(.51); self.a(Create(lit),t=1.6)
        rows=[('Nordpol: Polartag (bis 6 Monate)',GREEN),('66,5° N Polarkreis: 24 h',Y),('23,5° N Wendekreis: ≈ 13½ h',Y),('0° Äquator: 12 h',X),('23,5° S Wendekreis: ≈ 10½ h',MUTED),('66,5° S Polarkreis: 0 h',MUTED),('Südpol: Polarnacht',MUTED),('idealisiert · ohne Refraktion',MUTED)]
        g=stack([fit(txt(s,25,col),5.6) for s,col in rows],point(3.45,-.15),.3,5.6); g[-1].scale(.85,about_edge=LEFT)
        for i,t in zip([3,2,1,0,4,5,6,7],[.60,.63,.66,.70,.78,.81,.84,.88]): self.cue(t); self.a(FadeIn(g[i],shift=UP*.1),t=.7)

    def v_e23_quiz(self):
        S=point(-3.4,6.5); ths=np.radians([-18,-9,0,9,18])
        def P(r,t): return S+r*point(np.sin(t),-np.cos(t))
        mer=VGroup(*[line(P(4.4,t),P(9.6,t),FG if t else MUTED,2) for t in ths]); mer[2].set_stroke(MUTED,3)
        arcs=VGroup(*[Arc(radius=r,start_angle=-PI/2-np.radians(19),angle=np.radians(38),arc_center=S,color=Y if r in (5.6,8.4) else X,stroke_width=4 if r in (5.6,8.4) else 2) for r in [4.4,5.6,7.0,8.4,9.6]])
        self.a(Create(mer),Create(arcs),t=1.8); self.add(txt('Mittelmeridian',18,MUTED).next_to(P(4.4,0),UP,buff=.22))
        g=stack([txt('Blattrand oder Meridian?',30,Y),txt('Wo stimmt der Maßstab?',30,Y),txt('Pause',24,MUTED),txt('rwK: am Meridian durch A',28,GREEN),txt('Fehler wächst mit Abstand zum Mittelmeridian',24),txt('Maßstab: auf den Standardparallelen',26,Y),txt('Äquator am 21. Juni: 12 h',27,X),txt('Tag-Nacht-Grenze halbiert den Großkreis',24)],RIGHT*3.45,.3,5.9)
        A,B=P(8.0,np.radians(-18)),P(5.9,np.radians(7))
        self.cue(.03); self.a(FadeIn(Dot(A)),FadeIn(Dot(B)),FadeIn(txt('A',24).next_to(A,LEFT,buff=.12)),FadeIn(txt('B',24).next_to(B,UP,buff=.12)),Create(line(A,B,Y,4)),t=1.2)
        crs=screen_heading(B-A); n=normalize(S-A); mh=screen_heading(n)
        self.cue(.16); self.a(Create(DashedLine(A,A+UP*1.9,color=Z,dash_length=.08)),Create(harc(A,1.45,0,crs,Z,3)),FadeIn(txt('Blatt',20,Z).move_to(A+UP*2.12)),t=1)
        self.a(GrowArrow(arrow(A,A+n*1.9,GREEN)),Create(harc(A,1.0,mh,crs,GREEN,4)),t=1)
        self.cue(.30); self.a(FadeIn(g[0],shift=UP*.1),t=.7); self.a(FadeIn(g[1],shift=UP*.1),t=.7)
        self.cue(.41); self.a(FadeIn(g[2],shift=UP*.1),t=.6)
        self.cue(.45); self.a(FadeIn(g[3],shift=UP*.1),Indicate(mer[0],color=GREEN),t=1)
        self.cue(.51); self.a(FadeIn(g[4],shift=UP*.1),t=.8)
        self.cue(.67); self.a(FadeIn(g[5],shift=UP*.1),Indicate(VGroup(arcs[1],arcs[3]),color=Y),t=1)
        self.cue(.80); self.a(FadeIn(g[6],shift=UP*.1),t=.8); self.cue(.89); self.a(FadeIn(g[7],shift=UP*.1),t=.8)

    # ======================= 24 · Kursbegriffe =======================
    def _c5_norths(self,c,dirs,r=2.15):
        """Rose with north arrows; dirs = [(heading,label,color,length,label_offset)]."""
        self.add(rose(c,r)); arrs=VGroup()
        for psi,lab,col,l,off in dirs:
            tip=c+hv(psi)*l; a=arrow(c,tip,col); arrs.add(VGroup(a,txt(lab,22,col).move_to(tip+off)))
        return arrs

    def v_e24_norths(self):
        c=point(-3.4,-.35)
        arrs=self._c5_norths(c,[(0,'rwN',X,2.15,UP*.25),(20,'mwN',GREEN,2.0,UP*.25),(40,'KN',Z,1.85,RIGHT*.4),(85,'Kurs',Y,2.05,RIGHT*.5)])
        g=stack([txt('rwN · rechtweisend Nord · True North',25,X),txt('mwN · missweisend Nord · Magnetic North',25,GREEN),txt('KN · Kompassnord · Compass North',25,Z),txt('OM · Ortsmissweisung · Variation',25),txt('(in Folge 4: Mw)',21,MUTED),txt('dev · Deviation',25),txt('rwK · mwK · KK',27,Y),txt('True · Magnetic · Compass Course',23,Y)],RIGHT*3.35,.3,6.1)
        self.cue(.02); self.a(GrowArrow(arrs[0][0]),FadeIn(arrs[0][1]),t=.8); self.a(GrowArrow(arrs[1][0]),FadeIn(arrs[1][1]),t=.8); self.a(GrowArrow(arrs[2][0]),FadeIn(arrs[2][1]),t=.8)
        for i,t in enumerate([.19,.29,.37]): self.cue(t); self.a(FadeIn(g[i],shift=UP*.1),Indicate(arrs[i],color=[X,GREEN,Z][i]),t=1)
        self.cue(.48); self.a(Create(harc(c,1.45,0,20,GREEN,5)),FadeIn(g[3],shift=UP*.1),t=1); self.add(txt('OM',17,GREEN).move_to(c+hv(10)*1.2))
        self.cue(.61); self.a(FadeIn(g[4],shift=UP*.1),t=.7)
        self.cue(.71); self.a(Create(harc(c,1.45,20,40,Z,5)),FadeIn(g[5],shift=UP*.1),t=1); self.add(txt('dev',17,Z).move_to(c+hv(30)*1.2))
        self.cue(.78); self.a(GrowArrow(arrs[3][0]),FadeIn(arrs[3][1]),t=.9)
        self.cue(.82); self.a(FadeIn(g[6],shift=UP*.1),Create(harc(c,.55,0,85,X,3)),Create(harc(c,.75,20,85,GREEN,3)),Create(harc(c,.95,40,85,Z,3)),t=1.2)
        self.a(FadeIn(g[7],shift=UP*.1),t=.7)
        self.cue(.92); self.a(Indicate(arrs[3],color=Y),t=1.2); self.add(txt('Winkel schematisch',20,MUTED).move_to(c+DOWN*2.55))

    def v_e24_chain(self):
        c=point(-3.4,-.35)
        arrs=self._c5_norths(c,[(0,'rwN',X,2.15,UP*.25),(20,'mwN',GREEN,2.0,UP*.25),(40,'KN',Z,1.85,RIGHT*.4),(85,'Kurs',Y,2.05,RIGHT*.5)])
        self.a(*[FadeIn(a) for a in arrs],t=1)
        g=stack([txt('Uhrzeigersinn · Ost positiv',27),eq(r'\mathrm{mwK}=\mathrm{rwK}-\mathrm{OM}',42,GREEN),eq(r'\mathrm{KK}=\mathrm{mwK}-\mathrm{dev}',42,Z),eq(r'\boxed{\mathrm{KK}=\mathrm{rwK}-\mathrm{OM}-\mathrm{dev}}',44,Y),txt('West negativ:  −(−x) = +x',27),txt('OM: Karte · dev: Flugzeug, Geräte',26),txt('Konvention der Quelle prüfen!',26,Z)],RIGHT*3.3,.38,6.0)
        self.cue(.04); self.a(Create(harc(c,.7,0,85,X,5)),t=1); self.add(txt('rwK',22,X).move_to(c+point(-1.3,-2.6)))
        self.cue(.09); self.a(FadeIn(g[0],shift=UP*.1),t=.8)
        self.cue(.14); self.a(Indicate(arrs[1],color=GREEN),t=1)
        self.cue(.23); self.a(Create(harc(c,1.05,20,85,GREEN,5)),t=1); self.add(txt('mwK',22,GREEN).move_to(c+point(0,-2.6)))
        self.cue(.31); self.a(FadeIn(g[1],shift=UP*.1),t=.8)
        self.cue(.40); self.a(Create(harc(c,1.4,40,85,Z,5)),FadeIn(g[2],shift=UP*.1),t=1); self.add(txt('KK',22,Z).move_to(c+point(1.3,-2.6)))
        self.cue(.58); self.a(FadeIn(g[3],shift=UP*.1),t=1)
        self.cue(.64); self.a(FadeIn(g[4],shift=UP*.1),t=.8)
        self.cue(.74); self.a(FadeIn(g[5],shift=UP*.1),t=.8)
        self.cue(.87); self.a(FadeIn(g[6],shift=UP*.1),t=.8)

    def v_e24_dev_table(self):
        hdg=['N','30°','60°','O','120°','150°','S','210°','240°','W','300°','330°']; cmp_=['001°','031°','062°','090°','119°','149°','179°','208°','237°','269°','301°','332°']
        xs=[-4.85+.96*i for i in range(12)]; y1,y2=2.25,1.55
        # demo: compass field with a disturbance that turns with the aircraft
        pc=point(-5.3,-1.55); vc=point(-2.6,-2.55); tr=ValueTracker(0)
        pl=always_redraw(lambda: mini_plane(pc,tr.get_value(),.3))
        base=arrow(vc,vc+UP*1.6,GREEN)
        def dist():
            d=hv(tr.get_value()+70)*.6; return VGroup(arrow(vc+UP*1.6,vc+UP*1.6+d,Z),arrow(vc,vc+UP*1.6+d,Y))
        dv=always_redraw(dist)
        self.a(FadeIn(pl),GrowArrow(base),t=1); self.add(dv,txt('Erdfeld',18,GREEN).next_to(vc,DOWN,buff=.1),txt('Störfeld dreht mit',18,Z).move_to(vc+point(1.55,1.95)),txt('Kompass folgt',18,Y).move_to(vc+point(1.45,.55)))
        self.cue(.17); self.play(tr.animate.set_value(360),run_time=6,rate_func=linear); self.elapsed+=6
        pl.clear_updaters(); dv.clear_updaters()
        self.cue(.36); labs=VGroup(txt('Steuerkurs',19,MUTED).move_to(point(-6.15,y1)),txt('Kompass',19,MUTED).move_to(point(-6.15,y2)))
        self.a(FadeIn(labs),Create(line(point(-6.75,(y1+y2)/2),point(6.6,(y1+y2)/2),GRID,2)),t=.8)
        cols=VGroup(*[VGroup(txt(h,24).move_to(point(x,y1)),txt(k,24,Y).move_to(point(x,y2))) for h,k,x in zip(hdg,cmp_,xs)])
        self.cue(.41); self.a(LaggedStart(*[FadeIn(cl,shift=DOWN*.1) for cl in cols],lag_ratio=.15),t=3)
        hl=RoundedRectangle(width=.92,height=1.35,corner_radius=.1,color=Z).move_to(point(xs[8],(y1+y2)/2))
        self.cue(.51); self.a(Create(hl),t=.8)
        g=stack([eq(r'\mathrm{KK}=\mathrm{mwK}-\mathrm{dev}',38),eq(r'237^\circ=240^\circ-\mathrm{dev}',38),eq(r'\mathrm{dev}=+3^\circ',44,Y),txt('Messwerte eines Beispielflugzeugs',23,MUTED),txt('flugzeugspezifisch · Elektrik an/aus',23,MUTED)],point(3.3,-1.1),.25,5.6)
        self.cue(.58); self.a(FadeIn(g[0],shift=UP*.1),t=.8); self.cue(.66); self.a(FadeIn(g[1],shift=UP*.1),t=.8); self.cue(.74); self.a(FadeIn(g[2],shift=UP*.1),t=.8)
        self.cue(.83); self.a(FadeIn(g[3],shift=UP*.1),t=.8); self.cue(.90); self.a(FadeIn(g[4],shift=UP*.1),t=.8)

    def v_e24_interpolation(self):
        ax=Axes(x_range=[0,360,30],y_range=[-3,3,1],x_length=10.8,y_length=3.6,tips=False,axis_config={'color':MUTED,'stroke_width':2}).move_to(point(.35,.75))
        self.a(Create(ax),t=1.2)
        self.add(*[txt(f'{v}°',18,MUTED).next_to(ax.c2p(v,-3),DOWN,buff=.1) for v in range(0,361,90)],*[txt(s,18,MUTED).next_to(ax.c2p(0,v),LEFT,buff=.1) for s,v in [('+3°',3),('0',0),('−3°',-3)]])
        self.add(txt('Steuerkurs',20,MUTED).next_to(ax.c2p(360,-3),DOWN,buff=.42).shift(LEFT*.5))
        self.add(DashedLine(ax.c2p(0,0),ax.c2p(360,0),color=GRID,dash_length=.08))
        dev=[-1,-1,-2,0,1,1,1,2,3,1,-1,-2,-1]
        dots=[Dot(ax.c2p(30*i,d),color=Y,radius=.07) for i,d in enumerate(dev)]
        self.cue(.07); self.a(FadeIn(txt('dev = Steuerkurs − Kompass',24).move_to(point(-2.6,2.85))),t=.8)
        for grp,t in [(range(0,3),.19),(range(3,7),.27),(range(7,9),.35),(range(9,13),.43)]:
            self.cue(t); self.a(LaggedStart(*[FadeIn(dots[i],scale=2) for i in grp],lag_ratio=.3),t=1.2)
        self.a(Create(path([ax.c2p(30*i,d) for i,d in enumerate(dev)],GREEN,3)),t=1.6)
        self.cue(.58); self.a(Create(DashedLine(ax.c2p(255,-3),ax.c2p(255,2),color=X,dash_length=.08)),t=1)
        self.cue(.63); self.a(*[Indicate(dots[i],color=Z,scale_factor=2) for i in (8,9)],t=1)
        self.cue(.70); p=Dot(ax.c2p(255,2),color=X,radius=.09); self.a(FadeIn(p,scale=2),FadeIn(txt('255°: +2°',20,X).next_to(ax.c2p(255,2),RIGHT,buff=.15)),Create(DashedLine(ax.c2p(255,2),ax.c2p(0,2),color=X,dash_length=.08)),t=1)
        e1=eq(r'\mathrm{dev}(255^\circ)\approx\tfrac{3+1}{2}=+2^\circ',38,Y).move_to(point(-3.1,-2.0)); e2=eq(r'\mathrm{KK}\approx255^\circ-2^\circ=253^\circ',38,GREEN).move_to(point(3.2,-2.0))
        self.a(FadeIn(e1,shift=UP*.1),t=.8)
        self.cue(.84); self.a(FadeIn(e2,shift=UP*.1),t=.8)
        self.cue(.89); self.a(FadeIn(txt('lineare Interpolation = Näherung zwischen Stützstellen',24,MUTED).move_to(point(0,-2.85))),t=.8)

    def v_e24_heading_track(self):
        g=stack([txt('Kurzzeichen  C · H · T',30),txt('H · Heading = Steuerkurs (Längsachse)',26,X),txt('T · Track = Kurs über Grund',26,GREEN),txt('C · Compass: Kompasskurs im Cockpit',26,Z),txt('ohne Wind: H ≈ T',29),txt('Seitenwind: H ≠ T',29,Y),txt('→ Winddreieck in Folge 25',23,MUTED)],RIGHT*3.35,.38,6.0)
        self.cue(.05); self.a(FadeIn(g[0],shift=UP*.1),t=.8)
        O=point(-3.9,-2.3); pl=mini_plane(O,0,.3); h=arrow(O+UP*.75,O+UP*1.6,X); craft=VGroup(pl,h)
        hl=txt('H',22,X).next_to(h,LEFT,buff=.1); craft.add(hl)
        self.cue(.20); self.a(FadeIn(pl),GrowArrow(h),FadeIn(hl),FadeIn(g[1],shift=UP*.1),t=1)
        trk=DashedLine(O,O+UP*4.6,color=GREEN,dash_length=.1)
        self.cue(.30); self.a(Create(trk),FadeIn(g[2],shift=UP*.1),t=1)
        self.cue(.42); self.a(FadeIn(g[3],shift=UP*.1),t=.8)
        self.cue(.52); self.a(FadeIn(g[4],shift=UP*.1),t=.8); self.a(craft.animate.shift(UP*3.0),t=3); self.a(craft.animate.shift(DOWN*3.0),FadeOut(trk),t=1)
        wind=VGroup(*[arrow(point(-6.4,y),point(-5.6,y),Y) for y in [-1.4,0,1.4]]); self.cue(.66); self.a(FadeIn(wind),FadeIn(txt('Wind',22,Y).move_to(point(-6.0,2.0))),FadeIn(g[5],shift=UP*.1),t=1)
        end=O+point(1.4,3.0); trk2=line(O,end,GREEN,4)
        self.cue(.71); self.a(Create(trk2),craft.animate.shift(end-O),t=4,)
        self.add(txt('T',22,GREEN).next_to(trk2.point_from_proportion(.55),RIGHT,buff=.12),harc(O,1.0,0,screen_heading(end-O),Y,3))
        self.cue(.80); self.a(Indicate(h,color=X),t=1)
        self.cue(.87); self.a(FadeIn(g[6],shift=UP*.1),t=.8)

    def v_e24_example(self):
        c=point(-3.4,-.35); k=4  # small angles drawn k times larger
        arrs=self._c5_norths(c,[(0,'rwN',X,2.15,UP*.25),(3*k,'mwN',GREEN,1.9,RIGHT*.5),((3+2)*k,'KN',Z,1.6,RIGHT*.45),(213,'213°',Y,2.05,LEFT*.55)])
        g=stack([eq(r'\mathrm{rwK}=213^\circ',40),eq(r'\mathrm{OM}=+3^\circ\ (\text{Ost, angenommen})',36),eq(r'\mathrm{mwK}=213^\circ-3^\circ=210^\circ',38,GREEN),eq(r'210^\circ\rightarrow208^\circ:\ \mathrm{dev}=+2^\circ',38),eq(r'\mathrm{KK}=210^\circ-2^\circ=208^\circ',38,Z),eq(r'213^\circ-3^\circ-2^\circ=208^\circ',40,Y),txt('kleine Winkel vergrößert gezeichnet',22,MUTED)],RIGHT*3.3,.36,6.0)
        self.cue(.04); self.a(GrowArrow(arrs[0][0]),FadeIn(arrs[0][1]),GrowArrow(arrs[3][0]),FadeIn(arrs[3][1]),FadeIn(g[0],shift=UP*.1),t=1); self.a(Create(harc(c,.55,0,213,X,4)),t=1)
        self.cue(.13); self.a(GrowArrow(arrs[1][0]),FadeIn(arrs[1][1]),FadeIn(g[1],shift=UP*.1),t=1)
        self.cue(.34); self.a(Create(harc(c,.8,3*k,213,GREEN,4)),FadeIn(g[2],shift=UP*.1),t=1.2)
        self.cue(.43); self.a(GrowArrow(arrs[2][0]),FadeIn(arrs[2][1]),FadeIn(g[3],shift=UP*.1),t=1)
        self.cue(.59); self.a(Create(harc(c,1.05,5*k,213,Z,4)),FadeIn(g[4],shift=UP*.1),t=1.2)
        self.cue(.72); self.a(FadeIn(g[5],shift=UP*.1),t=.8)
        self.cue(.78); self.a(Indicate(VGroup(arrs[0],arrs[1],arrs[2]),color=Y),t=1.2)
        self.cue(.94); self.a(FadeIn(g[6],shift=UP*.1),t=.8)

    def v_e24_quiz(self):
        c=point(-3.4,-.35); k=4
        arrs=self._c5_norths(c,[(0,'rwN',X,2.15,UP*.25),(-2*k,'mwN',GREEN,1.9,LEFT*.55),(-2*k+3*k,'KN',Z,1.6,RIGHT*.45),(238,'238°',Y,2.05,LEFT*.55)])
        self.a(GrowArrow(arrs[0][0]),FadeIn(arrs[0][1]),GrowArrow(arrs[3][0]),FadeIn(arrs[3][1]),t=1)
        g=stack([eq(r'\mathrm{rwK}=238^\circ,\quad \mathrm{OM}=2^\circ\ \text{West}',38),txt('Kompasskurs mit der Tabelle?',28,Y),txt('Pause',24,MUTED),eq(r'\mathrm{OM}=-2^\circ',38),eq(r'\mathrm{mwK}=238^\circ-(-2^\circ)=240^\circ',36,GREEN),eq(r'\mathrm{dev}(240^\circ)=+3^\circ',38),eq(r'\mathrm{KK}=240^\circ-3^\circ=237^\circ',40,Z),txt('Vorzeichen vertauscht → ≈ 233° (falsch)',23,MUTED),txt('mwN westlich → mwK > rwK',25)],RIGHT*3.3,.3,6.0)
        for i,t in enumerate([.02,.12,.21]): self.cue(t); self.a(FadeIn(g[i],shift=UP*.1),t=.8)
        self.cue(.25); self.a(GrowArrow(arrs[1][0]),FadeIn(arrs[1][1]),FadeIn(g[3],shift=UP*.1),t=1)
        self.cue(.35); self.a(Create(harc(c,.8,-2*k,238,GREEN,4)),FadeIn(g[4],shift=UP*.1),t=1.2)
        self.cue(.45); self.a(GrowArrow(arrs[2][0]),FadeIn(arrs[2][1]),t=.8); self.cue(.52); self.a(FadeIn(g[5],shift=UP*.1),t=.8)
        self.cue(.55); self.a(Create(harc(c,1.05,k,238,Z,4)),FadeIn(g[6],shift=UP*.1),t=1.2)
        self.cue(.69); self.a(FadeIn(g[7],shift=UP*.1),t=.8)
        self.cue(.89); self.a(FadeIn(g[8],shift=UP*.1),Indicate(arrs[1],color=GREEN),t=1)
        self.add(txt('Winkel vergrößert',20,MUTED).move_to(c+DOWN*2.55))

    # ======================= 25 · Winddreieck =======================
    def v_e25_drift(self):
        O=point(-6.2,1.55); trk=np.radians(9.0647); L=11.1
        plan=DashedLine(O,O+RIGHT*12.3,color=MUTED,dash_length=.12); pl=mini_plane(O,90,.22); h=arrow(O+RIGHT*.55,O+RIGHT*1.15,X); craft=VGroup(pl,h)
        self.a(Create(plan),FadeIn(craft),t=1.2); self.add(txt('geplant: 090°',20,MUTED).next_to(O+RIGHT*12.3,UP,buff=.1).shift(LEFT*.8))
        g=[txt('Heading 090° (Nase)',27,X).move_to(point(-3.4,-1.75)),txt('Track ≈ 099° (Spur über Grund)',27,GREEN).move_to(point(3.0,-1.75)),txt('Driftwinkel DA ≈ 9°',27,Y).move_to(point(-3.4,-2.6)),txt('nach 1 h: 15 NM südlich',27,Z).move_to(point(3.0,-2.6))]
        self.a(FadeIn(g[0]),t=.7)
        ghost=craft.copy().set_opacity(.35)
        self.cue(.16); self.a(ghost.animate.shift(RIGHT*L),t=2.4); self.a(FadeOut(ghost),t=.5)
        wind=VGroup(*[arrow(point(x,2.6),point(x,2.6)+hv(240)*.75,Y) for x in [-3.0,0,3.0,6.0]])
        self.cue(.25); self.a(LaggedStart(*[GrowArrow(w) for w in wind],lag_ratio=.2),FadeIn(txt('Wind aus 060°',22,Y).move_to(point(-5.3,2.55))),t=1.2)
        end=O+L*point(np.cos(trk),-np.sin(trk)); tl=line(O,end,GREEN,4)
        self.cue(.45); self.play(Create(tl),craft.animate.shift(end-O),run_time=6,rate_func=linear); self.elapsed+=6; self.a(FadeIn(g[1]),t=.7)
        self.cue(.64); self.a(Create(Arc(radius=2.4,start_angle=0,angle=-trk,arc_center=O,color=Y,stroke_width=4)),FadeIn(g[2]),t=1)
        self.add(txt('DA',22,Y).move_to(O+point(3.0,-.12)))
        foot=point(end[0],O[1]); self.cue(.84); self.a(Create(DashedLine(foot,end,color=Z,dash_length=.08)),FadeIn(g[3]),t=1)

    def _c5_triangle(self,O,psi,k,tas=120,wd=60,ws=30):
        """Wind triangle (north up): returns TAS tip, ground tip and the three arrows."""
        T=O+hv(psi)*tas*k; G=T+hv(wd+180)*ws*k
        return T,G,VGroup(arrow(O,T,X),arrow(T,G,Y),arrow(O,G,GREEN))

    def v_e25_triangle(self):
        O=point(-6.0,.6); k=.04; T,G,(ta,wa,ga)=self._c5_triangle(O,90,k)
        g=stack([txt('TAS: Richtung = Heading',27,X),txt('Wind: Luft gegenüber Boden',27,Y),eq(r'\boldsymbol v_{\mathrm{GS}}=\boldsymbol v_{\mathrm{TAS}}+\boldsymbol v_{\mathrm{Wind}}',42),txt('GS-Vektor: Richtung = Track',27,GREEN),txt('Länge = Groundspeed',27,GREEN),txt('WD: Wind kommt AUS dieser Richtung',25,Y),txt('WS: Windgeschwindigkeit',25),txt('maßstäblich: 120 kt · 30 kt',22,MUTED)],RIGHT*3.35,.3,6.0)
        self.add(Dot(O,color=FG),txt('Abflugpunkt',20,MUTED).next_to(O,DOWN,buff=.15))
        self.cue(.04); self.a(GrowArrow(ta),FadeIn(g[0],shift=UP*.1),t=1.2); self.add(eq(r'\boldsymbol v_{\mathrm{TAS}}',32,X).next_to((O+T)/2,UP,buff=.12))
        self.cue(.15); self.a(GrowArrow(wa),FadeIn(g[1],shift=UP*.1),t=1); self.add(eq(r'\boldsymbol v_{\mathrm{Wind}}',30,Y).move_to(T+point(.55,-.55)))
        self.cue(.28); self.a(FadeIn(g[2],shift=UP*.1),t=.9)
        self.cue(.36); self.a(Indicate(ta,color=X),t=.8); self.a(Indicate(wa,color=Y),t=.8)
        self.cue(.54); self.a(GrowArrow(ga),FadeIn(g[3],shift=UP*.1),t=1.2); self.add(eq(r'\boldsymbol v_{\mathrm{GS}}',32,GREEN).next_to((O+G)/2,DOWN,buff=.22))
        self.cue(.58); self.a(FadeIn(g[4],shift=UP*.1),t=.8)
        rc=point(-3.4,-2.0); r=.65
        self.cue(.67); self.a(Create(rose(rc,r)),FadeIn(txt('N',18,MUTED).move_to(rc+UP*(r+.18))),FadeIn(g[5],shift=UP*.1),t=1)
        self.cue(.74); self.a(GrowArrow(arrow(rc+hv(60)*r,rc+hv(240)*r,Y)),t=1); self.add(txt('aus 060°',20,Y).move_to(rc+hv(60)*r+point(.85,.15)),txt('nach 240°',20,Y).move_to(rc+hv(240)*r+point(-.9,-.12)))
        self.cue(.89); self.a(FadeIn(g[6],shift=UP*.1),t=.8); self.cue(.93); self.a(FadeIn(g[7],shift=UP*.1),t=.8)

    def v_e25_wca(self):
        O=point(-6.0,.9); k=.04; tr=ValueTracker(90.)
        self.add(DashedLine(O,O+RIGHT*5.6,color=MUTED,dash_length=.1),txt('gewünschter Kurs 090°',20,MUTED).move_to(O+point(1.3,-.65)),Dot(O))
        T0,G0,old=self._c5_triangle(O,90,k); ghost=old[2].copy().set_opacity(.3)
        tri=always_redraw(lambda: self._c5_triangle(O,tr.get_value(),k)[2])
        self.a(FadeIn(tri),t=1); self.add(ghost)
        g=stack([txt('Nase in den Wind drehen',27,X),txt('WCA = Vorhaltewinkel',29,Y),eq(r'|\boldsymbol v_{\mathrm{TAS}}|\ \text{bleibt gleich}',36,X),txt('Wind unverändert, wandert mit',26,Y),txt('DA: Abweichung Heading – Track',26,Z),txt('vorgehalten: DA = WCA',28,GREEN),txt('ohne Vorhalt: Track daneben',25),txt('GS: 95 kt → 93 kt',26,GREEN)],RIGHT*3.35,.32,6.0)
        self.cue(.07); self.a(FadeIn(g[0],shift=UP*.1),t=.8); self.play(tr.animate.set_value(82.819),run_time=4); self.elapsed+=4
        tri.clear_updaters()
        wca=Arc(radius=2.2,start_angle=0,angle=np.radians(7.181),arc_center=O,color=Y,stroke_width=5)
        self.cue(.24); self.a(Create(wca),FadeIn(g[1],shift=UP*.1),t=1); self.add(txt('WCA ≈ 7,2°',22,Y).move_to(O+point(2.2,.85)))
        self.cue(.39); self.a(Indicate(tri[0],color=X),t=1); self.cue(.47); self.a(FadeIn(g[2],shift=UP*.1),t=.8)
        self.cue(.56); self.a(Indicate(tri[1],color=Y),FadeIn(g[3],shift=UP*.1),t=1)
        self.cue(.63); self.a(FadeIn(g[4],shift=UP*.1),t=.8); self.cue(.71); self.a(FadeIn(g[5],shift=UP*.1),t=.8)
        self.cue(.84); self.a(FadeIn(g[6],shift=UP*.1),ghost.animate.set_opacity(.8),t=1)
        self.cue(.94); self.a(FadeIn(g[7],shift=UP*.1),Indicate(tri[2],color=GREEN),t=1)

    def v_e25_crosswind(self):
        A=point(-6.3,1.6); self.a(GrowArrow(arrow(A,A+RIGHT*6.0,MUTED)),t=1); self.add(txt('Kurslinie rwK (hier 090°)',21,MUTED).next_to(A+RIGHT*2.6,UP,buff=.1))
        W0=point(-1.4,.55); k=.09; d=hv(240)*30*k; W1=W0+d; F=point(W1[0],W0[1])
        g=stack([txt('Bezugsachse: Kurslinie rwK',26),txt('Wind: quer + längs zerlegen',26),eq(r'\text{weht nach }WD+180^\circ',36,Y),eq(r'\text{Winkel}=WD-\mathrm{rwK}-180^\circ',36),eq(r'h=WS\,\sin(WD-\mathrm{rwK}-180^\circ)',36,Z),txt('h > 0: nach rechts · h < 0: nach links',24,Z),eq(r'60^\circ-90^\circ-180^\circ=-210^\circ',36),eq(r'h=30\sin(-210^\circ)=+15\ \mathrm{kt}',38,Z)],RIGHT*3.35,.3,6.0)
        self.cue(.02); self.a(FadeIn(g[0],shift=UP*.1),t=.8)
        wv=arrow(W0,W1,Y); self.cue(.10); self.a(GrowArrow(wv),FadeIn(g[1],shift=UP*.1),t=1); self.add(txt('Wind',22,Y).move_to((W0+W1)/2+point(.5,-.87)*.42))
        self.a(Create(DashedLine(W0,F,color=Y,dash_length=.08)),Create(DashedLine(F,W1,color=Z,dash_length=.08)),t=1.2)
        self.add(txt('längs',20,Y).next_to((W0+F)/2,UP,buff=.1),right_mark(F,RIGHT,DOWN,.18))
        self.cue(.20); self.a(FadeIn(g[2],shift=UP*.1),t=.8)
        self.cue(.30); self.a(Create(harc(W0,.55,90,240,FG,3)),FadeIn(g[3],shift=UP*.1),t=1); self.add(txt('150°',20).move_to(W0+point(.75,-.6)))
        hv_=arrow(F,W1,Z); hv_.set_stroke(width=6)
        self.cue(.54); self.a(GrowArrow(hv_),FadeIn(g[4],shift=UP*.1),t=1); self.add(txt('h',26,Z).next_to((F+W1)/2,LEFT,buff=.12))
        pl=mini_plane(point(-5.6,-1.75),90,.22); right=arrow(point(-5.6,-2.2),point(-5.6,-3.0),Z)
        self.cue(.64); self.a(FadeIn(pl),GrowArrow(right),FadeIn(g[5],shift=UP*.1),t=1); self.add(txt('rechts der Kurslinie (hier Süden)',20,Z).move_to(point(-3.3,-2.6)))
        self.cue(.75); self.a(FadeIn(g[6],shift=UP*.1),t=.8)
        self.cue(.91); self.a(FadeIn(g[7],shift=UP*.1),t=.8); self.add(txt('15 kt',20,Z).next_to((F+W1)/2,LEFT,buff=.5).shift(DOWN*.45))

    def v_e25_wca_formula(self):
        O=point(-6.0,-1.3); L=4.7; w=np.radians(25); P=O+L*point(np.cos(w),np.sin(w)); F=point(P[0],O[1]); G=F+LEFT*1.0
        self.add(DashedLine(O,O+RIGHT*5.7,color=MUTED,dash_length=.1),Dot(O),txt('Kurslinie rwK',20,MUTED).next_to(O+RIGHT*5.7,DOWN,buff=.1).shift(LEFT*.8))
        ta=arrow(O,P,X); wa=arrow(P,G,Y).set_opacity(.45); ga=arrow(O,G,GREEN).set_opacity(.45)
        self.a(GrowArrow(ta),t=1); self.a(GrowArrow(wa),GrowArrow(ga),t=1); self.add(txt('TAS',24,X).next_to((O+P)/2,UP+LEFT,buff=.05),txt('Wind',20,Y).set_opacity(.6).next_to((P+G)/2,LEFT,buff=.1))
        g=stack([txt('Querkomponenten heben sich auf',26),txt('TAS = Hypotenuse, h = Gegenkathete',25),eq(r'\sin\mathrm{WCA}=h/\mathrm{TAS}',38),eq(r'\mathrm{WCA}=\arcsin(h/\mathrm{TAS})',38,Y),eq(r'h>0:\ \text{Steuerkurs}=\mathrm{rwK}-\mathrm{WCA}',34,X),txt('h < 0: WCA negativ, Steuerkurs rechts',24),eq(r'|h|\le\mathrm{TAS}',40,Z),eq(r'\arcsin\tfrac{15}{120}\approx7{,}2^\circ',38,Y),eq(r'90^\circ-7{,}2^\circ\approx82{,}8^\circ',38,GREEN)],RIGHT*3.35,.22,6.0)
        self.cue(.0); self.a(FadeIn(g[0],shift=UP*.1),t=.8)
        hl=line(F,P,Z,5); al=line(O,F,X,5)
        self.cue(.11); self.a(Create(hl),Create(al),Create(right_mark(F,LEFT,UP,.2)),FadeIn(g[1],shift=UP*.1),t=1.2); self.add(txt('h',26,Z).next_to((F+P)/2,RIGHT,buff=.12),txt('a',26,X).next_to((O+F)/2,DOWN,buff=.12))
        self.cue(.24); self.a(Create(Arc(radius=1.3,start_angle=0,angle=w,arc_center=O,color=Y,stroke_width=5)),FadeIn(g[2],shift=UP*.1),t=1); self.add(txt('WCA',22,Y).move_to(O+point(1.75,.35)))
        self.cue(.30); self.a(FadeIn(g[3],shift=UP*.1),t=.8)
        self.cue(.42); self.a(FadeIn(g[4],shift=UP*.1),Indicate(ta,color=X),t=1)
        self.cue(.57); self.a(FadeIn(g[5],shift=UP*.1),t=.8)
        self.cue(.66); self.a(FadeIn(g[6],shift=UP*.1),t=.8)
        self.cue(.75); self.a(Indicate(hl,color=Z),t=1)
        self.cue(.85); self.a(FadeIn(g[7],shift=UP*.1),t=.8); self.cue(.92); self.a(FadeIn(g[8],shift=UP*.1),t=.8)
        self.add(txt('Winkel schematisch',20,MUTED).move_to(point(-3.6,-3.0)))

    def _c5_full_triangle(self,O,k):
        T,G,(ta,wa,ga)=self._c5_triangle(O,82.819,k); F=point(T[0],O[1])
        return T,G,F,ta,wa,ga

    def v_e25_groundspeed(self):
        O=point(-6.3,-.4); k=.045; T,G,F,ta,wa,ga=self._c5_full_triangle(O,k)
        self.add(DashedLine(O,O+RIGHT*6.0,color=MUTED,dash_length=.1),Dot(O))
        self.a(GrowArrow(ta),t=.8); self.a(GrowArrow(wa),t=.6); self.a(GrowArrow(ga),t=.8)
        self.add(txt('TAS',22,X).next_to((O+T)/2,UP,buff=.12),txt('Wind',20,Y).next_to((T+G)/2,DOWN+RIGHT,buff=.05),line(F,T,Z,3),txt('h',22,Z).next_to((F+T)/2,RIGHT,buff=.1))
        g=stack([eq(r'b=\sqrt{WS^2-h^2}',42,Y),eq(r'a=\sqrt{\mathrm{TAS}^2-h^2}',42,X),txt('Pythagoras, gemeinsames h',25),eq(r'\mathrm{GS}=a\pm b',44,GREEN),txt('+ Rückenwind · − Gegenwind',25,GREEN),eq(r'\text{Folie: }\sqrt{h^2-\mathrm{TAS}^2}\ \text{(nicht reell)}',32,Z),eq(r'\text{konsistent: }\sqrt{\mathrm{TAS}^2-h^2}',34,X)],RIGHT*3.4,.34,5.9)
        b=dim_line(G+DOWN*.95,F+DOWN*.95,Y,'b (Gegenwind)',21)
        self.cue(.10); self.a(Create(DashedLine(T,F,color=MUTED,dash_length=.06)),FadeIn(b),FadeIn(g[0],shift=UP*.1),t=1)
        a=dim_line(O+DOWN*.5,F+DOWN*.5,X,'a',22,UP,.08)
        self.cue(.24); self.a(FadeIn(a),FadeIn(g[1],shift=UP*.1),t=1)
        self.cue(.40); self.a(FadeIn(g[2],shift=UP*.1),Indicate(VGroup(ta,wa),scale_factor=1.03),t=1)
        gs=dim_line(O+DOWN*1.65,G+DOWN*1.65,GREEN,'GS = a − b',24)
        self.cue(.51); self.a(FadeIn(gs),FadeIn(g[3],shift=UP*.1),t=1); self.cue(.57); self.a(FadeIn(g[4],shift=UP*.1),t=.8)
        self.cue(.67); self.a(FadeIn(g[5],shift=UP*.1),t=.8); self.cue(.88); self.a(FadeIn(g[6],shift=UP*.1),Indicate(a,color=X),t=1)

    def v_e25_example(self):
        O=point(-6.3,.2); k=.045; T,G,F,ta,wa,ga=self._c5_full_triangle(O,k)
        self.add(DashedLine(O,O+RIGHT*6.0,color=MUTED,dash_length=.1),Dot(O))
        g=stack([txt('TAS 120 kt · rwK 090° · Wind 060°/30 kt',25),txt('frei gewählte Übungswerte',22,MUTED),eq(r'h=30\sin(-210^\circ)=+15\ \mathrm{kt}',34,Z),eq(r'\mathrm{WCA}=\arcsin\tfrac{15}{120}\approx7{,}2^\circ',34,Y),eq(r'\text{Steuerkurs}=90^\circ-7{,}2^\circ\approx82{,}8^\circ',34,X),eq(r'b=\sqrt{900-225}\approx26\ \mathrm{kt}',34,Y),eq(r'a=\sqrt{14400-225}\approx119{,}1\ \mathrm{kt}',34,X),eq(r'\mathrm{GS}=a-b\approx93\ \mathrm{kt}',40,GREEN),txt('ohne Vorhalt: DA ≈ 9°, 15 NM Versatz pro Stunde',22,Z)],RIGHT*3.4,.2,5.9)
        self.cue(.07); self.a(FadeIn(g[0],shift=UP*.1),t=.8); self.cue(.19); self.a(FadeIn(g[1],shift=UP*.1),t=.8)
        self.cue(.24); self.a(Create(line(F,T,Z,4)),FadeIn(g[2],shift=UP*.1),t=1); self.add(txt('h = 15',20,Z).next_to((F+T)/2,RIGHT,buff=.1))
        self.cue(.38); self.a(GrowArrow(ta),Create(Arc(radius=2.6,start_angle=0,angle=np.radians(7.181),arc_center=O,color=Y,stroke_width=4)),FadeIn(g[3],shift=UP*.1),t=1.2)
        self.add(txt('TAS 120 kt',22,X).move_to(point(-5.2,-2.75)),txt('7,2°',20,Y).move_to(O+point(2.6,.62)))
        self.cue(.47); self.a(FadeIn(g[4],shift=UP*.1),t=.8)
        self.cue(.55); self.a(GrowArrow(wa),FadeIn(g[5],shift=UP*.1),t=1); self.add(txt('Wind 30 kt',22,Y).move_to(point(-3.0,-2.75)))
        self.add(dim_line(G+DOWN*.95,F+DOWN*.95,Y,'b ≈ 26',20))
        self.cue(.62); self.a(FadeIn(g[6],shift=UP*.1),FadeIn(dim_line(O+DOWN*.5,F+DOWN*.5,X,'a ≈ 119,1',20,UP,.06)),t=1)
        self.cue(.80); self.a(GrowArrow(ga),FadeIn(g[7],shift=UP*.1),FadeIn(dim_line(O+DOWN*1.6,G+DOWN*1.6,GREEN,'GS ≈ 93 kt',22)),t=1.2)
        self.cue(.86); self.a(FadeIn(g[8],shift=UP*.1),t=.8)

    def v_e25_quiz(self):
        O=point(-3.6,-2.65); k=.045; psi=360-11.537
        T=O+hv(psi)*100*k; G=T+hv(90)*20*k
        g=stack([txt('TAS 100 kt · Kurs 360° · Wind 270°/20 kt',25),txt('WCA? Steuerkurs? GS?',30,Y),txt('Pause',24,MUTED),eq(r'270^\circ-360^\circ-180^\circ=-270^\circ',34),eq(r'h=20\sin(-270^\circ)=+20\ \mathrm{kt}',34,Z),eq(r'\mathrm{WCA}=\arcsin0{,}2\approx11{,}5^\circ',34,Y),eq(r'360^\circ-11{,}5^\circ\approx348{,}5^\circ',34,X),eq(r'b=0,\quad\mathrm{GS}=\sqrt{10000-400}\approx98\ \mathrm{kt}',30,GREEN),txt('reiner Seitenwind kostet Groundspeed',24)],RIGHT*3.3,.26,6.0)
        for i,t in enumerate([.01,.18,.22]): self.cue(t); self.a(FadeIn(g[i],shift=UP*.1),t=.8)
        self.cue(.25); self.a(Create(DashedLine(O,O+UP*5.3,color=MUTED,dash_length=.1)),FadeIn(Dot(O)),FadeIn(g[3],shift=UP*.1),t=1); self.add(txt('Kurs 360°',20,MUTED).next_to(O+UP*5.3,RIGHT,buff=.1).shift(DOWN*.2))
        self.cue(.39); self.a(GrowArrow(arrow(T,G,Y)),FadeIn(g[4],shift=UP*.1),t=1); self.add(txt('Wind 20 kt',20,Y).next_to(T,LEFT,buff=.15))
        self.cue(.50); self.a(GrowArrow(arrow(O,T,X)),Create(harc(O,1.4,psi-360,0,Y,4)),FadeIn(g[5],shift=UP*.1),t=1.2); self.add(txt('TAS 100',20,X).next_to((O+T)/2,LEFT,buff=.15),txt('WCA',20,Y).move_to(O+point(-.75,1.15)))
        self.cue(.60); self.a(FadeIn(g[6],shift=UP*.1),t=.8)
        self.cue(.76); self.a(GrowArrow(arrow(O,G,GREEN)),FadeIn(g[7],shift=UP*.1),t=1.2); self.add(txt('GS ≈ 98 kt',20,GREEN).next_to((O+G)/2,RIGHT,buff=.15))
        self.cue(.87); self.a(FadeIn(g[8],shift=UP*.1),t=.8)

    # ======================= 26 · Flugplanung =======================
    def v_e26_chain(self):
        w,h=2.75,.95; P=lambda x,y: point(x,y)
        boxes=[('Koordinaten',P(-4.8,1.6),FG),('Entfernung s',P(-1.6,1.6),X),('rwK am Meridian',P(1.6,1.6),GREEN),('Winddreieck: WCA · GS',P(4.8,1.6),Y),('OM · dev',P(4.8,-.4),FG),('Kompasskurs KK',P(1.6,-.4),Z),('Flugzeit t = s / GS',P(-1.6,-.4),X)]
        cards=[card(p,w,h,col,s,24) for s,p,col in boxes]
        self.cue(.09); self.a(FadeIn(txt('Positionsbestimmung · Kartenbezug · Kursrechnung',26,MUTED).move_to(point(0,2.7))),t=1)
        self.cue(.28); self.a(FadeIn(cards[0]),t=.7); self.a(GrowArrow(card_arrow(boxes[0][1],boxes[1][1],w,h)),FadeIn(cards[1]),t=.8)
        for i,t in [(2,.46),(3,.54)]: self.cue(t); self.a(GrowArrow(card_arrow(boxes[i-1][1],boxes[i][1],w,h)),FadeIn(cards[i]),t=.8)
        self.cue(.64); self.a(GrowArrow(card_arrow(boxes[3][1],boxes[4][1],w,h)),FadeIn(cards[4]),t=.8); self.a(GrowArrow(card_arrow(boxes[4][1],boxes[5][1],w,h)),FadeIn(cards[5]),t=.8)
        self.cue(.76); self.a(GrowArrow(card_arrow(boxes[1][1],boxes[6][1],w,h)),FadeIn(cards[6]),t=.8); self.add(txt('÷ GS',20,MUTED).move_to(point(-1.05,.6)))
        self.cue(.83); self.a(FadeIn(txt('Im Flug: Koppelnavigation  (Richtung · Geschwindigkeit · Zeit)',24,Y).move_to(point(0,-1.7))),t=.8)
        p=point(-3.2,-2.7); legs=[point(1.3,.3),point(1.3,-.2),point(1.3,.25),point(1.3,-.15),point(1.3,.1)]
        self.add(Dot(p,color=Y,radius=.07)); pl=mini_plane(p,screen_heading(legs[0]),.15); self.add(pl)
        self.cue(.91)
        for d in legs:
            q=p+d; self.a(GrowArrow(arrow(p,q,Y)),pl.animate.move_to(q),t=.6); self.add(Dot(q,color=Y,radius=.05)); p=q

    def v_e26_distance(self):
        c=point(-3.6,-.45); R=2.3; a1,a2=np.radians(20),np.radians(95)
        P1,P2=c+R*point(np.cos(a1),np.sin(a1)),c+R*point(np.cos(a2),np.sin(a2))
        self.a(Create(Circle(radius=R,color=MUTED).move_to(c)),FadeIn(Dot(c)),t=1.2)
        g=stack([txt('Großkreis auf der Kugel (Folge 6)',25,MUTED),eq(r'\sigma=\arccos\big(\sin\varphi_1\sin\varphi_2',38),eq(r'+\cos\varphi_1\cos\varphi_2\cos(\lambda_2-\lambda_1)\big)',38),eq(r's=R_\mathrm{E}\,\sigma',46,GREEN),txt('σ im Bogenmaß!',29,Z),txt('Breite ≠ Länge · Minuten → Dezimalgrad',24,Y),eq(r'R_\mathrm{E}=6378{,}137\ \mathrm{km}',40,X)],RIGHT*3.35,.36,6.0)
        self.cue(.10); self.a(FadeIn(g[0],shift=UP*.1),t=.8)
        self.cue(.19); self.a(GrowArrow(arrow(c,P1,X)),GrowArrow(arrow(c,P2,X)),FadeIn(g[1],shift=UP*.1),t=1.2)
        self.add(eq(r'(\varphi_1,\lambda_1)',28,X).next_to(P1,RIGHT,buff=.12),eq(r'(\varphi_2,\lambda_2)',28,X).next_to(P2,UP,buff=.12))
        sig=Arc(radius=.7,start_angle=a1,angle=a2-a1,arc_center=c,color=Y,stroke_width=5)
        self.cue(.35); self.a(Create(sig),FadeIn(g[2],shift=UP*.1),t=1.2); self.add(eq(r'\sigma',34,Y).move_to(c+.98*point(np.cos((a1+a2)/2),np.sin((a1+a2)/2))))
        arc=Arc(radius=R,start_angle=a1,angle=a2-a1,arc_center=c,color=GREEN,stroke_width=8)
        self.cue(.57); self.a(Create(arc),FadeIn(g[3],shift=UP*.1),t=1.5); self.add(eq(r's',36,GREEN).move_to(c+(R+.35)*point(np.cos(.95),np.sin(.95))))
        self.cue(.68); self.a(FadeIn(g[4],shift=UP*.1),Indicate(sig,color=Z),t=1)
        self.cue(.77); self.a(FadeIn(g[5],shift=UP*.1),t=.8); self.cue(.88); self.a(FadeIn(g[6],shift=UP*.1),t=.8)

    def _c5_nue_map(self,c=point(-3.4,-.2),k=2.6):
        def M(phi,lam): return c+point(k*np.cos(np.radians(49.9))*(lam-11.5),k*(phi-49.9))
        grid=VGroup(*[line(M(phi,10.4),M(phi,12.6),GRID,2) for phi in [49,49.5,50,50.5]],*[line(M(48.95,lam),M(50.75,lam),GRID,2) for lam in [10.5,11,11.5,12,12.5]])
        labs=VGroup(*[txt(s,18,MUTED).next_to(M(phi,10.4),LEFT,buff=.08) for s,phi in [('49° N',49),('50° N',50)]],*[txt(s,18,MUTED).next_to(M(48.95,lam),DOWN,buff=.08) for s,lam in [('11° E',11),('12° E',12)]])
        return M,grid,labs

    def v_e26_nue_hof(self):
        M,grid,labs=self._c5_nue_map(); A,B=M(49.4987,11.0782),M(50.2888,11.855)
        self.a(Create(grid),FadeIn(labs),t=1.5)
        g=stack([eq(r"\mathrm{EDDN}:\ 49^\circ29{,}92'\,\mathrm N,\ 11^\circ04{,}69'\,\mathrm E",34),eq(r"\mathrm{EDQM}:\ 50^\circ17{,}33'\,\mathrm N,\ 11^\circ51{,}30'\,\mathrm E",34),eq(r'\varphi_1\approx49{,}4987^\circ,\ \lambda_1\approx11{,}0782^\circ',34),eq(r'\varphi_2\approx50{,}2888^\circ,\ \lambda_2\approx11{,}8550^\circ',34),eq(r'\sigma\approx0{,}9353^\circ\approx0{,}016324\ \mathrm{rad}',36,Y),eq(r's\approx104{,}1\ \mathrm{km}\approx56{,}2\ \mathrm{NM}',42,GREEN),txt('Baustein 1: Entfernung',24,MUTED)],RIGHT*3.35,.36,6.1)
        self.cue(.03); self.a(FadeIn(Dot(A,color=X,radius=.09)),FadeIn(txt('EDDN Nürnberg',22,X).next_to(A,DOWN,buff=.15)),FadeIn(Dot(B,color=Y,radius=.09)),FadeIn(txt('EDQM Hof',22,Y).next_to(B,UP,buff=.15)),t=1)
        for i,t in enumerate([.14,.27,.39,.50,.62]): self.cue(t); self.a(FadeIn(g[i],shift=UP*.1),t=.8)
        self.cue(.70); self.a(Create(line(A,B,GREEN,5)),t=1.5)
        self.cue(.79); self.a(FadeIn(g[5],shift=UP*.1),t=.8); self.add(txt('56,2 NM',22,GREEN).next_to((A+B)/2,RIGHT,buff=.15))
        self.cue(.89); self.a(FadeIn(g[6],shift=UP*.1),t=.8)

    def v_e26_short_course(self):
        O=point(-5.2,-2.45); k=.09; N=O+UP*47.41*k; H=N+RIGHT*30.03*k
        self.add(Dot(O,color=X,radius=.08),txt('EDDN',20,X).next_to(O,DOWN,buff=.12)); self.a(FadeIn(txt('Näherung: Umgebung lokal eben',20,MUTED).move_to(point(-3.2,2.85))),t=.8)
        g=stack([txt('kurze Strecke: lokal eben',26),eq(r'\Delta\varphi=0{,}790^\circ=47{,}4\ \text{Bogenminuten}',33),eq(r'\Rightarrow47{,}4\ \mathrm{NM}\ \text{nach Nord}',35,X),eq(r'p\approx60\cdot0{,}777\cdot\cos49{,}9^\circ',35),eq(r'\approx30{,}0\ \mathrm{NM}\ \text{nach Ost}',35,Y),eq(r'\mathrm{rwK}\approx\arctan\frac{30{,}0}{47{,}4}\approx32^\circ',37,GREEN),eq(r'\sqrt{47{,}4^2+30{,}0^2}\approx56{,}1\ \mathrm{NM}',35),txt('Langstrecke: Kurs ändert sich',24,Z)],RIGHT*3.35,.3,6.0)
        self.cue(.11); self.a(FadeIn(g[0],shift=UP*.1),t=.8)
        self.cue(.27); self.a(GrowArrow(arrow(O,N,X)),FadeIn(g[1],shift=UP*.1),t=1.2); self.add(txt('47,4 NM',22,X).next_to((O+N)/2,LEFT,buff=.15))
        self.cue(.32); self.a(FadeIn(g[2],shift=UP*.1),t=.8)
        self.cue(.41); self.a(GrowArrow(arrow(N,H,Y)),FadeIn(g[3],shift=UP*.1),Create(right_mark(N,DOWN,RIGHT,.22)),t=1.2); self.add(txt('30,0 NM',22,Y).next_to((N+H)/2,UP,buff=.12),Dot(H,color=Y,radius=.08),txt('EDQM',20,Y).next_to(H,RIGHT,buff=.12))
        self.cue(.55); self.a(FadeIn(g[4],shift=UP*.1),t=.8)
        self.cue(.67); self.a(Create(line(O,H,GREEN,5)),Create(harc(O,1.2,0,screen_heading(H-O),GREEN,4)),FadeIn(g[5],shift=UP*.1),t=1.4); self.add(txt('rwK ≈ 32°',22,GREEN).move_to(O+point(1.55,.55)))
        self.cue(.80); self.a(FadeIn(g[6],shift=UP*.1),t=.8); self.add(txt('56,1 NM',22,GREEN).next_to((O+H)/2,RIGHT,buff=.2))
        self.cue(.86); self.a(FadeIn(g[7],shift=UP*.1),t=.8)

    def v_e26_jfk_lhr(self):
        grid,m,pts,J,L=mercator_jfk()
        self.a(Create(grid),FadeIn(txt('Mercator, schematisch',18,MUTED).move_to(point(-3.4,-2.4))),t=1.5)
        self.a(FadeIn(Dot(J,color=FG)),FadeIn(Dot(L,color=FG)),FadeIn(txt('JFK',22).next_to(J,DOWN,buff=.12)),FadeIn(txt('LHR',22).next_to(L,DOWN,buff=.12)),t=.8)
        g=stack([eq(r'\Delta\lambda=74{,}175^\circ,\quad\varphi_m=46{,}057^\circ',34),eq(r'c\approx\Delta\lambda\sin\varphi_m\approx53{,}409^\circ',36),eq(r'K_{\text{lox}}=77{,}93^\circ',38,Y),eq(r'K_{\text{Anfang}}\approx77{,}93^\circ-\tfrac{53{,}409^\circ}{2}\approx51{,}23^\circ',32,GREEN),eq(r'K_{\text{Ende}}\approx77{,}93^\circ+\tfrac{53{,}409^\circ}{2}\approx104{,}63^\circ',32,GREEN),txt('Orthodrome: Kurs ändert sich',27,GREEN),txt('Modellwerte · Konvergenznäherung',22,MUTED)],RIGHT*3.4,.38,5.9)
        self.cue(.09); self.a(FadeIn(g[0],shift=UP*.1),t=.8)
        self.cue(.22); self.a(FadeIn(g[1],shift=UP*.1),t=.8)
        self.cue(.38); self.a(Create(line(J,L,Y,4)),FadeIn(g[2],shift=UP*.1),t=1.4); self.add(txt('Loxodrome',20,Y).next_to((J+L)/2,DOWN,buff=.12).shift(RIGHT*.3))
        gc=path(pts,GREEN,5); self.cue(.49); self.a(Create(gc),t=2); self.add(txt('Orthodrome',20,GREEN).move_to(m(55.6,-36)))
        for (P,Q,lab,t,gi) in [(J,pts[3],'≈ 51°',.61,3),(L,L+(L-pts[-4]),'≈ 105°',.72,4)]:
            d=normalize(Q-P); psi=screen_heading(d)
            self.cue(t); self.a(GrowArrow(arrow(P,P+UP*1.0,X)),GrowArrow(arrow(P,P+d*1.0,GREEN)),Create(harc(P,.55,0,psi,GREEN,3)),FadeIn(g[gi],shift=UP*.1),t=1.2)
            self.add(txt(lab,20,GREEN).move_to(P+hv(psi/2)*.85+(RIGHT*.25 if psi>90 else LEFT*0)))
        self.cue(.87); self.a(FadeIn(g[5],shift=UP*.1),Indicate(gc,color=GREEN),t=1)
        self.cue(.95); self.a(FadeIn(g[6],shift=UP*.1),t=.8)

    def v_e26_direction(self):
        S=point(-3.4,7.5)
        def P(r,t): return S+r*point(np.sin(np.radians(t)),-np.cos(np.radians(t)))
        A,B=P(9.6,-15),P(6.0,12)
        mers=VGroup(line(P(5.2,-15),P(10.0,-15),MUTED,2),line(P(5.2,12),P(10.0,12),MUTED,2))
        pars=VGroup(*[Arc(radius=r,start_angle=np.radians(-90-17),angle=np.radians(32),arc_center=S,color=X,stroke_width=2) for r in [9.6,6.0]])
        self.a(Create(mers),Create(pars),t=1.5)
        self.add(txt('10° W',18,MUTED).next_to(P(10.0,-15),DOWN,buff=.08),txt('11° E',18,MUTED).next_to(P(10.0,12),DOWN,buff=.08),txt('30° N',18,X).next_to(P(9.6,15),RIGHT,buff=.08),txt('50° N',18,X).next_to(P(6.0,-17),LEFT,buff=.08))
        g=stack([txt('Richtung immer mit angeben!',28,Y),txt('A: 30° N, 10° W    B: 50° N, 11° E',25),txt('Großkreis + Kursgleiche',27,GREEN),txt('Kurse am örtlichen Meridian',27,X),txt('Rückflug: Endkurs + 180°',28,Z),eq(r'104{,}6^\circ+180^\circ=284{,}6^\circ',38,Z),eq(r'\text{nicht }51{,}2^\circ+180^\circ=231{,}2^\circ',34,MUTED),txt('Loxodrome: Hinkurs + 180°',27,Y)],RIGHT*3.4,.33,5.9)
        self.cue(.03); self.a(FadeIn(g[0],shift=UP*.1),t=.8)
        C=(A+B)/2+1.0*normalize(np.cross(OUT,B-A))
        gc=VMobject(color=GREEN,stroke_width=5); gc.set_points_as_corners([(1-t)**2*A+2*t*(1-t)*C+t**2*B for t in np.linspace(0,1,60)])
        self.cue(.13); self.a(FadeIn(Dot(A)),FadeIn(Dot(B)),FadeIn(txt('A',24).next_to(A,DOWN+RIGHT,buff=.05)),FadeIn(txt('B',24).next_to(B,RIGHT,buff=.15)),FadeIn(g[1],shift=UP*.1),t=1)
        self.cue(.31); self.a(Create(gc),Create(DashedLine(A,B,color=Y,dash_length=.1)),FadeIn(g[2],shift=UP*.1),t=1.6)
        self.add(txt('Großkreis',20,GREEN).next_to(C,UP+LEFT,buff=.0),txt('Kursgleiche',20,Y).move_to((A+B)/2+point(.75,-.35)))
        nA,nB=normalize(S-A),normalize(S-B); tA,tB=normalize(C-A),normalize(B-C)
        self.cue(.41); self.a(GrowArrow(arrow(A,A+nA*1.2,X)),GrowArrow(arrow(B,B+nB*1.2,X)),FadeIn(g[3],shift=UP*.1),t=1)
        self.a(Create(sarc(A,.6,screen_heading(nA),screen_heading(tA),GREEN,3)),Create(sarc(B,.6,screen_heading(nB),screen_heading(tB),GREEN,3)),GrowArrow(arrow(B,B+tB*.9,GREEN)),t=1)
        self.cue(.54); back=arrow(B,B-tB*1.3,Z); self.a(GrowArrow(back),FadeIn(g[4],shift=UP*.1),t=1); self.add(txt('Rückflug',20,Z).next_to(B-tB*1.3,LEFT,buff=.1))
        self.cue(.71); self.a(FadeIn(g[5],shift=UP*.1),t=.8)
        wrong=DashedLine(B,B-hv(screen_heading(tA)-screen_heading(nA)+screen_heading(nB))*1.2,color=MUTED,dash_length=.08)
        self.cue(.78); self.a(Create(wrong),FadeIn(g[6],shift=UP*.1),t=1)
        self.cue(.88); self.a(FadeIn(g[7],shift=UP*.1),t=.8)

    def v_e26_plan(self):
        O=point(-5.0,-2.4); crs=32.35; H=O+hv(crs)*4.7
        self.add(Dot(O,color=X,radius=.08),txt('EDDN',20,X).next_to(O,DOWN,buff=.12),Dot(H,color=Y,radius=.08),txt('EDQM',20,Y).next_to(H,RIGHT,buff=.12))
        trk=DashedLine(O,H,color=GREEN,dash_length=.1); self.a(Create(trk),GrowArrow(arrow(O,O+UP*1.5,MUTED)),t=1); self.add(txt('rwN',18,MUTED).next_to(O+UP*1.5,UP,buff=.05))
        g=stack([eq(r's=56{,}2\ \mathrm{NM},\quad\mathrm{rwK}\approx32^\circ',34),txt('Übung: TAS 100 kt · Wind 300°/20 kt · OM 3° Ost',22,MUTED),eq(r'h=20\sin88^\circ\approx20\ \mathrm{kt}',34,Z),eq(r'\mathrm{WCA}\approx11{,}5^\circ:\ 32^\circ-11{,}5^\circ=20{,}5^\circ',32,X),eq(r'\mathrm{GS}\approx98{,}0+0{,}7=98{,}7\ \mathrm{kt}',34,GREEN),eq(r't=\tfrac{56{,}2}{98{,}7}\ \mathrm h\approx34\ \mathrm{min}',36,GREEN),eq(r'20{,}5^\circ-3^\circ=17{,}5^\circ',34),eq(r'\mathrm{dev}=-1^\circ:\ \mathrm{KK}\approx18{,}5^\circ',36,Y)],RIGHT*3.4,.3,5.9)
        self.cue(.06); self.a(FadeIn(g[0],shift=UP*.1),Create(harc(O,.9,0,crs,GREEN,3)),t=1); self.add(txt('32°',20,GREEN).move_to(O+hv(50)*1.05))
        self.cue(.18); self.a(FadeIn(g[1],shift=UP*.1),t=.8)
        wind=VGroup(*[arrow(p,p+hv(120)*.7,Y) for p in [point(-6.3,1.2),point(-3.0,.2),point(-4.2,2.4),point(-2.0,2.6)]])
        self.cue(.32); self.a(LaggedStart(*[GrowArrow(w) for w in wind],lag_ratio=.2),t=1.2); self.add(txt('Wind aus 300°',20,Y).move_to(point(-5.5,2.55)))
        self.cue(.36); self.a(FadeIn(g[2],shift=UP*.1),t=.8)
        hdg=crs-11.53; pl=mini_plane(O,hdg,.2); nose=arrow(O,O+hv(hdg)*1.3,X)
        self.cue(.44); self.a(FadeIn(pl),GrowArrow(nose),Create(harc(O,1.55,hdg,crs,X,3)),FadeIn(g[3],shift=UP*.1),t=1); self.add(txt('Steuerkurs 20,5°',20,X).move_to(O+point(-.6,2.0)))
        craft=VGroup(pl); self.cue(.57); self.a(FadeIn(g[4],shift=UP*.1),t=.8)
        self.play(craft.animate.move_to(H-hv(crs)*.6),run_time=4,rate_func=linear); self.elapsed+=4
        self.cue(.68); self.a(FadeIn(g[5],shift=UP*.1),t=.8)
        self.cue(.77); self.a(FadeIn(g[6],shift=UP*.1),t=.8)
        self.cue(.85); self.a(FadeIn(g[7],shift=UP*.1),t=.8)
        self.cue(.93); self.a(Indicate(g[7],color=Y),t=1)

    def v_e26_quiz(self):
        grid,m,pts,J,L=mercator_jfk()
        self.a(Create(grid),Create(path(pts,GREEN,5)),FadeIn(Dot(J)),FadeIn(Dot(L)),FadeIn(txt('JFK',20).next_to(J,DOWN,buff=.1)),FadeIn(txt('LHR',20).next_to(L,DOWN,buff=.1)),t=1.6)
        g=stack([txt('1) Endkurs > Anfangskurs? Rückflug?',27,Y),txt('2) Flugzeit ohne Wind, GS = 100 kt?',27,Y),txt('Pause',24,MUTED),txt('Meridiane konvergieren → Kurs wächst',25),eq(r'\approx51^\circ\ \rightarrow\ \approx105^\circ',38,GREEN),eq(r'104{,}6^\circ+180^\circ\approx284{,}6^\circ',38,Z),eq(r't=\tfrac{56{,}2}{100}\ \mathrm h=0{,}562\ \mathrm h\approx34\ \mathrm{min}',34,X),txt('Seitenwind kostete nur ≈ ½ min',25,MUTED)],RIGHT*3.4,.34,5.9)
        for i,t in enumerate([.03,.19,.34]): self.cue(t); self.a(FadeIn(g[i],shift=UP*.1),t=.8)
        self.cue(.38); self.a(FadeIn(g[3],shift=UP*.1),t=.8)
        lons=[-73.722,-45,-15,.453]; idx=[int(np.argmin([abs(p[0]-m(50,lon)[0]) for p in pts])) for lon in lons]; idx[0]=0; idx[-1]=len(pts)-1
        for j,i in enumerate(idx):
            p=pts[i]; q=pts[min(i+2,len(pts)-1)] if i<len(pts)-1 else p+(p-pts[i-2]); d=normalize(q-p) if i<len(pts)-1 else normalize(p-pts[i-2]); psi=screen_heading(d)
            self.a(Create(line(p+DOWN*.2,p+UP*.8,X,3)),Create(harc(p,.45,0,psi,Y,4)),t=.7)
        self.cue(.50); self.a(FadeIn(g[4],shift=UP*.1),t=.8)
        tL=normalize(L-pts[-4]); self.cue(.61); self.a(GrowArrow(arrow(L,L-tL*1.2,Z)),FadeIn(g[5],shift=UP*.1),t=1)
        self.cue(.74); self.a(FadeIn(g[6],shift=UP*.1),t=.8); self.cue(.87); self.a(FadeIn(g[7],shift=UP*.1),t=.8)
