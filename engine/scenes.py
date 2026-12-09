"""Manim CE renderer: original TSF teaching graphics, no external assets.
Core scene logic, episode 00 and the intro live here; chapters 1-7 are mixins in engine/chNN.py (one file per chapter)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import importlib, traceback
def _chapter(n):
    # A broken chapter module only breaks that chapter's scenes, not the whole course.
    try: return getattr(importlib.import_module(f'ch{n:02d}'),f'Ch{n:02d}')
    except Exception:
        print(f'WARNING: engine/ch{n:02d}.py failed to import:',file=sys.stderr); traceback.print_exc(); return type(f'Ch{n:02d}',(),{})
Ch01,Ch02,Ch03,Ch04,Ch05,Ch06,Ch07=(_chapter(n) for n in range(1,8))

class LectureScene(Ch01, Ch02, Ch03, Ch04, Ch05, Ch06, Ch07, Scene):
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

    def box_arrow(self,q,p,hw,hh,color=MUTED,gap=.06):
        """Arrow from the edge of a box centred at q to the edge of a box centred at p (half width hw, half height hh)."""
        d=normalize(p-q); e=min(hw/max(abs(d[0]),1e-9),hh/max(abs(d[1]),1e-9))+gap
        return arrow(q+d*e,p-d*e,color)
    def v_course_audience(self):
        def card(x,title,col,icon,lines):
            box=RoundedRectangle(width=3.6,height=3.9,corner_radius=.2,color=col,stroke_width=4).move_to(point(x,-.35))
            head=txt(title,32,col).move_to(point(x,1.15)); icon.move_to(point(x,.15))
            body=VGroup(*[txt(l,24,FG) for l in lines]).arrange(DOWN,buff=.14).move_to(point(x,-1.35))
            return VGroup(box,head,icon,body)
        gauge=VGroup(Circle(radius=.55,color=GREEN,stroke_width=4),Line(ORIGIN,point(.32,.38),color=Y,stroke_width=5),Dot(radius=.06,color=Y))
        cards=[card(-4.2,'Zielgruppe',X,plane().scale(.3),['Luftfahrttechnik','alle Neugierigen']),
               card(0,'Vorwissen',Y,eq(r'\sin\varphi\quad \vec v\quad F=m\,a',34),['Trigonometrie','Vektoren','Mechanik']),
               card(4.2,'Ziel',GREEN,gauge,['Messgröße','Modell','Grenzen'])]
        for c,f in zip(cards,[.04,.30,.66]):
            self.cue(f); self.a(Create(c[0]),FadeIn(c[1]),t=.8); self.a(FadeIn(c[2],scale=.7),LaggedStart(*[FadeIn(l,shift=UP*.1) for l in c[3]],lag_ratio=.3),t=1.2)
    def v_course_source(self):
        def doc(x,col,label):
            page=Polygon(point(-.8,1.05),point(.45,1.05),point(.8,.7),point(.8,-1.05),point(-.8,-1.05),color=col,stroke_width=4)
            rows=VGroup(*[Line(point(-.5,y),point(.5 if i%3 else .2,y),color=MUTED,stroke_width=3) for i,y in enumerate(np.linspace(.6,-.7,6))])
            return VGroup(page,rows,txt(label,28,col).move_to(point(0,-1.5))).move_to(point(x,.55))
        frame=Rectangle(width=2.6,height=1.6,color=GREEN,stroke_width=4)
        fgrid=VGroup(*[Line(point(x,-.8),point(x,.8),color=GRID,stroke_width=2) for x in np.linspace(-1.0,1.0,5)],*[Line(point(-1.3,y),point(1.3,y),color=GRID,stroke_width=2) for y in (-.4,0,.4)])
        play=Triangle(color=Y,fill_opacity=.6,stroke_width=3).scale(.3).rotate(-PI/2)
        video=VGroup(frame,fgrid,play,txt('Animation',28,GREEN).move_to(point(0,-1.5))).move_to(point(4.4,.55))
        notes=doc(-4.4,X,'Mitschrift'); script=doc(0,Y,'Skript')
        self.cue(.03); self.a(Create(notes[0]),Create(notes[1]),FadeIn(notes[2]),t=1.2)
        self.cue(.15); self.a(GrowArrow(arrow(point(-4.4+.8+.15,.95),point(-.8-.15,.95),MUTED)),t=.5); self.a(Create(script[0]),Create(script[1]),FadeIn(script[2]),t=1.0)
        self.cue(.27); self.a(GrowArrow(arrow(point(.8+.15,.95),point(4.4-1.3-.15,.95),MUTED)),t=.5); self.a(Create(frame),Create(fgrid),FadeIn(play),FadeIn(video[3]),t=1.0)
        self.cue(.50); self.a(FadeIn(txt('schematisch · nicht maßstäblich',26,MUTED).move_to(point(3.9,-1.55)),shift=UP*.1))
        self.cue(.62); self.a(FadeIn(txt('Formeln, Zahlen, Beispiele: aus der Mitschrift',28).move_to(point(0,-2.3)),shift=UP*.1))
        self.cue(.82); self.a(FadeIn(txt('Maßgeblich bleiben die Unterlagen eurer Lehrveranstaltung.',28,Y).move_to(point(0,-2.95)),shift=UP*.1))
    def v_course_structure(self):
        labels=['Intro','Frage','Modell & Herleitung','Rechenbeispiel','Kontrollfrage','Ausblick']; cols=[X,Y,GREEN,X,Z,Y]
        coords=[(-3.8,1.0),(0,1.0),(3.8,1.0),(3.8,-1.3),(0,-1.3),(-3.8,-1.3)]; cues=[.04,.12,.26,.48,.64,.82]
        for i,(l,c,(x,y),f) in enumerate(zip(labels,cols,coords,cues)):
            self.cue(f); p=point(x,y); box=RoundedRectangle(width=3.0,height=1.0,corner_radius=.16,color=c,stroke_width=4).move_to(p)
            self.a(Create(box),FadeIn(fit(txt(l,28,c),2.7).move_to(p)),t=.75)
            if i: self.a(GrowArrow(self.box_arrow(point(*coords[i-1]),p,1.5,.5)),t=.45)
        self.cue(.92); self.a(FadeIn(txt('Jede Folge · gleicher Aufbau',26,MUTED).move_to(point(0,-2.75))))
    def v_course_howto(self):
        items=['Bei der Kontrollfrage anhalten','Beispiele mitrechnen','Skizzen selbst nachzeichnen','Folgen mehrmals anschauen']
        rows=VGroup(*[VGroup(Square(.5,color=MUTED,stroke_width=4),txt(t,32)).arrange(RIGHT,buff=.4) for t in items]).arrange(DOWN,aligned_edge=LEFT,buff=.45).move_to(point(0,.55))
        for r,f in zip(rows,[.05,.30,.48,.68]):
            self.cue(f); sq=r[0]; c=sq.get_center()
            tick=path([c+point(-.17,0),c+point(-.04,-.15),c+point(.2,.18)],GREEN,6)
            self.a(Create(sq),FadeIn(r[1],shift=RIGHT*.1),t=.6); self.a(Create(tick),sq.animate.set_stroke(GREEN),t=.5)
        chain=fit(txt('Grundlagen → Barometrie → Kreisel → INS → Navigation → Funk / GNSS → Radar',26,MUTED),12.4).move_to(point(0,-2.6))
        self.cue(.80); self.a(FadeIn(chain,shift=UP*.1),t=1.0)
    def v_teaser(self):
        # End screen: the 16:9 frame (left) and the circles (right) are placeholders. After upload, place the YouTube
        # end-screen elements over them in YouTube Studio: "video" on the frame, "link" on each circle (SITE_LINKS).
        vid=RoundedRectangle(width=5.6,height=3.15,corner_radius=.18,color=X,stroke_width=5).move_to(point(-3.3,-.45))
        play=Triangle(color=X,fill_opacity=.3,stroke_width=3).scale(.42).rotate(-PI/2).move_to(vid)
        head=txt('Nächste Folge',40,Y).next_to(vid,UP,buff=.35)
        links=SITE_LINKS[:2]; xs=[3.6] if len(links)<2 else [2.3,4.9]
        circles=VGroup(*[Circle(radius=1.0,color=GREEN,stroke_width=5).move_to(point(x,-.15)) for x in xs])
        labels=VGroup(*[VGroup(txt(name,28,GREEN),fit(txt(url,24,FG),3.0 if len(links)<2 else 2.5)).arrange(DOWN,buff=.12).next_to(c,DOWN,buff=.25) for c,(name,url) in zip(circles,links)])
        # Black logo on a light badge, otherwise it vanishes on the dark background.
        badge=VGroup(RoundedRectangle(width=1.05,height=.8,corner_radius=.14,color=FG,fill_color=FG,fill_opacity=1,stroke_width=2),spyminer_logo(.75))
        side=VGroup(badge,txt('SpyMiner',36,FG)).arrange(RIGHT,buff=.3).move_to(point(3.6,head.get_y()))
        self.cue(.06); self.a(Create(vid),FadeIn(play),t=1.2)
        self.cue(.18); self.a(FadeIn(head,shift=UP*.15),t=.9)
        self.cue(.42); self.a(FadeIn(side,shift=UP*.15),Create(circles),FadeIn(labels,shift=UP*.1),t=1.2)
        self.cue(.70); self.a(Indicate(vid,color=Y,scale_factor=1.03),t=1.0)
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
