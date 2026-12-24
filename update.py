"""Updates of the packaged app: look for a newer release on GitHub, download its installer, check it and start it.
From source there is no version.txt and nothing is ever looked up."""
from __future__ import annotations
import hashlib, json, os, platform, re, shutil, ssl, subprocess, sys, threading, time, urllib.request
from pathlib import Path
import paths
REPO='SpyMinerX/Manim-Video-Course-Creator'; LATEST=f'https://api.github.com/repos/{REPO}/releases/latest'; FILES=f'https://github.com/{REPO}/releases/download/'
DAY=86400; LOCK=threading.Lock()
STATE={'state':'none','version':None,'progress':0,'error':None}  # none, available, downloading, ready, error
OPENED=threading.Event()  # the page was opened: the program may have been running for hours
FOUND={}  # name, url, size, sha256 of the installer of the newest release

def version():
    try: return (paths.HERE/'version.txt').read_text(encoding='utf-8').strip()
    except OSError: return None
def number(v): m=re.fullmatch(r'v?(\d+)\.(\d+)\.(\d+)',v or ''); return tuple(map(int,m.groups())) if m else None
def suffix():
    """End of the file name of the installer for this computer."""
    if paths.WINDOWS: return '-Windows-Setup.exe'
    return '-macOS-AppleSilicon.dmg' if platform.machine()=='arm64' else '-macOS-Intel.dmg'

def folder(): return paths.ROOT/'.cache/update'
def settings():
    try: return {'auto':True,**json.loads((folder()/'settings.json').read_text(encoding='utf-8'))}
    except (OSError,ValueError): return {'auto':True}
def set_auto(on): folder().mkdir(parents=True,exist_ok=True); (folder()/'settings.json').write_text(json.dumps({'auto':bool(on)}),encoding='utf-8')

def fetch(url,start=0):
    try: import certifi; safe=ssl.create_default_context(cafile=certifi.where())  # the packaged Python of macOS has no certificates of its own
    except ImportError: safe=ssl.create_default_context()
    head={'User-Agent':'video-course-creator'}|({'Accept':'application/vnd.github+json'} if url==LATEST else {})
    return urllib.request.urlopen(urllib.request.Request(url,headers=head),timeout=30,context=safe)

def newer(release,current,end):
    """The installer in the data of a release if it is newer than current, else None. Only complete, checkable files of this project."""
    new,old=number(release.get('tag_name')),number(current)
    if not new or not old or new<=old or release.get('draft') or release.get('prerelease'): return None
    for a in release.get('assets',[]):
        digest=a.get('digest') or ''
        if a['name'].endswith(end) and re.fullmatch(r'[\w.-]+',a['name']) and a['browser_download_url'].startswith(FILES) and re.fullmatch(r'sha256:[0-9a-f]{64}',digest): return {'version':'.'.join(map(str,new)),'name':a['name'],'url':a['browser_download_url'],'size':a['size'],'sha256':digest[7:]}
    return None

def info(): return {**STATE,'current':version(),'auto':settings()['auto'],'mac':sys.platform=='darwin'}

def check():
    """Ask GitHub once. Returns True if there is a newer version."""
    if not number(version()): return False
    with LOCK:
        if STATE['state'] in ('downloading','ready'): return True
        with fetch(LATEST) as r: found=newer(json.load(r),version(),suffix())
        FOUND.clear(); FOUND.update(found or {}); STATE.update(state='available' if found else 'none',version=found and found['version'],progress=0,error=None); return bool(found)

def matches(p,f):
    if not p.is_file() or p.stat().st_size!=f['size']: return False
    h=hashlib.sha256()
    with p.open('rb') as x:
        while chunk:=x.read(1<<20): h.update(chunk)
    return h.hexdigest()==f['sha256']

def download():
    """Load the installer and compare its checksum. Runs in a thread of its own."""
    with LOCK:
        if not FOUND or STATE['state'] in ('downloading','ready'): return
        STATE.update(state='downloading',progress=0,error=None)
    f=dict(FOUND); target=folder()/f['name']; part=target.with_name(target.name+'.part')
    try:
        folder().mkdir(parents=True,exist_ok=True)
        for p in folder().iterdir():
            if p.suffix in ('.exe','.dmg','.part') and p!=target: p.unlink(missing_ok=True)  # installers of older versions
        if not matches(target,f):
            if shutil.disk_usage(folder()).free<f['size']+500*2**20: raise RuntimeError('Not enough disk space for the update.')
            with fetch(f['url']) as r,part.open('wb') as out:
                done=0
                while chunk:=r.read(1<<18):
                    out.write(chunk); done+=len(chunk); STATE['progress']=min(1,done/f['size'])
                    if done>f['size']: break
            if not matches(part,f): raise RuntimeError('The downloaded update is damaged. Please try again.')
            os.replace(part,target)
        STATE.update(state='ready',progress=1)
    except Exception as e: part.unlink(missing_ok=True); STATE.update(state='error',error=str(e) if isinstance(e,RuntimeError) else f'The update could not be downloaded ({e}).')

def install():
    """Start the installer. On Windows the caller then has to end the program; the installer starts the new version."""
    target=folder()/FOUND.get('name','')
    if STATE['state']!='ready' or not matches(target,FOUND):
        STATE.update(state='available' if FOUND else 'none'); raise RuntimeError('The update has to be downloaded again.')
    if paths.WINDOWS: subprocess.Popen([str(target),'/SILENT','/SUPPRESSMSGBOXES','/NORESTART','/relaunch=1'],creationflags=subprocess.DETACHED_PROCESS|subprocess.CREATE_NEW_PROCESS_GROUP,close_fds=True); return True
    subprocess.Popen(['open',str(target)]); return False

def watch():
    """At the start, once a day and when the window is opened again (OPENED), but not more often than every ten minutes: look
    for a new version and load it, if the user has not switched that off."""
    last=-DAY
    while True:
        if time.monotonic()-last>600 and settings()['auto']:
            last=time.monotonic()
            try:
                if check(): download()
            except Exception as e: print(f'Update check: {type(e).__name__}: {e}',file=sys.stderr)  # offline: try again later
        OPENED.wait(DAY); OPENED.clear()
