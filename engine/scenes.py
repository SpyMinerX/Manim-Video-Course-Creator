"""Manim CE renderer: original TSF teaching graphics, no external assets."""
import os, math
import numpy as np
from manim import *

BG='#101820'; FG='#E9F0F5'; MUTED='#9CAFBF'; X='#58B8E8'; Y='#FFCF66'; Z='#E98491'; GREEN='#67D9AB'; GRID='#344958'
config.background_color=BG

def txt(s, size=34, color=FG): return Text(s,font_size=size,color=color)
def eq(s, size=42, color=FG): return MathTex(s,font_size=size,color=color)
def fit(m,w=6):
    if m.width>w: m.scale_to_fit_width(w)
    return m

def point(x,y): return np.array([x,y,0.])
def normalize(v): return v/np.linalg.norm(v) if np.linalg.norm(v)>0 else v
def line(a,b,color=FG,sw=3): return Line(a,b,color=color,stroke_width=sw)
def arrow(a,b,color=FG): return Arrow(a,b,buff=0,color=color,stroke_width=4,max_tip_length_to_length_ratio=.17)
def path(points,color=FG,width=4):
    return VMobject(color=color,stroke_width=width).set_points_as_corners(np.array(points))
def stack(items, pos=RIGHT*3, gap=.35, width=6):
    return VGroup(*[fit(i,width) for i in items]).arrange(DOWN,aligned_edge=LEFT,buff=gap).move_to(pos)

def plane():
    # Top view, nose upward. Coordinates are schematic, not aircraft geometry.
    fuse=Polygon(point(0,2.1),point(.29,1.3),point(.3,-1.4),point(0,-1.9),point(-.3,-1.4),point(-.29,1.3),color=FG,fill_color=GRID,fill_opacity=1)
    wing=Polygon(point(-.27,.8),point(-2.2,-.25),point(-2.15,-.65),point(-.27,-.32),point(.27,-.32),point(2.15,-.65),point(2.2,-.25),point(.27,.8),color=X,fill_color=X,fill_opacity=.35)
    tail=Polygon(point(-.2,-1.14),point(-.95,-1.62),point(-.95,-1.85),point(0,-1.64),point(.95,-1.85),point(.95,-1.62),point(.2,-1.14),color=Y,fill_color=Y,fill_opacity=.35)
    engines=VGroup(*[RoundedRectangle(width=.38,height=.92,corner_radius=.15,color=GREEN,fill_opacity=.5).move_to(point(x,-.1)) for x in [-.92,.92]])
    return VGroup(wing,tail,fuse,engines)

def body_proj(v):
    a,b,c=v; return point(.87*a+.74*b,.47*a-.64*b-c)
def body_plane(R=np.eye(3), center=ORIGIN):
    def poly(pts,c): return Polygon(*[body_proj(R@np.array(p))+center for p in pts],color=c,fill_color=c,fill_opacity=.30,stroke_width=3)
    return VGroup(poly([(1.9,0,0),(.9,.19,0),(-1.6,.18,0),(-1.9,0,0),(-1.6,-.18,0),(.9,-.19,0)],FG),poly([(.6,-.15,0),(-.3,-1.6,0),(-.62,-1.6,0),(-.25,-.15,0),(-.25,.15,0),(-.62,1.6,0),(-.3,1.6,0),(.6,.15,0)],X),poly([(-1.05,-.13,0),(-1.65,-.7,0),(-1.8,0,0),(-1.65,.7,0),(-1.05,.13,0)],Y),poly([(-1.05,0,0),(-1.65,0,-.8),(-1.8,0,0)],Z))
def rot(axis,a):
    c,s=np.cos(a),np.sin(a)
    return np.array([[[1,0,0],[0,c,-s],[0,s,c]],[[c,0,s],[0,1,0],[-s,0,c]],[[c,-s,0],[s,c,0],[0,0,1]]][axis])
def body_axes(center):
    group=VGroup()
    for i,(name,col) in enumerate(zip(['x','y','z'],[X,Y,Z])):
        v=np.eye(3)[i]*2.4; p=body_proj(v)+center
        group.add(arrow(center,p,col),txt('+'+name,28,col).move_to(p+normalize(p-center)*.28))
    return group

def latlon(lat,lon):
    a,b=np.radians([lat,lon]); return np.array([np.cos(a)*np.cos(b),np.cos(a)*np.sin(b),np.sin(a)])
# Orthographic projection, viewing Earth from 15° N, 25° E.
view=latlon(15,25); east=np.array([-np.sin(25*DEGREES),np.cos(25*DEGREES),0]); north=np.cross(view,east)
def gp(v,center=LEFT*3.35,r=2.2): return center+point(r*np.dot(v,east),r*np.dot(v,north))
def geo_curve(coords,center=LEFT*3.35,r=2.2,color=GRID,sw=2):
    return path([gp(latlon(a,b),center,r) for a,b in coords],color,sw)
def earth(center=LEFT*3.35,r=2.2):
    g=VGroup(Circle(radius=r,color=MUTED,stroke_width=2).move_to(center))
    for lat in [-60,-30,0,30,60]: g.add(geo_curve([(lat,lon) for lon in np.linspace(-65,115,100)],center,r,GRID if lat else X,2))
    for lon in [-60,-30,0,30,60,90]: g.add(geo_curve([(lat,lon) for lat in np.linspace(-90,90,90)],center,r,GRID if lon else GREEN,2))
    return g

class LectureScene(Scene):
    def construct(self):
        self.total=float(os.environ.get('TSF_DURATION','35')); self.elapsed=0.
        self.add(NumberPlane(x_range=[-8,8,1],y_range=[-5,5,1],background_line_style={'stroke_color':GRID,'stroke_width':1,'stroke_opacity':.35},axis_config={'stroke_opacity':0}))  # checkered background, see DESIGN.md
        self.visual=os.environ.get('TSF_VISUAL','hook')
        self.heading=fit(txt(os.environ.get('TSF_TITLE','Technische Systeme im Flugzeug'),42),12.8).to_edge(UP,buff=.35)
        self.footer=txt('TSF  /  '+os.environ.get('TSF_ID','00_01')+'   ·   Technische Systeme im Flugzeug',19,MUTED).to_edge(DOWN,buff=.22)
        if self.visual!='intro_title': self.add(self.footer); self.a(FadeIn(self.heading),t=.65)
        getattr(self,'v_'+self.visual)()
        self.hold(max(.2,self.total-self.elapsed))
    def a(self,*anims,t=1.15):
        self.play(*anims,run_time=t); self.elapsed+=t
    def hold(self,t):
        if t>0: self.wait(t); self.elapsed+=t
    def cue(self,f): self.hold(max(0,self.total*f-self.elapsed))
    def steps(self,items,pos=RIGHT*3.2,gap=.35,width=6,start=.13,end=.75):
        g=stack(items,pos,gap,width)
        for i,m in enumerate(g):
            self.cue(start+(end-start)*i/max(1,len(g)-1)); self.a(FadeIn(m,shift=UP*.10))
        return g
    def v_hook(self):
        p=plane().shift(LEFT*3.15); self.a(Create(p),t=2)
        a=arrow(p.get_center(),p.get_center()+UP*2.9,GREEN); self.cue(.18); self.a(GrowArrow(a))
        self.steps([txt('Wie schnell?',43,GREEN),txt('Wie hoch?',43,X),txt('Wohin?',43,Y),txt('Messung → Zustand',30,MUTED)],start=.28,end=.83)
    def v_roadmap(self):
        labels=['Grundlagen','Barometrie','Kreisel','INS','Flugnavigation','Funk / GNSS','Radar']
        coords=[(-4.8,1.45),(-1.6,1.45),(1.6,1.45),(4.8,1.45),(3.2,-.9),(0,-.9),(-3.2,-.9)]
        for i,(s,(x,y)) in enumerate(zip(labels,coords)):
            self.cue(.10+.105*i); p=point(x,y); box=RoundedRectangle(width=2.4,height=.82,corner_radius=.15,color=[X,Y,GREEN][i%3]).move_to(p); label=fit(txt(s,27),2.2).move_to(p)
            self.a(Create(box),FadeIn(label),t=.75)
            if i:
                q=point(*coords[i-1]); d=normalize(p-q); e=min(1.2/max(abs(d[0]),1e-9),.41/max(abs(d[1]),1e-9))+.06  # distance from box centre to its edge, plus gap
                self.a(GrowArrow(arrow(q+d*e,p-d*e,MUTED)),t=.45)
    def v_pipeline(self):
        labels=['Messgröße','Modell','Rechnung','Interpretation']; cols=[GREEN,X,Y,FG]
        for i,(s,c) in enumerate(zip(labels,cols)):
            self.cue(.13+i*.17); p=point(-4.8+3.2*i,0); b=RoundedRectangle(width=2.65,height=1.1,corner_radius=.16,color=c).move_to(p); self.a(Create(b),FadeIn(fit(txt(s,29,c),2.5).move_to(p)))
            if i<3: self.a(GrowArrow(arrow(p+RIGHT*1.35,p+RIGHT*1.86,MUTED)),t=.4)
        self.cue(.83); self.a(FadeIn(txt('Kapitel 1  ·  Grundlagen',38).shift(DOWN*1.8)))
    def v_parts(self):
        p=plane().shift(LEFT*3.3); self.a(Create(p),t=2)
        labels=[('Rumpf / fuselage',p[2],FG),('Flügel / wings',p[0],X),('Gondeln / nacelles',p[3],GREEN),('Leitwerk / empennage',p[1],Y)]
        g=stack([txt(s,31,c) for s,_,c in labels]+[txt('Fahrwerk / landing gear',31,Z)],RIGHT*3.2)
        for i,(s,m,c) in enumerate(labels): self.cue(.12+i*.15); self.a(Indicate(m,color=c),FadeIn(g[i]))
        self.cue(.72); wheels=VGroup(*[Dot(point(x,y)+LEFT*3.3,radius=.11,color=Z) for x,y in [(0,1.12),(-.55,-.58),(.55,-.58)]]); self.a(FadeIn(wheels),FadeIn(g[4]))
    def v_controls(self):
        p=plane().shift(LEFT*3.4); self.a(Create(p),t=1.7)
        a=VGroup(*[line(point(s*1.38,-.50)+LEFT*3.4,point(s*2.06,-.61)+LEFT*3.4,X,12) for s in [-1,1]])
        e=line(point(-.8,-1.78)+LEFT*3.4,point(.8,-1.78)+LEFT*3.4,Y,10)
        # Rudder shown separately on fin silhouette; not misleadingly drawn on top-view tail.
        fin=Polygon(point(-.8,-.4),point(.35,1),point(.7,-.4),color=Z,fill_opacity=.3).scale(.75).move_to(point(-.2,-2.05)); rud=line(fin.get_vertices()[1],fin.get_vertices()[2],Z,8)
        flap=VGroup(*[line(point(s*.36,-.35)+LEFT*3.4,point(s*1.12,-.46)+LEFT*3.4,GREEN,10) for s in [-1,1]])
        self.cue(.15); self.a(Create(a),FadeIn(txt('Querruder → Rollen',33,X).move_to(point(3.1,1.5))))
        self.cue(.30); self.a(Create(e),FadeIn(txt('Höhenruder → Nicken',33,Y).move_to(point(3.1,.65))))
        self.cue(.43); self.a(Create(fin),Create(rud),FadeIn(txt('Seitenruder → Gieren',33,Z).move_to(point(3.1,-.2))))
        self.cue(.60); self.a(Create(flap),FadeIn(txt('Flaps · Spoiler · Tabs',31,GREEN).move_to(point(3.1,-1.2))))
        self.cue(.77); self.a(FadeIn(txt('Primär: Drehmomente',26,MUTED).move_to(point(3.1,-2.1))))
    def v_flight(self):
        pts=[(-5.7,-2),(-4.6,-2),(-3.45,-.5),(-2.3,1.25),(1.1,1.25),(2.65,.15),(3.5,-.65),(4.35,-1.5),(4.85,-2),(5.8,-2)]
        names=['0 Taxi','1 Start','2 Climb','3 Cruise','4 Descent','5 Approach','6 Final','7 Landing','8 Taxi']
        self.a(Create(line(point(-6,-2.25),point(6,-2.25),GRID)),FadeIn(txt('Zeit →',24,MUTED).move_to(point(5.5,-2.65))))
        for i,s in enumerate(names):
            self.cue(.10+.075*i); a,b=map(lambda p:point(*p),pts[i:i+2]); label=fit(txt(s,21),1.5).move_to((a+b)/2+UP*(.32 if i%2==0 else .60)); self.a(Create(line(a,b,X,5)),FadeIn(label),t=.8)
        self.cue(.80); a=point(4.35,-1.5); b=point(5.5,.9); self.a(GrowArrow(arrow(a,b,Y)),FadeIn(txt('9 Go-around',26,Y).move_to(point(4.6,1.32))))
    def v_axes(self):
        c=LEFT*3.3; p=body_plane(center=c); self.a(Create(p),t=1.5); axes=body_axes(c); self.cue(.17); self.a(Create(axes))
        self.steps([txt('x → nach vorne',34,X),txt('y → nach rechts',34,Y),txt('z → nach unten',34,Z),eq(r'\mathbf e_x\times\mathbf e_y=\mathbf e_z',38),txt('Achsen bewegen sich mit.',27,MUTED)],start=.23,end=.79)
    def v_rotations(self):
        c=LEFT*3.3; p=body_plane(center=c); ax=body_axes(c); self.add(ax,p)
        for i,(n,desc,col) in enumerate(zip(['Roll','Pitch','Yaw'],['x · rechte Fläche sinkt','y · Nase steigt','z · Nase nach rechts'],[X,Y,Z])):
            self.cue(.12+i*.26); lab=VGroup(txt(n,48,col),txt(desc,27),eq([r'p',r'q',r'r'][i],52,col)).arrange(DOWN,buff=.45).move_to(RIGHT*3.2); self.a(FadeIn(lab)); tracker=ValueTracker(0); p.add_updater(lambda m,axis=i, tr=tracker:m.become(body_plane(rot(axis,tr.get_value()),c))); self.play(tracker.animate.set_value(28*DEGREES),run_time=2); self.elapsed+=2; self.hold(1); self.play(tracker.animate.set_value(0),run_time=1.5); self.elapsed+=1.5; p.clear_updaters(); self.a(FadeOut(lab),t=.5)
    def v_notation(self):
        columns=[-1.6,1.5,4.6]; rows=[1.6,.65,-.3,-1.25,-2.2]
        for i,(name,col) in enumerate(zip(['x','y','z'],[X,Y,Z])): self.add(eq(name,45,col).move_to(point(columns[i],rows[0])))
        for j,(label,vals) in enumerate(zip(['Geschwindigkeit','Drehrate','Kraft','Moment'],[['u','v','w'],['p','q','r'],['X','Y','Z'],['L','M','N']])):
            self.cue(.14+j*.18); g=VGroup(txt(label,26).move_to(point(-4.7,rows[j+1])),*[eq(v,42,c).move_to(point(x,rows[j+1])) for v,c,x in zip(vals,[X,Y,Z],columns)]); self.a(FadeIn(g))
        self.cue(.88); self.a(FadeIn(txt('Drehrate ≠ Lagewinkel',25,MUTED).move_to(point(0,-2.85))))
    def v_sixpack(self):
        for i,(name,measure) in enumerate(zip(['Fahrtmesser','Kreiselhorizont','Höhenmesser','Wendezeiger','Kurskreisel','Variometer'],['IAS','Fluglage','Höhe','Drehung','Kurs','Steig-/Sinkrate'])):
            self.cue(.08+i*.13); c=point((i%3-1)*3.6,1.2-(i//3)*2.65); circle=Circle(radius=.72,color=X,stroke_width=3).move_to(c); ticks=VGroup(*[line(c+.55*point(np.cos(a),np.sin(a)),c+.65*point(np.cos(a),np.sin(a)),MUTED,2) for a in np.linspace(0,TAU,12,endpoint=False)])
            if i==1: needle=VGroup(line(c+LEFT*.58,c+RIGHT*.58,Y,5),line(c+UP*.5,c+DOWN*.5,GRID,2))
            else: needle=arrow(c,c+.53*point(np.cos((i+1)*.62),np.sin((i+1)*.62)),GREEN)
            self.a(Create(circle),Create(ticks),Create(needle),FadeIn(txt(name,24).next_to(circle,DOWN,buff=.10)),FadeIn(txt(measure,19,MUTED).next_to(circle,DOWN,buff=.43)))
    def v_glass(self):
        for i,(s,label,c) in enumerate([('PFD','Flugführung',X),('ND','Navigation',GREEN),('ECAM','Systemstatus',Y)]):
            self.cue(.1+i*.19); p=point((i-1)*4.15,.7); b=RoundedRectangle(width=3.45,height=2.45,corner_radius=.15,color=c).move_to(p); self.a(Create(b),FadeIn(txt(s,42,c).move_to(p+UP*.45)),FadeIn(txt(label,29).move_to(p+DOWN*.45)))
        self.cue(.74); self.a(FadeIn(txt('Sensor  →  Rechner  →  Anzeige',35,MUTED).move_to(DOWN*1.9)))
    def v_north(self):
        c=LEFT*3.4; ball=Circle(radius=1.65,color=MUTED).move_to(c); self.a(Create(ball)); self.cue(.13); self.a(Create(line(c+DOWN*2,c+UP*2,X)),Create(line(c+point(-.65,-1.9),c+point(.65,1.9),GREEN)))
        self.steps([txt('Rotationsachse',30,X),txt('Magnetische Dipolachse',30,GREEN),txt('Inklination: vertikaler Winkel',26),txt('Missweisung: horizontaler Winkel',26),txt('Deviation: Störung am Flugzeug',26,Z)],start=.20,end=.82)
        self.cue(.86); c2=point(-3.4,-2.32); self.a(Create(line(c2+LEFT*1.1,c2+RIGHT*1.1,MUTED)),GrowArrow(arrow(c2,c2+point(.9,-.55),GREEN)),t=.7)
    def v_compass(self):
        c=LEFT*3.4; self.add(Circle(radius=2.05,color=GRID).move_to(c))
        for a,label,col,l in [(0,'rwN',X,1.93),(10,'mwN',GREEN,1.7),(5,'KN',Z,1.45),(70,'Kurs',Y,1.95)]:
            p=c+l*point(np.sin(a*DEGREES),np.cos(a*DEGREES)); self.a(GrowArrow(arrow(c,p,col)),t=.65)
        self.steps([txt('rwN 0° · mwN 10° · KN 5°',25),eq(r'\mathrm{mwK}=\mathrm{rwK}-M_w',37),eq(r'70^\circ-10^\circ=60^\circ',39,GREEN),eq(r'\mathrm{KK}=\mathrm{mwK}-Dev',37),eq(r'60^\circ-(-5^\circ)=65^\circ',39,Y)],start=.13,end=.82)
        for a,b,col,rad in [(0,70,X,.67),(10,70,GREEN,1.02),(5,70,Z,1.35)]: self.a(Create(Arc(radius=rad,start_angle=(90-b)*DEGREES,angle=(b-a)*DEGREES,arc_center=c,color=col)),t=.4)
    def v_compassquiz(self):
        self.steps([eq(r'\mathrm{rwK}=240^\circ,\quad M_w=-8^\circ',43),eq(r'Dev=+3^\circ',43),txt('Pause: Wie groß ist KK?',36,Y),eq(r'\mathrm{mwK}=240^\circ-(-8^\circ)=248^\circ',40,GREEN),eq(r'\mathrm{KK}=248^\circ-3^\circ=245^\circ',42,Y)],pos=ORIGIN,gap=.45,width=12,start=.08,end=.87)
    def v_globe(self):
        self.a(Create(earth()),t=2.1); c=LEFT*3.35; p=gp(latlon(40,40)); self.cue(.17); self.a(FadeIn(Dot(p,color=Y,radius=.09)),Create(geo_curve([(a,40) for a in np.linspace(0,40,50)],color=Y,sw=5)),Create(geo_curve([(0,b) for b in np.linspace(0,40,50)],color=GREEN,sw=5)))
        self.steps([eq(r'\varphi=40^\circ\ \mathrm{N}',42,Y),eq(r'\lambda=40^\circ\ \mathrm{E}',42,GREEN),txt('Breite: vom Äquator',29),txt('Länge: vom Nullmeridian',29),txt('Kugelmodell · zuerst Breite',25,MUTED)],start=.23,end=.80)
    def v_dms(self):
        self.steps([eq(r"1^\circ=60',\quad 1'=60''",48),eq(r'\alpha=D+\frac{M}{60}+\frac{S}{3600}',48),eq(r"9^\circ 30'30''=9+\frac{30}{60}+\frac{30}{3600}",46),eq(r'\approx9.50833^\circ',46,GREEN),eq(r"49^\circ29.92'=49.49867^\circ",42,Y)],pos=ORIGIN,width=12,gap=.38,start=.07,end=.84)
    def v_departure(self):
        c=LEFT*3.35; self.a(Create(earth()),t=1.8)
        for lat,col in [(0,X),(60,Y)]: self.cue(.12 if lat==0 else .31); self.a(Create(geo_curve([(lat,b) for b in np.linspace(0,60,70)],color=col,sw=6)))
        self.steps([eq(r'1\ \mathrm{NM}=1852\ \mathrm{m}',38),eq(r'r_\varphi=r\cos\varphi',44),eq(r'p\approx60|\Delta\lambda|\cos\varphi',38),eq(r'10^\circ,\ 0^\circ\Rightarrow600\ \mathrm{NM}',36,X),eq(r'10^\circ,\ 60^\circ\Rightarrow300\ \mathrm{NM}',36,Y)],start=.17,end=.85)
    def v_convergence(self):
        c=LEFT*3.35; self.a(Create(earth()),t=2); self.cue(.18)
        for lon,col in [(0,X),(55,GREEN)]:
            self.a(Create(geo_curve([(a,lon) for a in np.linspace(15,90,70)],color=col,sw=5))); self.a(GrowArrow(arrow(gp(latlon(40,lon)),gp(latlon(62,lon)),col)),t=.6)
        self.steps([txt('Lokales Nord ≠ global parallel',27),eq(r'c\approx\Delta\lambda\sin\varphi_m',43),eq(r'10^\circ\sin60^\circ',43),eq(r'\approx8.66^\circ',46,Y),txt('Näherung für begrenzte Strecken',25,MUTED)],start=.25,end=.85)
    def v_routes(self):
        # Mercator: x=lambda, y=asinh(tan(phi)); two endpoints at 40° N.
        o=LEFT*3.3+DOWN*.5; sx=5.1/np.radians(100); sy=2.25/1.5
        def m(lat,lon): return o+point(sx*np.radians(lon),sy*np.arcsinh(np.tan(np.radians(lat))))
        g=VGroup(*[line(m(lat,-50),m(lat,50),GRID,1.5) for lat in [0,20,40,60]],*[line(m(0,lon),m(60,lon),GRID,1.5) for lon in [-50,-25,0,25,50]])
        self.a(Create(g),FadeIn(txt('Mercator (schematisch)',22,MUTED).move_to(o+DOWN*.45))); a,b=latlon(40,-45),latlon(40,45); ang=np.arccos(np.dot(a,b)); pts=[]
        for t in np.linspace(0,1,100):
            v=(np.sin((1-t)*ang)*a+np.sin(t*ang)*b)/np.sin(ang); lat=np.degrees(np.arcsin(v[2])); lon=np.degrees(np.arctan2(v[1],v[0])); pts.append(m(lat,lon))
        self.add(Dot(m(40,-45),color=FG),Dot(m(40,45),color=FG)); self.cue(.23); self.a(Create(path(pts,GREEN,5)),t=2); self.cue(.42); self.a(Create(line(m(40,-45),m(40,45),Y,5)),t=1.7)
        self.steps([txt('Orthodrome',36,GREEN),txt('Kürzester Kugelweg',27),txt('Loxodrome',36,Y),txt('Konstanter Kurswinkel',27),txt('Gleiche Start- und Zielpunkte',24,MUTED)],start=.26,end=.85)
    def v_distance(self):
        self.steps([eq(r'\sigma=\arccos(\sin\varphi_1\sin\varphi_2+\cos\varphi_1\cos\varphi_2\cos\Delta\lambda)',39),eq(r's=r\,\sigma,\qquad\sigma\ \text{in Radiant}',43,Y),txt('JFK  (40.644°, −73.722°)   →   LHR  (51.471°, +0.453°)',28),eq(r'\sigma\approx0.8783\ \mathrm{rad}',43),eq(r's\approx5602\ \mathrm{km}\approx3025\ \mathrm{NM}',46,GREEN)],pos=ORIGIN,width=12.2,gap=.45,start=.10,end=.84)
    def v_ellipsoid(self):
        c=LEFT*3.4; circle=Circle(radius=2,color=X).move_to(c); self.a(Create(circle)); self.cue(.20); self.a(Transform(circle,Ellipse(width=4,height=3.4,color=X).move_to(c)),t=2)
        self.a(GrowArrow(arrow(c,c+RIGHT*2,GREEN)),GrowArrow(arrow(c,c+UP*1.7,Y))); self.add(txt('a',29,GREEN).move_to(c+point(1,.23)),txt('c',29,Y).move_to(c+point(.23,.85)))
        self.steps([txt('WGS 84',41),eq(r'a=6378137\ \mathrm{m}',38,GREEN),eq(r'c\approx6356752.314\ \mathrm{m}',35,Y),eq(r'f=\frac{a-c}{a}=\frac1{298.257223563}',39),txt('Abplattung übertrieben gezeichnet',24,MUTED)],start=.22,end=.83)
    def v_exercise(self):
        self.steps([eq(r"\mathrm{EDDN}:49^\circ29.92'\mathrm{N},\quad11^\circ04.69'\mathrm{E}",39),eq(r"\mathrm{EDQM}:50^\circ17.33'\mathrm{N},\quad11^\circ51.30'\mathrm{E}",39),txt('Pause: Koordinaten umrechnen und Distanz bestimmen.',29,Y),eq(r'\sigma\approx0.9353^\circ\approx0.01632\ \mathrm{rad}',41),eq(r's\approx104.1\ \mathrm{km}\approx56.2\ \mathrm{NM}',44,GREEN)],pos=ORIGIN,width=12,gap=.48,start=.08,end=.85)

    def v_forces(self):
        c=LEFT*3.3; self.a(Create(line(c+LEFT*2.5,c+RIGHT*2.5,X,7)),FadeIn(Dot(c,color=FG)))
        l,r=c+LEFT*1.9,c+RIGHT*1.9
        a,b=arrow(l,l+UP*1.8,GREEN),arrow(r,r+UP*1.8,GREEN)
        self.cue(.12); self.a(GrowArrow(a),GrowArrow(b)); self.add(txt('Schwerpunkt',24).next_to(c,DOWN))
        self.cue(.28); self.a(Transform(a,arrow(l,l+UP*2.5,GREEN)),Transform(b,arrow(r,r+UP*1.2,GREEN)))
        self.cue(.40); self.a(Create(Arc(radius=.65,start_angle=PI/3,angle=-PI*1.4,arc_center=c,color=Y)),FadeIn(txt('Rollmoment',28,Y).move_to(c+DOWN*1.2)))
        self.steps([txt('Gleiche Kräfte: Momente heben sich auf',27),txt('Kraftdifferenz → Rollmoment',31,Y),eq(r'\boldsymbol M=\boldsymbol r\times\boldsymbol F',43),eq(r'|M|=rF\sin\alpha',40)],start=.44,end=.85)
    def v_secondary_controls(self):
        labels=[('Landeklappe','Auftrieb ↑ · Widerstand ↑',GREEN),('Spoiler','Auftrieb ↓ · Widerstand ↑',Z),('Trimmklappe','Scharniermoment ändern',Y)]
        for i,(name,desc,col) in enumerate(labels):
            self.cue(.08+i*.28); c=point(-4.4+i*4.4,.4)
            wing=Polygon(c+LEFT*1.7,c+point(-.8,.35),c+point(.85,.12),c+point(1.7,0),c+point(-.6,-.18),color=X,fill_opacity=.25)
            self.a(Create(wing),FadeIn(txt(name,29,col).move_to(c+UP*1.6)))
            if i==0: seg=line(c+point(.75,.06),c+point(1.62,-.52),col,7)
            elif i==1: seg=line(c+point(-.15,.22),c+point(.65,.97),col,7)
            else: seg=line(c+point(1.25,0),c+point(1.67,.30),col,7)
            self.a(Create(seg),FadeIn(fit(txt(desc,23),4.05).move_to(c+DOWN*1.3)))
        self.cue(.9); self.a(FadeIn(txt('Qualitative Wirkung · schematische Profile',25,MUTED).shift(DOWN*2.65)))
    def v_roll_example(self):
        c=LEFT*3.5; l,r=c+LEFT*2.2,c+RIGHT*2.2
        self.a(Create(line(l,r,X,6)),FadeIn(Dot(c)),GrowArrow(arrow(l,l+UP*2.2,GREEN)),GrowArrow(arrow(r,r+UP*1.8,GREEN)))
        self.add(txt('12 kN',28,GREEN).next_to(l+UP*2.2,UP),txt('10 kN',28,GREEN).next_to(r+UP*1.8,UP),txt('6 m',26).move_to((l+c)/2+DOWN*.4),txt('6 m',26).move_to((r+c)/2+DOWN*.4),txt('y → rechts',25,Y).move_to(c+DOWN*1.3))
        self.steps([txt('Wie groß ist das Rollmoment?',28,Y),eq(r'L=yF_z',45),eq(r'L_l=(-6)(-12)=72\ \mathrm{kNm}',34),eq(r'L_r=6(-10)=-60\ \mathrm{kNm}',34),eq(r'L=+12\ \mathrm{kNm}',45,GREEN),txt('Moment ≠ Winkel',25,MUTED)],start=.17,end=.87)
    def v_moving_frame(self):
        c=LEFT*3.4; self.add(arrow(c+DOWN*2,c+UP*2.3,X),arrow(c+LEFT*2,c+RIGHT*2.3,Y),txt('N',28,X).move_to(c+UP*2.6),txt('E',28,Y).move_to(c+RIGHT*2.6))
        p=plane().scale(.6).move_to(c); v=arrow(c,c+UP*1.9,GREEN); self.a(Create(p),GrowArrow(v))
        a=eq(r'(v_N,v_E)=(100,0)',40).move_to(RIGHT*3.2+UP*.9); self.cue(.18); self.a(FadeIn(a),FadeIn(eq(r'u=100\ \mathrm{m/s}',40,GREEN).move_to(RIGHT*3.2+DOWN*.2)))
        self.cue(.40); self.a(Rotate(p,-PI/2,about_point=c),Rotate(v,-PI/2,about_point=c),t=3)
        self.a(Transform(a,eq(r'(v_N,v_E)=(0,100)',40).move_to(a)))
        self.cue(.76); self.a(FadeIn(txt('Gleicher Betrag · andere Komponenten',25,MUTED).move_to(RIGHT*3.2+DOWN*1.5)))
    def v_rate_angle(self):
        a=Axes(x_range=[0,8,2],y_range=[0,6,2],x_length=5.1,y_length=2.1,tips=False).move_to(point(-3.3,1.3)); b=Axes(x_range=[0,8,2],y_range=[0,24,10],x_length=5.1,y_length=2.1,tips=False).move_to(point(-3.3,-1.45))
        self.a(Create(a),Create(b)); self.add(txt('p [°/s]',23,X).next_to(a,UP,buff=.05),txt('φ [°]',23,Y).next_to(b,UP,buff=.05),txt('t [s]',22).next_to(b,RIGHT))
        self.cue(.12); self.a(Create(path([a.c2p(0,5),a.c2p(4,5),a.c2p(4,0),a.c2p(8,0)],X,5)))
        self.cue(.32); shade=Polygon(a.c2p(0,0),a.c2p(0,5),a.c2p(4,5),a.c2p(4,0),color=X,fill_opacity=.25); self.a(FadeIn(shade),Create(path([b.c2p(0,0),b.c2p(4,20),b.c2p(8,20)],Y,5)),t=2.5)
        self.steps([eq(r'p=5^\circ/\mathrm{s}',40,X),eq(r'\Delta\phi=\int p\,dt',43),eq(r'5\cdot4=20^\circ',44,Y),txt('p = 0: Winkel bleibt konstant',26)],start=.35,end=.84)
    def v_dof_quiz(self):
        self.steps([eq(r'u=80\ \mathrm{m/s},\quad v=w=0',44),eq(r'q=3^\circ/\mathrm{s},\quad p=r=0',44),txt('Welche Komponente? Welches Nickmoment?',31,Y),eq(r'\boldsymbol v_B=(80,0,0)^\mathsf{T}',42,GREEN),eq(r'\boldsymbol\omega_B=(0,3,0)^\mathsf{T}\ [^\circ/\mathrm{s}]',40,GREEN),eq(r'M:\ \text{Nickmoment}\qquad L:\ \text{Rollmoment}',36)],pos=ORIGIN,width=12,gap=.38,start=.07,end=.87)
    def v_instrument_questions(self):
        pairs=[('Höhe','Höhenmesser','Höhenänderung','Variometer'),('Fluglage','Kreiselhorizont','Drehbewegung','Wendezeiger'),('Luftgeschwindigkeit','Fahrtmesser','Richtung','Kurskreisel')]
        for i,(q1,a1,q2,a2) in enumerate(pairs):
            self.cue(.08+i*.29); y=1.65-i*1.75
            for j,(q,ans,c) in enumerate([(q1,a1,X),(q2,a2,Y)]):
                x=-3.3+j*6.6; box=RoundedRectangle(width=5.7,height=1.4,corner_radius=.15,color=c).move_to(point(x,y)); self.a(Create(box),FadeIn(txt(q,26,MUTED).move_to(point(x,y+.32))),FadeIn(txt(ans,33,c).move_to(point(x,y-.30))),t=.85)
    def v_sensor_chain(self):
        labels=[('Physik','Druck',X),('Sensor','elektr. Signal',GREEN),('Rechner','Modell',Y),('Anzeige','Fahrt',FG)]
        for i,(n,s,c) in enumerate(labels):
            self.cue(.08+i*.19); p=point(-4.8+i*3.2,.5); box=RoundedRectangle(width=2.7,height=1.6,corner_radius=.15,color=c).move_to(p)
            self.a(Create(box),FadeIn(txt(n,29,c).move_to(p+UP*.33)),FadeIn(txt(s,23).move_to(p+DOWN*.33)))
            if i<3: self.a(GrowArrow(arrow(p+RIGHT*1.35,p+RIGHT*1.85,MUTED)),t=.5)
        self.cue(.75); self.a(GrowArrow(arrow(point(-1.6,-2),point(-1.6,-.35),Z)),FadeIn(txt('Fehler im Eingangssignal → Fehler in der Anzeige',29,Z).shift(DOWN*2.5)))
    def v_pfd_demo(self):
        c=LEFT*2.9; sky=Rectangle(width=3.5,height=1.2,stroke_width=0,fill_color=X,fill_opacity=.5).move_to(c+UP*.6); ground=Rectangle(width=3.5,height=1.2,stroke_width=0,fill_color='#896740',fill_opacity=.85).move_to(c+DOWN*.6); horizon=VGroup(sky,ground,line(c+LEFT*1.75,c+RIGHT*1.75,FG,4)); self.a(FadeIn(horizon))
        fixed=VGroup(line(c+LEFT*.7,c+LEFT*.15,Y,5),line(c+RIGHT*.15,c+RIGHT*.7,Y,5),Dot(c,color=Y)); self.add(fixed)
        for x,s,col in [(-5.4,'100 kt',GREEN),(-.4,'3000 ft',Y)]:
            p=point(x,0); b=RoundedRectangle(width=1.5,height=3,corner_radius=.1,color=col); b.move_to(p); self.a(Create(b),FadeIn(fit(txt(s,26,col),1.35).move_to(p)))
        self.cue(.36); self.a(Rotate(horizon,-20*DEGREES,about_point=c),t=2.5); self.bring_to_front(fixed)
        self.steps([txt('PFD: zentrale Flugführung',30,X),txt('Fluglage · Fahrt · Höhe',27),txt('ND: räumliche Navigation',29,GREEN),txt('ECAM: Systemüberwachung',29,Y),txt('Didaktische Skizze, kein echtes PFD',21,MUTED)],pos=RIGHT*3.4,width=5.5,start=.40,end=.86)
    def v_instrument_quiz(self):
        self.steps([txt('Höhe 3000 ft · Variometer 0',42),txt('Fahrt 100 kt · Querneigung',42),txt('Widerspruch?',42,Y),txt('Nein: Kurve bei konstanter Höhe möglich.',35,GREEN),txt('Lage ≠ Höhenänderung',36),txt('Mehrere Anzeigen können dieselbe Sensorquelle nutzen.',27,MUTED)],pos=ORIGIN,width=12,gap=.42,start=.08,end=.87)
    def v_field_projection(self):
        c=point(-3.3,.15); self.a(Create(line(c+LEFT*2.3,c+RIGHT*2.3,MUTED)),GrowArrow(arrow(c,c+point(1.7,-1.7),GREEN)))
        self.cue(.17); self.a(GrowArrow(arrow(c,c+RIGHT*1.7,X)),Create(DashedLine(c+RIGHT*1.7,c+point(1.7,-1.7),color=Z)),Create(Arc(radius=.7,start_angle=-PI/4,angle=PI/4,arc_center=c,color=Y)))
        self.add(txt('I',29,Y).move_to(c+point(.95,-.37)),txt('Seitenansicht',25).move_to(c+UP*1.2))
        self.cue(.46); d=point(3.2,.15); self.a(GrowArrow(arrow(d,d+UP*2,X)),GrowArrow(arrow(d,d+point(1,1.73),GREEN)),Create(Arc(radius=.8,start_angle=PI/3,angle=PI/6,arc_center=d,color=Y))); self.add(txt('Draufsicht',25).move_to(d+DOWN*.9),txt('rwN',25,X).move_to(d+UP*2.35),txt('mwN',25,GREEN).move_to(d+point(1.35,1.75)),txt('Mw',27,Y).move_to(d+point(.55,1.05)))
        self.cue(.8); self.a(FadeIn(txt('Inklination: zur Horizontalen    ·    Missweisung: in der Horizontalen',29).shift(DOWN*2.45)))
    def v_magnetic_sum(self):
        c=LEFT*3.4+DOWN*1.3; a=c+UP*3.0; b=a+RIGHT*1.25+DOWN*.35
        self.a(GrowArrow(arrow(c,a,X)),FadeIn(txt('Erdfeld',25,X).move_to(c+point(-.9,1.5))))
        self.cue(.22); self.a(GrowArrow(arrow(a,b,Z)),FadeIn(txt('Störfeld',25,Z).next_to((a+b)/2,UP)))
        self.cue(.4); self.a(GrowArrow(arrow(c,b,GREEN)),Create(Arc(radius=.8,start_angle=np.arctan2(2.65,1.25),angle=PI/2-np.arctan2(2.65,1.25),arc_center=c,color=Y)))
        self.steps([eq(r'\boldsymbol B_{\rm res}=\boldsymbol B_{\rm Erde}+\boldsymbol B_{\rm St\ddot or}',34),txt('Kompass folgt der Resultierenden',28,GREEN),txt('Deviation kann kursabhängig sein',28,Y),txt('Korrektur: Deviationstabelle',26,MUTED)],start=.44,end=.87)
    def v_wrap_course(self):
        c=LEFT*3.4; self.add(Circle(radius=2,color=GRID).move_to(c))
        for angle,label,col,radius in [(0,'rwN',X,2),(12,'mwN',GREEN,1.8),(9,'KN',Z,1.55),(4,'Kurs',Y,1.95)]:
            tip=c+radius*point(np.sin(angle*DEGREES),np.cos(angle*DEGREES)); self.a(GrowArrow(arrow(c,tip,col)),t=.7)
        self.steps([eq(r'\mathrm{rwK}=4^\circ,\quad M_w=+12^\circ',38),eq(r'Dev=-3^\circ',40),txt('Pause: Kurse berechnen',28,Y),eq(r'\mathrm{mwK}=4-12=-8^\circ\equiv352^\circ',34,GREEN),eq(r'\mathrm{KK}=-8-(-3)=-5^\circ\equiv355^\circ',33,Y),txt('Normalisieren auf [0°, 360°)',24,MUTED)],start=.10,end=.87)
    def v_nm_derivation(self):
        c=LEFT*3.4; self.a(Create(Circle(radius=2,color=X).move_to(c)),GrowArrow(arrow(c,c+RIGHT*2,GREEN)))
        self.cue(.2); self.a(Create(Arc(radius=2,start_angle=0,angle=.32,arc_center=c,color=Y,stroke_width=8)),Create(line(c,c+2*point(np.cos(.32),np.sin(.32)),Y)),FadeIn(txt('1′ (stark vergrößert)',24,Y).move_to(c+UP*2.5)))
        self.steps([eq(r'U=2\pi r\approx40075.017\ \mathrm{km}',37),eq(r'360\cdot60=21600',39),eq(r'\frac{40075.017}{21600}\ \mathrm{km}\approx1855.3\ \mathrm m',34,Y),eq(r'1\ \mathrm{NM}=1852\ \mathrm m',40,GREEN),txt('Definition ≠ Kugelnäherung',26,MUTED)],start=.24,end=.85)
    def v_departure_geometry(self):
        c=LEFT*3.4; phi=60*DEGREES; r=2.25; p=c+r*point(np.cos(phi),np.sin(phi)); d=c+RIGHT*r*np.cos(phi)
        self.a(Create(Circle(radius=r,color=GRID).move_to(c)),Create(line(c+LEFT*r,c+RIGHT*r,X)),GrowArrow(arrow(c,p,GREEN)))
        self.cue(.2); self.a(Create(DashedLine(d,p,color=MUTED)),GrowArrow(arrow(c,d,Y)),Create(Arc(radius=.65,start_angle=0,angle=phi,arc_center=c,color=Y))); self.add(eq(r'\varphi',32,Y).move_to(c+point(.83,.45)),eq(r'r',34,GREEN).move_to((c+p)/2+LEFT*.3))
        self.steps([eq(r'r_\varphi=r\cos\varphi',45,Y),eq(r'p=r_\varphi|\Delta\lambda_{\rm rad}|',41),eq(r'p\approx60|\Delta\lambda_{\rm deg}|\cos\varphi',35),eq(r'\cos60^\circ=\frac12',43,GREEN),txt('Breitenkreisbogen, nicht Großkreis',24,MUTED)],start=.24,end=.86)
    def v_geo_quiz(self):
        self.steps([eq(r'\varphi=50^\circ,\quad |\Delta\lambda|=8^\circ',45),txt('Pause: Abweitung und Konvergenz?',35,Y),eq(r'p\approx60\cdot8\cos50^\circ',43),eq(r'p\approx308.5\ \mathrm{NM}',46,GREEN),eq(r'c\approx8^\circ\sin50^\circ\approx6.13^\circ',42,X),txt('Länge ≠ Winkel',30,MUTED)],pos=ORIGIN,width=12,gap=.38,start=.09,end=.87)
    def v_dot_derivation(self):
        c=LEFT*3.65+DOWN*.4; a=c+point(2.1,.4); b=c+point(.5,2.1)
        self.a(Create(Circle(radius=2.15,color=GRID).move_to(c)),GrowArrow(arrow(c,a,X)),GrowArrow(arrow(c,b,GREEN)),Create(Arc(radius=.85,start_angle=np.arctan2(.4,2.1),angle=np.arctan2(2.1,.5)-np.arctan2(.4,2.1),arc_center=c,color=Y))); self.add(eq(r'\sigma',35,Y).move_to(c+point(.8,.8)))
        self.steps([eq(r'\hat{\boldsymbol r}_1\cdot\hat{\boldsymbol r}_2=\cos\sigma',41),eq(r'\hat{\boldsymbol r}=(\cos\varphi\cos\lambda,\cos\varphi\sin\lambda,\sin\varphi)',31),eq(r'\cos\lambda_1\cos\lambda_2+\sin\lambda_1\sin\lambda_2=\cos\Delta\lambda',30),eq(r'\cos\sigma=\sin\varphi_1\sin\varphi_2+\cos\varphi_1\cos\varphi_2\cos\Delta\lambda',31,GREEN),eq(r's=r\arccos(\hat{\boldsymbol r}_1\cdot\hat{\boldsymbol r}_2)',37,Y)],start=.13,end=.85)
    def v_datum_demo(self):
        c=LEFT*3.4; a=Ellipse(width=4.2,height=3.5,color=X).move_to(c); b=Ellipse(width=4.2,height=3.5,color=Y).move_to(c+point(.45,.30)); self.a(Create(a),FadeIn(Dot(c,color=X)))
        self.cue(.20); self.a(Create(b),FadeIn(Dot(c+point(.45,.30),color=Y)))
        self.cue(.35); p=c+point(1.48,1.23); q=p+point(.45,.30); self.a(GrowArrow(arrow(c,p,X)),GrowArrow(arrow(c+point(.45,.30),q,Y)),FadeIn(Dot(p,color=X)),FadeIn(Dot(q,color=Y)))
        self.steps([txt('Ellipsoid: geometrische Form',30),txt('Datum: Zuordnung zur realen Erde',29),txt('Gleiche Zahlen können andere Orte meinen.',27,Y),txt('WGS 84 · ED 50 · Massawa',28),txt('Versatz nur symbolisch',25,MUTED)],start=.40,end=.87)
    def v_teaser(self):
        c=point(0,-.2); bar=arrow(c+LEFT*3.2,c+RIGHT*3.2,X); bar.set_stroke(width=14); bar.tip.scale(2.2)
        self.cue(.12); self.a(GrowArrow(bar),t=1.6)
        self.cue(.45); self.a(FadeIn(txt('Nächste Folge',44,Y).next_to(bar,UP,buff=.5),shift=UP*.15))
        self.cue(.70); self.a(Indicate(bar,color=Y,scale_factor=1.04),t=1.2)
    def at(self,t): self.hold(max(0,t-self.elapsed))
    def tunnel(self,m,s0,s1,o0,o1,rate=smooth):
        """Scale m about the origin from s0 to s1 while fading its opacity o0 -> o1, keeping each part's own fill/stroke opacity."""
        base=m.copy(); fam=m.get_family(); orig=[(x.get_stroke_opacity(),x.get_fill_opacity()) for x in fam]
        def f(mob,a):
            mob.become(base); mob.scale(s0+(s1-s0)*a,about_point=ORIGIN); o=o0+(o1-o0)*a
            for x,(so,fo) in zip(mob.get_family(),orig): x.set_stroke(opacity=so*o); x.set_fill(opacity=fo*o)
        return UpdateFromAlphaFunc(m,f,rate_func=rate)
    def v_intro_title(self):
        # Timeline matches tools/make_intro_music.py: T0=2.9 s zoom into the first system, one system every 1.5 s,
        # T_OUT=11.9 s zoom back out to the plane, title 13.8 s, name 16.1 s.
        T0,STEP=2.9,1.5; T_OUT=T0+6*STEP
        rng=np.random.default_rng(3); streaks=VGroup(*[Line(point(x,y),point(x,y-rng.uniform(.8,2.2)),color=MUTED,stroke_width=rng.uniform(1,3),stroke_opacity=.5) for x,y in zip(rng.uniform(-7,7,28),rng.uniform(-5,5,28))])
        def flow(m,dt):
            for l in m:
                l.shift(DOWN*dt*10)
                if l.get_top()[1]<-4.6: l.shift(UP*10.4)
        streaks.add_updater(flow); self.add(streaks)
        pl=plane().scale(1.15).shift(DOWN*4.6); self.add(pl); self.a(pl.animate.move_to(ORIGIN),t=2.7)
        def panel(title,color,equation,*icon):
            return VGroup(*icon,txt(title,34,color).move_to(UP*3.05),fit(eq(equation,40),7).move_to(DOWN*3.05))
        def ticks(r,n,l=.14,color=MUTED): return [Line(r*np.array([np.cos(a),np.sin(a),0]),(r-l)*np.array([np.cos(a),np.sin(a),0]),color=color,stroke_width=3) for a in np.linspace(0,TAU,n,endpoint=False)]
        # 1 pitot tube
        flowarrows=VGroup(*[arrow(point(-3.9,y),point(-2.5,y),MUTED) for y in (-.9,0,.9)])
        sys1=panel('Fahrtmesser · Staudruck',X,r'q=\tfrac12\rho v^2',Line(point(-2.0,0),point(1.6,0),color=X,stroke_width=14),Circle(radius=.28,color=X,stroke_width=4).move_to(point(1.9,0)),Line(point(0,0),point(0,-1.6),color=X,stroke_width=8),flowarrows)
        # 2 altimeter
        needle=Line(ORIGIN,point(0,1.05),color=Y,stroke_width=8)
        sys2=panel('Höhenmesser · Barometrie',Y,r'p=p_0\left(1-\tfrac{Lh}{T_0}\right)^{5{,}26}',Circle(radius=1.6,color=Y,stroke_width=4),*ticks(1.6,10),needle,Dot(color=Y))
        # 3 gyro
        rotor=VGroup(Circle(radius=1.05,color=GREEN,stroke_width=5),*[Line(point(-1.05,0),point(1.05,0),color=GREEN,stroke_width=4).rotate(a) for a in (0,PI/3,2*PI/3)])
        sys3=panel('Kreisel · Drehimpuls',GREEN,r'\vec M=\dot{\vec L}=\vec\omega\times\vec L',Circle(radius=1.7,color=MUTED,stroke_width=3),Ellipse(width=3.0,height=1.6,color=MUTED,stroke_width=3),rotor,Dot(color=GREEN))
        # 4 compass
        cneedle=Polygon(point(0,1.15),point(.2,0),point(0,-1.15),point(-.2,0),color=Z,stroke_width=5)
        sys4=panel('Kompass · Missweisung',Z,r'\psi_{mg}=\psi_{rw}-\Delta',Circle(radius=1.55,color=MUTED,stroke_width=3),*ticks(1.55,24),*[txt(l,26,FG).move_to(point(*(2.0*np.array(v)))) for l,v in zip('NOSW',[(0,1),(1,0),(0,-1),(-1,0)])],cneedle,Dot(color=Z))
        # 5 GNSS
        P=point(0,-.6); sats=[point(-2.4,1.2),point(2.4,1.0),point(.2,1.9)]
        def arc(sc): a0=np.arctan2(*(P-sc)[1::-1]); return Arc(radius=np.linalg.norm(P-sc),start_angle=a0-.4,angle=.8,arc_center=sc,color=GREEN,stroke_width=4)
        arcs=VGroup(*[arc(sc) for sc in sats])
        sys5=panel('GNSS · Laufzeitmessung',GREEN,r'd_i=c\,\Delta t_i',Circle(radius=1.0,color=X,stroke_width=4).move_to(point(0,-1.6)),*[Square(.28,color=FG,stroke_width=4).move_to(sc) for sc in sats],Dot(P,color=Y),arcs)
        # 6 radar
        sweep=Line(ORIGIN,point(2.1,0),color=GREEN,stroke_width=7)
        sys6=panel('Radar · Laufzeit',X,r'R=\tfrac{c\,t}{2}',*[Circle(radius=r,color=GRID,stroke_width=3) for r in (.55,1.1,1.65,2.2)],Line(point(-2.2,0),point(2.2,0),color=GRID,stroke_width=2),Line(point(0,-2.2),point(0,2.2),color=GRID,stroke_width=2),Dot(point(1.0,.9),color=Y),sweep)
        lives=[lambda:[a.animate.shift(RIGHT*.8) for a in flowarrows],lambda:[Rotate(needle,angle=-2.6,about_point=ORIGIN,run_time=.7)],lambda:[Rotate(rotor,angle=PI,about_point=ORIGIN,run_time=.7)],lambda:[Rotate(cneedle,angle=-.9,about_point=ORIGIN,run_time=.7)],lambda:[Create(arcs,run_time=.7)],lambda:[Rotate(sweep,angle=-TAU*.8,about_point=ORIGIN,run_time=.7)]]
        systems=[sys1,sys2,sys3,sys4,sys5,sys6]; prev=None; K=.15
        for k,(sysk,live) in enumerate(zip(systems,lives)):
            self.at(T0+k*STEP)
            self.add(sysk)
            anims=[self.tunnel(sysk,K,1,0,1,rush_from)]
            if prev is None: anims+=[FadeOut(streaks,run_time=1.0),FadeOut(pl,scale=10)]
            else: anims.append(self.tunnel(prev,1,6,1,0))
            self.play(*anims,run_time=.7); self.elapsed+=.7
            if prev is not None: self.remove(prev)
            prev=sysk; self.play(*live(),run_time=.7); self.elapsed+=.7
        pl2=plane().scale(1.15)
        self.at(T_OUT); self.play(self.tunnel(prev,1,6,1,0),FadeIn(pl2,scale=7),Flash(ORIGIN,color=X,line_length=.6,flash_radius=2.6),run_time=1.4); self.elapsed+=1.4; self.remove(prev)
        title=txt('Technische Systeme im Flugzeug',52).shift(DOWN*.95); sub=txt('Messen · Modellieren · Navigieren',28,MUTED).next_to(title,DOWN,buff=.28)
        name=txt('SpyMiner',40,Y).next_to(sub,DOWN,buff=.5); rule=Line(LEFT*.9,RIGHT*.9,color=Y,stroke_width=3).next_to(name,UP,buff=.18)
        self.at(T_OUT+1.9); self.a(pl2.animate.scale(.62).shift(UP*1.55),Write(title),t=1.4)
        self.at(T_OUT+3.3); self.a(FadeIn(sub,shift=UP*.15),t=.9)
        self.at(T_OUT+4.2); self.a(Create(rule),FadeIn(name,shift=UP*.2),t=1.0)
        self.a(pl2.animate.shift(UP*.15),t=1.5)
