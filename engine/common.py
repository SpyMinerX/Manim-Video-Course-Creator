"""Colours, drawing helpers and course data for all visuals (see DESIGN.md). Loaded courses rely on these names: do not remove any."""
import json, math, os
from pathlib import Path
import numpy as np
from manim import *

BG='#101820'; FG='#E9F0F5'; MUTED='#9CAFBF'; X='#58B8E8'; Y='#FFCF66'; Z='#E98491'; GREEN='#67D9AB'; GRID='#344958'
config.background_color=BG
META=json.loads(Path(os.environ['COURSE_META']).read_text(encoding='utf-8')) if 'COURSE_META' in os.environ else {}  # course.json: title, author, footer, links …
SITE_LINKS=[tuple(l) for l in META.get('links',[])]  # end screen: (label, address as displayed), max. 2

def spyminer_logo(width=1.0, color=BLACK):
    """SpyMiner logo: closed bow-tie path TL -> BR -> TR -> BL with a thick stroke and round outer corners.
    Built at its final size because stroke width (1 unit = 100) does not scale with the mobject."""
    t=.11*width; w=width/2-t/2; h=.36*width-t/2
    return Polygon(point(-w,h),point(w,-h),point(w,h),point(-w,-h),color=color,stroke_width=t*100,joint_type=LineJointType.ROUND)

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
