#!/usr/bin/env python3
"""Voice-over recorder: teleprompter, takes and take editing in the browser.

    python tools/recorder/server.py            # opens http://127.0.0.1:8790

Standard library only, reachable from this computer only. Takes are kept in
<episode>/voiceover/takes/<scene id>/ (git-ignored), the finished cut goes to
<episode>/voiceover/<scene id>.wav, which is where render.py assemble looks for it.
"""
from __future__ import annotations
import argparse, atexit, hashlib, json, os, re, shutil, subprocess, sys, tempfile, threading, time, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs
HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parents[1]),str(HERE)]
import audio, course, render

STATIC={'/':('index.html','text/html'),'/app.js':('app.js','text/javascript'),'/dsp.js':('dsp.js','text/javascript'),'/worklet.js':('worklet.js','text/javascript'),'/style.css':('style.css','text/css')}
MAX_BODY=512*1024*1024
LOCK=threading.Lock()
TEMP=Path(tempfile.mkdtemp(prefix='recorder-')); atexit.register(shutil.rmtree,TEMP,True)  # full .course files on their way in and out
LISTENING={}  # the running recording: {session id: audio.Listener}

def segments(s):
    """Sentences with a suggested pause after each (see course.sentences), scaled to the time left in the scene."""
    segs=course.sentences(s.voice,s.animation,(s.course.meta if s.course else {}).get('wpm',130))
    total=sum(g['pause'] for g in segs); slack=s.duration-sum(g['speech'] for g in segs)-course.LEAD_TAIL
    scale=min(2.,max(.6,slack/total)) if total else 1
    for g in segs: g.update(pause=round(g['pause']*scale,1),speech=round(g['speech'],2))
    return segs

def takes_dir(s): return s.folder/'voiceover'/'takes'/s.id
def take_files(s): return sorted(p.name for p in takes_dir(s).glob('take_*.wav'))
def clip(s):
    for q in ('final','medium','preview'):
        p=render.clip_path(s,q)
        if p.is_file(): return p

def read_json(p,default):
    try: return json.loads(p.read_text(encoding='utf-8'))
    except FileNotFoundError: return default

def write_atomic(p,data):
    p.parent.mkdir(parents=True,exist_ok=True); tmp=p.with_name(p.name+'.tmp'); tmp.write_bytes(data); os.replace(tmp,p)

def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def is_wav(b): return b[:4]==b'RIFF' and b[8:12]==b'WAVE'

def summary(s):
    chapter=0 if s.folder.parent==s.course.videos else int(s.folder.parent.name[:2])
    heading=re.match(r'#\s+\d\d\s+·\s+(.+)',(s.folder/'scenes.md').read_text(encoding='utf-8'))
    return {'id':s.id,'course':s.course.id,'title':s.title,'duration':s.duration,'episode':s.episode,'episodeTitle':heading[1].strip(),'chapter':chapter,'takes':len(take_files(s)),'voice':s.audio is not None}

def course_info(c): return {'id':c.id,'title':c.meta.get('title') or c.id,'language':c.meta.get('language','de')}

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

    def route(self):
        # Other web pages open in the browser must not be able to reach this server.
        allowed={f'{h}:{self.server.server_port}' for h in ('127.0.0.1','localhost')}
        origin=self.headers.get('Origin')
        if self.headers.get('Host') not in allowed or (origin and origin.removeprefix('http://') not in allowed): return self.error(403,'Forbidden')
        path,_,query=self.path.partition('?'); get=self.command=='GET'
        if get and path in STATIC: name,ctype=STATIC[path]; return self.reply((HERE/name).read_bytes(),ctype=ctype)
        if get and path=='/guide.md': return self.reply((render.HERE/'COURSE_FORMAT.md').read_bytes(),ctype='text/markdown')
        if get and path=='/example.course': return self.reply((render.HERE/'examples/pendulum.course').read_bytes())
        if get and path=='/api/courses': return self.reply([course_info(c) for c in render.courses()])
        if path=='/api/courses' and self.command=='POST':  # a .course file; nothing in it is executed here
            if not (upload:=self.upload()): return
            try:
                with LOCK: c,warnings=render.import_course(upload,'update=1' in query)
            except course.CourseError as e: return self.error(400,'This file cannot be loaded.',problems=e.problems)
            except FileExistsError as e: return self.error(409,str(e))
            finally: upload.unlink(missing_ok=True)
            return self.reply({**course_info(c),'warnings':warnings})
        if get and path=='/api/features': return self.reply(audio.features())
        m=re.fullmatch(r'/api/([a-z0-9][a-z0-9-]*)/(.+)',path)
        try: c=m and render.get_course(m[1])
        except ValueError: c=None
        if not c: return self.error(404,'Not found')
        if get and m[2]=='scenes': return self.reply([summary(s) for s in render.load_scenes(False,c)])
        if get and m[2]=='file': return self.reply(render.export_course(c).encode(),ctype='application/octet-stream')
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
            c=clip(s); return self.reply({**summary(s),'animation':s.animation,'segments':segments(s),'files':take_files(s),'clip':c.parent.parent.name if c else None,'project':read_json(folder/'project.json',None)})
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
            if old and not ours and 'overwrite' not in q: return self.error(409,f'{old.name} already exists and was not made by this recorder.',exists=old.name)
            with LOCK:
                if old and not ours:  # keep the foreign recording, and never leave two files for one scene ID
                    folder.mkdir(parents=True,exist_ok=True); shutil.move(old,folder/f'replaced_{time.strftime("%Y%m%d-%H%M%S")}{old.suffix}')
                write_atomic(target,body); write_atomic(marker,json.dumps({'sha256':hashlib.sha256(body).hexdigest()}).encode())
            return self.reply({'file':target.relative_to(render.ROOT).as_posix()})
        self.error(404,'Not found')

class Server(ThreadingHTTPServer):
    allow_reuse_address=os.name!='nt'  # on Windows this would let two programs share one port

def open_server(port):
    for p in range(port,port+20):
        try: return Server(('127.0.0.1',p),Handler)
        except OSError: print(f'Port {p} is in use, trying the next one.',flush=True)
    sys.exit(f'No free port between {port} and {port+19}. Choose another one with --port.')

def use_venv():
    """Started with a Python without Vosk: run again with the one in .venv, where setup_audio.py installs it."""
    if audio.features()['listen'] is True or os.environ.get('RECORDER_VENV'): return
    for p in (render.ROOT/'.venv/Scripts/python.exe',render.ROOT/'.venv/bin/python'):
        if p.is_file() and p.resolve()!=Path(sys.executable).resolve():
            try: sys.exit(subprocess.run([str(p),*sys.argv],env=os.environ|{'RECORDER_VENV':'1'}).returncode)
            except KeyboardInterrupt: sys.exit(0)

def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('--port',type=int,default=8790); p.add_argument('--no-browser',action='store_true'); a=p.parse_args()
    use_venv()
    if audio.features()['listen'] is True: threading.Thread(target=audio.Listener.load,daemon=True).start()
    server=open_server(a.port); url=f'http://127.0.0.1:{server.server_port}'
    print(f'Recorder: {url}  (Ctrl+C to stop)',flush=True)
    if not a.no_browser: webbrowser.open(url)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
if __name__=='__main__': main()
