"""Built-in visuals drawn from data, so a course needs no Python for them. The fields are checked in course.py (VISUALS)
and described in COURSE_FORMAT.md. Content area: x -6.6..6.6, y -3.1..2.6. Reveal times: "at" (0..1) or evenly spread."""
import sys, textwrap
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))
from common import *
from core import META
from course import compile_expr
COLOR={'blue':X,'yellow':Y,'green':GREEN,'pink':Z,'white':FG,'muted':MUTED}; CYCLE=[X,Y,GREEN,Z]

def wrap(s,chars): return '\n'.join(textwrap.wrap(s,chars)) or s
def centred(m,lines):
    """Centre the lines of a wrapped Text (Manim aligns them left)."""
    i=0  # one submobject per character, spaces and line breaks included
    if len(lines)<2 or len('\n'.join(lines))!=len(m): return m
    x=m.get_x()
    for l in lines: m[i:i+len(l)].set_x(x); i+=len(l)+1
    return m
def label(item,size=32,width=6.,color=FG,chars=44,left=False):
    """Mobject for "text" or {"text"|"math", "color"}, never wider than width."""
    d=item if isinstance(item,dict) else {'text':item}; col=COLOR[d['color']] if 'color' in d else color
    if 'math' in d: return fit(eq(d['math'],size*1.2,col),width)
    s=wrap(d['text'],chars); m=Text(s,font_size=size,color=col,line_spacing=.7,disable_ligatures='\n' in s); return fit(m if left else centred(m,s.split('\n')),width)
def limit(m,w=12.6,h=5.3):
    if m.width>w: m.scale_to_fit_width(w)
    if m.height>h: m.scale_to_fit_height(h)
    return m

class Builtin:
    def show(self,items,start=.06,end=.82):
        """items: [(source data, animations)]; plays them one after the other at their time."""
        n=len(items)
        for i,(d,anims) in enumerate(items):
            self.cue(d['at'] if isinstance(d,dict) and 'at' in d else start+(end-start)*i/max(1,n-1)); t=min(1.,max(.3,(self.total-self.elapsed)/(n-i)*.6)); self.a(*anims,t=t)
    def b_title(self,v):
        title=fit(txt(v.get('title') or META.get('title',''),56),12.4); sub=v.get('subtitle') or META.get('tagline'); author=v.get('author') or META.get('author')
        g=VGroup(title); 
        if sub: g.add(fit(txt(sub,30,MUTED),12))
        if author: g.add(Line(LEFT*.9,RIGHT*.9,color=Y,stroke_width=3),txt(author,40,Y))
        g.arrange(DOWN,buff=.4).move_to(ORIGIN); self.a(Write(title),t=1.6)
        for m in g[1:]: self.a(FadeIn(m,shift=UP*.15),t=.8)
    def b_steps(self,v):
        rows=VGroup()
        for i,it in enumerate(v['items']):
            m=label(it,34,11.4,chars=60,left=True); rows.add(VGroup(Dot(radius=.09,color=CYCLE[i%4]),m).arrange(RIGHT,buff=.35))
        limit(rows.arrange(DOWN,aligned_edge=LEFT,buff=.42)).move_to(point(0,-.25)); self.show([(it,[FadeIn(r,shift=UP*.1)]) for it,r in zip(v['items'],rows)])
    def b_cards(self,v):
        n=len(v['cards']); w=min(4.2,12.8/n-.4); items=[]
        for i,c in enumerate(v['cards']):
            col=COLOR[c['color']] if 'color' in c else CYCLE[i%4]; x=(i-(n-1)/2)*(w+.4); box=RoundedRectangle(width=w,height=4.4,corner_radius=.2,color=col,stroke_width=4).move_to(point(x,-.35))
            body=limit(VGroup(*[label(l,26,w-.5,chars=int(w*6)) for l in c['lines']]).arrange(DOWN,buff=.26),w-.4,3.0).move_to(point(x,-.75)); items.append((c,[Create(box),FadeIn(label(c['title'],32,w-.4,col,int(w*5)).move_to(point(x,1.35))),FadeIn(body,shift=UP*.1)]))
        self.show(items)
    def b_flow(self,v):
        n=len(v['boxes']); cols=n if n<=4 else (n+1)//2; w=min(3.2,12.6/cols-.55); step=(12.6-w)/max(1,cols-1) if cols>2 else w+1.4; items=[]; prev=None
        for i,b in enumerate(v['boxes']):  # second row runs back, so every arrow is short
            row,k=divmod(i,cols); k=cols-1-k if row else k; p=point((k-(cols-1)/2)*step,0 if n<=4 else .95-2.3*row); col=COLOR[b['color']] if isinstance(b,dict) and 'color' in b else CYCLE[i%4]
            anims=[Create(RoundedRectangle(width=w,height=1.2,corner_radius=.16,color=col,stroke_width=4).move_to(p)),FadeIn(limit(label(b,28,w-.3,col,int(w*6)),w-.3,1.).move_to(p))]
            if prev is not None: anims.insert(0,GrowArrow(self.box_arrow(prev,p,w/2,.6)))
            items.append((b,anims)); prev=p
        self.show(items)
    def b_formula(self,v):
        terms=v.get('terms',[]); f=limit(label({'math':v['math'],'color':v.get('color','white')},54,12),12,2.).move_to(point(0,1.3 if terms else -.2)); self.cue(.05); self.a(Write(f),t=1.6)
        if not terms: return
        rows=VGroup(*[VGroup(eq(t['math'],40,COLOR[t['color']] if 'color' in t else CYCLE[i%4]),label(t['text'],28,8.5,chars=60,left=True)) for i,t in enumerate(terms)]); mw=max(r[0].width for r in rows)
        for r in rows: r[1].next_to(r[0].get_left()+RIGHT*(mw+.5),RIGHT,buff=0)
        limit(rows.arrange(DOWN,aligned_edge=LEFT,buff=.35),12,3.2).move_to(point(0,-1.35)); self.show([(t,[FadeIn(r,shift=UP*.1)]) for t,r in zip(terms,rows)],.25)
    def b_derivation(self,v):
        rows=VGroup(*[VGroup(label({'math':l['math'],'color':l.get('color','green' if i==len(v['lines'])-1 else 'white')},38,8),label(l.get('note',' '),24,4.2,MUTED,34,True)).arrange(RIGHT,buff=.7) for i,l in enumerate(v['lines'])]).arrange(DOWN,aligned_edge=LEFT,buff=.45)
        limit(rows).move_to(point(0,-.25)); self.show([(l,[Write(r[0]),FadeIn(r[1])] if 'note' in l else [Write(r[0])]) for l,r in zip(v['lines'],rows)])
    def b_plot(self,v):
        (x0,x1,dx),(y0,y1,dy)=v['x'],v['y']; named=any('label' in c for c in v['curves']); drawn=[]; ax=Axes(x_range=v['x'],y_range=v['y'],x_length=9.4 if named else 10.8,y_length=4.5,axis_config={'color':MUTED,'stroke_width':2,'include_tip':False}).move_to(point(-1.1 if named else .1,-.25)); num=lambda a:f'{a:.6g}'.replace('.',',' if META.get('language')=='de' else '.')
        ox,oy=min(max(0,x0),x1),min(max(0,y0),y1)
        marks=VGroup(*[txt(num(round(a,9)),18,MUTED).next_to(ax.c2p(a,oy),DOWN,buff=.14) for a in np.arange(x0,x1+dx/2,dx)],*[txt(num(round(a,9)),18,MUTED).next_to(ax.c2p(ox,a),LEFT,buff=.14) for a in np.arange(y0,y1+dy/2,dy) if abs(a-oy)>1e-9])
        if 'xlabel' in v: marks.add(fit(txt(v['xlabel'],24),6).next_to(ax.c2p(x1,y0),DOWN,buff=.42,aligned_edge=RIGHT))
        if 'ylabel' in v: marks.add(fit(txt(v['ylabel'],24),6).next_to(ax.c2p(ox,y1),RIGHT,buff=.2))
        self.cue(.02); self.a(Create(ax),FadeIn(marks),t=1.4); items=[]
        for i,c in enumerate(v['curves']):
            f=compile_expr(c['expr']); col=COLOR[c['color']] if 'color' in c else CYCLE[i%4]; runs=[[]]
            for x in np.linspace(x0,x1,400):  # split where the curve leaves the plot or is not defined
                try: y=f(float(x))
                except (ValueError,ZeroDivisionError,OverflowError,TypeError): y=float('nan')
                if y0-1e-9<=y<=y1+1e-9: runs[-1].append(ax.c2p(x,y))
                elif runs[-1]: runs.append([])
            runs=[r for r in runs if len(r)>1]; drawn+=[q for r in runs for q in r]
            if not runs: continue
            anims=[Create(path(r,col,5)) for r in runs]
            if 'label' in c: anims.append(FadeIn(fit(txt(c['label'],26,col),2.6).move_to(point(3.95,1.8-.5*i),aligned_edge=LEFT)))
            items.append((c,anims))
        for i,p in enumerate(v.get('points',[])):
            col=COLOR[p['color']] if 'color' in p else Y; d=Dot(ax.c2p(p['x'],p['y']),color=col,radius=.09); anims=[FadeIn(d,scale=.5)]
            if 'label' in p:  # the corner that is farthest from the curves
                spots=[fit(txt(p['label'],24,col),3).next_to(d,s,buff=.12) for s in (UP+RIGHT,UP+LEFT,DOWN+RIGHT,DOWN+LEFT)]; free=lambda m:min((max(abs(q[0]-m.get_x())-m.width/2,abs(q[1]-m.get_y())-m.height/2) for q in drawn),default=1)
                anims.append(FadeIn(max(spots,key=free)))
            items.append((p,anims))
        self.show(items,.12)
    def b_table(self,v):
        n=len(v['headers']); w=12.4/n; rows=[v['headers']]+v['rows']; h=min(.85,5.2/len(rows)); top=2.2; items=[]
        for i,r in enumerate(rows):
            y=top-h*(i+.5); g=VGroup(*[limit(label(c or ' ',28 if i else 30,w-.3,FG if i else CYCLE[k%4],int(w*6)),w-.3,h-.12).move_to(point((k-(n-1)/2)*w,y)) for k,c in enumerate(r)]); items.append(({},[FadeIn(g,shift=UP*.08),Create(Line(point(-6.2,y-h/2),point(6.2,y-h/2),color=MUTED if i==0 else GRID,stroke_width=3 if i==0 else 2))]))
        self.show(items)
    def b_diagram(self,v):
        nodes={}; items=[]
        for i,n in enumerate(v['nodes']):
            col=COLOR[n['color']] if 'color' in n else CYCLE[i%4]; p=point(n['x'],n['y']); m=limit(label({k:n[k] for k in ('text','math') if k in n} or n['id'],26,2.4,col,18),2.4,.9).move_to(p); w,h=max(1.3,m.width+.4),max(.7,m.height+.3); nodes[n['id']]=(p,w/2,h/2); items.append((n,[Create(RoundedRectangle(width=w,height=h,corner_radius=.14,color=col,stroke_width=4).move_to(p)),FadeIn(m)]))
        for e in v.get('edges',[]):
            (p,pw,ph),(q,qw,qh)=nodes[e['from']],nodes[e['to']]; d=normalize(q-p); edge=lambda w,h:min(w/max(abs(d[0]),1e-9),h/max(abs(d[1]),1e-9))+.06
            if np.linalg.norm(q-p)<=edge(pw,ph)+edge(qw,qh)+.1: continue  # boxes touch: no room for an arrow
            a=arrow(p+d*edge(pw,ph),q-d*edge(qw,qh),COLOR[e.get('color','muted')]); anims=[GrowArrow(a)]
            if 'label' in e: side=np.array([-d[1],d[0],0]); side=side if side[1]>=0 else -side; anims.append(FadeIn(fit(txt(e['label'],22,COLOR[e.get('color','muted')]),2.6).move_to(a.get_center()+side*.28)))
            items.append((e,anims))
        self.show(items)
    def b_quiz(self,v):
        q=limit(label(v['question'],36,11.8,Y,56),11.8,1.8).move_to(point(0,1.5)); self.cue(.03); self.a(Write(q),t=1.4); at=v.get('answer_at',.55)
        bar=Line(point(-3,.1),point(3,.1),color=GRID,stroke_width=8); fill=Line(point(-3,.1),point(3,.1),color=Y,stroke_width=8); self.add(bar); self.a(Create(fill,rate_func=linear),t=max(.5,self.total*at-self.elapsed-.6)); self.a(FadeOut(bar),FadeOut(fill),t=.4)
        rows=limit(VGroup(*[label(a,32,11.4,GREEN if i==0 else FG,60) for i,a in enumerate(v['answer'])]).arrange(DOWN,buff=.35),11.8,3.).move_to(point(0,-1.2)); self.show([(a,[FadeIn(r,shift=UP*.1)]) for a,r in zip(v['answer'],rows)],at,max(at,.88))
    def b_teaser(self,v):
        # Placeholders for the YouTube end screen: "video" on the frame, "link" on each circle.
        links=META.get('links',[])[:2]; vx=-3.3 if links or META.get('author') else 0; vid=RoundedRectangle(width=5.6,height=3.15,corner_radius=.18,color=X,stroke_width=5).move_to(point(vx,-.45)); head=fit(txt(v['next'],36,Y),6.2).next_to(vid,UP,buff=.3); play=Triangle(color=X,fill_opacity=.3,stroke_width=3).scale(.42).rotate(-PI/2).move_to(vid)
        self.cue(.06); self.a(Create(vid),FadeIn(play),t=1.2); self.a(FadeIn(head,shift=UP*.15),t=.8); side=VGroup()
        if META.get('author'): side.add(fit(txt(META['author'],36),5).move_to(point(3.6,head.get_y())))
        for x,(name,url) in zip([3.6] if len(links)==1 else [2.3,4.9],links):
            c=Circle(radius=1.,color=GREEN,stroke_width=5).move_to(point(x,-.15)); side.add(c,VGroup(fit(txt(name,28,GREEN),2.5),fit(txt(url,24),3. if len(links)==1 else 2.5)).arrange(DOWN,buff=.12).next_to(c,DOWN,buff=.25))
        if len(side): self.cue(.35); self.a(FadeIn(side,shift=UP*.1),t=1.)
