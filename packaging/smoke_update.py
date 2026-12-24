#!/usr/bin/env python3
"""Test of the Windows installer on a build machine: install the app, open its window, install over it as the app does for an
update, and check that the new one is complete and opens by itself. It installs for the current user: do not run it on your own computer."""
import json, os, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path
NAME='Video Course Creator'
def programs():
    """{process id: command line} of the installed app"""
    out=subprocess.run(['powershell','-NoProfile','-Command',f"Get-CimInstance Win32_Process -Filter \"Name='{NAME}.exe'\" | Select-Object ProcessId,CommandLine | ConvertTo-Json -Compress"],capture_output=True,text=True).stdout.strip()
    found=json.loads(out) if out else []; return {p['ProcessId']:p['CommandLine'] or '' for p in (found if isinstance(found,list) else [found])}
def until(what,test,seconds):
    end=time.time()+seconds
    while time.time()<end:
        if x:=test(): return x
        time.sleep(.5)
    raise SystemExit(f'Not within {seconds} s: {what}. Running: {programs()}')
def main():
    if not os.environ.get('CI'): sys.exit('Only for build machines: this replaces the installed app.')
    setup=next(Path('dist').glob('*-Windows-Setup.exe')).resolve(); home=Path(tempfile.mkdtemp(prefix='update tést ')); env=os.environ|{'COURSE_HOME':str(home)}; quiet=['/SILENT','/SUPPRESSMSGBOXES','/NORESTART']
    subprocess.run([str(setup),*quiet],env=env,check=True,timeout=300); app=next(p for p in (Path(os.environ['LOCALAPPDATA'])/'Programs'/NAME,Path(os.environ['PROGRAMFILES'])/NAME) if p.is_dir())
    files=lambda:{str(p.relative_to(app)):p.stat().st_size for p in app.rglob('*') if p.is_file() and not p.name.startswith('unins')}; before=files(); print(len(before),'files installed',flush=True)
    def alive():
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{(home/'.cache/port').read_text()}/api/alive",timeout=3) as r: return r.status==200
        except (OSError,ValueError): return False
    def both(): p=programs(); return p if alive() and any('--serve' in c for c in p.values()) and any('--serve' not in c for c in p.values()) else None
    subprocess.Popen([str(app/f'{NAME}.exe')],env=env); old=until('the window and the server run',both,90); time.sleep(8); assert both(),programs()
    t=time.time(); update=subprocess.Popen([str(setup),*quiet,'/relaunch=1'],env=env)
    for pid,command in old.items():  # the server ends after it has started the installer; nobody tells the window here
        if '--serve' in command: subprocess.run(['taskkill','/F','/PID',str(pid)],check=True,capture_output=True)
    until('the old window is closed',lambda:not set(old)&set(programs()),15); print(f'Window closed after {time.time()-t:.1f} s',flush=True)
    code=update.wait(300); assert code==0,f'The installer ended with {code}'
    new=until('the new version opens',both,90); assert not set(old)&set(new); after=files(); assert after==before,sorted(set(before.items())^set(after.items()))[:20]
    log=(home/'.cache/window.log').read_text(encoding='utf-8',errors='replace'); assert 'No window of its own' not in log,log
    print(f'Updated and open again after {time.time()-t:.0f} s, all {len(after)} files are there.')
    for pid in new: subprocess.run(['taskkill','/F','/PID',str(pid)],capture_output=True)
if __name__=='__main__': main()
