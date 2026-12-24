"""Finding, downloading and checking a new version."""
import hashlib, io, sys, tempfile, unittest
from pathlib import Path
from unittest import mock
sys.path[:0]=[str(Path(__file__).resolve().parents[1])]
import update
DATA=b'installer'*1000
def release(tag='v1.2.0',**change):
    a={'name':'VideoCourseCreator-1.2.0-Windows-Setup.exe','browser_download_url':update.FILES+'v1.2.0/VideoCourseCreator-1.2.0-Windows-Setup.exe','size':len(DATA),'digest':'sha256:'+hashlib.sha256(DATA).hexdigest()}|change
    return {'tag_name':tag,'assets':[{**a,'name':'other.dmg'},a]}
END='-Windows-Setup.exe'

class UpdateTest(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup); self.home=Path(t.name)
        for p in (mock.patch.object(update.paths,'ROOT',self.home),mock.patch.dict(update.FOUND,clear=True),mock.patch.dict(update.STATE,{'state':'none','version':None,'progress':0,'error':None})): p.start(); self.addCleanup(p.stop)
    def find(self): update.FOUND.update(update.newer(release(),'1.1.9',END)); update.STATE.update(state='available',version='1.2.0')
    def test_only_newer_versions(self):
        self.assertEqual(update.newer(release(),'1.1.9',END)['version'],'1.2.0'); self.assertTrue(update.newer(release('v1.10.0'),'1.9.0',END))
        for current in ('1.2.0','1.3.0','2.0.0',None,''): self.assertIsNone(update.newer(release(),current,END))
        self.assertIsNone(update.newer(release()|{'prerelease':True},'1.0.0',END)); self.assertIsNone(update.newer(release(),'1.0.0','-macOS-Intel.dmg'))
    def test_only_files_of_this_project_with_checksum(self):
        for bad in ({'browser_download_url':'https://example.org/VideoCourseCreator-1.2.0-Windows-Setup.exe'},{'digest':None},{'digest':'md5:1'},{'name':'../x-Windows-Setup.exe'}): self.assertIsNone(update.newer(release(**bad),'1.0.0',END),bad)
    def test_download(self):
        self.find(); old=update.folder()/'VideoCourseCreator-1.1.0-Windows-Setup.exe'; old.parent.mkdir(parents=True); old.write_bytes(b'old')
        with mock.patch.object(update,'fetch',return_value=io.BytesIO(DATA)): update.download()
        self.assertEqual(update.STATE['state'],'ready'); self.assertEqual([p.name for p in update.folder().iterdir()],[update.FOUND['name']])
    def test_damaged_download_is_never_started(self):
        for data in (DATA[:-1],DATA+b'x',b'x'*len(DATA)):
            self.find()
            with mock.patch.object(update,'fetch',return_value=io.BytesIO(data)): update.download()
            self.assertEqual(update.STATE['state'],'error'); self.assertEqual(list(update.folder().iterdir()),[])
        self.find(); p=update.folder()/update.FOUND['name']; p.write_bytes(b'changed later'); update.STATE.update(state='ready')
        with mock.patch.object(update.subprocess,'Popen') as start, self.assertRaises(RuntimeError): update.install()
        start.assert_not_called()
    def test_source_never_asks_github(self):
        with mock.patch.object(update,'version',return_value=None),mock.patch.object(update,'fetch') as f: self.assertFalse(update.check()); f.assert_not_called()
    def test_opening_the_window_looks_again(self):
        clock=[1e6]; waits=[]; steps=iter([5,5,700,None])  # seconds until the window is opened again
        def wait(_):
            waits.append(checks.call_count); s=next(steps)
            if s is None: raise SystemExit
            clock[0]+=s
        with mock.patch.object(update,'settings',return_value={'auto':True}), mock.patch.object(update,'check',return_value=False) as checks, mock.patch.object(update.time,'monotonic',lambda:clock[0]), mock.patch.object(update,'OPENED',mock.Mock(wait=wait)), self.assertRaises(SystemExit): update.watch()
        self.assertEqual(waits,[1,1,1,2])  # at the start, not again within ten minutes, then again
    def test_setting(self): self.assertTrue(update.settings()['auto']); update.set_auto(False); self.assertFalse(update.settings()['auto'])
if __name__=='__main__': unittest.main()
