#!/usr/bin/env python3
"""The app: a page in the browser and this local server. Start it with: python main.py

Standard library only, reachable from this computer only. Everything a course consists of is in courses/<id>/. Takes are
kept in <episode>/voiceover/takes/<scene id>/, the finished cut goes to <episode>/voiceover/<scene id>.wav.
"""
from __future__ import annotations
import argparse, atexit, functools, hashlib, json, os, re, shutil, socketserver, subprocess, sys, tempfile, threading, time, urllib.request, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs
SOURCE=Path(__file__).resolve().parent
sys.path[:0]=[str(SOURCE.parent),str(SOURCE)]
import audio, course, edit, files, jobs, paths, render, update
HERE=paths.HERE/'app'

STATIC={'/':('index.html','text/html'),'/app.js':('app.js','text/javascript'),'/write.js':('write.js','text/javascript'),'/files.js':('files.js','text/javascript'),'/timeline.js':('timeline.js','text/javascript'),'/menu.js':('menu.js','text/javascript'),'/make.js':('make.js','text/javascript'),'/update.js':('update.js','text/javascript'),'/dsp.js':('dsp.js','text/javascript'),'/worklet.js':('worklet.js','text/javascript'),'/style.css':('style.css','text/css')}
MAX_BODY=512*1024*1024
LOCK=threading.Lock()
TEMP=paths.long(tempfile.mkdtemp(prefix='recorder-')); atexit.register(shutil.rmtree,TEMP,True)  # full .course files on their way in and out
SEEN=[time.time(),False]  # last sign of life of the page, page closed
PICKED={}  # files the user picked in a dialog and has to answer a question about: {number: path}
LISTENING={}  # the running recording: {session id: audio.Listener}

def segments(s):
    """Sentences with a suggested pause after each (see course.sentences), scaled to the time left in the scene."""
    return scaled(course.sentences(s.voice,s.animation,(s.course.meta if s.course else {}).get('wpm',130)),s.duration)
def scaled(segs,duration):
    total=sum(g['pause'] for g in segs); slack=duration-sum(g['speech'] for g in segs)-course.LEAD_TAIL
    scale=min(2.,max(.6,slack/total)) if total else 1
    for g in segs: g.update(pause=round(g['pause']*scale,1),speech=round(g['speech'],2))
    return segs

def timing(voice,animation,wpm,duration=None):
    """Estimated length of a text, and its lines with reading time and pause. The page places them (planOf in app.js)."""
    seconds=course.estimate(voice,animation,wpm); return {'seconds':seconds,'lines':scaled(course.sentences(voice,animation,wpm),duration or seconds)}

def takes_dir(s): return s.folder/'voiceover'/'takes'/s.id
def take_files(s): return sorted(p.name for p in takes_dir(s).glob('take_*.wav'))
def clip(s):
    """The clip to show: the best quality that is up to date, else the newest."""
    found=[render.clip_path(s,q) for q in ('final','medium','preview') if render.clip_state(s,q)=='ok']
    return found[0] if found else max((p for q in render.QUALITY if (p:=render.clip_path(s,q)).is_file()),key=lambda p:p.stat().st_mtime,default=None)

def read_json(p,default):
    try: return json.loads(p.read_text(encoding='utf-8'))
    except FileNotFoundError: return default

def write_atomic(p,data):
    p.parent.mkdir(parents=True,exist_ok=True); tmp=p.with_name(p.name+'.tmp'); tmp.write_bytes(data); os.replace(tmp,p)

def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def is_wav(b): return b[:4]==b'RIFF' and b[8:12]==b'WAVE'

@functools.lru_cache(maxsize=256)
def episode_title(path,mtime): return re.match(r'#\s+\d\d\s+·\s+(.+)',Path(path).read_text(encoding='utf-8'))[1].strip()
def summary(s):
    chapter=0 if s.folder.parent==s.course.videos else int(s.folder.parent.name[:2])
    md=f'{s.folder}/scenes.md'; states={render.clip_state(s,q) for q in render.QUALITY}
    return {'id':s.id,'course':s.course.id,'title':s.title,'duration':s.duration,'episode':s.episode,'episodeTitle':episode_title(md,os.stat(md).st_mtime_ns),'chapter':chapter,'takes':len(take_files(s)),'voice':edit.voice_state(s),'clip':'ok' if 'ok' in states else 'old' if 'old' in states else 'none'}

def course_info(c): d=files.linked(c); return {'id':c.id,'title':c.meta.get('title') or c.id,'language':c.meta.get('language','de'),'episodes':sum(1 for _ in c.videos.rglob('scenes.md')),'file':str(d['path']) if d else None}
def opened(path,how=None,remember=True):
    """Answer after a course file was read. Without remember the file is only a copy the browser sent."""
    try:
        with LOCK: c,notes,ours=files.load(path,how); remember and ours and files.link(c,path,course.is_full(path))
    except files.Differs as e: return {'ask':str(e),'id':e.course.id,'title':e.course.meta.get('title') or e.course.id}
    return {**course_info(c),'warnings':notes}

class Handler(BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'; disable_nagle_algorithm=True
    def log_message(self,*a): pass
    def reply(self,data,status=200,ctype='application/json'):
        if not isinstance(data,bytes): data=json.dumps(data,ensure_ascii=False).encode()
        self.send_response(status); self.send_header('Content-Type',ctype+('; charset=utf-8' if ctype.startswith(('text','application/json')) else ''))
        self.send_header('Content-Length',str(len(data))); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(data)
    def error(self,status,message,**extra): self.close_connection=True; self.reply({'error':message,**extra},status)
    def send_file(self,p,ctype):
        size=p.stat().st_size; a,b,status=0,size-1,200
        m=re.fullmatch(r'bytes=(\d+)-(\d*)',self.headers.get('Range',''))  # video seeking needs ranges
        if m and int(m[1])<size: a=int(m[1]); b=min(int(m[2] or b),b); status=206
        self.send_response(status); self.send_header('Content-Type',ctype); self.send_header('Accept-Ranges','bytes'); self.send_header('Cache-Control','no-store')
        if status==206: self.send_header('Content-Range',f'bytes {a}-{b}/{size}')
        self.send_header('Content-Length',str(b-a+1)); self.end_headers()
        with p.open('rb') as f:
            f.seek(a); left=b-a+1
            while left>0 and (chunk:=f.read(min(left,1<<18))): self.wfile.write(chunk); left-=len(chunk)
    def handle_any(self):
        try: self.route()
        except (ConnectionError,TimeoutError): self.close_connection=True
        except edit.Conflict as e: self.error(409,str(e),conflict=True)
        except course.CourseError as e: self.error(400,'Please correct this first.',problems=e.problems)
        except (ValueError,RuntimeError) as e: self.error(400,str(e),log=getattr(e,'log',None))
        except Exception as e:
            print(f'{self.command} {self.path}: {type(e).__name__}: {e}',file=sys.stderr)
            try: self.error(500,f'{type(e).__name__}: {e}')
            except OSError: pass
    do_GET=do_POST=do_PUT=do_DELETE=handle_any

    def body(self):
        size=int(self.headers.get('Content-Length') or 0)
        if not 0<size<=MAX_BODY: return self.error(413,'Empty or too large')
        data=self.rfile.read(size)
        return data if len(data)==size else self.error(400,'Incomplete upload')

    def upload(self):
        """Body -> temporary file, for files that are too large for the memory."""
        left=int(self.headers.get('Content-Length') or 0)
        if left<=0: return self.error(413,'Empty file')
        if left>shutil.disk_usage(TEMP).free-500*1024*1024: return self.error(507,'Not enough disk space for this file.')
        fd,name=tempfile.mkstemp(dir=TEMP); p=Path(name)
        try:
            with open(fd,'wb') as f:
                while left>0 and (chunk:=self.rfile.read(min(left,1<<20))): f.write(chunk); left-=len(chunk)
        except BaseException: p.unlink(missing_ok=True); raise
        if left: p.unlink(); return self.error(400,'Incomplete upload')
        return p

    def save_file(self,c,b):
        """Into the file of the course, or into one the user picks ('as', or when there is none yet)."""
        d=files.linked(c); full=b.get('full')
        if b.get('as') or not d:
            if full is None: return self.reply({'choose':True})
            try: path=files.ask(True,f'{c.id}{"-full" if full else ""}.course',str(d['path'].parent) if d and d['path'].parent.is_dir() else None)
            except files.NoDialog as e: return self.reply({'nodialog':str(e)})
            if not path: return self.reply({'cancelled':True})
        else:
            path=d['path']; full=d['full']
            if not path.parent.is_dir(): return self.reply({'choose':True,'gone':str(path)})
            if path.is_file() and files.stat(path)!=d['stat'] and not b.get('force'): return self.reply({'changed':path.name})
        try:
            with LOCK: count=files.save(c,path,full)
        except OSError as e: raise RuntimeError(f'“{path.name}” could not be written: {e.strerror or e}. The old file is unchanged, and your work is kept on this computer.') from None
        return self.reply({**files.state(c),'count':count})

    def route(self):
        # Other web pages open in the browser must not be able to reach this server.
        allowed={f'{h}:{self.server.server_port}' for h in ('127.0.0.1','localhost')}
        origin=self.headers.get('Origin')
        if self.headers.get('Host') not in allowed or (origin and origin.removeprefix('http://') not in allowed): return self.error(403,'Forbidden')
        path,_,query=self.path.partition('?'); get=self.command=='GET'
        if get and path in STATIC:
            if path=='/': update.OPENED.set()
            name,ctype=STATIC[path]; return self.reply((HERE/name).read_bytes(),ctype=ctype)
        if get and path=='/guide.md': return self.reply((paths.HERE/'COURSE_FORMAT.md').read_bytes(),ctype='text/markdown')
        if get and path=='/example.course': return self.reply((paths.HERE/'examples/pendulum.course').read_bytes())
        if get and path=='/api/courses': return self.reply([course_info(c) for c in render.courses()])
        if path=='/api/courses' and self.command=='POST':  # a .course file; nothing in it is executed here
            if not (upload:=self.upload()): return
            try: return self.reply(opened(upload,(parse_qs(query).get('how') or [None])[0],False))
            except course.CourseError as e: return self.error(400,'This file cannot be loaded.',problems=e.problems)
            finally: upload.unlink(missing_ok=True)
        if path=='/api/open' and self.command=='POST':  # with the dialog of the system; "again": the answer to a question about that file
            if not (body:=self.body()): return
            b=json.loads(body)
            if 'again' in b: found=PICKED.get(b['again'])
            else:
                try: found=files.ask()
                except files.NoDialog as e: return self.reply({'nodialog':str(e)})
            if not found: return self.reply({'cancelled':True})
            try: r=opened(found,b.get('how'))
            except course.CourseError as e: return self.error(400,'This file cannot be loaded.',problems=e.problems)
            except OSError as e: raise RuntimeError(f'The file cannot be read: {e.strerror or e}') from None
            if 'ask' in r: PICKED.clear(); key=str(time.time_ns()); PICKED[key]=found; r['again']=key
            return self.reply(r)
        if get and path=='/api/features': return self.reply({**audio.features(),'app':paths.FROZEN,'browser':in_browser(),'workers':paths.workers(),'schema':{k:course.schema(v) for k,v in course.VISUALS.items()}})
        if get and path=='/api/alive': return self.reply({'ok':True})  # asked by the window itself, says nothing about the page
        if self.command=='POST' and path=='/api/window':
            if not (body:=self.body()): return
            in_browser(bool(json.loads(body).get('browser'))); return self.reply({'ok':True})
        if get and path=='/api/ping': SEEN[:]=[time.time(),False]; return self.reply({'app':'video-course-creator'})
        if self.command=='POST' and path=='/api/bye': SEEN[1]=True; self.body(); return self.reply({'ok':True})
        if get and path=='/api/update': return self.reply(update.info())
        if self.command=='POST' and (n:=re.fullmatch(r'/api/update/(check|download|install|auto)',path)):
            self.body(); return self.reply(update_step(self.server,n[1],'on=1' in query))
        if get and path=='/api/jobs': SEEN[:]=[time.time(),False]; return self.reply([j.info() for j in reversed(jobs.JOBS)])
        if self.command=='POST' and path=='/api/jobs/pause': jobs.PAUSED[0]=time.time()+900 if 'on=1' in query else 0; self.body(); return self.reply({'ok':True})
        if self.command=='POST' and (n:=re.fullmatch(r'/api/jobs/(\d+)/stop',path)): self.body(); jobs.stop(int(n[1])); return self.reply({'ok':True})
        if self.command=='POST' and path=='/api/preview/stop': self.body(); jobs.PREVIEW[0] and jobs.PREVIEW[0].stop(); return self.reply({'ok':True})
        if self.command=='POST' and path=='/api/new':
            if not (body:=self.body()): return
            with LOCK: return self.reply(course_info(edit.create(json.loads(body))))
        if get and (n:=re.fullmatch(r'/preview/(preview-\d+)/(\d\d_\d\d\.(png|mp4))',path)):
            found=next(iter((TEMP/n[1]).rglob(n[2])),None); return self.send_file(found,'image/png' if n[3]=='png' else 'video/mp4') if found else self.error(404,'Not found')
        m=re.fullmatch(r'/api/([a-z0-9][a-z0-9-]*)/(.+)',path)
        try: c=m and render.get_course(m[1])
        except ValueError: c=None
        if not c: return self.error(404,'Not found')
        if get and m[2]=='scenes': return self.reply([summary(s) for s in render.load_scenes(False,c)])
        if get and m[2]=='file': return self.reply(render.export_course(c).encode(),ctype='application/octet-stream')
        if get and m[2]=='outline': return self.reply({**edit.outline(c),'trusted':edit.trusted(c)})
        if get and m[2]=='file-state': return self.reply(files.state(c))
        if get and m[2]=='status': return self.reply(jobs.status(c,(parse_qs(query).get('q') or ['final'])[0]))
        if get and (n:=re.fullmatch(r'method/([a-z0-9_]+)',m[2])) and (x:=edit.methods(edit.doc(c)['python']).get(n[1])): return self.reply({'source':x['source'],'file':x['file']})
        if get and (n:=re.fullmatch(r'python/([a-z][a-z0-9_]*\.py)',m[2])) and (c.visuals/n[1]).is_file(): return self.reply({'text':(c.visuals/n[1]).read_text(encoding='utf-8')})
        if get and (n:=re.fullmatch(r'log/(preview|medium|final)/(\d\d_\d\d)',m[2])):
            p=c.work/n[1]/f'{n[2]}.log'; return self.reply({'log':p.read_text(encoding='utf-8',errors='replace')[-20000:] if p.is_file() else ''})
        if get and (n:=re.fullmatch(r'video/(preview|medium|final)/(\d\d)',m[2])) and (p:=c.out/n[1]/n[2]/f'{n[2]}_complete.mp4').is_file(): return self.send_file(p,'video/mp4')
        if self.command=='POST' and (n:=re.fullmatch(r'change/([a-z_]+)',m[2])):
            if not (body:=self.body()): return
            with LOCK: return self.reply({'open':edit.change(c,n[1],json.loads(body))})
        if self.command=='POST' and m[2] in ('render','show','trust','estimate','cues','save-file') or self.command=='POST' and (n:=re.fullmatch(r'(save|preview)/(\d\d_\d\d)',m[2])):
            if not (body:=self.body()): return
            b=json.loads(body)
            if m[2]=='estimate': return self.reply(timing(b['voice'],b['animation'],c.meta.get('wpm',150),b.get('duration')))
            if m[2]=='cues': return self.reply(edit.cues(edit.doc(c)['python'],b['source']))
            if m[2]=='save-file': return self.save_file(c,b)
            if m[2]=='trust': edit.trust(c); return self.reply({'ok':True})
            if m[2]=='show': return self.reply({'ok':show(c.out/b['quality']/b['episode'])})
            if m[2]!='render' and n[1]=='save':
                with LOCK: edit.save_scene(c,n[2],b); return self.reply(edit.scene_info(c,n[2]))
            if not edit.trusted(c): return self.error(403,'This course contains its own Python code.',trust=True)
            if m[2]=='render': return self.reply({'job':jobs.start(c,b).id})
            try: made,t=jobs.preview(c,n[2],b,TEMP,b.get('still',True))
            except render.Cancelled: return self.reply({'stopped':True})
            return self.reply({'url':f'/preview/{made.relative_to(TEMP).parts[0]}/{made.name}','seconds':round(t,1)})
        if self.command=='POST' and m[2]=='full':  # build the file first, then the browser downloads it straight to disk
            for p in TEMP.glob('*-full.course'):
                try: p.unlink()
                except OSError: pass  # still being downloaded
            name=f'{c.id}-{time.time_ns()}-full.course'
            with LOCK: count=course.save_full(c,TEMP/name)
            return self.reply({'file':name,'count':count,'size':(TEMP/name).stat().st_size})
        if get and (f:=re.fullmatch(r'full/([a-z0-9-]+-full\.course)',m[2])) and (TEMP/f[1]).is_file(): return self.send_file(TEMP/f[1],'application/octet-stream')
        m=re.fullmatch(r'(scene|project|take|export|clip|listen|restore)/(\d\d_\d\d)(?:/((?:\d{8}-\d{6}_)?take_\d{3}\.wav))?',m[2])
        s=m and next((x for x in render.load_scenes(False,c) if x.id==m[2]),None)
        if not s: return self.error(404,'Not found')
        kind,name=m[1],m[3]; folder=takes_dir(s); q={k:v[0] for k,v in parse_qs(query).items()}
        if get and kind=='scene':
            c=clip(s); return self.reply({**summary(s),'animation':s.animation,'segments':segments(s),'files':take_files(s),'clip':f'{c.parent.parent.name}-{c.stat().st_mtime_ns}' if c else None,'clipOld':bool(c) and render.clip_state(s,c.parent.parent.name)=='old','voiceState':edit.voice_state(s),'editor':edit.scene_info(s.course,s.id),'project':read_json(folder/'project.json',None)})
        if get and kind=='clip' and (c:=clip(s)): return self.send_file(c,'video/mp4')
        if get and kind=='take' and name and (folder/name).is_file():
            return self.send_file(audio.clean(folder/name,q['clean'],s.course.meta.get('language','de')) if q.get('clean') in audio.STRENGTH else folder/name,'audio/wav')
        if self.command=='DELETE' and kind=='take' and name and (folder/name).is_file():
            with LOCK:
                trash=folder/'deleted'; trash.mkdir(exist_ok=True); gone=f'{time.strftime("%Y%m%d-%H%M%S")}_{name}'; os.replace(folder/name,trash/gone)
                for c in audio.STRENGTH: (folder/'clean'/c/name).unlink(missing_ok=True)  # can be made again
            return self.reply({'deleted':gone})
        if self.command not in ('POST','PUT'): return self.error(404,'Not found')
        if kind=='restore' and name and (folder/'deleted'/name).is_file():
            with LOCK:
                back=folder/name[-12:]
                if back.exists(): return self.error(409,f'{back.name} exists')
                os.replace(folder/'deleted'/name,back)
            return self.reply({'file':back.name})
        if not (body:=self.body()): return
        if kind=='project':
            json.loads(body)
            with LOCK: write_atomic(folder/'project.json',body)
            return self.reply({'ok':True})
        if kind=='listen':  # next piece of the running recording; the page sends them one after the other
            session=q['session']
            if session not in LISTENING: LISTENING.clear(); LISTENING[session]=audio.Listener()
            ear=LISTENING[session]; ear.feed(body)
            if q.get('end'): del LISTENING[session]; return self.reply({'words':ear.finish()})
            segs=segments(s); return self.reply(ear.check(segs[int(q['line'])]['text'],float(q['since'])))
        if not is_wav(body): return self.error(400,'Not a WAV file')
        if kind=='take':
            with LOCK:  # numbers are never reused, not even those of deleted takes
                used=[int(re.search(r'take_(\d{3})',p.name)[1]) for p in folder.glob('take_*.wav')]
                deleted=[int(re.search(r'take_(\d{3})',p.name)[1]) for p in (folder/'deleted').glob('*_take_*.wav')]
                name=f'take_{max(used+deleted,default=0)+1:03d}.wav'; write_atomic(folder/name,body)
            return self.reply({'file':name})
        if kind=='export':
            target=s.folder/'voiceover'/f'{s.id}.wav'; marker=folder/'export.json'; old=s.audio
            ours=old==target and read_json(marker,{}).get('sha256')==digest(target)
            if old and not ours and 'overwrite' not in q: return self.error(409,f'{old.name} already exists and was not made in this app.',exists=old.name)
            with LOCK:
                if old and not ours:  # keep the foreign recording, and never leave two files for one scene ID
                    folder.mkdir(parents=True,exist_ok=True); shutil.move(old,folder/f'replaced_{time.strftime("%Y%m%d-%H%M%S")}{old.suffix}')
                write_atomic(target,body); write_atomic(marker,json.dumps({'sha256':hashlib.sha256(body).hexdigest(),'text':s.voice}).encode())
            return self.reply({'file':target.relative_to(render.ROOT).as_posix()})
        self.error(404,'Not found')

def show(folder):
    """Open a folder in the file manager."""
    if not folder.is_dir(): return False
    if paths.WINDOWS: os.startfile(folder)
    else: subprocess.Popen(['open' if sys.platform=='darwin' else 'xdg-open',str(folder)])
    return True

def update_step(server,step,on):
    if step=='auto': update.set_auto(on)
    if step=='check' or step=='auto' and on:
        try: update.check()
        except (OSError,ValueError) as e: raise RuntimeError(f'GitHub cannot be reached: {e}') from None
    if step=='download' or step in ('check','auto') and update.settings()['auto']: threading.Thread(target=update.download,daemon=True).start()
    if step=='install':
        if jobs.active(): raise RuntimeError('Videos are still being rendered. Install the update when they are finished.')
        if update.install(): threading.Timer(.5,server.shutdown).start()  # the answer goes out first
    return update.info()

class Server(ThreadingHTTPServer):
    allow_reuse_address=os.name!='nt'  # on Windows this would let two programs share one port
    def server_bind(self):  # without the search for the computer's name: macOS would ask for access to the local network
        socketserver.TCPServer.server_bind(self); self.server_name,self.server_port=self.server_address[:2]

def open_server(port):
    for p in range(port,port+20):
        try: return Server(('127.0.0.1',p),Handler)
        except OSError: print(f'Port {p} is in use, trying the next one.',flush=True)
    sys.exit(f'No free port between {port} and {port+19}. Choose another one with --port.')

def use_venv():
    """Started with a Python without Vosk: run again with the one in .venv, where setup_audio.py installs it."""
    if paths.FROZEN or audio.features()['listen'] is True or os.environ.get('RECORDER_VENV'): return
    for p in (paths.HERE/'.venv/Scripts/python.exe',paths.HERE/'.venv/bin/python'):
        if p.is_file() and p.resolve()!=Path(sys.executable).resolve():
            try: sys.exit(subprocess.run([str(p),*sys.argv],env=os.environ|{'RECORDER_VENV':'1'}).returncode)
            except KeyboardInterrupt: sys.exit(0)

def in_browser(on=None):
    """Has the user chosen the browser instead of the window of the app? With on: remember the choice."""
    p=paths.ROOT/'.cache/browser'
    if on is None: return p.is_file()
    if on: p.touch(); open_browser(f"http://127.0.0.1:{(paths.ROOT/'.cache/port').read_text()}")
    else: p.unlink(missing_ok=True)

def open_window(url):
    """The window of the app, until it is closed. Without a web view in the system, or if the user wants it: the browser."""
    if not in_browser():
        try: import window; return window.show(url)
        except Exception as e: print(f'No window of its own: {type(e).__name__}: {e}',file=sys.stderr,flush=True)
    open_browser(url)

def open_browser(url):
    """Edge or Chrome as a window of its own with its own settings, else a tab in the default browser."""
    if paths.WINDOWS: places=[Path(os.environ.get(v,'C:/'))/p for p in ('Google/Chrome/Application/chrome.exe','Microsoft/Edge/Application/msedge.exe') for v in ('ProgramFiles','ProgramFiles(x86)','LocalAppData')]
    elif sys.platform=='darwin': places=[Path(r)/f'Applications/{n}.app' for r in ('/',Path.home()) for n in ('Google Chrome','Microsoft Edge','Chromium')]
    else: places=[Path(p) for n in ('google-chrome','chromium','microsoft-edge') if (p:=shutil.which(n))]
    for p in places:
        if p.exists():
            start=['open','-na',str(p),'--args'] if sys.platform=='darwin' else [str(p)]  # started by macOS itself, so that the browser asks for the microphone in its own name
            try: subprocess.Popen([*start,f'--app={url}',f'--user-data-dir={paths.ROOT/".cache/window"}','--no-first-run','--no-default-browser-check','--window-size=1500,940'],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); return
            except OSError: pass
    webbrowser.open(url)

def running():
    """Address of an app that is already open with the same data, else None."""
    try:
        port=int((paths.ROOT/'.cache/port').read_text())
        with urllib.request.urlopen(f'http://127.0.0.1:{port}/api/ping',timeout=2) as r: return f'http://127.0.0.1:{port}' if json.loads(r.read()).get('app')=='video-course-creator' else None
    except (OSError,ValueError): return None

def close_with_window(server):
    """End the program when its window is closed, but finish rendering first."""
    last=SEEN[0]; quiet=0  # seconds without a sign of life, counted here so that a sleeping computer does not end the program
    while True:
        time.sleep(2); quiet=0 if SEEN[0]!=last else quiet+2; last=SEEN[0]
        if quiet>(75 if SEEN[1] else 900) and not jobs.active(): server.shutdown(); return

def in_window(port):
    """The server runs as a program of its own: it finishes rendering when the window is closed, and the window can be opened again meanwhile."""
    if not (url:=running()):
        start=[sys.executable] if paths.FROZEN else [sys.executable,str(paths.HERE/'main.py')]; quiet={k:subprocess.DEVNULL for k in ('stdin','stdout','stderr')}
        p=subprocess.Popen([*start,'--serve','--port',str(port)],**quiet,**({'creationflags':subprocess.CREATE_NO_WINDOW|subprocess.CREATE_NEW_PROCESS_GROUP} if paths.WINDOWS else {'start_new_session':True}))
        for _ in range(600):
            if (url:=running()) or p.poll() is not None: break
            time.sleep(.1)
        if not url: sys.exit(f'The app did not start. See {paths.ROOT/".cache/app.log"}')
    open_window(url)

def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('--port',type=int,default=8790); p.add_argument('--no-browser',action='store_true',help='only start the server'); p.add_argument('--serve',action='store_true',help=argparse.SUPPRESS); p.add_argument('--check-window',help=argparse.SUPPRESS); p.add_argument('--window',action='store_true',help='open as a window and end when it is closed (always on in the packaged app)'); a=p.parse_args()
    use_venv(); (paths.ROOT/'.cache').mkdir(parents=True,exist_ok=True); window=(a.window or paths.FROZEN) and not a.no_browser and not a.serve
    if paths.FROZEN: sys.stdout=sys.stderr=open(paths.ROOT/'.cache'/('window.log' if window or a.check_window else 'app.log'),'w',encoding='utf-8',buffering=1)
    if a.check_window: import window as w; return w.check(running(),a.check_window)
    if window: return in_window(a.port)
    if audio.features()['listen'] is True: threading.Thread(target=audio.Listener.load,daemon=True).start()
    server=open_server(a.port); url=f'http://127.0.0.1:{server.server_port}'; (paths.ROOT/'.cache/port').write_text(str(server.server_port))
    print(f'Video Course Creator: {url}  (Ctrl+C to stop)',flush=True)
    if update.version() and not a.no_browser: threading.Thread(target=update.watch,daemon=True).start()
    if a.serve: SEEN[0]=time.time(); threading.Thread(target=close_with_window,args=(server,),daemon=True).start()
    elif not a.no_browser: webbrowser.open(url)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: jobs.stop_all()
if __name__=='__main__': main()
