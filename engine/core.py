"""Shared by all courses: timing (a, cue, hold), heading, footer and background of a scene. Texts come from course.json."""
import json, os
from pathlib import Path
from common import *
_meta=Path(os.environ.get('TSF_META') or Path(__file__).resolve().parents[1]/'course.json')
META=json.loads(_meta.read_text(encoding='utf-8')) if _meta.is_file() else {}

class Lecture:
    def construct(self):
        self.total=float(os.environ.get('TSF_DURATION','35')); self.elapsed=0.
        self.add(NumberPlane(x_range=[-8,8,1],y_range=[-5,5,1],background_line_style={'stroke_color':GRID,'stroke_width':1,'stroke_opacity':.35},axis_config={'stroke_opacity':0}))  # checkered background, see DESIGN.md
        self.visual=os.environ.get('TSF_VISUAL','hook')
        self.heading=fit(txt(os.environ.get('TSF_TITLE') or META.get('title','Titel'),42),12.8).to_edge(UP,buff=.35)
        self.footer=txt((META['footer']+'  /  ' if META.get('footer') else '')+os.environ.get('TSF_ID','00_01')+'   ·   '+META.get('title',''),19,MUTED).to_edge(DOWN,buff=.22)
        spec=json.loads(Path(os.environ['TSF_SPEC']).read_text(encoding='utf-8')) if self.visual=='builtin' else None
        if self.visual!='intro_title' and not (spec and spec['type']=='title'): self.add(self.footer); self.a(FadeIn(self.heading),t=.65)
        if spec: getattr(self,'b_'+spec['type'])(spec)  # built-in visual drawn from data, see builtin.py
        else: getattr(self,'v_'+self.visual)()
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
    def box_arrow(self,q,p,hw,hh,color=MUTED,gap=.06):
        """Arrow from the edge of a box centred at q to the edge of a box centred at p (half width hw, half height hh)."""
        d=normalize(p-q); e=min(hw/max(abs(d[0]),1e-9),hh/max(abs(d[1]),1e-9))+gap
        return arrow(q+d*e,p-d*e,color)
    def at(self,t): self.hold(max(0,t-self.elapsed))
    def tunnel(self,m,s0,s1,o0,o1,rate=smooth):
        """Scale m about the origin from s0 to s1 while fading its opacity o0 -> o1, keeping each part's own fill/stroke opacity."""
        base=m.copy(); fam=m.get_family(); orig=[(x.get_stroke_opacity(),x.get_fill_opacity()) for x in fam]
        def f(mob,a):
            mob.become(base); mob.scale(s0+(s1-s0)*a,about_point=ORIGIN); o=o0+(o1-o0)*a
            for x,(so,fo) in zip(mob.get_family(),orig): x.set_stroke(opacity=so*o); x.set_fill(opacity=fo*o)
        return UpdateFromAlphaFunc(m,f,rate_func=rate)
