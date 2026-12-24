#!/usr/bin/env python3
"""Course CLI: load, check, render and assemble. Python standard library; Manim and FFmpeg are external tools."""
from __future__ import annotations
import argparse, csv, functools, hashlib, json, os, re, shutil, signal, subprocess, sys, tempfile, threading, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from pathlib import Path
import course as coursefile, paths
ROOT=paths.ROOT; ENGINE=paths.HERE/'engine/scenes.py'
QUALITY={'preview':'-ql','medium':'-qm','final':'-qh'}

@dataclass(frozen=True)
class Course:
    """A loaded course: courses/<id>/ with course.json, videos/, engine/ (own animations), renders/ and .work/."""
    id: str; base: Path; meta: dict = field(hash=False,compare=False)
    videos=property(lambda self:self.base/'videos'); visuals=property(lambda self:self.base/'engine'); out=property(lambda self:self.base/'renders'); work=property(lambda self:self.base/'.work')
    intro=property(lambda self:self.meta.get('intro'))

def get_course(cid=None):
    """Without an id: the only loaded course."""
    if not cid:
        ids=[c.id for c in courses()]
        if not ids: raise ValueError('No course loaded yet. Load one with: python render.py import FILE.course')
        if len(ids)>1: raise ValueError(f'Several courses are loaded. Choose one with --course: {", ".join(ids)}')
        cid=ids[0]
    base=ROOT/'courses'/cid
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]*',cid) or not (base/'course.json').is_file(): raise ValueError(f'Unknown course {cid}. Load it with: python render.py import FILE.course')
    return Course(cid,base,coursefile.meta(base))
def courses(): return [get_course(p.parent.name) for p in sorted((ROOT/'courses').glob('*/course.json'))]

@dataclass(frozen=True)
class SceneSpec:
    id: str; title: str; duration: int; visual: str; voice: str; animation: str; episode: str; folder: Path; course: Course
    @property
    def spec(self): return self.folder/'visuals'/f'{self.id}.json'  # data of a built-in visual
    @property
    def audio(self):
        base=f'{self.folder}/voiceover/{self.id}'
        for suffix in ('.wav','.flac','.m4a','.mp3'):
            if os.path.isfile(base+suffix): return Path(base+suffix)
        return None

def load_scenes(strict,course):
    all_scenes=[]
    for md in sorted(course.videos.rglob('scenes.md')):
        try: all_scenes+=parse_scenes(md,course)
        except ValueError as e:
            if strict: raise
            print(f'WARNING: skipping {md}: {e}',file=sys.stderr)
    if len({s.id for s in all_scenes})!=len(all_scenes): raise ValueError('Duplicate scene ID')
    return all_scenes

def parse_scenes(md,course):
        all_scenes=[]
        raw=md.read_text(encoding='utf-8'); ep=re.match(r'#\s+(\d\d)\s+·\s+(.+)',raw)
        if not ep: raise ValueError(f'Invalid episode heading: {md}')
        chunks=re.split(r'^## (\d\d_\d\d) — (.+)\s*$',raw,flags=re.M)
        if len(chunks)<4: raise ValueError(f'No scenes in {md}')
        for i in range(1,len(chunks),3):
            sid,title,body=chunks[i:i+3]
            m=re.search(r'^Duration: (\d+)\s*\nVisual: ([a-z0-9_]+)\s*$',body,re.M)
            if not m or int(m[1])<10 or not sid.startswith(ep[1]+'_'): raise ValueError(f'Bad metadata in {sid}: need "Duration: <int >= 10>" then "Visual: <[a-z0-9_]+>" and an ID starting with the episode number')
            a,v=body.split('### Animation',1)[1].split('### Voice-over',1)
            if not v.strip() or not a.strip(): raise ValueError(f'Empty script: {sid}')
            all_scenes.append(SceneSpec(sid,title,int(m[1]),m[2],v.strip(),a.strip(),ep[1],md.parent,course))
        return all_scenes

def select(target,course):
    def chapter(s): return 0 if s.folder.parent==course.videos else int(s.folder.parent.name[:2])
    r=[s for s in load_scenes(False,course) if target=='all' or target==s.episode or target==s.id or target==f'chapter{chapter(s)}']
    if not r: raise ValueError(f'Unknown target {target}; use python render.py list')
    return r

class Cancelled(Exception): pass
class Control:
    """Lets another thread stop everything that was started through run() with this control."""
    def __init__(self): self.procs=set(); self.lock=threading.Lock(); self.stopped=False
    def stop(self):
        with self.lock: self.stopped=True; procs=list(self.procs)
        for p in procs: kill_tree(p)
CONTROL=threading.local()  # .now: Control of the job this thread works for; jobs run at low priority

def kill_tree(p):
    if p.poll() is not None: return
    if paths.WINDOWS: subprocess.run(['taskkill','/T','/F','/PID',str(p.pid)],capture_output=True,**paths.QUIET)
    else:
        try: os.killpg(p.pid,signal.SIGKILL)
        except ProcessLookupError: pass

def run(cmd,log=None,env=None):
    """Run a program to its end. log: file for its output. Can be stopped through CONTROL.now."""
    c=getattr(CONTROL,'now',None); cmd=[str(x) for x in cmd]; kw={}
    if paths.WINDOWS: kw['creationflags']=(subprocess.CREATE_NO_WINDOW|subprocess.BELOW_NORMAL_PRIORITY_CLASS) if c else 0
    elif c: kw['start_new_session']=True; cmd=['nice','-n','10',*cmd]
    if log is None and c: kw|={'stdout':subprocess.PIPE,'stderr':subprocess.STDOUT}
    elif log: kw|={'stdout':log,'stderr':subprocess.STDOUT}
    if c is None: p=subprocess.Popen(cmd,env=env,**kw)
    else:
        with c.lock:
            if c.stopped: raise Cancelled
            p=subprocess.Popen(cmd,env=env,stdin=subprocess.DEVNULL,**kw); c.procs.add(p)
    try: out=p.communicate()[0]
    except BaseException: kill_tree(p); raise
    finally:
        if c: c.procs.discard(p)
    if c and c.stopped: raise Cancelled
    if p.returncode: raise subprocess.CalledProcessError(p.returncode,cmd,(out or b'').decode('utf-8','replace')[-3000:])

def ffmpeg():
    exe=paths.program('ffmpeg')
    if not exe: raise RuntimeError('FFmpeg not found. See README.md.')
    return exe

def duration(p):
    probe=paths.program('ffprobe')
    if probe: return float(json.loads(subprocess.check_output([probe,'-v','error','-show_entries','format=duration','-of','json',str(p)],text=True,**paths.QUIET))['format']['duration'])
    import av
    with av.open(str(p)) as f: return f.duration/av.time_base

@functools.lru_cache
def nvenc_ffmpeg():
    """First FFmpeg that can really open h264_nvenc with the installed driver, else None. FFmpeg 9 needs driver 610+,
    so the FFmpeg 7.1 from the pinned imageio-ffmpeg package in .venv is tried as well."""
    for exe in dict.fromkeys([ffmpeg(),*map(str,sorted(paths.HERE.glob('.venv/[Ll]ib/**/imageio_ffmpeg/binaries/ffmpeg-*')))]):
        try: ok=subprocess.run([exe,'-v','error','-f','lavfi','-i','color=s=640x360:r=30:d=0.2','-pix_fmt','yuv420p','-c:v','h264_nvenc','-f','null','-'],capture_output=True,timeout=30,**paths.QUIET).returncode==0
        except (OSError,subprocess.TimeoutExpired): ok=False
        if ok: return exe
    return None

def loudness(p):
    """Integrated loudness in LUFS (EBU R128), None for silence."""
    err=subprocess.run([ffmpeg(),'-hide_banner','-nostats','-i',str(p),'-af','ebur128','-f','null','-'],capture_output=True,text=True,errors='replace',check=True,**paths.QUIET).stderr
    values=re.findall(r'^\s+I:\s+(-?[\d.]+) LUFS',err,re.M); return float(values[-1]) if values and float(values[-1])>-69 else None

# ---------- is a clip up to date? ----------
def clip_path(s,q): return s.course.out/q/s.episode/f'{s.id}.mp4'

@functools.lru_cache(maxsize=64)
def _methods(path,mtime):
    """{method: its code} and the rest of a file, so that a change in one animation does not affect all others."""
    text=Path(path).read_text(encoding='utf-8'); lines=text.split('\n'); found=coursefile.animations(text)[0]
    code={k:'\n'.join(lines[a:b]) for k,(a,b) in found.items()}
    for a,b in sorted(found.values(),reverse=True): del lines[a:b]
    return code,'\n'.join(lines)

def fingerprint(s):
    """Hash of everything that decides how the clip of a scene looks."""
    m=s.course.meta; parts=[s.id,s.title,s.duration,s.visual,*(m.get(k) for k in ('title','author','tagline','footer','links','language'))]
    if s.visual=='builtin': parts.append(s.spec.read_text(encoding='utf-8') if s.spec.is_file() else '')
    else:
        files={p.stem:_methods(str(p),p.stat().st_mtime_ns) for p in sorted(s.course.visuals.glob('*.py'))}; todo=['v_'+s.visual]; seen=set(); used=set()
        while todo:
            name=todo.pop()
            if name in seen: continue
            seen.add(name)
            for stem,(code,rest) in files.items():
                if name in code: parts.append(code[name]); used.add(stem); todo+=re.findall(r'\bv_\w+',code[name])
        for stem in sorted(used): parts.append(files[stem][1]); parts+=[files[o][1] for o in files if o!=stem and re.search(rf'\b(from|import)\s+{o}\b',files[stem][1])]
    return hashlib.sha256(json.dumps(parts,ensure_ascii=False).encode()).hexdigest()

def mark_file(s,q): return s.course.work/q/f'{s.id}.inputs'
def clip_state(s,q):
    """'none', 'old' (script or animation changed since) or 'ok'. Clips from a loaded file have no mark and count as ok."""
    if not os.path.isfile(clip_path(s,q)): return 'none'
    p=mark_file(s,q); return 'ok' if not p.is_file() or p.read_text()==fingerprint(s) else 'old'

def remember_clips(course):
    """Before a change: note what the existing clips show, so that the change can be noticed."""
    for q in QUALITY:
        if not (course.out/q).is_dir(): continue
        for s in load_scenes(False,course):
            p=mark_file(s,q)
            if clip_path(s,q).is_file() and not p.is_file(): p.parent.mkdir(parents=True,exist_ok=True); p.write_text(fingerprint(s))

# ---------- rendering ----------
def manim_error(log):
    """The line of a Manim log that says what went wrong."""
    lines=[re.sub(r'[│╭╮╰╯─❱]+',' ',l).strip() for l in log.splitlines()]; hits=[l for l in lines if re.match(r'(\w+\.)*\w*(Error|Exception)\b',l)]
    tex=[l for l in lines if l.startswith('! ')]
    return ' '.join((tex[-1:] or hits[-1:] or lines[-1:] or ['Unknown error'])[0].split())[:400]

def manim(settings,q,work,name,log,still=False,backend='local'):
    """Run Manim for one scene. settings: COURSE_* values. Returns the finished file."""
    work=paths.long(work)
    flags=['render',*(['-ql','-s'] if still else [QUALITY[q]]),'--disable_caching']
    if backend=='local': cmd=[*paths.python(),'--manim',*flags,'--media_dir',str(work),'-o',name,str(ENGINE),'LectureScene']; env=paths.tool_env()|settings
    else:
        if not paths.program('docker'): raise RuntimeError('Docker not found.')
        inside=lambda p:'/manim/'+Path(p).relative_to(ROOT).as_posix(); cmd=['docker','run','--rm','-v',f'{ROOT}:/manim','-w','/manim']
        if sys.platform.startswith('linux'): cmd+=['--user',f'{os.getuid()}:{os.getgid()}','-e','HOME=/tmp','-e','XDG_CACHE_HOME=/tmp']
        for k,v in settings.items(): cmd+=['-e',f'{k}={inside(v) if k in ("COURSE_META","COURSE_VISUALS","COURSE_SPEC") else v}']
        cmd+=['--entrypoint','manim','manimcommunity/manim:v0.19.0',*flags,'--media_dir',inside(work),'-o',name,'/manim/engine/scenes.py','LectureScene']; env=os.environ
    log.parent.mkdir(parents=True,exist_ok=True)
    try:
        with log.open('wb') as f: run(cmd,log=f,env=env)
    except subprocess.CalledProcessError: raise RuntimeError(manim_error(log.read_text(encoding='utf-8',errors='replace'))) from None
    matches=[p for p in work.rglob(name+('.png' if still else '.mp4')) if 'partial_movie_files' not in p.parts]
    if len(matches)!=1: raise RuntimeError(f'Expected one finished file, found {len(matches)}')
    return matches[0]

def settings(s,meta=None,visuals=None,spec=None): return {'COURSE_VISUAL':s.visual,'COURSE_TITLE':s.title,'COURSE_ID':s.id,'COURSE_DURATION':str(s.duration),'COURSE_META':str(meta or s.course.base/'course.json'),'COURSE_VISUALS':str(visuals or s.course.visuals),'COURSE_SPEC':str(spec or s.spec)}

def render(s,q,backend='local',force=False):
    """Render a scene unless its clip is up to date. Returns the seconds it took, None if there was nothing to do."""
    target=clip_path(s,q)
    if not force and clip_state(s,q)=='ok': print(f'{s.id} is up to date',flush=True); return None
    print(f'Rendering {s.id}: {s.title}',flush=True); t0=time.perf_counter(); state=fingerprint(s); work=s.course.work/q/s.id; shutil.rmtree(work,ignore_errors=True)
    made=manim(settings(s),q,work,s.id,s.course.work/q/f'{s.id}.log',backend=backend)
    target.parent.mkdir(parents=True,exist_ok=True); tmp=target.with_suffix('.tmp'); shutil.copy2(made,tmp); os.utime(tmp); replace(tmp,target); mark_file(s,q).write_text(state)
    shutil.rmtree(work,ignore_errors=True); t=time.perf_counter()-t0; print(f'Done {s.id}: {t:.1f} s for {s.duration} s of video',flush=True); return t

def replace(tmp,target):
    """os.replace, but patient: on Windows the page may just be reading the old video."""
    for i in range(20):
        try: return os.replace(tmp,target)
        except PermissionError:
            if i==19: raise
            time.sleep(.25)

def render_all(scenes,q,backend,force=False,jobs=1):
    failed=[]
    with ThreadPoolExecutor(jobs) as pool:
        work={pool.submit(render,s,q,backend,force):s for s in scenes}
        for f in as_completed(work):
            try: f.result()
            except (RuntimeError,OSError) as e: failed.append(work[f].id); print(f'ERROR {work[f].id}: {e}',file=sys.stderr,flush=True)
    if failed: raise RuntimeError(f'{len(failed)} of {len(scenes)} scenes failed: {", ".join(sorted(failed))}. Logs: {scenes[0].course.work/q}')

def tc(t):
    return f'{int(t)//3600:02d}:{int(t)%3600//60:02d}:{int(t)%60:02d}.{round(t%1*1000)%1000:03d}'

def assemble(scenes,q,require_voice=False,intro=True,encoder='x264',voice_lufs=None):
    gpu=nvenc_ffmpeg() if encoder in ('auto','nvenc') else None
    if encoder=='nvenc' and not gpu: raise RuntimeError('No FFmpeg with a working h264_nvenc found. See README.md (GPU).')
    exe=gpu or ffmpeg(); vcodec=['-c:v','h264_nvenc','-preset','p5','-rc','vbr','-cq','19','-b:v','0'] if gpu else ['-c:v','libx264','-preset','fast','-crf','18']
    print(f"Video encoder: {'h264_nvenc (GPU)' if gpu else 'libx264 (CPU)'}",flush=True)
    for s in scenes:
        if not clip_path(s,q).exists(): raise RuntimeError(f'Missing clip {s.id}. Run render first.')
        if require_voice and s.audio is None: raise RuntimeError(f'Missing narration for {s.id}: {s.folder}/voiceover/{s.id}.wav')
    course=scenes[0].course; out=course.out
    for episode in sorted({s.episode for s in scenes}):
        group=[s for s in scenes if s.episode==episode]; dest=out/q/episode; whole=len(group)==sum(x.episode==episode for x in load_scenes(False,course)); output=dest/(f'{episode}_complete.mp4' if whole else f'{group[0].id}_voiced.mp4')
        if intro and course.intro and episode!=course.intro[:2] and whole:  # every complete lesson starts with the course intro ("intro" in course.json)
            title=next(x for x in load_scenes(False,course) if x.id==course.intro)
            if not clip_path(title,q).exists(): raise RuntimeError(f'Missing intro clip {course.intro}. Render that scene first.')
            group=[title]+group
        entries=[]; offset=0.
        with tempfile.TemporaryDirectory(prefix='assemble-',dir=dest) as td:
            tdir=Path(td); parts=[]
            for i,s in enumerate(group):
                vid=clip_path(s,q); voice=s.audio; music=s.folder/'music'/f'{s.id}.wav'; music=music if music.is_file() else None
                vd=duration(vid); ad=duration(voice) if voice else 0; target=max(vd,ad+.15 if voice else vd,duration(music) if music else 0)
                part=tdir/f'{i:03}.mp4'; cmd=[exe,'-hide_banner','-loglevel','error','-y','-i',vid]
                if voice: cmd+=['-i',voice]
                else:
                    print(f'{s.id}: no voice file, adding silence',flush=True); cmd+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']
                extra=max(0,target-vd)+.1; level='anull'
                if voice and voice_lufs is not None and (lufs:=loudness(voice)) is not None:  # same loudness in every scene; the limiter only catches peaks
                    level=f'volume={voice_lufs-lufs:.2f}dB,alimiter=limit=0.8:level=disabled'; print(f'{s.id}: voice {lufs:.1f} -> {voice_lufs:.1f} LUFS',flush=True)
                if music:  # music bed: 30 % under the narration, back to full level within a second after it
                    cmd+=['-i',music,'-filter_complex',f"[1:a]{level},aresample=48000,apad[v];[2:a]aresample=48000,volume='{f'0.3+0.7*clip(t-{ad:.3f},0,1)' if voice else 1}':eval=frame[m];[v][m]amix=inputs=2:duration=longest:normalize=0[a]",'-map','0:v:0','-map','[a]']
                else: cmd+=['-map','0:v:0','-map','1:a:0','-af',level+',aresample=48000,apad']
                cmd+=['-vf',f'tpad=stop_mode=clone:stop_duration={extra:.6f},fps=30,format=yuv420p','-ac','2','-t',f'{target:.6f}',*vcodec,'-c:a','aac','-b:a','192k',part]
                run(cmd); actual=duration(part); entries.append([s.id,tc(offset),tc(offset+actual),s.title,str(voice.relative_to(course.base) if voice.is_relative_to(course.base) else voice) if voice else '',s.voice]); offset+=actual; parts.append(part)
            concat=tdir/'concat.txt'; concat.write_text(''.join(f"file '{p.name}'\n" for p in parts),encoding='utf-8')
            run([ffmpeg(),'-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',concat,'-c','copy','-movflags','+faststart',tdir/'done.mp4']); replace(tdir/'done.mp4',output)
        with output.with_suffix('.csv').open('w',newline='',encoding='utf-8-sig') as f:
            w=csv.writer(f); w.writerow(['scene','start','end','title','voice_file','narration']); w.writerows(entries)
        print(f'Created {output.relative_to(ROOT) if output.is_relative_to(ROOT) else output} and cue CSV',flush=True)

def visual_methods(course):
    files=[f for f in sorted(course.visuals.glob('*.py')) if f.stem not in coursefile.RESERVED]
    return {name[2:] for f in files for name in coursefile.animations(f.read_text(encoding='utf-8'))[0]}

def unmarked_clips(course):
    """Clips that came with a file and were not rendered here: {(quality, scene id)}. A newer file may replace them."""
    return {(q,s.id) for q in QUALITY for s in load_scenes(False,course) if clip_path(s,q).is_file() and not mark_file(s,q).is_file()}

def import_course(raw,update=False):
    """Load a .course file (content or path) into courses/<id>/. Returns (Course, warnings). Runs nothing from the file."""
    if isinstance(raw,Path):
        if not coursefile.is_full(raw): return import_course(raw.read_bytes(),update)
        data=coursefile.read_full(raw); cid=coursefile.load(data)[0]['id']; loose=unmarked_clips(get_course(cid)) if update and (ROOT/'courses'/cid/'course.json').is_file() else set()
        c,warnings=import_course(data,update); return c,warnings+coursefile.restore_media(c,raw,loose)[1]
    data,warnings=coursefile.load(raw)
    base=ROOT/'courses'/data['id']
    if (base/'course.json').is_file() and update:
        import edit
        remember_clips(get_course(data['id'])); [edit.remember_voice(s) for s in load_scenes(False,get_course(data['id']))]
    if (base/'course.json').is_file() and not update: raise FileExistsError(f'The course "{data["id"]}" is already loaded.')
    coursefile.unpack(data,base); return get_course(data['id']),warnings

def export_course(course): return coursefile.dump(coursefile.pack(course.base))

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--course',help='id of a loaded course; not needed if only one is loaded'); sub=p.add_subparsers(dest='cmd',required=True)
    sub.add_parser('courses',help='List loaded courses'); sub.add_parser('list',help='List episode and scene IDs'); sub.add_parser('check',help='Validate scripts and visuals')
    a=sub.add_parser('import',help='Load a .course file'); a.add_argument('file',type=Path); a.add_argument('--update',action='store_true',help='replace scripts and visuals of a loaded course, recordings stay')
    a=sub.add_parser('export',help='Write the course to a .course file'); a.add_argument('file',type=Path,nargs='?'); a.add_argument('--full',action='store_true',help='include voice-overs, takes and rendered videos (a ZIP inside, can be large)')
    for name in ['render','assemble']:
        a=sub.add_parser(name); a.add_argument('target',help='all, a chapter (chapter1), an episode (01) or a scene (01_02)'); a.add_argument('--quality',choices=QUALITY,default='preview')
        if name=='render': a.add_argument('--backend',choices=['docker','local'],default='local'); a.add_argument('--force',action='store_true',help='also scenes that did not change'); a.add_argument('--jobs',type=int,default=paths.workers(),help='scenes rendered in parallel (CPU cores)')
        else: a.add_argument('--require-voice',action='store_true'); a.add_argument('--voice-lufs',type=float,help='bring the narration of every scene to this loudness, e.g. -16'); a.add_argument('--encoder',choices=['auto','nvenc','x264'],default='x264',help='nvenc = NVIDIA GPU, auto = GPU if it works, else CPU'); a.add_argument('--no-intro',action='store_true',help='do not prepend the course intro')
    args=p.parse_args()
    if args.cmd=='import':
        try: c,warnings=import_course(args.file,args.update)
        except FileExistsError as e: raise ValueError(f'{e} Use --update to replace its scripts and visuals; recordings stay.') from None
        for w in warnings: print('WARNING:',w)
        print(f'Loaded "{c.meta["title"]}". Use it with: python render.py --course {c.id} list'); return
    if args.cmd=='courses':
        for c in courses(): print(f'{c.id:20} {c.meta.get("title","")}  ({len(load_scenes(False,c))} scenes)')
        return
    course=get_course(args.course)
    if args.cmd=='export' and args.full:
        target=args.file or course.base/f'{course.id}-full.course'; n=coursefile.save_full(course,target); print(f'Wrote {target}: {target.stat().st_size/1e6:.0f} MB with {n} recordings and videos.')
    elif args.cmd=='export':
        target=args.file or course.base/f'{course.id}.course'; target.write_text(export_course(course),encoding='utf-8',newline='\n'); print(f'Wrote {target}. It contains scripts, visuals and music, but no recordings.')
    elif args.cmd=='list':
        for s in load_scenes(True,course): print(f'{s.id}  {s.duration:3}s  {s.title}  [{s.visual}]')
    elif args.cmd=='check':
        scenes=load_scenes(True,course); missing={s.visual for s in scenes}-visual_methods(course)-{'builtin'}
        if missing: raise ValueError(f'No Manim implementation: {missing}')
        bad=[f'{s.id}: {e}' for s in scenes if s.visual=='builtin' for e in (coursefile.check_visual(json.loads(s.spec.read_text(encoding='utf-8'))) if s.spec.is_file() else [f'{s.spec} is missing'])]
        if bad: raise ValueError('\n'.join(bad))
        print(f'OK: {len(scenes)} Markdown scenes, {sum(s.duration for s in scenes)} seconds; all visual IDs implemented.')
    elif args.cmd=='render': render_all(select(args.target,course),args.quality,args.backend,args.force,args.jobs)
    elif args.cmd=='assemble': assemble(select(args.target,course),args.quality,args.require_voice,not args.no_intro,args.encoder,args.voice_lufs)
if __name__=='__main__':
    sys.modules['render']=sys.modules['__main__']  # course.pack() uses this module
    for stream in (sys.stdout,sys.stderr): stream.reconfigure(encoding='utf-8',errors='replace')
    try: main()
    except (ValueError,RuntimeError,FileNotFoundError,subprocess.CalledProcessError) as e: print(f'ERROR: {e}',file=sys.stderr); sys.exit(1)
