#!/usr/bin/env python3
"""TSF course CLI. Python standard library; Manim and FFmpeg are external tools."""
from __future__ import annotations
import argparse, csv, functools, json, os, re, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from pathlib import Path
import course as coursefile
HERE=ROOT=Path(__file__).resolve().parent
VIDEOS=ROOT/'videos'; OUT=ROOT/'renders'; WORK=ROOT/'.work'; ENGINE=ROOT/'engine/scenes.py'
QUALITY={'preview':'-ql','medium':'-qm','final':'-qh'}

@dataclass(frozen=True)
class Course:
    """Where a course lives. The main course is this folder itself, loaded ones are in courses/<id>/ with the same layout."""
    id: str; base: Path; videos: Path; out: Path; work: Path; meta: dict = field(hash=False,compare=False)
    @property
    def main(self): return self.base==ROOT
    @property
    def visuals(self): return self.base/'engine'
    @property
    def intro(self): return self.meta.get('intro')

def main_course(): m=coursefile.meta(ROOT); return Course(m.get('id','tsf'),ROOT,VIDEOS,OUT,WORK,m)
def get_course(cid=None):
    main=main_course()
    if cid in (None,'',main.id): return main
    base=ROOT/'courses'/cid
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]*',cid) or not (base/'course.json').is_file(): raise ValueError(f'Unknown course {cid}. Load it with: python render.py import FILE.course')
    return Course(cid,base,base/'videos',base/'renders',base/'.work',coursefile.meta(base))
def courses(): return [main_course()]+[get_course(p.parent.name) for p in sorted((ROOT/'courses').glob('*/course.json'))]

@dataclass(frozen=True)
class SceneSpec:
    id: str; title: str; duration: int; visual: str; voice: str; animation: str; episode: str; folder: Path; course: Course = None
    @property
    def spec(self): return self.folder/'visuals'/f'{self.id}.json'  # data of a built-in visual
    @property
    def audio(self):
        for suffix in ('.wav','.flac','.m4a','.mp3'):
            p=self.folder/'voiceover'/f'{self.id}{suffix}'
            if p.is_file(): return p
        return None

def load_scenes(strict=True,course=None):
    course=course or main_course(); all_scenes=[]
    for md in sorted(course.videos.rglob('scenes.md')):
        try: all_scenes+=parse_scenes(md,course)
        except ValueError as e:
            if strict: raise
            print(f'WARNING: skipping {md}: {e}',file=sys.stderr)
    if len({s.id for s in all_scenes})!=len(all_scenes): raise ValueError('Duplicate scene ID')
    return all_scenes

def parse_scenes(md,course=None):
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

def select(target,course=None):
    course=course or main_course()
    def chapter(s): return 0 if s.folder.parent==course.videos else int(s.folder.parent.name[:2])
    r=[s for s in load_scenes(False,course) if target=='all' or target==s.episode or target==s.id or target==f'chapter{chapter(s)}']
    if not r: raise ValueError(f'Unknown target {target}; use python render.py list')
    return r

def run(cmd, **kwargs):
    subprocess.run([str(x) for x in cmd],check=True,**kwargs)

def require(exe):
    if not shutil.which(exe): raise RuntimeError(f'{exe} not found on PATH. See README.md.')

def duration(p):
    require('ffprobe'); out=subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','json',str(p)],text=True)
    return float(json.loads(out)['format']['duration'])

def local_env():
    """PATH for the local backend: project venv and the portable TinyTeX in .tools (if present) come first."""
    dirs=[ROOT/'.venv/Scripts',ROOT/'.venv/bin',ROOT/'.tools/TinyTeX/bin/windows']
    return os.environ|{'PYTHONUTF8':'1','PATH':os.pathsep.join([str(d) for d in dirs if d.is_dir()]+[os.environ.get('PATH','')])}

@functools.lru_cache
def nvenc_ffmpeg():
    """First FFmpeg that can really open h264_nvenc with the installed driver, else None. FFmpeg 9 needs driver 610+,
    so the FFmpeg 7.1 from the pinned imageio-ffmpeg package in .venv is tried as well."""
    bundled=sorted(ROOT.glob('.venv/[Ll]ib/**/imageio_ffmpeg/binaries/ffmpeg-*'))
    for exe in ['ffmpeg',*bundled]:
        try: ok=subprocess.run([str(exe),'-v','error','-f','lavfi','-i','color=s=640x360:r=30:d=0.2','-pix_fmt','yuv420p','-c:v','h264_nvenc','-f','null','-'],capture_output=True,timeout=30).returncode==0
        except (OSError,subprocess.TimeoutExpired): ok=False
        if ok: return str(exe)
    return None

def loudness(p):
    """Integrated loudness in LUFS (EBU R128), None for silence."""
    err=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',str(p),'-af','ebur128','-f','null','-'],capture_output=True,text=True,errors='replace',check=True).stderr
    values=re.findall(r'^\s+I:\s+(-?[\d.]+) LUFS',err,re.M); return float(values[-1]) if values and float(values[-1])>-69 else None

def clip_path(s,q): return (s.course.out if s.course else OUT)/q/s.episode/f'{s.id}.mp4'

def render(s,q,backend,force=False,renderer='cairo',quiet=False):
    gl=renderer=='opengl'; out=q+'_opengl' if gl else q  # never mix the two looks in one folder
    target=clip_path(s,out); target.parent.mkdir(parents=True,exist_ok=True)
    if target.exists() and not force: print(f'Skip {s.id} (use --force to rebuild)',flush=True); return
    settings={'TSF_VISUAL':s.visual,'TSF_TITLE':s.title,'TSF_ID':s.id,'TSF_DURATION':str(s.duration)}
    c=s.course or main_course(); inside=lambda p:'/manim/'+p.relative_to(ROOT).as_posix(); at=str if backend=='local' else inside
    settings|={'TSF_META':at(c.base/'course.json'),'TSF_VISUALS':at(c.visuals),'TSF_SPEC':at(s.spec)}
    work=c.work/out/s.id; work.mkdir(parents=True,exist_ok=True)
    if backend=='local':
        env=local_env()|settings; manim=shutil.which('manim',path=env['PATH'])
        if not manim: raise RuntimeError('manim not found on PATH or in .venv. See README.md.')
        cmd=[manim,'render',QUALITY[q],*(['--renderer=opengl','--write_to_movie'] if gl else []),'--disable_caching','--media_dir',str(work),'-o',s.id,str(ENGINE),'LectureScene']
    else:
        if gl: raise RuntimeError('--renderer opengl needs --backend local (no GPU in the container)')
        require('docker'); cmd=['docker','run','--rm','-v',f'{ROOT}:/manim','-w','/manim']
        if sys.platform.startswith('linux') and hasattr(os,'getuid'): cmd+=['--user',f'{os.getuid()}:{os.getgid()}','-e','HOME=/tmp','-e','XDG_CACHE_HOME=/tmp']
        for k,v in settings.items(): cmd+=['-e',f'{k}={v}']
        cmd+=['--entrypoint','manim','manimcommunity/manim:v0.19.0','render',QUALITY[q],'--disable_caching','--media_dir','/manim/'+work.relative_to(ROOT).as_posix(),'-o',s.id,'/manim/engine/scenes.py','LectureScene']; env=os.environ
    print(f'Rendering {s.id}: {s.title}',flush=True); t0=time.perf_counter()
    if quiet:  # parallel jobs: one log file per scene instead of interleaved progress bars
        log=work/'render.log'
        with log.open('w',encoding='utf-8') as f:
            if subprocess.run(cmd,cwd=ROOT,env=env,stdout=f,stderr=subprocess.STDOUT).returncode: raise RuntimeError(f'{s.id} failed, see {log}')
    else: run(cmd,cwd=ROOT,env=env)
    matches=[p for p in work.rglob(s.id+'.mp4') if 'partial_movie_files' not in p.parts]
    if len(matches)!=1: raise RuntimeError(f'Expected one complete clip, found {matches}')
    shutil.copy2(matches[0],target); print(f'Done {s.id}: {time.perf_counter()-t0:.1f} s for {s.duration} s of video',flush=True)

def render_all(scenes,q,backend,force=False,renderer='cairo',jobs=1):
    if jobs<=1:
        for s in scenes: render(s,q,backend,force,renderer)
        return
    failed=[]
    with ThreadPoolExecutor(jobs) as pool:
        for f in as_completed([pool.submit(render,s,q,backend,force,renderer,True) for s in scenes]):
            try: f.result()
            except (RuntimeError,OSError) as e: failed.append(str(e)); print(f'ERROR: {e}',file=sys.stderr,flush=True)
    if failed: raise RuntimeError(f'{len(failed)} of {len(scenes)} scenes failed')

def tc(t):
    return f'{int(t)//3600:02d}:{int(t)%3600//60:02d}:{int(t)%60:02d}.{round(t%1*1000)%1000:03d}'

def assemble(scenes,q,require_voice=False,intro=True,encoder='x264',voice_lufs=None):
    require('ffmpeg'); require('ffprobe'); gpu=nvenc_ffmpeg() if encoder in ('auto','nvenc') else None
    if encoder=='nvenc' and not gpu: raise RuntimeError('No FFmpeg with a working h264_nvenc found. See README.md (GPU).')
    ffmpeg=gpu or 'ffmpeg'; vcodec=['-c:v','h264_nvenc','-preset','p5','-rc','vbr','-cq','19','-b:v','0'] if gpu else ['-c:v','libx264','-preset','fast','-crf','18']
    print(f"Video encoder: {'h264_nvenc (GPU)' if gpu else 'libx264 (CPU)'}",flush=True)
    for s in scenes:
        if not clip_path(s,q).exists(): raise RuntimeError(f'Missing clip {s.id}. Run render first.')
        if require_voice and s.audio is None: raise RuntimeError(f'Missing narration for {s.id}: {s.folder}/voiceover/{s.id}.wav')
    course=scenes[0].course or main_course(); out=scenes[0].course.out if scenes[0].course else OUT
    for episode in sorted({s.episode for s in scenes}):
        group=[s for s in scenes if s.episode==episode]; dest=out/q/episode; output=dest/(f'{episode}_complete.mp4' if len(group)==sum(x.episode==episode for x in load_scenes(False,course)) else f'{group[0].id}_voiced.mp4')
        if intro and course.intro and episode!=course.intro[:2] and group[0].id.endswith('_01'):  # every complete lesson starts with the course intro ("intro" in course.json)
            title=next(x for x in load_scenes(False,course) if x.id==course.intro)
            if not clip_path(title,q).exists(): raise RuntimeError(f'Missing intro clip {course.intro}. Render that scene first.')
            group=[title]+group
        entries=[]; offset=0.
        with tempfile.TemporaryDirectory(prefix='assemble-',dir=dest) as td:
            tdir=Path(td); parts=[]
            for i,s in enumerate(group):
                vid=clip_path(s,q); voice=s.audio; music=s.folder/'music'/f'{s.id}.wav'; music=music if music.is_file() else None
                vd=duration(vid); ad=duration(voice) if voice else 0; target=max(vd,ad+.15 if voice else vd,duration(music) if music else 0)
                part=tdir/f'{i:03}.mp4'; cmd=[ffmpeg,'-hide_banner','-loglevel','error','-y','-i',vid]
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
            run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',concat,'-c','copy','-movflags','+faststart',output])
        with output.with_suffix('.csv').open('w',newline='',encoding='utf-8-sig') as f:
            w=csv.writer(f); w.writerow(['scene','start','end','title','voice_file','narration']); w.writerows(entries)
        print(f'Created {output.relative_to(ROOT) if output.is_relative_to(ROOT) else output} and cue CSV',flush=True)

def visual_methods(course):
    import ast
    files=[f for f in sorted(course.visuals.glob('*.py')) if f.stem not in coursefile.RESERVED]
    return {n.name[2:] for f in files for n in ast.walk(ast.parse(f.read_text(encoding='utf-8'))) if isinstance(n,ast.FunctionDef) and n.name.startswith('v_')}

def import_course(raw,update=False):
    """Load a .course file (content or path) into courses/<id>/. Returns (Course, warnings). Runs nothing from the file."""
    if isinstance(raw,Path):
        if not coursefile.is_full(raw): return import_course(raw.read_bytes(),update)
        c,warnings=import_course(coursefile.read_full(raw),update); return c,warnings+coursefile.restore_media(c,raw)[1]
    data,warnings=coursefile.load(raw); main=main_course()
    if data['id']==main.id:  # the main course is this folder: never overwrite it from a file
        if coursefile.pack(ROOT,VIDEOS)!=data: raise coursefile.CourseError([f'"{main.id}" is the main course in this project folder, and the file differs from it. The folder was not changed. Give the file another "id" to load it as a separate course.'])
        return main,warnings
    base=ROOT/'courses'/data['id']
    if (base/'course.json').is_file() and not update: raise FileExistsError(f'The course "{data["id"]}" is already loaded.')
    coursefile.unpack(data,base); return get_course(data['id']),warnings

def export_course(course): return coursefile.dump(coursefile.pack(course.base,course.videos))

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--course',help='id of a loaded course; without it the main course of this folder'); sub=p.add_subparsers(dest='cmd',required=True)
    sub.add_parser('courses',help='List loaded courses'); sub.add_parser('list',help='List episode and scene IDs'); sub.add_parser('check',help='Validate scripts and visuals')
    a=sub.add_parser('import',help='Load a .course file'); a.add_argument('file',type=Path); a.add_argument('--update',action='store_true',help='replace scripts and visuals of a loaded course, recordings stay')
    a=sub.add_parser('export',help='Write the course to a .course file'); a.add_argument('file',type=Path,nargs='?'); a.add_argument('--full',action='store_true',help='include voice-overs, takes and rendered videos (a ZIP inside, can be large)')
    for name in ['render','assemble']:
        a=sub.add_parser(name); a.add_argument('target',help='all, chapter1…chapter7, episode 00–40 or scene 00_01'); a.add_argument('--quality',choices=QUALITY,default='preview')
        if name=='render': a.add_argument('--backend',choices=['docker','local'],default='docker'); a.add_argument('--force',action='store_true'); a.add_argument('--renderer',choices=['cairo','opengl'],default='cairo',help='opengl = GPU drawing, experimental: check labels, writes to renders/<quality>_opengl'); a.add_argument('--jobs',type=int,default=1,help='scenes rendered in parallel (CPU cores)')
        else: a.add_argument('--require-voice',action='store_true'); a.add_argument('--voice-lufs',type=float,help='bring the narration of every scene to this loudness, e.g. -16'); a.add_argument('--encoder',choices=['auto','nvenc','x264'],default='x264',help='nvenc = NVIDIA GPU, auto = GPU if it works, else CPU'); a.add_argument('--no-intro',action='store_true',help='do not prepend the course intro 00_00 to lessons')
    args=p.parse_args()
    if args.cmd=='import':
        try: c,warnings=import_course(args.file,args.update)
        except FileExistsError as e: raise ValueError(f'{e} Use --update to replace its scripts and visuals; recordings stay.') from None
        for w in warnings: print('WARNING:',w)
        print(f'Loaded "{c.meta["title"]}". Use it with: python render.py --course {c.id} list'); return
    course=get_course(args.course)
    if args.cmd=='courses':
        for c in courses(): print(f'{c.id:20} {c.meta.get("title","")}  ({len(load_scenes(False,c))} scenes)')
    elif args.cmd=='export' and args.full:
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
    elif args.cmd=='render': render_all(select(args.target,course),args.quality,args.backend,args.force,args.renderer,args.jobs)
    elif args.cmd=='assemble': assemble(select(args.target,course),args.quality,args.require_voice,not args.no_intro,args.encoder,args.voice_lufs)
if __name__=='__main__':
    sys.modules['render']=sys.modules['__main__']  # course.pack() uses this module
    for stream in (sys.stdout,sys.stderr): stream.reconfigure(encoding='utf-8',errors='replace')
    try: main()
    except (ValueError,RuntimeError,FileNotFoundError,subprocess.CalledProcessError) as e: print(f'ERROR: {e}',file=sys.stderr); sys.exit(1)
