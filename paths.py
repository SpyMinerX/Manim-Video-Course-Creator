"""Where things are. HERE: program files (read-only in the packaged app). ROOT: the user's data, with courses/.
From source both are this folder. The packaged app keeps all data in "Video Course Creator" in the home folder,
so that updating or removing the program never touches a recording. COURSE_HOME overrides ROOT."""
from __future__ import annotations
import os, shutil, subprocess, sys
from pathlib import Path
FROZEN=bool(getattr(sys,'frozen',False)); WINDOWS=os.name=='nt'
HERE=Path(sys._MEIPASS) if FROZEN else Path(__file__).resolve().parent
ROOT=Path(os.environ.get('COURSE_HOME') or (Path.home()/'Video Course Creator' if FROZEN else HERE))
_exe=Path(sys.executable).resolve().parent
TOOLS=HERE/'.tools' if not FROZEN else _exe.parent/'Resources/bundled' if sys.platform=='darwin' else _exe/'bundled'  # TinyTeX, vosk, deepfilter
QUIET={'creationflags':subprocess.CREATE_NO_WINDOW} if WINDOWS else {}  # no console windows popping up

def long(p):
    """The path without short Windows names such as RUNNER~1: LaTeX cannot read a path with ~."""
    return Path(p).resolve() if WINDOWS and '~' in str(p) else Path(p)

def program(name):
    """ffmpeg (or ffprobe) to use: the bundled one in the packaged app, else the one on PATH, else that of imageio-ffmpeg."""
    found=shutil.which(name)
    if found and not FROZEN: return found
    if name=='ffmpeg':
        try: import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
        except (ImportError,RuntimeError): pass
        for p in sorted(HERE.glob('.venv/[Ll]ib/**/imageio_ffmpeg/binaries/ffmpeg-*')): return str(p)
    return found

def python():
    """Command that runs Python code of this project: the packaged worker, the project's .venv, or this Python."""
    if FROZEN: worker=Path(sys.executable).with_name('worker.exe'); return [str(worker if worker.is_file() else sys.executable)]
    return [str(next((p for p in (HERE/'.venv/Scripts/python.exe',HERE/'.venv/bin/python') if p.is_file()),sys.executable)),str(HERE/'main.py')]

def tool_env():
    """Environment for Manim: TinyTeX first on PATH, its caches in a folder that can be written."""
    dirs=[d for d in (TOOLS/'TinyTeX/bin/windows',TOOLS/'TinyTeX/bin/universal-darwin',TOOLS/'TinyTeX/bin/x86_64-linux',HERE/'.venv/Scripts',HERE/'.venv/bin') if d.is_dir()]
    env=os.environ|{'PYTHONUTF8':'1','PATH':os.pathsep.join([str(d) for d in dirs]+[os.environ.get('PATH','')])}
    if FROZEN and (TOOLS/'TinyTeX').is_dir(): env|={'TEXMFVAR':str(ROOT/'.cache/texmf-var'),'TEXMFCONFIG':str(ROOT/'.cache/texmf-config'),'TEXMFHOME':str(ROOT/'.cache/texmf')}
    return env

def ram():
    """Memory in GB, 8 if unknown."""
    try:
        if not WINDOWS: return os.sysconf('SC_PAGE_SIZE')*os.sysconf('SC_PHYS_PAGES')/2**30
        import ctypes
        class Status(ctypes.Structure): _fields_=[('length',ctypes.c_ulong),('load',ctypes.c_ulong)]+[(n,ctypes.c_ulonglong) for n in ('total','free','a','b','c','d','e')]
        s=Status(); s.length=ctypes.sizeof(s); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(s)); return s.total/2**30
    except (OSError,ValueError,AttributeError): return 8
def workers(): return int(max(1,min(8,(os.cpu_count() or 2)//2,ram()//2)))  # scenes rendered at the same time; about 1 GB each at 1080p
