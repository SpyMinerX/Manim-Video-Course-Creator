# PyInstaller recipe, started by packaging/build.py. One folder with two programs on Windows: the app (no console) and
# worker.exe, a console program that runs Manim. TinyTeX and the audio tools are copied next to it afterwards.
import os, re, sys
from PyInstaller.utils.hooks import collect_all, copy_metadata
ROOT=os.path.dirname(SPECPATH); VERSION=os.environ.get('APP_VERSION','0.0.0'); NAME='Video Course Creator'
datas=[(f'{ROOT}/engine/*.py','engine'),(f'{ROOT}/examples/*.course','examples'),(f'{ROOT}/COURSE_FORMAT.md','.'),(f'{ROOT}/LICENSE.md','.'),(f'{ROOT}/packaging/THIRD_PARTY.md','.'),(f'{ROOT}/build/version.txt','.')]+[(f'{ROOT}/app/{n}','app') for n in os.listdir(f'{ROOT}/app') if n.endswith(('.html','.css','.js'))]
binaries=[]; hidden=['certifi','course','json','math','random','itertools','colorsys']
for package in ('certifi','webview','manim','manimpango','vosk','imageio_ffmpeg','av','moderngl','moderngl_window','glcontext','pathops','mapbox_earcut','isosurfaces','svgelements'):
    d,b,h=collect_all(package); datas+=d; binaries+=b; hidden+=h
for package in ('manim','imageio_ffmpeg'): datas+=copy_metadata(package)
a=Analysis([f'{ROOT}/main.py'],pathex=[ROOT,f'{ROOT}/app'],datas=datas,binaries=binaries,hiddenimports=hidden,excludes=['tkinter','IPython','matplotlib','pytest','PyQt5','PySide6','manim.renderer.shaders.tests'])
pyz=PYZ(a.pure); icon=f'{ROOT}/packaging/icon.'+('icns' if sys.platform=='darwin' else 'ico'); icon=icon if os.path.isfile(icon) else None
def details(name):
    """What Windows shows under Properties > Details. Antivirus programs trust programs without it less."""
    from PyInstaller.utils.win32.versioninfo import FixedFileInfo, StringFileInfo, StringStruct, StringTable, VarFileInfo, VarStruct, VSVersionInfo
    number=tuple([int(n) for n in re.findall(r'\d+',VERSION)[:3]]+[0]*4)[:4]
    texts={'CompanyName':'SpyMinerX','FileDescription':NAME if name==NAME else NAME+' (rendering)','FileVersion':VERSION,'InternalName':name,'LegalCopyright':'SpyMinerX','OriginalFilename':name+'.exe','ProductName':NAME,'ProductVersion':VERSION}
    return VSVersionInfo(FixedFileInfo(filevers=number,prodvers=number),[StringFileInfo([StringTable('040904B0',[StringStruct(k,v) for k,v in texts.items()])]),VarFileInfo([VarStruct('Translation',[1033,1200])])])
def exe(name,console): return EXE(pyz,a.scripts,[],exclude_binaries=True,name=name,console=console,icon=icon,upx=False,version=details(name) if sys.platform=='win32' else None)
programs=[exe(NAME,False)]+([exe('worker',True)] if sys.platform=='win32' else [])
folder=COLLECT(*programs,a.binaries,a.datas,name=NAME,upx=False)
if sys.platform=='darwin':
    BUNDLE(folder,name=NAME+'.app',icon=icon,bundle_identifier='dev.spyminer.video-course-creator',version=VERSION,info_plist={'NSHighResolutionCapable':True,'LSMinimumSystemVersion':'15.0','NSAppTransportSecurity':{'NSAllowsLocalNetworking':True},'NSMicrophoneUsageDescription':'Needed to record your voice-over.'})
