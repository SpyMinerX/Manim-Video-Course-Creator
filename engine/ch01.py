"""Chapter 1: Grundlagen, Avionik und Navigation. Visual methods for videos/01_grundlagen/ (episodes 01-06)."""
from common import *

# ---------- chapter-1 helpers ----------
def box(w,h,c,pos,r=.15): return RoundedRectangle(width=w,height=h,corner_radius=r,color=c).move_to(pos)
def edge(b,d):
    """Point on the bounding box of b in direction d (unit) from its centre."""
    w,h=b.width/2,b.height/2; t=min(w/abs(d[0]) if abs(d[0])>1e-9 else 1e9,h/abs(d[1]) if abs(d[1])>1e-9 else 1e9); return b.get_center()+d*t
def link(b1,b2,color=MUTED,gap=.04):
    d=normalize(b2.get_center()-b1.get_center()); return arrow(edge(b1,d)+d*gap,edge(b2,-d)-d*gap,color)
def label_line(lab,target,color=MUTED):
    """Thin connector from the nearest side of a label to a target point."""
    d=normalize(target-lab.get_center()); return line(edge(lab,d)+d*.08,target,color,2)
def arc_between(c,a1,a2,r,color,sw=3):
    """Shortest arc around c from direction angle a1 to a2 (radians)."""
    d=(a2-a1+PI)%TAU-PI; return Arc(radius=r,start_angle=a1,angle=d,arc_center=c,color=color,stroke_width=sw)
def sphere_view(c,R,lat,lon):
    """Orthographic view of a unit sphere from (lat,lon); returns projection and visibility test."""
    v=latlon(lat,lon); e=np.array([-np.sin(np.radians(lon)),np.cos(np.radians(lon)),0]); n=np.cross(v,e)
    return (lambda p:c+R*point(np.dot(p,e),np.dot(p,n))),(lambda p:np.dot(p,v)>=0)
def sphere_curve(pts,proj,vis,color,sw=4):
    """Polyline on the sphere: front side solid, back side faint."""
    g=VGroup()
    for p,q in zip(pts[:-1],pts[1:]):
        front=vis((p+q)/2); g.add(Line(proj(p),proj(q),color=color,stroke_width=sw if front else 2,stroke_opacity=1 if front else .3))
    return g
def lat_circle(lat,n=160): return [latlon(lat,b) for b in np.linspace(0,360,n)]
def mer_circle(lon,n=160):
    a=np.radians(lon); return [np.array([np.cos(t)*np.cos(a),np.cos(t)*np.sin(a),np.sin(t)]) for t in np.linspace(0,TAU,n)]
def horizon_window(c,s,ang):
    """Sky and ground polygons of an attitude display: square window (side s) cut by a horizon line rotated by ang."""
    h=s/2; sq=[c+point(-h,-h),c+point(h,-h),c+point(h,h),c+point(-h,h)]; nrm=point(-np.sin(ang),np.cos(ang))
    def clip(sign):
        out=[]
        for i in range(4):
            p,q=sq[i],sq[(i+1)%4]; dp,dq=sign*np.dot(p-c,nrm),sign*np.dot(q-c,nrm)
            if dp>=0: out.append(p)
            if dp*dq<0: out.append(p+(q-p)*dp/(dp-dq))
        return out
    sky=Polygon(*clip(1),stroke_width=0,fill_color=X,fill_opacity=.45); ground=Polygon(*clip(-1),stroke_width=0,fill_color=Y,fill_opacity=.30)
    d=point(np.cos(ang),np.sin(ang)); t=h/max(abs(d[0]),abs(d[1]))
    return VGroup(sky,ground,line(c-d*t,c+d*t,FG,4))

class Ch01:
    # ===================== Episode 01 =====================
    def v_parts(self):
        p=plane().shift(LEFT*3.3); self.a(Create(p),t=2)
        labels=[('Rumpf / fuselage',p[2],FG),('Flügel / wings',p[0],X),('Gondeln / nacelles',p[3],GREEN),('Leitwerk / empennage',p[1],Y)]
        g=stack([txt(s,31,c) for s,_,c in labels]+[txt('Fahrwerk / landing gear',31,Z)],RIGHT*3.2)
        for i,(s,m,c) in enumerate(labels): self.cue(.12+i*.15); self.a(Indicate(m,color=c),FadeIn(g[i]))
        self.cue(.72); wheels=VGroup(*[Dot(point(x,y)+LEFT*3.3,radius=.11,color=Z) for x,y in [(0,1.12),(-.55,-.58),(.55,-.58)]]); self.a(FadeIn(wheels),FadeIn(g[4]))
    def v_controls(self):
        o=LEFT*3.6; p=plane().shift(o); self.a(Create(p),t=1.7)
        ail=VGroup(*[line(point(s*1.38,-.50)+o,point(s*2.06,-.61)+o,X,12) for s in [-1,1]])
        elev=VGroup(*[line(point(s*.85,-1.83)+o,point(s*.25,-1.70)+o,Y,9) for s in [-1,1]])
        spo=VGroup(*[line(point(s*1.15,-.02)+o,point(s*1.5,-.14)+o,Z,7) for s in [-1,1]])
        flap=VGroup(*[line(point(s*.36,-.35)+o,point(s*1.12,-.46)+o,GREEN,10) for s in [-1,1]])
        # Rudder in a separate side-view inset of the fin (it is not visible in the top view).
        f=point(-.55,-2.45); fin=Polygon(f+point(-.5,0),f+point(.05,.95),f+point(.42,.95),f+point(.5,0),color=FG,fill_color=GRID,fill_opacity=1,stroke_width=3)
        rud=line(f+point(.47,.04),f+point(.40,.9),Z,8); base=line(f+point(-.85,0),f+point(.75,0),FG,3); cap=txt('Seitenflosse (Seitenansicht)',18,MUTED).next_to(base,DOWN,buff=.1)
        col=3.3
        self.cue(.10); self.a(Create(ail),FadeIn(txt('Querruder → Rollen',33,X).move_to(point(col,1.9))))
        self.cue(.25); self.a(Create(elev),FadeIn(txt('Höhenruder → Nicken',33,Y).move_to(point(col,1.05))))
        self.cue(.38); self.a(Create(base),Create(fin),Create(rud),FadeIn(cap),FadeIn(txt('Seitenruder → Gieren',33,Z).move_to(point(col,.2))))
        self.cue(.52); self.a(FadeIn(txt('gleicht Schiebebewegungen aus',24,MUTED).move_to(point(col,-.35))))
        self.cue(.64); self.a(Create(flap),Create(spo),FadeIn(txt('Klappen · Spoiler · Tabs',31,GREEN).move_to(point(col,-1.25))))
        self.cue(.80); self.a(FadeIn(txt('Primär: Drehmomente',26,MUTED).move_to(point(col,-2.1))))
    def v_flight(self):
        # Schematic altitude profile with numbered phases (after the lecture figure); not to scale.
        xs=[-6.2,-5.4,-4.6,-2.9,1.2,2.5,3.5,4.4,5.1,6.2]; ys=[-.55,-.55,.05,1.25,1.25,.55,.05,-.4,-.55,-.55]
        de=['Rollen','Start und Anfangssteigflug','Steigflug','Reiseflug','Sinkflug','Landeanflug','Endanflug','Landung','Rollen','Durchstarten']
        en=['taxi','takeoff and initial climb','climb','cruise','descent','initial approach','final approach','landing','taxi','go-around']
        self.a(Create(line(point(-6.3,-.55),point(6.3,-.55),GRID,2)),FadeIn(txt('Zeit →',22,MUTED).move_to(point(5.75,-.85))),t=.8)
        def legend(i):
            x=-5.2+2.6*(i%5); y=-1.45 if i<5 else -2.55; col=Y if i==9 else FG
            names=['1  Start und','Anfangssteigflug'] if i==1 else [f'{i}  {de[i]}']
            return VGroup(*[fit(txt(n,21,col),2.5) for n in names],fit(txt(en[i],18,MUTED),2.5)).arrange(DOWN,buff=.06).move_to(point(x,y))
        for i in range(9):
            self.cue(.06+.075*i); a,b=point(xs[i],ys[i]),point(xs[i+1],ys[i+1])
            sep=DashedLine(point(xs[i+1],-.55),point(xs[i+1],1.85),color=GRID,stroke_width=2) if i<8 else VGroup()
            num=txt(str(i),30).move_to(point((xs[i]+xs[i+1])/2,2.2))
            self.a(Create(line(a,b,X,5)),Create(sep),FadeIn(num),FadeIn(legend(i)),t=.8)
        self.cue(.78); a=point(4.4,-.4); b=point(5.55,1.0)
        self.a(GrowArrow(arrow(a,b,Y)),FadeIn(txt('9',30,Y).next_to(b,UP,buff=.12)),FadeIn(legend(9)))
        self.cue(.88); self.a(FadeIn(txt('schematisch, nicht maßstäblich',20,MUTED).move_to(point(-1.0,.55))))
    def v_forces(self):
        c=LEFT*3.3+DOWN*.3; self.a(Create(line(c+LEFT*2.5,c+RIGHT*2.5,X,7)),FadeIn(Dot(c,color=FG)))
        l,r=c+LEFT*1.9,c+RIGHT*1.9
        a,b=arrow(l,l+UP*1.8,GREEN),arrow(r,r+UP*1.8,GREEN)
        self.cue(.12); self.a(GrowArrow(a),GrowArrow(b)); self.add(txt('Schwerpunkt',24).next_to(c,DOWN,buff=.25),txt('Blick von hinten',20,MUTED).move_to(c+DOWN*1.5))
        self.cue(.28); self.a(Transform(a,arrow(l,l+UP*2.5,GREEN)),Transform(b,arrow(r,r+UP*1.2,GREEN)))
        mom=Arc(radius=.75,start_angle=150*DEGREES,angle=-120*DEGREES,arc_center=c,color=Y,stroke_width=4).add_tip(tip_length=.2)
        self.cue(.40); self.a(Create(mom),FadeIn(txt('Rollmoment',28,Y).move_to(c+UP*1.25)))
        self.steps([txt('Gleiche Kräfte: Momente heben sich auf',27),txt('Kraftdifferenz → Rollmoment',31,Y),eq(r'\boldsymbol M=\boldsymbol r\times\boldsymbol F',43),eq(r'|M|=rF\sin\alpha',40)],start=.44,end=.85)
    def v_secondary_controls(self):
        labels=[('Landeklappe','Auftrieb ↑ · Widerstand ↑',GREEN),('Spoiler','Auftrieb ↓ · Widerstand ↑',Z),('Trimmklappe','Steuerkraft ausgleichen',Y)]
        for i,(name,desc,col) in enumerate(labels):
            self.cue([.10,.40,.76][i]); c=point(-4.4+i*4.4,.6)
            wing=Polygon(c+LEFT*1.7,c+point(-.8,.35),c+point(.85,.12),c+point(1.7,0),c+point(-.6,-.18),color=X,fill_opacity=.25)
            self.a(Create(wing),FadeIn(txt(name,29,col).move_to(c+UP*1.6)))
            if i==0: seg=line(c+point(.75,.06),c+point(1.62,-.52),col,7)
            elif i==1: seg=line(c+point(-.15,.22),c+point(.65,.97),col,7)
            else: seg=line(c+point(1.25,0),c+point(1.67,.30),col,7)
            self.a(Create(seg),FadeIn(fit(txt(desc,23),4.05).move_to(c+DOWN*1.1)))
            if i==1:
                self.cue(.55); self.a(FadeIn(txt('Ground Spoiler: nach dem Aufsetzen Auftrieb vernichten',24,Z).move_to(DOWN*1.45)))
                self.cue(.64); self.a(FadeIn(txt('Speed Brakes: auch als Luftbremsen im Flug',24,Z).move_to(DOWN*2.0)))
        self.cue(.88); self.a(FadeIn(txt('Qualitative Wirkung · schematische Profile',22,MUTED).move_to(DOWN*2.75)))
    def v_roll_example(self):
        c=LEFT*3.5; l,r=c+LEFT*2.2,c+RIGHT*2.2
        self.a(Create(line(l,r,X,6)),FadeIn(Dot(c)),GrowArrow(arrow(l,l+UP*2.2,GREEN)),GrowArrow(arrow(r,r+UP*1.8,GREEN)))
        self.add(txt('12 kN',28,GREEN).next_to(l+UP*2.2,UP),txt('10 kN',28,GREEN).next_to(r+UP*1.8,UP),txt('6 m',26).move_to((l+c)/2+DOWN*.4),txt('6 m',26).move_to((r+c)/2+DOWN*.4),txt('y → rechts',25,Y).move_to(c+DOWN*1.3))
        self.steps([txt('Wie groß ist das Rollmoment?',28,Y),eq(r'L=yF_z',45),eq(r'L_l=(-6)(-12)=72\ \mathrm{kNm}',34),eq(r'L_r=6(-10)=-60\ \mathrm{kNm}',34),eq(r'L=+12\ \mathrm{kNm}',45,GREEN),txt('Moment ≠ Winkel',25,MUTED)],start=.17,end=.87)
    def v_e01_terms(self):
        # Vocabulary from the lecture table, grouped; the tail inset shows the four empennage surfaces.
        groups=[('Antrieb',GREEN,[('Triebwerk','engine, powerplant'),('Triebwerksgondel','engine nacelle'),('Propeller','propeller')],-6.5,2.45),
                ('Flügel / wing',X,[('Querruder','aileron'),('Landeklappe','flap'),('Trimmklappe','tab'),('Querruder-Trimmklappe','aileron tab')],-6.5,.15),
                ('Leitwerk / empennage',Y,[('Seitenflosse','fin'),('Seitenruder','rudder'),('Höhenflosse','horizontal stabilizer'),('Höhenruder','elevator')],.55,2.45)]
        starts=[.08,.33,.70]
        f=point(3.6,-1.95); stab=Polygon(f+point(-2.2,-.05),f+point(-.3,-.05),f+point(-.3,.09),f+point(-2.2,.06),color=Y,fill_opacity=.3,stroke_width=3)
        elevl=line(f+point(-.3,.02),f+point(.35,.02),Y,8); fin=Polygon(f+point(-1.7,.15),f+point(-.6,1.35),f+point(-.05,1.35),f+point(.05,.15),color=Y,fill_opacity=.3,stroke_width=3)
        rud=line(f+point(.05,.18),f+point(-.02,1.3),Z,8); body=line(f+point(-2.6,.15),f+point(.4,.15),FG,3)
        tail=VGroup(body,fin,rud,stab,elevl)
        for k,(head,col,rows,x0,y0) in enumerate([groups[0],groups[2],groups[1]]):
            self.cue(starts[k])
            hd=txt(head,28,col).move_to(point(x0,y0),aligned_edge=LEFT); self.a(FadeIn(hd),t=.6)
            for j,(d,e) in enumerate(rows):
                y=y0-.55*(j+1); self.a(FadeIn(txt(d,25).move_to(point(x0+.15,y),aligned_edge=LEFT)),FadeIn(txt(e,25,col).move_to(point(x0+(3.9 if x0<0 else 3.0),y),aligned_edge=LEFT)),t=.5)
            if k==1:
                self.a(Create(tail),t=1.2)
                self.add(txt('fin',20,Y).move_to(f+point(-1.45,1.0)),txt('rudder',20,Z).move_to(f+point(.75,.95)),txt('stabilizer',20,Y).move_to(f+point(-1.25,-.35)),txt('elevator',20,Y).move_to(f+point(.85,-.3)))
        self.cue(.88); self.a(FadeIn(txt('Leitwerk in Seitenansicht · schematisch',20,MUTED).move_to(point(3.6,-3.05))))
    def v_e01_systems(self):
        p=plane().scale(.95); self.a(Create(p),t=1.6)
        items=[('Cockpit',point(0,1.7),point(-4.3,2.1),FG),('Tragwerk',point(-1.5,-.15),point(-4.6,.55),X),('Fahrwerk',point(-.52,-.55),point(-4.6,-.95),Z),
               ('Rumpfstruktur',point(.15,.6),point(4.4,1.75),FG),('Triebwerksanlage',point(.87,-.1),point(4.5,.55),GREEN),('Versorgungssysteme',point(.15,-.85),point(4.5,-.65),MUTED),('Leitwerksanlenkungen',point(.55,-1.6),point(4.3,-1.85),Y)]
        for i,(s,tgt,pos,c) in enumerate(items):
            self.cue(.12+.09*i); lab=txt(s,27,c).move_to(pos); d=Dot(tgt,radius=.07,color=c)
            self.a(FadeIn(lab),FadeIn(d),Create(label_line(lab,tgt,c)),t=.8)
        self.cue(.85); self.a(FadeIn(txt('Zuordnung schematisch · hinter der Außenhaut',22,MUTED).move_to(DOWN*2.85)))
    def v_e01_quiz(self):
        q1=txt('1  Bauteile auf Englisch?',30,Y).move_to(point(-3.4,2.2)); q2=txt('2  Welche Steuerfläche → welche Drehung?',30,Y).move_to(point(3.35,2.2))
        fit(q2,6.4); self.cue(.04); self.a(FadeIn(q1)); self.a(FadeIn(q2))
        left=[('Rumpf','fuselage'),('Tragflächen','wings'),('Leitwerk','empennage'),('Fahrwerk','landing gear'),('Triebwerksgondel','engine nacelle')]
        right=[('Querruder','Rollen',X),('Höhenruder','Nicken',Y),('Seitenruder','Gieren',Z)]
        qs=[txt(d,27).move_to(point(-6.3,1.3-.72*i),aligned_edge=LEFT) for i,(d,_) in enumerate(left)]
        rs=[txt(d,27).move_to(point(.7,1.3-.72*i),aligned_edge=LEFT) for i,(d,_,_) in enumerate(right)]
        self.cue(.10); self.a(*[FadeIn(m) for m in qs+rs])
        self.cue(.18); self.a(FadeIn(txt('Pause: erst selbst antworten',26,MUTED).move_to(point(3.6,-1.3))))
        for i,(d,e) in enumerate(left):
            self.cue(.58+.05*i); self.a(FadeIn(txt('→  '+e,27,GREEN).move_to(point(-3.4,1.3-.72*i),aligned_edge=LEFT)),t=.6)
        for i,(d,e,c) in enumerate(right):
            self.cue(.82+.05*i); self.a(FadeIn(txt('→  '+e,27,c).move_to(point(3.4,1.3-.72*i),aligned_edge=LEFT)),t=.6)

    # ===================== Episode 02 =====================
    def v_axes(self):
        c=LEFT*3.3; p=body_plane(center=c); self.a(Create(p),t=1.5); axes=body_axes(c); self.cue(.17); self.a(Create(axes))
        self.steps([txt('x → nach vorne',34,X),txt('y → nach rechts',34,Y),txt('z → nach unten',34,Z),eq(r'\mathbf e_x\times\mathbf e_y=\mathbf e_z',38),txt('Achsen bewegen sich mit.',27,MUTED)],start=.23,end=.79)
    def v_rotations(self):
        c=LEFT*3.3; p=body_plane(center=c); ax=body_axes(c); self.add(ax,p)
        info=[('Rollen · roll','um x · Längsachse','rechte Fläche sinkt',X),('Nicken · pitch','um y · Querachse','Nase steigt',Y),('Gieren · yaw','um z · Hochachse','Nase nach rechts',Z)]
        for i,(n,axis,desc,col) in enumerate(info):
            self.cue(.12+i*.26); lab=VGroup(txt(n,44,col),txt(axis,29),txt(desc,26,MUTED),eq([r'p',r'q',r'r'][i],52,col)).arrange(DOWN,buff=.38).move_to(RIGHT*3.3); self.a(FadeIn(lab)); tracker=ValueTracker(0); p.add_updater(lambda m,axis=i, tr=tracker:m.become(body_plane(rot(axis,tr.get_value()),c))); self.play(tracker.animate.set_value(28*DEGREES),run_time=2); self.elapsed+=2; self.hold(1); self.play(tracker.animate.set_value(0),run_time=1.5); self.elapsed+=1.5; p.clear_updaters(); self.a(FadeOut(lab),t=.5)
    def v_notation(self):
        columns=[-1.6,1.5,4.6]; rows=[1.9,1.0,.1,-.8,-1.7]
        self.add(txt('Achse',26,MUTED).move_to(point(-4.7,rows[0])))
        for i,(name,col) in enumerate(zip(['x','y','z'],[X,Y,Z])): self.add(eq(name,45,col).move_to(point(columns[i],rows[0])))
        self.add(line(point(-6,rows[0]-.45),point(5.4,rows[0]-.45),GRID,2))
        for j,(label,vals) in enumerate(zip(['Geschwindigkeit','Drehrate','Kraft','Moment'],[['u','v','w'],['p','q','r'],['X','Y','Z'],['L','M','N']])):
            self.cue(.14+j*.18); g=VGroup(txt(label,26).move_to(point(-4.7,rows[j+1])),*[eq(v,42,c).move_to(point(x,rows[j+1])) for v,c,x in zip(vals,[X,Y,Z],columns)]); self.a(FadeIn(g))
        self.cue(.88); self.a(FadeIn(txt('Drehrate ≠ Lagewinkel',25,MUTED).move_to(point(0,-2.65))))
    def v_moving_frame(self):
        o=point(-6.0,1.55); self.add(arrow(o,o+UP*1.0,X),arrow(o,o+RIGHT*1.0,Y),txt('N',26,X).next_to(o+UP*1.0,UP,buff=.08),txt('E',26,Y).next_to(o+RIGHT*1.0,RIGHT,buff=.08),txt('erdfest',20,MUTED).next_to(o,DOWN,buff=.15))
        c=point(-3.0,-.5); p=plane().scale(.6).move_to(c); v=arrow(c+UP*1.3,c+UP*2.6,GREEN); self.a(Create(p),GrowArrow(v))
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

    # ===================== Episode 03 =====================
    def v_sixpack(self):
        for i,(name,measure) in enumerate(zip(['Fahrtmesser','Kreiselhorizont','Höhenmesser','Wendezeiger','Kurskreisel','Variometer'],['Fahrt','Fluglage','Höhe','Drehrate','Kurs','Steig-/Sinkrate'])):
            self.cue(.08+i*.13); c=point((i%3-1)*3.6,1.25-(i//3)*2.75); circle=Circle(radius=.72,color=X,stroke_width=3).move_to(c); ticks=VGroup(*[line(c+.55*point(np.cos(a),np.sin(a)),c+.65*point(np.cos(a),np.sin(a)),MUTED,2) for a in np.linspace(0,TAU,12,endpoint=False)])
            if i==1: needle=VGroup(line(c+LEFT*.58,c+RIGHT*.58,Y,5),line(c+UP*.5,c+DOWN*.5,GRID,2))
            else: needle=arrow(c,c+.53*point(np.cos((i+1)*.62),np.sin((i+1)*.62)),GREEN)
            nm=txt(name,24).next_to(circle,DOWN,buff=.12); ms=txt(measure,20,MUTED).next_to(nm,DOWN,buff=.08)
            self.a(Create(circle),Create(ticks),Create(needle),FadeIn(nm),FadeIn(ms))
    def v_glass(self):
        for i,(s,label,c) in enumerate([('PFD','Flugführung',X),('ND','Navigation',GREEN),('ECAM','Systemüberwachung',Y)]):
            self.cue(.1+i*.17); p=point((i-1)*4.15,1.0); b=box(3.45,2.25,c,p); self.a(Create(b),FadeIn(txt(s,42,c).move_to(p+UP*.4)),FadeIn(fit(txt(label,27),3.1).move_to(p+DOWN*.45)))
        self.cue(.58); self.a(FadeIn(txt('ECAM = Electronic Centralized Aircraft Monitoring',26,Y).move_to(DOWN*.8)))
        self.cue(.78); self.a(FadeIn(txt('Sensor  →  Rechner  →  Anzeige',35,MUTED).move_to(DOWN*2.0)))
    def v_instrument_questions(self):
        pairs=[('Höhe','Höhenmesser','Höhenänderung','Variometer'),('Fluglage','Kreiselhorizont','Drehbewegung','Wendezeiger'),('Luftgeschwindigkeit','Fahrtmesser','Richtung','Kurskreisel')]
        for i,(q1,a1,q2,a2) in enumerate(pairs):
            self.cue(.08+i*.29); y=1.65-i*1.75
            for j,(q,ans,c) in enumerate([(q1,a1,X),(q2,a2,Y)]):
                x=-3.3+j*6.6; b=box(5.7,1.4,c,point(x,y)); self.a(Create(b),FadeIn(txt(q,26,MUTED).move_to(point(x,y+.32))),FadeIn(txt(ans,33,c).move_to(point(x,y-.30))),t=.85)
    def v_sensor_chain(self):
        labels=[('Physik','Druck',X),('Sensor','elektr. Signal',GREEN),('Rechner','Modell',Y),('Anzeige','Fahrt',FG)]; boxes=[]
        for i,(n,s,c) in enumerate(labels):
            self.cue(.08+i*.19); p=point(-4.8+i*3.2,.5); b=box(2.35,1.6,c,p); boxes.append(b)
            self.a(Create(b),FadeIn(txt(n,29,c).move_to(p+UP*.33)),FadeIn(fit(txt(s,23),2.1).move_to(p+DOWN*.33)))
            if i: self.a(GrowArrow(link(boxes[i-1],b)),t=.5)
        self.cue(.75); src=point(-1.6,-1.95); self.a(GrowArrow(arrow(src,point(-1.6,boxes[1].get_bottom()[1]-.04),Z)),FadeIn(txt('Fehler im Eingangssignal → Fehler in der Anzeige',29,Z).move_to(DOWN*2.4)))
    def v_pfd_demo(self):
        c=point(-3.0,.45); s=2.5; roll=ValueTracker(0)
        hz=always_redraw(lambda:horizon_window(c,s,roll.get_value())); frame=Square(s,color=FG,stroke_width=3).move_to(c)
        fixed=VGroup(line(c+LEFT*.75,c+LEFT*.2,Y,6),line(c+RIGHT*.2,c+RIGHT*.75,Y,6),Dot(c,color=Y))
        self.add(hz); self.a(FadeIn(hz),Create(frame)); self.add(fixed)
        for x,lab,col in [(-5.25,'100 kt',GREEN),(-.75,'3000 ft',Y)]:
            p=point(x,.45); b=box(1.4,s,col,p,.1); self.a(Create(b),FadeIn(fit(txt(lab,25,col),1.25).move_to(p)),t=.8)
        hb=box(s,.55,X,c+DOWN*(s/2+.5),.1); self.a(Create(hb),FadeIn(txt('Kurs 090',22,X).move_to(hb)),t=.8)
        self.cue(.36); self.play(roll.animate.set_value(20*DEGREES),run_time=2.5); self.elapsed+=2.5
        self.steps([txt('PFD: zentrale Flugführung',30,X),txt('Fluglage · Fahrt · Höhe · Kurs',26),txt('ND: Navigation',29,GREEN),txt('ECAM: Systemüberwachung',29,Y),txt('Didaktische Skizze, kein echtes PFD',21,MUTED)],pos=RIGHT*3.6,width=5.4,start=.42,end=.86)
    def v_instrument_quiz(self):
        self.steps([txt('Höhe 3000 ft · Variometer 0',42),txt('Fahrt 100 kt · Querneigung',42),txt('Widerspruch?',42,Y),txt('Nein: Kurve bei konstanter Höhe möglich.',35,GREEN),txt('Lage ≠ Höhenänderung',36),txt('Mehrere Anzeigen können dieselbe Sensorquelle nutzen.',27,MUTED)],pos=ORIGIN,width=12,gap=.42,start=.08,end=.87)
    def v_e03_glider(self):
        # Glider panel after the schematic figure in the lecture notes (tikz coordinates scaled).
        P=lambda x,y:point(-5.225+.95*x,-2.75+.95*y)
        panel=RoundedRectangle(width=11*.95,height=4.9*.95,corner_radius=.3,color=MUTED,stroke_width=3,fill_color=GRID,fill_opacity=.35).move_to(P(5.5,2.45))
        self.a(Create(panel),t=1.2)
        def inst(x,y,r,lines,col,size=20):
            c=Circle(radius=r*.95,color=col,stroke_width=4).move_to(P(x,y)); t=VGroup(*[txt(s,size,col) for s in lines]).arrange(DOWN,buff=.05).move_to(P(x,y)); fit(t,r*.95*1.8); return VGroup(c,t)
        asi=inst(5.5,3.35,.82,['Fahrtmesser','airspeed'],X); alt=inst(5.5,1.08,.77,['Höhenmesser','altimeter'],X)
        evar=inst(2.30,2.55,.77,['Elektrisches','Variometer'],GREEN,18); mvar=inst(8.75,2.55,.77,['Variometer','mechanisch'],GREEN)
        gm=inst(2.55,.94,.56,['G-Meter'],Y,18)
        radio=VGroup(box(1.5,.75,MUTED,P(8.72,.94),.08),txt('Funkgerät',19,MUTED).move_to(P(8.72,.94)))
        comp=VGroup(Rectangle(width=1.02*.95,height=.57*.95,color=Z,stroke_width=4,fill_color=BG,fill_opacity=1).move_to(P(6.01,4.835)),txt('Kompass',17,Z).move_to(P(6.01,4.835)))
        knob=Rectangle(width=.53*.95,height=.68*.95,color=Y,fill_color=Y,fill_opacity=.8,stroke_width=2).move_to(P(.685,.86))
        knob_lab=txt('Schleppseilauslöser (Cable Release) · kein Messinstrument',20,Y).move_to(P(.3,-.42),aligned_edge=LEFT)
        for t0,grp in [(.32,[asi,alt]),(.45,[mvar,evar]),(.55,[gm]),(.64,[comp]),(.70,[radio])]:
            self.cue(t0); self.a(*[FadeIn(g) for g in grp],t=.9)
        self.cue(.80); self.a(FadeIn(knob),FadeIn(knob_lab),t=.9)
        self.cue(.88); self.a(Indicate(knob,color=Z),t=1)
    def v_e03_b737(self):
        def panel(cx,title,col):
            return VGroup(box(6.0,3.9,col,point(cx,.55),.2),txt(title,30,col).move_to(point(cx,2.15)))
        L,R=panel(-3.4,'Cessna 172',GREEN),panel(3.4,'Boeing 737-200',X)
        self.a(Create(L[0]),FadeIn(L[1]),t=1)
        cess=VGroup(*[Circle(radius=.36,color=FG,stroke_width=3).move_to(point(-5.6+.85*(i%3),1.2-.9*(i//3))) for i in range(6)])
        radios=VGroup(*[box(1.25,.32,MUTED,point(-2.0,1.4-.45*k),.05) for k in range(4)]); rl=txt('Funk / Nav',20,MUTED).next_to(radios,DOWN,buff=.12)
        def yoke(p): return VGroup(line(p+LEFT*.4,p+RIGHT*.4,Y,4),line(p+LEFT*.4,p+point(-.4,.25),Y,4),line(p+RIGHT*.4,p+point(.4,.25),Y,4),line(p,p+DOWN*.3,Y,4))
        yokes=VGroup(yoke(point(-4.75,-.95)),yoke(point(-1.9,-.95))); yl=txt('Steuerhörner',20,Y).move_to(point(-3.33,-1.05))
        self.cue(.08); self.a(Create(cess),t=1.2); self.cue(.16); self.a(Create(radios),FadeIn(rl),t=.9); self.cue(.24); self.a(Create(yokes),FadeIn(yl),t=.9)
        self.cue(.30); self.a(Create(R[0]),FadeIn(R[1]),t=1)
        names=['Fahrt','Horizont','Höhe','Kurs','Vario','RMI']; inst=VGroup()
        for i,n in enumerate(names):
            c=point(1.15+1.05*(i%3),1.25-1.2*(i//3)); col=Y if n=='RMI' else FG
            inst.add(VGroup(Circle(radius=.36,color=col,stroke_width=3).move_to(c),txt(n,18,col).next_to(c+DOWN*.36,DOWN,buff=.06)))
        eng=VGroup(*[Circle(radius=.17,color=GREEN,stroke_width=3).move_to(point(5.25+.55*(i%2),1.35-.5*(i//2))) for i in range(6)]); el=txt('Triebwerke',18,GREEN).move_to(point(5.52,-.3))
        self.cue(.36); self.a(Create(eng),FadeIn(el),t=1)
        self.cue(.48); self.a(LaggedStart(*[FadeIn(m) for m in inst[:3]],lag_ratio=.3),t=1.2); self.cue(.56); self.a(LaggedStart(*[FadeIn(m) for m in inst[3:]],lag_ratio=.3),t=1.2)
        self.cue(.68); self.a(Indicate(inst[5],color=Y),FadeIn(txt('RMI: Richtung + Funkpeilung',22,Y).move_to(point(3.4,-1.0))),t=1)
        self.cue(.80); self.a(FadeIn(txt('Gemeinsam: Fahrt · Fluglage · Höhe · Steig-/Sinkrate · Richtung',27).move_to(DOWN*2.15)))
        self.cue(.90); self.a(FadeIn(txt('Konkrete Beispiele, keine verbindliche Anordnung',21,MUTED).move_to(DOWN*2.8)))
    def v_e03_a340(self):
        # A340 main panel after the schematic figure in the lecture notes (tikz coordinates scaled).
        P=lambda x,y:point(-5.9+.85*x,-2.3+.85*y)
        def rect(x0,y0,x1,y1,col,fo=.12): return Rectangle(width=.85*(x1-x0),height=.85*(y1-y0),color=col,stroke_width=3,fill_color=col,fill_opacity=fo).move_to(P((x0+x1)/2,(y0+y1)/2))
        panel=rect(0,0,13.9,4.8,MUTED,0); self.a(Create(panel),t=1.2)
        def disp(x,lab,col): r=rect(x,2.75,x+1.73,4.2,col); return VGroup(r,txt(lab,26,col).move_to(r))
        pfd=VGroup(disp(.8,'PFD',X),disp(11.4,'PFD',X)); nd=VGroup(disp(3.1,'ND',GREEN),disp(9.15,'ND',GREEN))
        ew=rect(5.8,2.75,8.05,4.2,Y); ews=VGroup(ew,VGroup(txt('ECAM',22,Y),txt('Engine / Warning',17,Y)).arrange(DOWN,buff=.06).move_to(ew))
        sy=rect(5.8,.84,8.05,2.38,Y); sys=VGroup(sy,VGroup(txt('ECAM',22,Y),txt('Systems',17,Y)).arrange(DOWN,buff=.06).move_to(sy))
        sb=rect(5.88,4.48,7.95,4.72,Z,.5); sbl=txt('Standby-Instrumente',19,Z).next_to(sb,UP,buff=.1)
        tab=line(P(1.2,.72),P(4.9,.72),MUTED,4); tabl=txt('Klapptisch (optional)',18,MUTED).next_to(tab,DOWN,buff=.1)
        self.cue(.27); self.a(FadeIn(pfd),t=.9)
        self.cue(.33); self.a(FadeIn(nd),t=.9)
        self.cue(.42); self.a(FadeIn(ews),t=.9)
        self.cue(.54); self.a(FadeIn(sys),t=.9)
        self.cue(.66); self.a(FadeIn(sb),FadeIn(sbl),t=.9)
        self.cue(.74); self.a(Create(tab),FadeIn(tabl),t=.8)
        self.cue(.82); self.a(FadeIn(txt('Links und rechts je PFD + ND · Mitte: ECAM · Standby als Reserve',23).move_to(DOWN*2.95)))

    # ===================== Episode 04 =====================
    def v_north(self):
        c=point(-3.4,-.2); R=1.2; tilt=-16*DEGREES; ca,sa=np.cos(tilt),np.sin(tilt)
        def dp(x,y): return c+point(ca*x-sa*y,sa*x+ca*y)
        ball=Circle(radius=R,color=MUTED,stroke_width=3,fill_color=GRID,fill_opacity=.5).move_to(c)
        rot_ax=line(c+DOWN*2.2,c+UP*2.2,X); dip=line(dp(0,-2.2),dp(0,2.2),GREEN)
        self.a(Create(ball)); self.cue(.10); self.a(Create(rot_ax),FadeIn(txt('Erdachse',20,X).next_to(c+UP*2.2,UP,buff=.08)))
        self.cue(.17); self.a(Create(dip),FadeIn(txt('Dipolachse',20,GREEN).next_to(dp(0,2.2),RIGHT,buff=.1)))
        field=VGroup()
        for L in [1.55,2.1]:
            t0=np.arcsin(np.sqrt(1/L))
            for s in [1,-1]: field.add(path([dp(s*L*R*np.sin(t)**3,L*R*np.sin(t)**2*np.cos(t)) for t in np.linspace(t0,PI-t0,90)],GREEN,2).set_stroke(opacity=.55))
        self.cue(.24); self.a(Create(field),t=1.6); self.bring_to_front(rot_ax,dip)
        th=42*DEGREES; P=dp(R*np.sin(th),R*np.cos(th)); out=normalize(P-c)
        fd=normalize(point(ca*3*np.sin(th)*np.cos(th)-sa*(2*np.cos(th)**2-np.sin(th)**2),sa*3*np.sin(th)*np.cos(th)+ca*(2*np.cos(th)**2-np.sin(th)**2)))
        if np.dot(fd,out)>0: fd=-fd   # field points into the Earth on the northern hemisphere
        hz=point(-out[1],out[0]);
        if np.dot(hz,-fd)<0: hz=-hz
        a1,a2=np.arctan2(-fd[1],-fd[0]),np.arctan2(hz[1],hz[0])
        self.cue(.40); self.a(Create(line(P-hz*.55,P+hz*1.0,FG,3)),GrowArrow(arrow(P-fd*1.0,P,GREEN)),FadeIn(Dot(P,radius=.06,color=FG)))
        self.a(Create(arc_between(P,a2,a1,.55,Y,4)),FadeIn(txt('I',26,Y).move_to(P+.8*normalize(-fd+hz))),t=.8)
        self.steps([txt('Rotationsachse',30,X),txt('Magnetische Dipolachse',30,GREEN),txt('Inklination: Neigung zur Horizontalen',26),txt('Missweisung: horizontaler Winkel',26),txt('Deviation: Störung am Flugzeug',26,Z)],start=.30,end=.82)
        self.cue(.88); self.a(FadeIn(txt('Dipolmodell · schematisch',20,MUTED).move_to(point(-3.4,-2.95))))
    def v_compass(self):
        c=point(-3.4,-1.0); self.add(Arc(radius=2.75,start_angle=-10*DEGREES,angle=200*DEGREES,arc_center=c,color=GRID))
        def tip(a,l): return c+l*point(np.sin(a*DEGREES),np.cos(a*DEGREES))
        rays=[(0,'rwN',X,2.75,UP),(10,'mwN',GREEN,2.4,RIGHT),(5,'KN',Z,1.6,RIGHT),(70,'Kurs',Y,2.65,RIGHT)]
        for a,lab,col,l,d in rays:
            p=tip(a,l); t=txt(lab,24,col).next_to(p,d,buff=.12)
            if lab=='KN': t.shift(RIGHT*.32)
            self.a(GrowArrow(arrow(c,p,col)),FadeIn(t),t=.65)
        self.steps([eq(r'\mathrm{rwN}\ 0^\circ\ \cdot\ \mathrm{mwN}\ 10^\circ\ \cdot\ \mathrm{KN}\ 5^\circ',33),eq(r'\mathrm{mwK}=\mathrm{rwK}-M_w',37),eq(r'70^\circ-10^\circ=60^\circ',39,GREEN),eq(r'\mathrm{KK}=\mathrm{mwK}-Dev',37),eq(r'60^\circ-(-5^\circ)=65^\circ',39,Z)],pos=RIGHT*3.5,start=.13,end=.82)
        for a,b,col,rad in [(0,70,X,.75),(10,70,GREEN,1.95),(5,70,Z,1.15)]: self.a(Create(Arc(radius=rad,start_angle=(90-a)*DEGREES,angle=-(b-a)*DEGREES,arc_center=c,color=col)),t=.4)
        self.add(txt('rwK',20,X).move_to(c+.97*point(np.sin(52*DEGREES),np.cos(52*DEGREES))),txt('mwK',20,GREEN).move_to(c+2.22*point(np.sin(52*DEGREES),np.cos(52*DEGREES))),txt('KK',20,Z).move_to(c+1.5*point(np.sin(52*DEGREES),np.cos(52*DEGREES))))
    def v_compassquiz(self):
        self.steps([eq(r'\mathrm{rwK}=240^\circ,\quad M_w=-8^\circ',43),eq(r'Dev=+3^\circ',43),txt('Pause: Wie groß ist KK?',36,Y),eq(r'\mathrm{mwK}=240^\circ-(-8^\circ)=248^\circ',40,GREEN),eq(r'\mathrm{KK}=248^\circ-3^\circ=245^\circ',42,Y)],pos=ORIGIN,gap=.45,width=12,start=.08,end=.87)
    def v_field_projection(self):
        c=point(-3.3,.15); self.a(Create(line(c+LEFT*2.3,c+RIGHT*2.3,MUTED)),GrowArrow(arrow(c,c+point(1.7,-1.7),GREEN)))
        self.cue(.17); self.a(GrowArrow(arrow(c,c+RIGHT*1.7,X)),Create(DashedLine(c+RIGHT*1.7,c+point(1.7,-1.7),color=Z)),Create(Arc(radius=.7,start_angle=-PI/4,angle=PI/4,arc_center=c,color=Y)))
        self.add(txt('I',29,Y).move_to(c+point(.95,-.37)),txt('Seitenansicht',25).move_to(c+UP*1.2),txt('B',26,GREEN).move_to(c+point(1.1,-1.75)),txt('horizontal',20,X).move_to(c+point(1.0,.3)))
        self.cue(.46); d=point(3.2,.15); self.a(GrowArrow(arrow(d,d+UP*2,X)),GrowArrow(arrow(d,d+point(1,1.73),GREEN)),Create(Arc(radius=.8,start_angle=PI/3,angle=PI/6,arc_center=d,color=Y)))
        self.add(txt('Draufsicht',25).move_to(d+DOWN*.9),txt('rwN',25,X).next_to(d+UP*2,UP,buff=.1),txt('mwN',25,GREEN).next_to(d+point(1,1.73),RIGHT,buff=.12),txt('Mw',25,Y).move_to(d+point(.33,1.18)))
        self.cue(.8); self.a(FadeIn(txt('Inklination: zur Horizontalen    ·    Missweisung: in der Horizontalen',29).shift(DOWN*2.45)))
    def v_magnetic_sum(self):
        c=LEFT*3.4+DOWN*1.3; a=c+UP*3.0; b=a+RIGHT*1.25+DOWN*.35
        self.a(GrowArrow(arrow(c,a,X)),FadeIn(txt('Erdfeld',25,X).move_to(c+point(-.9,1.5))))
        self.cue(.22); self.a(GrowArrow(arrow(a,b,Z)),FadeIn(txt('Störfeld',25,Z).next_to((a+b)/2,UP)))
        self.cue(.4); self.a(GrowArrow(arrow(c,b,GREEN)),Create(Arc(radius=.8,start_angle=np.arctan2(2.65,1.25),angle=PI/2-np.arctan2(2.65,1.25),arc_center=c,color=Y)))
        self.add(txt('Resultierende',23,GREEN).move_to((c+b)/2+RIGHT*1.05),txt('Dev',22,Y).move_to(c+point(.22,1.1)))
        self.steps([eq(r'\boldsymbol B_{\rm res}=\boldsymbol B_{\rm Erde}+\boldsymbol B_{\rm St\ddot or}',34),txt('Kompass folgt der Resultierenden',28,GREEN),txt('Deviation kann kursabhängig sein',28,Y),txt('Korrektur: Deviationstabelle',26,MUTED)],pos=RIGHT*3.4,start=.44,end=.87)
    def v_wrap_course(self):
        # Angles near north are drawn spread by a factor of 4 so that the rays can be told apart.
        c=point(-3.4,-1.6); k=4; self.add(Arc(radius=2.9,start_angle=20*DEGREES,angle=140*DEGREES,arc_center=c,color=GRID))
        def tip(a,l): return c+l*point(np.sin(k*a*DEGREES),np.cos(k*a*DEGREES))
        for a,lab,col,l in [(0,'rwN',X,2.9),(4,'Kurs 4°',Y,2.7),(9,'KN 9°',Z,1.6),(12,'mwN 12°',GREEN,2.75)]:
            self.a(GrowArrow(arrow(c,tip(a,l),col)),FadeIn(txt(lab,22,col).move_to(tip(a,l+.45))),t=.7)
        self.add(txt('Winkel 4-fach gespreizt',20,MUTED).move_to(c+point(-1.7,-.25)))
        self.steps([eq(r'\mathrm{rwK}=4^\circ,\quad M_w=+12^\circ',38),eq(r'Dev=-3^\circ',40),txt('Pause: Kurse berechnen',28,Y),eq(r'\mathrm{mwK}=4-12=-8^\circ\equiv352^\circ',34,GREEN),eq(r'\mathrm{KK}=-8-(-3)=-5^\circ\equiv355^\circ',33,Z),txt('Normalisieren auf [0°, 360°)',24,MUTED)],pos=RIGHT*3.4,start=.10,end=.87)
        g=PI/2-k*12*DEGREES; h=PI/2-k*4*DEGREES; m=PI/2-k*9*DEGREES
        self.a(Create(Arc(radius=1.45,start_angle=g,angle=h-g,arc_center=c,color=GREEN,stroke_width=4)),t=.6)
        self.a(Create(Arc(radius=.85,start_angle=m,angle=h-m,arc_center=c,color=Z,stroke_width=4)),t=.6)
    def v_e04_poles(self):
        c=point(-3.4,-.25); R=2.0; proj,vis=sphere_view(c,R,10,0)
        self.a(Create(Circle(radius=R,color=MUTED).move_to(c)),*[Create(sphere_curve(lat_circle(l),proj,vis,GRID,2)) for l in (-60,-30,0,30,60)],*[Create(sphere_curve(mer_circle(l),proj,vis,GRID,2)) for l in (0,60,120)],t=1.5)
        npole,spole=proj(np.array([0,0,1.])),proj(np.array([0,0,-1.]))
        self.cue(.08); self.a(Create(DashedLine(spole+DOWN*.3,npole+UP*.5,color=X)),FadeIn(Dot(npole,color=X)),FadeIn(Dot(spole,color=X)),FadeIn(txt('geogr. N',20,X).next_to(npole+UP*.5,UP,buff=.05)),FadeIn(txt('geogr. S',20,X).next_to(spole+DOWN*.3,LEFT,buff=.12)))
        mN,mS=latlon(78,-35),latlon(-64,55)
        dN,dS=Dot(proj(mN),color=GREEN,radius=.09),Dot(proj(mS),color=GREEN,radius=.09)
        self.cue(.26); self.a(FadeIn(dN),FadeIn(dS),FadeIn(txt('magn. N',20,GREEN).next_to(dN,LEFT,buff=.35)),FadeIn(txt('magn. S',20,GREEN).next_to(dS,RIGHT,buff=.1)))
        self.a(Create(DashedLine(proj(mN),proj(mS),color=GREEN,stroke_width=2)),FadeIn(Dot(c,radius=.06,color=FG)),t=.8)
        g=stack([txt('Geografische Pole: auf der Rotationsachse',25,X),txt('Dipolachse: nur ein vereinfachtes Modell',25,MUTED),txt('Magnetpole: kein antipodales Paar',25,GREEN),txt('Wanderung nicht synchron',25,Y),txt('SS 2020: ≈ 90 m/Tag ≈ 30 km/Jahr',25),txt('historischer Wert, nicht aktuell',22,MUTED)],RIGHT*3.6,.35,5.6)
        for i,t0 in enumerate([.04,.15,.30]): self.cue(t0); self.a(FadeIn(g[i],shift=UP*.1))
        trN=[latlon(78-2*t,-35+22*t) for t in np.linspace(0,1,30)]; trS=[latlon(-64+1.5*t,55+8*t) for t in np.linspace(0,1,30)]
        self.cue(.42); self.a(FadeIn(g[3],shift=UP*.1)); self.a(Create(path([proj(v) for v in trN],Y,3)),MoveAlongPath(dN,path([proj(v) for v in trN])),Create(path([proj(v) for v in trS],Y,3)),MoveAlongPath(dS,path([proj(v) for v in trS])),t=3)
        for i,t0 in enumerate([.58,.72]): self.cue(t0); self.a(FadeIn(g[4+i],shift=UP*.1))
        self.cue(.86); self.a(FadeIn(txt('Isogonenkarte: Epoche angeben',24,Y).move_to(point(-3.4,-3.08))))
    def v_e04_deviation_table(self):
        # Values from the deviation card shown in the lecture figure (radio on / off).
        cols=['000','030','060','090','120']; on=['001','032','062','095','123']; off=['002','031','064','094','125']
        x0,w0,w=-5.2,2.9,1.35; ys=[2.1,1.45,.8]
        grid=VGroup(*[line(point(x0,y+.33),point(x0+w0+5*w,y+.33),GRID,2) for y in ys],line(point(x0,ys[-1]-.33),point(x0+w0+5*w,ys[-1]-.33),GRID,2),line(point(x0+w0,ys[0]+.33),point(x0+w0,ys[-1]-.33),GRID,2))
        self.a(Create(grid),t=.8)
        for r,(lab,vals,col) in enumerate([('FOR (mwK)',cols,FG),('STEER · RDO ON',on,Y),('STEER · RDO OFF',off,GREEN)]):
            self.cue(.06+.07*r); y=ys[r]
            self.a(FadeIn(txt(lab,24,col).move_to(point(x0+.1,y),aligned_edge=LEFT)),*[FadeIn(txt(v,26,col).move_to(point(x0+w0+w*(i+.5),y))) for i,v in enumerate(vals)],t=.7)
        self.cue(.42); hl=Rectangle(width=w-.1,height=2.0,color=Y,stroke_width=4).move_to(point(x0+w0+w*3.5,ys[1])); self.a(Create(hl))
        self.steps([eq(r'\mathrm{KK}=\mathrm{mwK}-Dev\ \Rightarrow\ Dev=\mathrm{mwK}-\mathrm{KK}',36),eq(r'\text{RDO ON: }\ 90^\circ-95^\circ=-5^\circ',36,Y),eq(r'\text{RDO OFF: }\ 90^\circ-94^\circ=-4^\circ',36,GREEN),txt('Deviation hängt von Kurs und Betriebszustand ab',26,Z)],pos=point(0,-1.35),width=11,gap=.3,start=.55,end=.88)
    def v_e04_quiz(self):
        self.cue(.03); self.a(FadeIn(txt('Worin unterscheiden sich Missweisung und Deviation?',32,Y).move_to(UP*2.35)))
        self.cue(.12); self.a(FadeIn(txt('Pause',26,MUTED).move_to(UP*1.75)))
        hx=[-.6,3.9]; self.cue(.22); self.a(FadeIn(txt('Missweisung',30,GREEN).move_to(point(hx[0],1.1))),FadeIn(txt('Deviation',30,Z).move_to(point(hx[1],1.1))),Create(line(point(-6.3,.75),point(6.3,.75),GRID,2)))
        rows=[('zwischen','rwN und mwN','mwN und KN'),('Ursache','Erdmagnetfeld','Störfelder am Flugzeug'),('hängt ab von','Ort und Epoche','Flugzeug, Kurs, Betriebszustand'),('erfasst in','Isogonenkarte','Deviationstabelle')]
        for i,(lab,a,b) in enumerate(rows):
            self.cue(.30+.14*i); y=.25-.78*i
            self.a(FadeIn(txt(lab,24,MUTED).move_to(point(-6.3,y),aligned_edge=LEFT)),FadeIn(fit(txt(a,26,GREEN),3.9).move_to(point(hx[0],y))),FadeIn(fit(txt(b,26,Z),4.4).move_to(point(hx[1],y))),t=.8)

    # ===================== Episode 05 =====================
    def v_globe(self):
        self.a(Create(earth()),t=2.1); p=gp(latlon(54,10)); self.cue(.17)
        self.a(FadeIn(Dot(p,color=Y,radius=.09)),Create(geo_curve([(a,10) for a in np.linspace(0,54,50)],color=Y,sw=5)),Create(geo_curve([(0,b) for b in np.linspace(0,10,30)],color=GREEN,sw=6)),FadeIn(txt('Kiel',22,Y).next_to(p,UP,buff=.1)))
        self.steps([eq(r'\varphi\approx54^\circ\ \mathrm{N}\quad(\mathrm{LAT})',40,Y),eq(r'\lambda\approx10^\circ\ \mathrm{E}\quad(\mathrm{LONG})',40,GREEN),txt('Breite: vom Äquator bis ±90°',28),txt('Länge: ab Greenwich bis 180° E/W',28),txt('Nord/Ost positiv · zuerst Breite',25,MUTED)],start=.23,end=.80)
    def v_dms(self):
        self.steps([eq(r"1^\circ=60',\quad 1'=60''",46),eq(r'\alpha_{\mathrm{dez}}=D+\frac{M}{60}+\frac{S}{3600}',46),eq(r"9^\circ 30'30''\,\mathrm N:\ 9+\frac{30}{60}+\frac{30}{3600}=9{,}50833^\circ\approx9{,}51^\circ",42,GREEN),eq(r"12^\circ45'15''\,\mathrm W\approx-12{,}75417^\circ",42,Z),eq(r"49^\circ29{,}92'=49+\frac{29{,}92}{60}\approx49{,}499^\circ",42,Y)],pos=DOWN*.2,width=12.4,gap=.38,start=.07,end=.84)
    def v_departure(self):
        self.a(Create(earth()),t=1.8)
        for lat,col in [(0,X),(60,Y)]: self.cue(.12 if lat==0 else .31); self.a(Create(geo_curve([(lat,b) for b in np.linspace(0,60,70)],color=col,sw=6)))
        self.steps([eq(r'1\ \mathrm{NM}=1852\ \mathrm{m}',38),eq(r'r_\varphi=r\cos\varphi',44),eq(r'p\,[\mathrm{NM}]\approx60\,|\Delta\lambda\,[^\circ]|\cos\varphi',36),eq(r'\Delta\lambda=10^\circ,\ \varphi=0^\circ:\ 600\ \mathrm{NM}',34,X),eq(r'\Delta\lambda=10^\circ,\ \varphi=60^\circ:\ 300\ \mathrm{NM}',34,Y)],start=.17,end=.85)
    def v_convergence(self):
        c0=point(-3.35,-.55); G=lambda v:gp(v,c0)
        self.a(Create(earth(c0)),t=2)
        l1,l2,phi=0,55,50
        def ndir(lat,lon):
            a,b=np.radians([lat,lon]); return np.array([-np.sin(a)*np.cos(b),-np.sin(a)*np.sin(b),np.cos(a)])
        def sdir(v): return normalize(point(np.dot(v,east),np.dot(v,north)))
        self.cue(.08)
        for lon,col in [(l1,X),(l2,GREEN)]: self.a(Create(geo_curve([(a,lon) for a in np.linspace(0,90,70)],center=c0,color=col,sw=5)),t=.8)
        eqa=VGroup(*[arrow(G(latlon(0,lon)),G(latlon(0,lon))+sdir(ndir(0,lon))*.75,col) for lon,col in [(l1,X),(l2,GREEN)]])
        self.cue(.16); self.a(*[GrowArrow(a) for a in eqa],FadeIn(txt('c = 0',22,FG).next_to(G(latlon(0,(l1+l2)/2)),DOWN,buff=.3)),t=.8)
        # Tangents to both meridians at latitude phi meet on the Earth axis at height 1/sin(phi) (exact 3D construction).
        apex=G(np.array([0,0,1/np.sin(np.radians(phi))])); P1,P2=G(latlon(phi,l1)),G(latlon(phi,l2))
        self.cue(.26); self.a(Create(DashedLine(P1,apex,color=Y)),Create(DashedLine(P2,apex,color=Y)),FadeIn(Dot(P1,color=Y)),FadeIn(Dot(P2,color=Y)),t=1.2)
        self.a(FadeIn(txt('c',26,Y).next_to(apex,LEFT,buff=.15)),FadeIn(txt('50° N',20,Y).next_to(P1,LEFT,buff=.12)),t=.6)
        self.steps([txt('Äquator: c = 0  ·  Pol: c = Δλ',27),eq(r'c\approx\Delta\lambda\,\sin\varphi_m,\quad\varphi_m=\frac{\varphi_1+\varphi_2}{2}',36),txt('New York – London:',26,MUTED),eq(r'\Delta\lambda=74{,}175^\circ,\quad\varphi_m=46{,}057^\circ',34),eq(r'c\approx74{,}175^\circ\sin46{,}057^\circ\approx53{,}41^\circ',34,Y),txt('Anfangs- und Endkurs verschieden',25,MUTED)],pos=RIGHT*3.4,width=6.2,start=.36,end=.88)
    def v_nm_derivation(self):
        c=LEFT*3.4; self.a(Create(Circle(radius=2,color=X).move_to(c)),GrowArrow(arrow(c,c+RIGHT*2,GREEN)))
        self.cue(.2); self.a(Create(Arc(radius=2,start_angle=0,angle=.32,arc_center=c,color=Y,stroke_width=8)),Create(line(c,c+2*point(np.cos(.32),np.sin(.32)),Y)),FadeIn(txt('1′ (stark vergrößert)',24,Y).move_to(c+UP*2.5)))
        self.add(eq(r'r_{\ddot A}',30,GREEN).move_to(c+point(1.0,-.3)))
        self.steps([eq(r'U_{\ddot A}=2\pi r_{\ddot A}\approx40\,075{,}017\ \mathrm{km}',36),eq(r'360\cdot60=21\,600',39),eq(r'\frac{40\,075{,}017}{21\,600}\ \mathrm{km}\approx1{,}8553\ \mathrm{km}',34,Y),eq(r'1\ \mathrm{NM}=1852\ \mathrm m',40,GREEN),txt('Definition ≠ Kugelnäherung',26,MUTED)],start=.24,end=.85)
    def v_departure_geometry(self):
        c=LEFT*3.4; phi=60*DEGREES; r=2.25; p=c+r*point(np.cos(phi),np.sin(phi)); d=c+RIGHT*r*np.cos(phi)
        self.a(Create(Circle(radius=r,color=GRID).move_to(c)),Create(line(c+LEFT*r,c+RIGHT*r,X)),GrowArrow(arrow(c,p,GREEN)))
        self.cue(.2); self.a(Create(DashedLine(d,p,color=MUTED)),GrowArrow(arrow(c,d,Y)),Create(Arc(radius=.65,start_angle=0,angle=phi,arc_center=c,color=Y))); self.add(eq(r'\varphi',32,Y).move_to(c+point(.83,.45)),eq(r'r',34,GREEN).move_to((c+p)/2+LEFT*.3))
        self.steps([eq(r'r_\varphi=r\cos\varphi',45,Y),eq(r'p=r_\varphi|\Delta\lambda_{\rm rad}|',41),eq(r'p\approx60|\Delta\lambda_{\rm deg}|\cos\varphi',35),eq(r'\cos60^\circ=\frac12',43,GREEN),txt('Breitenkreisbogen, nicht Großkreis',24,MUTED)],start=.24,end=.86)
    def v_geo_quiz(self):
        self.steps([eq(r'\varphi=50^\circ,\quad |\Delta\lambda|=8^\circ',45),txt('Pause: Abweitung und Konvergenz?',35,Y),eq(r'p\approx60\cdot8\cos50^\circ',43),eq(r'p\approx308{,}5\ \mathrm{NM}',46,GREEN),eq(r'c\approx8^\circ\sin50^\circ\approx6{,}13^\circ',42,X),txt('Länge ≠ Winkel',30,MUTED)],pos=ORIGIN,width=12,gap=.38,start=.09,end=.87)

    # ===================== Episode 06 =====================
    def v_routes(self):
        # Mercator: x=lambda, y=asinh(tan(phi)) with equal scale (conformal); two endpoints at 40° N.
        o=point(-3.4,-1.6); s=2.9/np.radians(50)
        def m(lat,lon): return o+point(s*np.radians(lon),s*np.arcsinh(np.tan(np.radians(lat))))
        g=VGroup(*[line(m(lat,-50),m(lat,50),GRID,1.5) for lat in [0,20,40,60]],*[line(m(0,lon),m(60,lon),GRID,1.5) for lon in [-50,-25,0,25,50]])
        labs=VGroup(*[txt(f'{lat}° N',18,MUTED).next_to(m(lat,50),RIGHT,buff=.08) for lat in [0,20,40,60]])
        self.a(Create(g),FadeIn(labs),FadeIn(txt('Mercator (schematisch)',22,MUTED).move_to(o+DOWN*.35))); a,b=latlon(40,-45),latlon(40,45); ang=np.arccos(np.dot(a,b)); pts=[]
        for t in np.linspace(0,1,100):
            v=(np.sin((1-t)*ang)*a+np.sin(t*ang)*b)/np.sin(ang); lat=np.degrees(np.arcsin(v[2])); lon=np.degrees(np.arctan2(v[1],v[0])); pts.append(m(lat,lon))
        self.add(Dot(m(40,-45),color=FG),Dot(m(40,45),color=FG)); self.cue(.23); self.a(Create(path(pts,GREEN,5)),t=2); self.cue(.42); self.a(Create(line(m(40,-45),m(40,45),Y,5)),t=1.7)
        self.steps([txt('Orthodrome',36,GREEN),txt('Kürzester Kugelweg',27),txt('Loxodrome',36,Y),txt('Konstanter Kurswinkel',27),txt('Gleiche Start- und Zielpunkte',24,MUTED)],pos=RIGHT*3.6,width=5.4,start=.26,end=.85)
    def v_distance(self):
        self.steps([eq(r'\sigma=\arccos\!\left(\sin\varphi_1\sin\varphi_2+\cos\varphi_1\cos\varphi_2\cos(\lambda_2-\lambda_1)\right)',36),eq(r's=r\,\sigma,\qquad\sigma\ \text{in Radiant},\qquad\sigma_{\rm rad}=\sigma_{\rm grad}\,\frac{\pi}{180}',36,Y),eq(r'\mathrm{JFK}:\ \varphi_1=40{,}644^\circ,\ \lambda_1=-73{,}722^\circ',34),eq(r'\mathrm{LHR}:\ \varphi_2=51{,}471^\circ,\ \lambda_2=+0{,}453^\circ',34),eq(r'\sigma\approx50{,}324^\circ\approx0{,}8783\ \mathrm{rad}',40),eq(r's\approx5602\ \mathrm{km}\approx3025\ \mathrm{NM}',44,GREEN)],pos=ORIGIN,width=12.4,gap=.36,start=.10,end=.84)
    def v_ellipsoid(self):
        c=LEFT*3.4; circle=Circle(radius=2,color=X).move_to(c); self.a(Create(circle)); self.cue(.20); self.a(Transform(circle,Ellipse(width=4,height=3.4,color=X).move_to(c)),t=2)
        self.a(GrowArrow(arrow(c,c+RIGHT*2,GREEN)),GrowArrow(arrow(c,c+UP*1.7,Y))); self.add(eq('a=b',29,GREEN).move_to(c+point(1,.25)),eq('c',29,Y).move_to(c+point(.25,.85)))
        self.steps([txt('WGS 84',41),eq(r'a=b=6\,378\,137\ \mathrm{m}',36,GREEN),eq(r'f=\frac{a-c}{a}=\frac1{298{,}257223563}',37),eq(r'c=a(1-f)\approx6\,356\,752{,}314\ \mathrm{m}',33,Y),txt('a > c · Abplattung übertrieben gezeichnet',23,MUTED)],start=.22,end=.83)
    def v_exercise(self):
        self.steps([eq(r"\mathrm{EDDN}:\ 49^\circ29{,}92'\,\mathrm{N},\quad11^\circ04{,}69'\,\mathrm{E}",37),eq(r"\mathrm{EDQM}:\ 50^\circ17{,}33'\,\mathrm{N},\quad11^\circ51{,}30'\,\mathrm{E}",37),txt('Pause: Koordinaten umrechnen und Distanz bestimmen.',29,Y),eq(r'\varphi_1=49{,}499^\circ,\ \lambda_1=11{,}078^\circ,\quad\varphi_2=50{,}289^\circ,\ \lambda_2=11{,}855^\circ',33),eq(r'\sigma\approx0{,}935^\circ\approx0{,}0163\ \mathrm{rad}',40),eq(r's\approx104{,}1\ \mathrm{km}=56{,}2\ \mathrm{NM}',44,GREEN)],pos=ORIGIN,width=12.2,gap=.42,start=.08,end=.85)
    def v_dot_derivation(self):
        c=LEFT*3.65+DOWN*.4; a=c+point(2.1,.4); b=c+point(.5,2.1)
        self.a(Create(Circle(radius=2.15,color=GRID).move_to(c)),GrowArrow(arrow(c,a,X)),GrowArrow(arrow(c,b,GREEN)),Create(Arc(radius=.85,start_angle=np.arctan2(.4,2.1),angle=np.arctan2(2.1,.5)-np.arctan2(.4,2.1),arc_center=c,color=Y))); self.add(eq(r'\sigma',35,Y).move_to(c+point(.8,.8)))
        self.steps([eq(r'\hat{\boldsymbol r}_1\cdot\hat{\boldsymbol r}_2=\cos\sigma',41),eq(r'\hat{\boldsymbol r}=(\cos\varphi\cos\lambda,\cos\varphi\sin\lambda,\sin\varphi)',31),eq(r'\cos\lambda_1\cos\lambda_2+\sin\lambda_1\sin\lambda_2=\cos\Delta\lambda',30),eq(r'\cos\sigma=\sin\varphi_1\sin\varphi_2+\cos\varphi_1\cos\varphi_2\cos\Delta\lambda',31,GREEN),eq(r's=r\arccos(\hat{\boldsymbol r}_1\cdot\hat{\boldsymbol r}_2)',37,Y)],start=.13,end=.85)
    def v_datum_demo(self):
        c=LEFT*3.4; a=Ellipse(width=4.2,height=3.5,color=X).move_to(c); b=Ellipse(width=4.2,height=3.5,color=Y).move_to(c+point(.45,.30)); self.a(Create(a),FadeIn(Dot(c,color=X)))
        self.cue(.20); self.a(Create(b),FadeIn(Dot(c+point(.45,.30),color=Y)))
        self.cue(.35); p=c+point(1.48,1.23); q=p+point(.45,.30); self.a(GrowArrow(arrow(c,p,X)),GrowArrow(arrow(c+point(.45,.30),q,Y)),FadeIn(Dot(p,color=X)),FadeIn(Dot(q,color=Y)))
        self.steps([txt('Ellipsoid: geometrische Form',30),txt('Datum: Lage und Orientierung',29),txt('Gleiche Zahlen können andere Orte meinen.',27,Y),txt('WGS 84 · European 1950 · Massawa',27),txt('Versatz nur symbolisch',25,MUTED)],pos=RIGHT*3.4,start=.40,end=.87)
    def v_e06_circles(self):
        c=point(-3.4,-.25); R=2.1; proj,vis=sphere_view(c,R,22,35)
        self.a(Create(Circle(radius=R,color=MUTED).move_to(c)),FadeIn(Dot(c,radius=.07,color=FG)),t=1)
        self.cue(.10); self.a(Create(sphere_curve(lat_circle(0),proj,vis,GREEN)),t=1.5)
        self.cue(.30); self.a(Create(sphere_curve(mer_circle(0),proj,vis,GREEN)),t=1.5)
        self.cue(.50); sc=proj(np.array([0,0,np.sin(np.radians(50))])); self.a(Create(sphere_curve(lat_circle(50),proj,vis,Y)),Create(DashedLine(c,sc,color=Y,stroke_width=2)),FadeIn(Dot(sc,radius=.05,color=Y)),t=1.5)
        self.steps([txt('Großkreis: Ebene durch den Mittelpunkt',26,GREEN),txt('Kleinkreis: Ebene nicht durch den Mittelpunkt',26,Y),txt('Äquator: Großkreis',26),txt('Meridian + Gegenmeridian: Großkreis',26),txt('Die meisten Breitenkreise: Kleinkreise',26),txt('Orthodrome: Bogen eines Großkreises',24,MUTED)],pos=RIGHT*3.5,width=6.0,start=.12,end=.84)
    def v_e06_course_change(self):
        # Conformal Mercator sketch JFK -> LHR; angle labels are the model values from the notes (convergence approximation).
        f1,l1,f2,l2=40.644,-73.722,51.471,.453; s=5.1/np.radians(l2-l1); y0=np.arcsinh(np.tan(np.radians(f1)))
        def m(lat,lon): return point(-6.0+s*np.radians(lon-l1),-1.0+s*(np.arcsinh(np.tan(np.radians(lat)))-y0))
        g=VGroup(*[line(m(lat,-80),m(lat,8),GRID,1.5) for lat in [35,45,55]],*[line(m(33,lon),m(57,lon),GRID,1.5) for lon in [-75,-50,-25,0]])
        self.a(Create(g),t=1); A,B=m(f1,l1),m(f2,l2)
        a,b=latlon(f1,l1),latlon(f2,l2); ang=np.arccos(np.dot(a,b)); pts=[]
        for t in np.linspace(0,1,120):
            v=(np.sin((1-t)*ang)*a+np.sin(t*ang)*b)/np.sin(ang); pts.append(m(np.degrees(np.arcsin(v[2])),np.degrees(np.arctan2(v[1],v[0]))))
        self.add(Dot(A,color=FG),Dot(B,color=FG),txt('JFK',22).next_to(A,DOWN,buff=.12),txt('LHR',22).next_to(B,DOWN,buff=.12))
        self.cue(.06); self.a(Create(line(A,B,Y,5)),t=1.4); self.cue(.12); self.a(Create(path(pts,GREEN,5)),t=1.8)
        nA,nB=arrow(A,A+UP*1.5,X),arrow(B,B+UP*1.5,X); self.cue(.22); self.a(GrowArrow(nA),GrowArrow(nB),t=.6)
        lox=np.arctan2(*(B-A)[1::-1]); oA=np.arctan2(*(pts[3]-pts[0])[1::-1]); oB=np.arctan2(*(pts[-1]-pts[-4])[1::-1])
        g=stack([eq(r'c\approx53{,}409^\circ',34),eq(r'K_{\rm Lox}=77{,}93^\circ',34,Y),eq(r'K_{\rm Anfang}\approx77{,}93^\circ-\frac{c}{2}\approx51{,}23^\circ',32,GREEN),eq(r'K_{\rm Ende}\approx77{,}93^\circ+\frac{c}{2}\approx104{,}63^\circ',32,GREEN),txt('Modellwerte der Konvergenznäherung',22,MUTED)],RIGHT*3.75,.35,5.4)
        self.cue(.33); self.a(FadeIn(g[0],shift=UP*.1))
        self.cue(.42); self.a(Create(arc_between(A,PI/2,lox,1.15,Y)),FadeIn(txt('77,93°',20,Y).move_to(A+point(1.55,-.2))),FadeIn(g[1],shift=UP*.1),t=1)
        self.cue(.62); self.a(Create(arc_between(A,PI/2,oA,.7,GREEN)),FadeIn(txt('51,23°',20,GREEN).move_to(A+point(.5,1.05))),FadeIn(g[2],shift=UP*.1),t=1)
        self.cue(.70); self.a(Create(Arc(radius=.55,start_angle=PI/2,angle=oB-PI/2,arc_center=B,color=GREEN)),FadeIn(txt('104,63°',20,GREEN).move_to(B+point(.45,.95))),FadeIn(g[3],shift=UP*.1),t=1)
        self.cue(.80); self.a(FadeIn(g[4],shift=UP*.1))
    def v_e06_two_meridians(self):
        # Qualitative figure from the lecture notes (tikz coordinates scaled); angles not to scale.
        P=lambda x,y:point(-6.4+.68*x,-2.0+.8*y)
        def bez(p0,p1,p2,p3=None,n=60):
            ts=np.linspace(0,1,n)
            if p3 is None: return [(1-t)**2*P(*p0)+2*(1-t)*t*P(*p1)+t**2*P(*p2) for t in ts]
            return [(1-t)**3*P(*p0)+3*(1-t)**2*t*P(*p1)+3*(1-t)*t**2*P(*p2)+t**3*P(*p3) for t in ts]
        par=VGroup(path(bez((.25,.35),(4.3,.7),(9.4,.38)),X,3),path(bez((.25,4.65),(4.3,4.0),(9.4,4.75)),X,3))
        self.a(Create(par),FadeIn(txt('30° N',20,X).next_to(P(.25,.35),UP,buff=.1)),FadeIn(txt('50° N',20,X).next_to(P(.25,4.65),DOWN,buff=.1)),t=1.2)
        A,B=P(1.55,1.15),P(7.9,3.8); mA,mB=line(A,P(1.55+1.1,1.15+4.45),MUTED,3),line(B,P(7.9-1.2,3.8+2.0),MUTED,3)
        self.cue(.10); self.a(Create(mA),Create(mB),FadeIn(Dot(A,color=FG)),FadeIn(Dot(B,color=FG)),FadeIn(txt('A',24).next_to(A,LEFT,buff=.12)),FadeIn(txt('B',24).move_to(B+point(.3,.62))),FadeIn(txt('10° W',20,MUTED).next_to(A,DOWN,buff=.2)),FadeIn(txt('11° E',20,MUTED).move_to(B+point(0,-.75))),t=1)
        self.cue(.24); self.a(Create(path(bez((1.55,1.15),(3.6,4.4),(5.55,4.6),(7.9,3.8)),GREEN,4)),FadeIn(txt('Großkreisstrecke',20,GREEN).move_to(P(4.6,4.95))),t=1.5)
        self.cue(.34); self.a(Create(DashedLine(A,B,color=Y,stroke_width=4)),FadeIn(txt('Kursgleiche',20,Y).move_to(P(5.3,2.25))),t=1.2)
        self.cue(.44); self.a(FadeIn(txt('35°',20,FG).move_to(P(2.75,2.45))),FadeIn(txt('6,5°',20,FG).move_to(P(3.3,1.6))),t=.7)
        nb=normalize(P(7.9-1.2,3.8+2.55)-B); a0=np.arctan2(nb[1],nb[0])
        self.cue(.54); self.a(Create(Arc(radius=.45,start_angle=a0,angle=-228*DEGREES,arc_center=B,color=Z,stroke_width=4)),FadeIn(txt('228°',20,Z).move_to(B+point(.9,-.1))),t=1)
        self.steps([txt('A: 30° N, 10° W  →  B: 50° N, 11° E',25),txt('Großkreis ≠ Kursgleiche',27,GREEN),txt('Ziel: 228° ab örtlichem Nord',27,Z),txt('Richtung immer angeben: A → B oder B → A',25,Y),txt('qualitativ, nicht maßstäblich',22,MUTED)],pos=RIGHT*3.75,width=5.6,start=.60,end=.88)
    def v_e06_datum_table(self):
        heads=['Kartendatum','Ellipsoid','X','Y','Z','Gebiet']; xs=[-4.9,-2.0,.55,1.65,2.75,4.85]
        rows=[('WGS 84','WGS 84','0','0','0','weltweit',X),('Massawa','Bessel 1841','639','405','60','Äthiopien',GREEN),('European 1950','International 1924','−112','−77','−145','Tunesien',Y),('European 1950','International 1924','−84','−107','−120','Portugal, Spanien',Y)]
        self.a(*[FadeIn(txt(h,24,MUTED).move_to(point(x,2.3))) for h,x in zip(heads,xs)],Create(line(point(-6.4,1.95),point(6.4,1.95),GRID,2)),t=.8)
        self.add(txt('Translation gegenüber WGS 84 in m',18,MUTED).move_to(point(1.65,2.65)))
        for i,r in enumerate(rows):
            self.cue(.08+.10*i); y=1.5-.62*i
            self.a(*[FadeIn(fit(txt(v,24,r[6] if k in (0,5) else FG),2.6).move_to(point(x,y))) for k,(v,x) in enumerate(zip(r[:6],xs))],t=.7)
        self.cue(.50); br=Rectangle(width=12.8,height=1.2,color=Y,stroke_width=3).move_to(point(0,1.5-.62*2.5)); self.a(Create(br))
        self.steps([txt('Gleiches Ellipsoid, andere regionale Parameter',26,Y),txt('Nicht ohne Richtung und Modell als universelle Parameter nutzen',24,MUTED),txt('GNSS-Empfänger und Karte: dasselbe Kartendatum!',28,GREEN)],pos=point(0,-1.75),width=12,gap=.32,start=.56,end=.84)
