#!/usr/bin/env python3
"""Test a finished app as a user would meet it: no Python, FFmpeg or LaTeX around, data in a folder with a space and an umlaut."""
import json, os, socket, subprocess, sys, tempfile, time, urllib.error, urllib.request
from pathlib import Path
def main():
    exe=Path(sys.argv[1]).resolve(); home=Path(tempfile.mkdtemp(prefix='smoke tést '))
    with socket.socket() as s: s.bind(('127.0.0.1',0)); port=s.getsockname()[1]
    keep={k:v for k,v in os.environ.items() if k.upper() in ('SYSTEMROOT','TEMP','TMP','TMPDIR','HOME','USERPROFILE','LOCALAPPDATA','APPDATA','PROGRAMFILES','COMSPEC','NUMBER_OF_PROCESSORS')}
    env=keep|{'COURSE_HOME':str(home),'PATH':os.environ['SYSTEMROOT']+'\\System32' if os.name=='nt' else '/usr/bin:/bin'}
    app=subprocess.Popen([str(exe),'--no-browser','--port',str(port)],env=env)
    def ask(path,body=None):
        req=urllib.request.Request(f'http://127.0.0.1:{port}{path}',data=body if body is None or isinstance(body,bytes) else json.dumps(body).encode())
        try:
            with urllib.request.urlopen(req,timeout=240) as r: data=r.read(); return json.loads(data) if 'json' in r.headers.get('Content-Type','') else data
        except urllib.error.HTTPError as e: raise SystemExit(f'{path}: {e.code} {e.read().decode()[-6000:]}') from None
    try:
        for _ in range(120):
            try: ask('/api/ping'); break
            except OSError: time.sleep(1)
            if app.poll() is not None: raise SystemExit(f'The app ended with code {app.returncode}')
        else: raise SystemExit('The app does not answer')
        assert b'Render' in ask('/') and ask('/example.course')['format']=='course' and len(ask('/guide.md'))>5000
        f=ask('/api/features'); print({k:f[k] for k in ('listen','app','workers')},{k:v for k,v in f.items() if k in ('clean','filter')},flush=True); assert f['app'] and f['listen'] is True and all(v is True for k,v in f.items() if k in ('clean','filter')),f
        target=home/'window.json'; subprocess.run([str(exe),'--check-window',str(target)],env=env,timeout=150)
        w=json.loads(target.read_text(encoding='utf-8')) if target.is_file() else {'error':'The window left no report'}; print('Window:',w,flush=True)
        assert w.get('secure') and w.get('native') and w.get('start') and w.get('menu')==['File','Edit','View','Settings','Help'] and w.get('worklet')==48000 and isinstance(w.get('devices'),int),w  # there is no microphone on the build machine
        ask('/api/courses',ask('/example.course')); t=time.time()
        s=ask('/api/pendulum/scene/01_02')['editor']; r=ask('/api/pendulum/preview/01_02',{'base':s['base'],'scene':s['scene'],'source':None,'still':True}); assert ask(r['url'])[:4]==b'\x89PNG'; print(f'Preview with a formula: {time.time()-t:.0f} s',flush=True); t=time.time()
        ask('/api/pendulum/render',{'quality':'preview','episodes':['01'],'lufs':-16,'encoder':'auto'})
        while True:
            job=ask('/api/jobs')[0]
            if job['state'] not in ('waiting','running'): break
            if time.time()-t>900: raise SystemExit('Rendering takes too long')
            time.sleep(1)
        if job['state']!='done': raise SystemExit(json.dumps(job,indent=1)+str([ask(f'/api/pendulum/log/preview/{s["id"]}')['log'][-3000:] for s in job['scenes'] if s['state']=='error']))
        video=ask('/api/pendulum/video/preview/01'); assert video[4:8]==b'ftyp' and len(video)>200000; print(f'Example rendered: {time.time()-t:.0f} s, {len(video)} bytes. The app works.')
    except BaseException:
        for log in (home/'.cache/app.log',home/'.cache/window.log'): print(log.name,log.read_text(encoding='utf-8',errors='replace')[-5000:] if log.is_file() else 'is missing')
        raise
    finally: app.kill()
if __name__=='__main__': main()
