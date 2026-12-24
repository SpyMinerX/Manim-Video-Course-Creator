"""The window of the app: the web view that belongs to the system (WebView2 on Windows, WebKit on macOS). It only shows the
page; the server is a program of its own, so rendering goes on when the window is closed."""
from __future__ import annotations
import json, os, sys, threading, time, urllib.error, urllib.request
from pathlib import Path
import paths
TITLE='Video Course Creator'

class Api:
    """What the page may ask the window to do: window.pywebview.api"""
    def __init__(self): self._w=None; self._done=False; self._asked=0; self._heard=False; self._error=None
    def heard(self): self._heard=True  # the page asks the user itself whether the window may close
    def quit(self): self._done=True; threading.Timer(.1,self._w.destroy).start()
    def fullscreen(self): self._w.toggle_fullscreen()
    def title(self,text): self._w.set_title(str(text)[:200])
    def _closing(self):
        """The page decides. Only if it did not react to the first attempt, the second one closes the window."""
        if self._done or self._asked and not self._heard and time.monotonic()-self._asked>2: return None
        self._asked=time.monotonic(); self._heard=False; threading.Thread(target=self._w.run_js,args=('askQuit()',),daemon=True).start(); return False

def _watch(api,url):
    """The server has ended, for example to install an update: the window must not keep the program files busy."""
    api._w.events.shown.wait(60); gone=False
    while not gone and not api._done:
        time.sleep(1)
        try: urllib.request.urlopen(url+'/api/alive',timeout=5).close()
        except urllib.error.HTTPError: pass
        except OSError as e: gone=isinstance(getattr(e,'reason',e),ConnectionRefusedError)  # only this is certain; a busy server is just slow
    if not api._done: api.quit()

def _windows(url,api):
    """The microphone is allowed for our own page only, and text can be copied with the right mouse button."""
    from webview.platforms import edgechromium as e
    from Microsoft.Web.WebView2.Core import CoreWebView2PermissionKind as Kind, CoreWebView2PermissionState as State
    ready=e.EdgeChrome.on_webview_ready
    def on_ready(self,sender,args):
        if not args.IsSuccess: api._error=str(args.InitializationException); return api.quit()  # show() reports it
        def permit(_,a): a.State=State.Allow if str(a.Uri).startswith(url) and a.PermissionKind in (Kind.Microphone,Kind.ClipboardRead) else State.Deny
        sender.CoreWebView2.PermissionRequested+=permit
        ready(self,sender,args)
        sender.CoreWebView2.Settings.AreDefaultContextMenusEnabled=True
    e.EdgeChrome.on_webview_ready=on_ready

def _mac(url):
    """macOS asks for the microphone once, in the name of the app. Without this, WebKit would ask again every time."""
    import objc
    from webview.platforms import cocoa
    def permit(self,view,origin,frame,kind,answer): answer(1 if origin.host()=='127.0.0.1' and kind==1 else 2)  # kind 1: microphone; 1 = allow, 2 = deny
    name=b'webView:requestMediaCapturePermissionForOrigin:initiatedByFrame:type:decisionHandler:'
    objc.classAddMethods(cocoa.BrowserView.BrowserDelegate,[objc.selector(permit,selector=name,signature=b'v@:@@@q@?')])

def show(url,check=None):
    """Open the window and wait until it is closed. Raises an exception if this computer cannot show it."""
    import webview
    webview.settings['ALLOW_DOWNLOADS']=True; api=Api()
    if port:=os.environ.get('COURSE_DEBUG_PORT'): webview.settings['REMOTE_DEBUGGING_PORT']=int(port)  # for the tests
    if paths.WINDOWS: _windows(url,api)
    elif sys.platform=='darwin': _mac(url)
    try: room=webview.screens[0]; size={'width':min(1500,room.width-60),'height':min(940,room.height-90)}
    except Exception: size={'width':1280,'height':800}
    api._w=w=webview.create_window(TITLE,url,js_api=api,**size,min_size=(900,600),background_color='#101820',text_select=True)
    w.events.closing+=api._closing; threading.Thread(target=_watch,args=(api,url),daemon=True).start()
    if check: threading.Thread(target=check,args=(w,api),daemon=True).start()
    try: webview.start(gui='edgechromium' if paths.WINDOWS else None,private_mode=False,storage_path=str(paths.ROOT/'.cache/webview'))
    finally:
        try: urllib.request.urlopen(urllib.request.Request(url+'/api/bye',data=b'x'),timeout=3).close()
        except OSError: pass
    if api._error: raise RuntimeError(api._error)

CHECK='''(async () => { const r = { secure: isSecureContext, native: !!window.pywebview, menu: [...document.querySelectorAll('#menubar > div > button')].map(b => b.textContent), start: !document.getElementById('start').hidden, agent: navigator.userAgent };
  try { const c = new AudioContext({ sampleRate: 48000 }); await c.audioWorklet.addModule('/worklet.js'); r.worklet = c.sampleRate; } catch (e) { r.worklet = String(e); }
  try { r.devices = (await navigator.mediaDevices.enumerateDevices()).length; } catch (e) { r.devices = String(e); }
  r.mic = await Promise.race([new Promise(d => setTimeout(() => d('no answer'), 8000)), navigator.mediaDevices.getUserMedia({ audio: { channelCount: { ideal: 2 }, echoCancellation: false } }).then(s => JSON.stringify(s.getAudioTracks()[0].getSettings()), e => String(e))]);
  window.windowCheck = JSON.stringify(r); })()'''
def check(url,target):
    """Test of the packaged app: open the window, look at the page in it, close it again and write down what was found."""
    def look(w,api):
        found={'error':'The page was not loaded'}
        try:
            if w.events.loaded.wait(60):
                w.run_js(CHECK); end=time.time()+30
                while time.time()<end and not (text:=w.evaluate_js('window.windowCheck || ""')): time.sleep(.5)
                found=json.loads(text) if text else {'error':'The page did not answer'}
        except Exception as e: found={'error':f'{type(e).__name__}: {e}'}
        Path(target).write_text(json.dumps(found),encoding='utf-8'); api.quit()
    show(url,look)
