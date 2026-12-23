"""Rendering in the background for the app: one job after the other, the scenes of a job side by side, everything can be
stopped. Previews of unsaved scenes run apart from the queue."""
from __future__ import annotations
import itertools, json, queue, shutil, subprocess, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import course as cf, edit, paths, render
QUEUE=queue.Queue(); JOBS=[]; IDS=itertools.count(1); PAUSED=[0.]  # paused until this time, while recording
SPEED={}  # quality -> seconds of work per second of video, measured

class Job:
    def __init__(self,c,scenes,q,force,episodes,lufs,encoder):
        self.id=next(IDS); self.c=c; self.q=q; self.force=force; self.lufs=lufs; self.encoder=encoder; self.control=render.Control(); self.state='waiting'; self.t0=time.time(); self.workers=paths.workers()
        self.scenes=[{'id':s.id,'title':s.title,'seconds':s.duration,'state':'waiting','error':None,'spec':s} for s in scenes]; self.videos=[{'id':e,'state':'waiting','error':None} for e in episodes]
    def info(self):
        left=sum(s['seconds']*(.5 if s['state']=='running' else 1) for s in self.scenes if s['state'] in ('waiting','running')); speed=SPEED.get(self.q)
        return {'id':self.id,'course':self.c.id,'courseTitle':self.c.meta.get('title'),'quality':self.q,'state':self.state,'paused':PAUSED[0]>time.time(),'left':round(left*speed/min(self.workers,max(1,len(self.scenes)))+8*sum(v['state']!='done' for v in self.videos)) if speed and self.state=='running' else None,'scenes':[{k:v for k,v in s.items() if k!='spec'} for s in self.scenes],'videos':self.videos}
    def one(self,s):
        while PAUSED[0]>time.time() and not self.control.stopped: time.sleep(.5)
        if self.control.stopped: s['state']='stopped'; return
        render.CONTROL.now=self.control; s['state']='running'
        try:
            t=render.render(s['spec'],self.q,force=self.force); s['state']='done'
            if t: SPEED[self.q]=(SPEED.get(self.q,t/s['seconds'])+t/s['seconds'])/2
        except render.Cancelled: s['state']='stopped'
        except Exception as e: s['state']='error'; s['error']=str(e) or type(e).__name__
        finally: render.CONTROL.now=None
    def run(self):
        if self.control.stopped: return
        self.state='running'
        with ThreadPoolExecutor(self.workers) as pool: list(pool.map(self.one,self.scenes))
        render.CONTROL.now=self.control
        for v in self.videos:
            if self.control.stopped: v['state']='stopped'; continue
            group=[s for s in render.load_scenes(False,self.c) if s.episode==v['id']]; bad=[s['id'] for s in self.scenes if s['state']=='error' and s['id'] in {x.id for x in group}|{self.c.intro}]
            if bad: v.update(state='error',error=f'Not made, because {", ".join(bad)} failed.'); continue
            v['state']='running'
            try: render.assemble(group,self.q,encoder=self.encoder,voice_lufs=self.lufs); v['state']='done'
            except render.Cancelled: v['state']='stopped'
            except subprocess.CalledProcessError as e: v.update(state='error',error=(e.output or str(e))[-600:])
            except Exception as e: v.update(state='error',error=str(e) or type(e).__name__)
        render.CONTROL.now=None

def loop():
    while True:
        job=QUEUE.get()
        try: job.run()
        except Exception as e: job.error=str(e)
        job.state='stopped' if job.control.stopped else 'error' if any(x['state']=='error' for x in job.scenes+job.videos) else 'done'
threading.Thread(target=loop,daemon=True).start()

def active(): return [j for j in JOBS if j.state in ('waiting','running')]
def start(c,b):
    """b: scenes (ids) and episodes to make videos of; quality; force. Scenes that are up to date take no time."""
    q=b.get('quality','final'); every={s.id:s for s in render.load_scenes(False,c)}; episodes=[e for e in b.get('episodes',[]) if any(s.episode==e for s in every.values())]
    if q not in render.QUALITY: raise ValueError('Unknown quality')
    ids=[i for i in b.get('scenes',[]) if i in every]; ids+=[i for i,s in every.items() if s.episode in episodes and i not in ids]
    if c.intro in every and any(e!=c.intro[:2] for e in episodes) and c.intro not in ids: ids.insert(0,c.intro)
    if not ids: raise ValueError('There is nothing to render.')
    job=Job(c,[every[i] for i in ids],q,bool(b.get('force')),episodes,b.get('lufs'),b.get('encoder','x264')); JOBS.append(job); del JOBS[:-20]; QUEUE.put(job); return job
def stop(number):
    for j in JOBS:
        if j.id==number: j.control.stop(); j.state='stopped' if j.state=='waiting' else j.state
def stop_all():
    for j in active(): j.control.stop()
    if PREVIEW[0]: PREVIEW[0].stop()

def status(c,q):
    """What is there and what is outdated, for the overview."""
    scenes=render.load_scenes(False,c); out={'scenes':{},'videos':{},'log':{}}
    for s in scenes: out['scenes'][s.id]={'clip':render.clip_state(s,q),'voice':edit.voice_state(s)}
    for e in dict.fromkeys(s.episode for s in scenes):
        p=c.out/q/e/f'{e}_complete.mp4'
        if not p.is_file(): out['videos'][e]={'state':'none'}; continue
        t=p.stat().st_mtime; group=[s for s in scenes if s.episode==e or (s.id==c.intro and e!=c.intro[:2])]; newer=lambda f:f and f.is_file() and f.stat().st_mtime>t+1
        old=any(out['scenes'][s.id]['clip']=='old' or newer(render.clip_path(s,q)) or newer(s.audio) or newer(s.folder/'music'/f'{s.id}.wav') for s in group); out['videos'][e]={'state':'old' if old else 'ok','size':p.stat().st_size,'time':t}
    return out

# ---------- preview of the scene in the editor, saved or not ----------
PREVIEW=[None]; PREVIEW_LOCK=threading.Lock()
def preview(c,sid,body,folder,still=True):
    """Render the editor's version of a scene in a temporary folder. Returns (picture or video, seconds). A new preview stops the last one."""
    control=render.Control()
    with PREVIEW_LOCK:
        if PREVIEW[0]: PREVIEW[0].stop()
        PREVIEW[0]=control
    d=edit.doc(c); edit.merged(d,sid,body); d,_=cf.load(cf.dump(d)); _,s=edit.scene_of(d,sid); base=Path(folder)/f'preview-{time.time_ns()}'; engine=base/'engine'; engine.mkdir(parents=True)
    for name,code in d['python'].items(): (engine/name).write_text(code,encoding='utf-8')
    own=isinstance(s['visual'],str); spec=base/'visual.json'; spec.write_text('' if own else json.dumps(s['visual']),encoding='utf-8')
    values={'COURSE_VISUAL':s['visual'] if own else 'builtin','COURSE_TITLE':s['title'],'COURSE_ID':sid,'COURSE_DURATION':str(s['duration']),'COURSE_META':str(c.base/'course.json'),'COURSE_VISUALS':str(engine),'COURSE_SPEC':str(spec)}
    render.CONTROL.now=control; t=time.time()
    try: made=render.manim(values,'preview',base/'media',sid,base/'log.txt',still=still)
    except RuntimeError as e: e.log=(base/'log.txt').read_text(encoding='utf-8',errors='replace')[-20000:] if (base/'log.txt').is_file() else ''; raise
    finally: render.CONTROL.now=None
    for old in sorted(Path(folder).glob('preview-*'))[:-3]: shutil.rmtree(old,ignore_errors=True)
    return made,time.time()-t
