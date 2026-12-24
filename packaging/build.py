#!/usr/bin/env python3
"""Build the self-contained app: python packaging/build.py --version 1.0.0

Needs packaging/requirements.txt. Fetches TinyTeX, the speech model and the noise filter into .tools/ if they are missing,
runs PyInstaller, tests the result and writes the installer (Windows, needs Inno Setup) or disk image (macOS) to dist/."""
import argparse, hashlib, json, lzma, os, platform, shutil, subprocess, sys, tarfile, tempfile, time, urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; TOOLS=ROOT/'.tools'; DIST=ROOT/'dist'; NAME='Video Course Creator'; WINDOWS=os.name=='nt'; MAC=sys.platform=='darwin'
def run(*cmd,**kw): print('+',*map(str,cmd),flush=True); return subprocess.run([str(c) for c in cmd],check=True,**kw)

def tex():
    if (TOOLS/'TinyTeX').is_dir(): return
    head={'Accept':'application/vnd.github+json'}|({'Authorization':'Bearer '+os.environ['GITHUB_TOKEN']} if os.environ.get('GITHUB_TOKEN') else {})
    with urllib.request.urlopen(urllib.request.Request('https://api.github.com/repos/rstudio/tinytex-releases/releases/latest',headers=head)) as r: assets=json.load(r)['assets']
    asset=next(a for a in assets if a['name'].startswith('TinyTeX-1-windows' if WINDOWS else 'TinyTeX-1-darwin')); print('Downloading',asset['name'],flush=True)
    with urllib.request.urlopen(asset['browser_download_url']) as r: data=r.read()
    if asset.get('digest') and asset['digest']!='sha256:'+hashlib.sha256(data).hexdigest(): sys.exit('TinyTeX: wrong checksum')
    with tempfile.TemporaryDirectory() as t:
        t=Path(t); file=t/asset['name']; file.write_bytes(data)
        if WINDOWS: run(file,'-y',f'-o{t/"out"}')
        else:
            with tarfile.open(file) as f: f.extractall(t/'out',filter='tar')
        TOOLS.mkdir(exist_ok=True); shutil.move(next(p for p in (t/'out').iterdir() if 'TinyTeX' in p.name),TOOLS/'TinyTeX')
    packages=(ROOT/'packaging/tex-packages.txt').read_text().split(); bin_=TOOLS/'TinyTeX/bin'/('windows' if WINDOWS else 'universal-darwin'); env=os.environ|{'PATH':f'{bin_}{os.pathsep}{os.environ["PATH"]}'}
    tlmgr=bin_/('tlmgr.bat' if WINDOWS else 'tlmgr'); run(tlmgr,'update','--self',env=env); run(tlmgr,'install',*packages,env=env)
    installed=subprocess.run([str(tlmgr),'info','--only-installed','--data','name'],env=env,capture_output=True,text=True,check=True).stdout.split()  # tlmgr.bat reports no errors
    if missing:=set(packages)-set(installed): shutil.rmtree(TOOLS/'TinyTeX'); sys.exit(f'TinyTeX packages were not installed: {missing}')

def icon():
    from PIL import Image, ImageDraw
    im=Image.new('RGBA',(1024,1024)); d=ImageDraw.Draw(im); d.rounded_rectangle((64,64,960,960),200,fill='#101820'); d.polygon([(380,290),(380,734),(770,512)],fill='#58B8E8')
    im.save(ROOT/'packaging/icon.ico',sizes=[(s,s) for s in (16,32,48,256)]); im.save(ROOT/'packaging/icon.icns')

def check_libraries(app):
    """Every library of the macOS app must be inside it, not in the Homebrew folder of the build machine."""
    bad=[]
    for p in app.rglob('*'):
        if p.is_symlink() or not p.is_file() or 'TinyTeX' in p.parts or not (p.suffix in ('.dylib','.so') or os.access(p,os.X_OK)): continue
        out=subprocess.run(['otool','-L',str(p)],capture_output=True,text=True,errors='replace').stdout.splitlines()[1:]
        bad+=[f'{p.name}: {l.strip()}' for l in out if any(d in l for d in ('/opt/homebrew','/usr/local','/Users/'))]
    if bad: sys.exit('Libraries outside the app:\n'+'\n'.join(bad))

MACHO={bytes.fromhex(x) for x in ('cffaedfe','cefaedfe','cafebabe','cafebabf')}
def macho(p):
    if p.is_symlink() or not p.is_file() or p.suffix in ('.a','.o','.class'): return False
    with p.open('rb') as f: return f.read(4) in MACHO
def codesign(*files):
    for i in range(5):  # the time stamp server of Apple is not always reachable
        try: return run('codesign','--force','--options','runtime','--timestamp','--entitlements',ROOT/'packaging/entitlements.plist','--sign',os.environ['SIGN_ID'],*files)
        except subprocess.CalledProcessError:
            if i==4: raise
            time.sleep(20)
def sign(app):
    """Sign with the Developer ID in SIGN_ID, otherwise only for this computer. Apple wants every program and library signed, also those among the bundled tools; codesign --deep skips them."""
    if not os.environ.get('SIGN_ID'): run('codesign','--force','--deep','--sign','-',app); run('codesign','--verify',app); return
    files=sorted((p for p in app.rglob('*') if macho(p)),key=lambda p:-len(p.parts)); print(len(files),'programs and libraries to sign',flush=True)
    for i in range(0,len(files),50): codesign(*files[i:i+50])
    for p in sorted(app.rglob('*.framework'),key=lambda p:-len(p.parts)):
        if not p.is_symlink(): codesign(p)
    codesign(app); run('codesign','--verify','--deep','--strict',app)
def notarize(file,staple):
    """Have Apple check the file and attach the answer, so that macOS opens it without a warning. NOTARY names the login stored in the keychain."""
    login=['--keychain-profile','notary','--keychain',os.environ['NOTARY']]; out=subprocess.run(['xcrun','notarytool','submit',str(file),*login,'--wait','--timeout','60m','--output-format','json'],capture_output=True,text=True)
    answer=json.loads(out.stdout or '{}'); print('Notarization:',answer or out.stderr,flush=True)
    if answer.get('status')!='Accepted':
        if answer.get('id'): subprocess.run(['xcrun','notarytool','log',answer['id'],*login])
        sys.exit('Apple did not accept the app.')
    run('xcrun','stapler','staple',staple)

def check_details(app,version):
    """Both programs must name the product and the version, see details() in app.spec."""
    import pefile
    for p in (app/f'{NAME}.exe',app/'worker.exe'):
        info={k.decode():v.decode() for part in pefile.PE(str(p)).FileInfo[0] if part.Key==b'StringFileInfo' for table in part.StringTable for k,v in table.entries.items()}; print(p.name,info,flush=True)
        if (info.get('ProductName'),info.get('ProductVersion'))!=(NAME,version): sys.exit(f'{p.name} has no version details')

def main():
    a=argparse.ArgumentParser(description=__doc__); a.add_argument('--version',default='0.0.0'); a.add_argument('--no-installer',action='store_true'); a=a.parse_args(); version=a.version.lstrip('v')
    run(sys.executable,ROOT/'app/setup_audio.py'); tex(); icon(); (ROOT/'build').mkdir(exist_ok=True); (ROOT/'build/version.txt').write_text(version)
    run(sys.executable,'-m','PyInstaller','--noconfirm','--log-level','WARN','--distpath',DIST,'--workpath',ROOT/'build',ROOT/'packaging/app.spec',env=os.environ|{'APP_VERSION':version})
    app=DIST/f'{NAME}.app' if MAC else DIST/NAME; target=app/'Contents/Resources/bundled' if MAC else app/'bundled'; print('Copying tools',flush=True); shutil.copytree(TOOLS,target,symlinks=True,dirs_exist_ok=True)
    if MAC: sign(app); check_libraries(app)
    if WINDOWS: check_details(app,version)
    run(sys.executable,ROOT/'packaging/smoke.py',app/f'Contents/MacOS/{NAME}' if MAC else app/f'{NAME}.exe')
    if a.no_installer: return
    if WINDOWS:
        iscc=shutil.which('iscc') or next((p for v in ('ProgramFiles(x86)','ProgramFiles') for p in Path(os.environ[v]).glob('Inno Setup */ISCC.exe')),None)
        if not iscc: sys.exit('Inno Setup is missing: https://jrsoftware.org/isdl.php')
        run(iscc,'/Qp',f'/DVersion={version}',ROOT/'packaging/installer.iss')
    if MAC:
        signed=bool(os.environ.get('SIGN_ID')); dmg=DIST/f"VideoCourseCreator-{version}-macOS-{'AppleSilicon' if platform.machine()=='arm64' else 'Intel'}.dmg"
        if signed: file=ROOT/'build/app.zip'; run('codesign','--verify','--deep','--strict',app); run('ditto','-c','-k','--keepParent',app,file); notarize(file,app)
        import dmg as image
        for i in range(8):  # macOS sometimes still scans the new files: "Resource busy"
            dmg.unlink(missing_ok=True); print('Writing',dmg.name,flush=True)
            try: image.build(app,dmg,NAME,ROOT/'build/dmg'); break
            except Exception as e:
                if i==7: raise
                print(e,flush=True); time.sleep(10)
        if signed: run('codesign','--timestamp','--sign',os.environ['SIGN_ID'],dmg); notarize(dmg,dmg); run('spctl','--assess','--type','open','--context','context:primary-signature','-v',dmg)
if __name__=='__main__': main()
