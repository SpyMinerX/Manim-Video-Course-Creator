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
        self.duration=float(os.environ.get('TSF_DURATION','35')); self.elapsed=0.
        self.visual=os.environ.get('TSF_VISUAL','hook')
        self.heading=fit(txt(os.environ.get('TSF_TITLE','Technische Systeme im Flugzeug'),42),12.8).to_edge(UP,buff=.35)
        self.footer=txt('TSF  /  '+os.environ.get('TSF_ID','00_01')+'   ·   Technische Systeme im Flugzeug',19,MUTED).to_edge(DOWN,buff=.22)
        self.add(self.footer); self.a(FadeIn(self.heading),t=.65)
        getattr(self,'v_'+self.visual)()
        self.hold(max(.2,self.duration-self.elapsed))
    def a(self,*anims,t=1.15):
        self.play(*anims,run_time=t); self.elapsed+=t
    def hold(self,t):
        if t>0: self.wait(t); self.elapsed+=t
    def cue(self,f): self.hold(max(0,self.duration*f-self.elapsed))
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
            self.cue(.10+.105*i); p=point(x,y); box=RoundedRectangle(width=2.75,height=.82,corner_radius=.15,color=[X,Y,GREEN][i%3]).move_to(p); label=fit(txt(s,27),2.5).move_to(p)
            if i: self.a(GrowArrow(arrow(point(*coords[i-1])+.52*normalize(p-point(*coords[i-1])),p-.52*normalize(p-point(*coords[i-1])),GRID)),t=.45)
            self.a(Create(box),FadeIn(label),t=.75)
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
