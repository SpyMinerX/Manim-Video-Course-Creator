"""Course files on the disk: the open and save dialogs of the system, and which file a course was opened from or saved to.
The page never sends a path: a file is only read or written after the user has picked it in a dialog of the system."""
from __future__ import annotations
import ctypes, hashlib, json, os, shutil, subprocess, sys, threading
from pathlib import Path
import course, edit, paths, render
ONE=threading.Lock()  # one dialog at a time
class NoDialog(RuntimeError): pass

def _windows(save,name,folder):
    from ctypes import wintypes as w
    class Data(ctypes.Structure):
        _fields_=[('size',w.DWORD),('owner',w.HWND),('instance',w.HINSTANCE),('filter',w.LPCWSTR),('custom',w.LPWSTR),('custom_size',w.DWORD),('index',w.DWORD),('file',w.LPWSTR),('file_size',w.DWORD),('title_buffer',w.LPWSTR),('title_size',w.DWORD),
            ('folder',w.LPCWSTR),('title',w.LPCWSTR),('flags',w.DWORD),('offset',w.WORD),('extension',w.WORD),('default',w.LPCWSTR),('data',w.LPARAM),('hook',w.LPVOID),('template',w.LPCWSTR),('reserved',w.LPVOID),('reserved2',w.DWORD),('more',w.DWORD)]
    text=ctypes.create_unicode_buffer(name,4096); d=Data(); d.size=ctypes.sizeof(d); d.file=ctypes.cast(text,w.LPWSTR); d.file_size=4096; d.folder=folder; d.default='course'
    d.filter='Course files (*.course)\0*.course;*.json\0All files\0*.*\0'; d.title='Save course' if save else 'Open course'
    user=ctypes.WinDLL('user32'); user.GetForegroundWindow.restype=w.HWND; d.owner=user.GetForegroundWindow()  # the window with the page, so that the dialog is in front of it
    d.flags=0x80000|0x8|0x4|(0x2|0x800 if save else 0x1000|0x800)  # Explorer look, keep the working folder, no read-only box, ask before replacing or: the file must exist
    ole=ctypes.WinDLL('ole32'); started=ole.CoInitializeEx(None,2)>=0; box=ctypes.WinDLL('comdlg32')
    try: done=(box.GetSaveFileNameW if save else box.GetOpenFileNameW)(ctypes.byref(d))
    finally: started and ole.CoUninitialize()
    if not done and (code:=box.CommDlgExtendedError()): raise NoDialog(f'dialog error {code}')
    return text.value if done else None

def _script(save,name,folder):
    quote=lambda t:'"'+t.replace('\\','\\\\').replace('"','\\"')+'"'; at=f' default location (POSIX file {quote(folder)})' if folder else ''
    return f'choose file name with prompt "Save course" default name {quote(name)}{at}' if save else f'choose file with prompt "Open course"{at}'
def _mac(save,name,folder):
    r=subprocess.run(['osascript','-e','activate','-e',f'POSIX path of ({_script(save,name,folder)})'],capture_output=True,text=True)
    if r.returncode and '-128' not in r.stderr: raise NoDialog(r.stderr.strip())  # -128: cancelled
    return r.stdout.strip() or None

def _linux(save,name,folder):
    if not shutil.which('zenity'): raise NoDialog('zenity is not installed')
    return subprocess.run(['zenity','--file-selection','--filename',os.path.join(folder or '',name),*(['--save','--confirm-overwrite'] if save else [])],capture_output=True,text=True).stdout.strip() or None

def ask(save=False,name='',folder=None):
    """Path the user picked, None if cancelled. Raises NoDialog if this computer cannot show one."""
    if not ONE.acquire(blocking=False): raise RuntimeError('A file window is already open. It may be behind this window.')
    try: found=(_windows if paths.WINDOWS else _mac if sys.platform=='darwin' else _linux)(save,name,folder)
    except OSError as e: raise NoDialog(str(e)) from None
    finally: ONE.release()
    if not found: return None
    p=Path(found); return p.with_name(p.name+'.course') if save and p.suffix.lower()!='.course' else p

# ---------- the file that belongs to a course ----------
def note(c): return c.work/'file.json'
def stat(p): s=p.stat(); return [s.st_size,s.st_mtime_ns]
def stamp(c,full):
    """Changes when the course has something that is not in its file yet."""
    music=[(p.name,*stat(p)) for p in sorted(c.videos.glob('**/music/*'))]; media=[(n,*stat(p)) for n,p in course.media_files(c,render.load_scenes(False,c))] if full else []
    return hashlib.sha256(json.dumps([edit.doc(c),music,media],ensure_ascii=False).encode()).hexdigest()
def linked(c):
    try: d=json.loads(note(c).read_text(encoding='utf-8')); return {**d,'path':Path(d['path'])}
    except (OSError,ValueError,KeyError): return None
def link(c,path,full): course.write(note(c),json.dumps({'path':str(path),'full':full,'stat':stat(path),'stamp':stamp(c,full)}))
def unlink(c): note(c).unlink(missing_ok=True)
def state(c):
    d=linked(c); return {'name':d['path'].name,'path':str(d['path']),'full':d['full'],'saved':d['path'].is_file() and d['stamp']==stamp(c,d['full'])} if d else {'name':None}

def same(raw,c):
    """Does the file hold the same scripts and animations as the loaded course?"""
    return course.dump(raw)==course.dump(course.load(course.dump(course.pack(c.base)))[0])

def load(path,how=None):
    """Open a file. how: None, 'mine' (keep the version on this computer) or 'file' (take the scripts of the file).
    Returns (course, notes for the user, True if the course now holds what is in the file: then they belong together)."""
    full=course.is_full(path); data,_=course.load(course.read_full(path) if full else path.read_bytes()); there=(render.ROOT/'courses'/data['id']/'course.json').is_file()
    if there:
        c=render.get_course(data['id']); d=linked(c); equal=same(data,c)
        if d and d['path']==path and d['stat']==stat(path) or how=='mine' or equal and not full: return c,[],equal
        if not equal and how!='file': raise Differs(c)
    c,notes=render.import_course(path,there); return c,notes,not any('Yours were kept' in n for n in notes)
class Differs(Exception):
    def __init__(self,c): self.course=c; super().__init__('This course is already on this computer, in a different version.')

def save(c,path,full):
    """Write the course to a file. The old file stays complete until the new one is finished."""
    if path.is_file() and not full and course.is_full(path): raise ValueError(f'“{path.name}” contains recordings and videos. Saving only the scripts there would remove them. Choose another file, or save everything.')
    if full: count=course.save_full(c,path)
    else:
        count=0; tmp=path.with_name(path.name+'.tmp')
        try: tmp.write_bytes(render.export_course(c).encode()); os.replace(tmp,path)
        finally: tmp.unlink(missing_ok=True)
    link(c,path,full); return count
