#!/usr/bin/env python3
"""TSF course CLI. Python standard library; Manim and FFmpeg are external tools."""
from __future__ import annotations
import argparse, csv, json, os, re, shutil, subprocess, sys, tempfile
from dataclasses import dataclass
from pathlib import Path
ROOT=Path(__file__).resolve().parent
VIDEOS=ROOT/'videos'; OUT=ROOT/'renders'; WORK=ROOT/'.work'; ENGINE=ROOT/'engine/scenes.py'
QUALITY={'preview':'-ql','medium':'-qm','final':'-qh'}

@dataclass(frozen=True)
class SceneSpec:
    id: str; title: str; duration: int; visual: str; voice: str; animation: str; episode: str; folder: Path
    @property
    def audio(self):
        for suffix in ('.wav','.flac','.m4a','.mp3'):
            p=self.folder/'voiceover'/f'{self.id}{suffix}'
            if p.is_file(): return p
        return None

def load_scenes(strict=True):
    all_scenes=[]
    for md in sorted(VIDEOS.rglob('scenes.md')):
        try: all_scenes+=parse_scenes(md)
        except ValueError as e:
            if strict: raise
            print(f'WARNING: skipping {md.relative_to(ROOT)}: {e}',file=sys.stderr)
    if len({s.id for s in all_scenes})!=len(all_scenes): raise ValueError('Duplicate scene ID')
    return all_scenes

def parse_scenes(md):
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
            all_scenes.append(SceneSpec(sid,title,int(m[1]),m[2],v.strip(),a.strip(),ep[1],md.parent))
        return all_scenes

def select(target):
    def chapter(s): return 0 if s.folder.parent==VIDEOS else int(s.folder.parent.name[:2])
    r=[s for s in load_scenes(strict=False) if target=='all' or target==s.episode or target==s.id or target==f'chapter{chapter(s)}']
    if not r: raise ValueError(f'Unknown target {target}; use python render.py list')
    return r

def run(cmd, **kwargs):
    subprocess.run([str(x) for x in cmd],check=True,**kwargs)

def require(exe):
    if not shutil.which(exe): raise RuntimeError(f'{exe} not found on PATH. See README.md.')

def duration(p):
    require('ffprobe'); out=subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','json',str(p)],text=True)
    return float(json.loads(out)['format']['duration'])

def clip_path(s,q): return OUT/q/s.episode/f'{s.id}.mp4'

def render(s,q,backend,force=False):
    target=clip_path(s,q); target.parent.mkdir(parents=True,exist_ok=True)
    if target.exists() and not force: print(f'Skip {target.relative_to(ROOT)} (use --force to rebuild)',flush=True); return
    settings={'TSF_VISUAL':s.visual,'TSF_TITLE':s.title,'TSF_ID':s.id,'TSF_DURATION':str(s.duration)}
    work=WORK/q/s.id; work.mkdir(parents=True,exist_ok=True)
    if backend=='local':
        require('manim'); cmd=['manim','render',QUALITY[q],'--disable_caching','--media_dir',str(work),'-o',s.id,str(ENGINE),'LectureScene']; env=os.environ|settings
    else:
        require('docker'); cmd=['docker','run','--rm','-v',f'{ROOT}:/manim','-w','/manim']
        if sys.platform.startswith('linux') and hasattr(os,'getuid'): cmd+=['--user',f'{os.getuid()}:{os.getgid()}','-e','HOME=/tmp','-e','XDG_CACHE_HOME=/tmp']
        for k,v in settings.items(): cmd+=['-e',f'{k}={v}']
        cmd+=['--entrypoint','manim','manimcommunity/manim:v0.19.0','render',QUALITY[q],'--disable_caching','--media_dir','/manim/'+work.relative_to(ROOT).as_posix(),'-o',s.id,'/manim/engine/scenes.py','LectureScene']; env=os.environ
    print(f'Rendering {s.id}: {s.title}',flush=True); run(cmd,cwd=ROOT,env=env)
    matches=[p for p in work.rglob(s.id+'.mp4') if 'partial_movie_files' not in p.parts]
    if len(matches)!=1: raise RuntimeError(f'Expected one complete clip, found {matches}')
    shutil.copy2(matches[0],target)

def tc(t):
    return f'{int(t)//3600:02d}:{int(t)%3600//60:02d}:{int(t)%60:02d}.{round(t%1*1000)%1000:03d}'

INTRO_ID='00_00'

def assemble(scenes,q,require_voice=False,intro=True):
    require('ffmpeg'); require('ffprobe')
    for s in scenes:
        if not clip_path(s,q).exists(): raise RuntimeError(f'Missing clip {s.id}. Run render first.')
        if require_voice and s.audio is None: raise RuntimeError(f'Missing narration for {s.id}: {s.folder}/voiceover/{s.id}.wav')
    for episode in sorted({s.episode for s in scenes}):
        group=[s for s in scenes if s.episode==episode]; dest=OUT/q/episode; output=dest/(f'{episode}_complete.mp4' if len(group)==len(select(episode)) else f'{group[0].id}_voiced.mp4')
        if intro and episode!='00' and group[0].id.endswith('_01'):  # every complete lesson starts with the course intro (scene 00_00)
            title=next(x for x in load_scenes(strict=False) if x.id==INTRO_ID)
            if not clip_path(title,q).exists(): raise RuntimeError(f'Missing intro clip {INTRO_ID}. Run: render.py render {INTRO_ID}')
            group=[title]+group
        entries=[]; offset=0.
        with tempfile.TemporaryDirectory(prefix='assemble-',dir=dest) as td:
            tdir=Path(td); parts=[]
            for i,s in enumerate(group):
                vid=clip_path(s,q); voice=s.audio; music=s.folder/'music'/f'{s.id}.wav'; music=music if music.is_file() else None
                vd=duration(vid); ad=duration(voice) if voice else 0; target=max(vd,ad+.15 if voice else vd,duration(music) if music else 0)
                part=tdir/f'{i:03}.mp4'; cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-i',vid]
                if voice: cmd+=['-i',voice]
                else:
                    print(f'{s.id}: no voice file, adding silence',flush=True); cmd+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']
                extra=max(0,target-vd)+.1
                if music:  # music bed: full level without narration, ducked to 30 % under it
                    cmd+=['-i',music,'-filter_complex',f"[1:a]aresample=48000,apad[v];[2:a]aresample=48000,volume={.3 if voice else 1}[m];[v][m]amix=inputs=2:duration=longest:normalize=0[a]",'-map','0:v:0','-map','[a]']
                else: cmd+=['-map','0:v:0','-map','1:a:0','-af','aresample=48000,apad']
                cmd+=['-vf',f'tpad=stop_mode=clone:stop_duration={extra:.6f},fps=30,format=yuv420p','-ac','2','-t',f'{target:.6f}','-c:v','libx264','-preset','fast','-crf','18','-c:a','aac','-b:a','192k',part]
                run(cmd); actual=duration(part); entries.append([s.id,tc(offset),tc(offset+actual),s.title,str(voice.relative_to(ROOT)) if voice else '',s.voice]); offset+=actual; parts.append(part)
            concat=tdir/'concat.txt'; concat.write_text(''.join(f"file '{p.name}'\n" for p in parts),encoding='utf-8')
            run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',concat,'-c','copy','-movflags','+faststart',output])
        with output.with_suffix('.csv').open('w',newline='',encoding='utf-8-sig') as f:
            w=csv.writer(f); w.writerow(['scene','start','end','title','voice_file','narration']); w.writerows(entries)
        print(f'Created {output.relative_to(ROOT)} and cue CSV',flush=True)

def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='cmd',required=True)
    sub.add_parser('list',help='List episode and scene IDs'); sub.add_parser('check',help='Validate Markdown and visual method coverage')
    for name in ['render','assemble']:
        a=sub.add_parser(name); a.add_argument('target',help='all, chapter1…chapter7, episode 00–40 or scene 00_01'); a.add_argument('--quality',choices=QUALITY,default='preview')
        if name=='render': a.add_argument('--backend',choices=['docker','local'],default='docker'); a.add_argument('--force',action='store_true')
        else: a.add_argument('--require-voice',action='store_true'); a.add_argument('--no-intro',action='store_true',help='do not prepend the course intro 00_00 to lessons')
    args=p.parse_args()
    if args.cmd=='list':
        for s in load_scenes(): print(f'{s.id}  {s.duration:3}s  {s.title}  [{s.visual}]')
    elif args.cmd=='check':
        import ast
        scenes=load_scenes(); methods={n.name[2:] for n in ast.walk(ast.parse('\n'.join(f.read_text() for f in sorted(ENGINE.parent.glob('*.py'))))) if isinstance(n,ast.FunctionDef) and n.name.startswith('v_')}; missing={s.visual for s in scenes}-methods
        if missing: raise ValueError(f'No Manim implementation: {missing}')
        print(f'OK: {len(scenes)} Markdown scenes, {sum(s.duration for s in scenes)} seconds; all visual IDs implemented.')
    elif args.cmd=='render':
        for s in select(args.target): render(s,args.quality,args.backend,args.force)
    elif args.cmd=='assemble': assemble(select(args.target),args.quality,args.require_voice,not args.no_intro)
if __name__=='__main__':
    try: main()
    except (ValueError,RuntimeError,subprocess.CalledProcessError) as e: print(f'ERROR: {e}',file=sys.stderr); sys.exit(1)
