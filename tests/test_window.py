"""The window of the app without a screen: who decides about closing, and what happens if there is no web view."""
import sys, tempfile, time, unittest
from pathlib import Path
from unittest import mock
ROOT=Path(__file__).resolve().parent.parent; sys.path[:0]=[str(ROOT),str(ROOT/'app')]
import paths, server, window

class Closing(unittest.TestCase):
    def setUp(self): self.api=window.Api(); self.api._w=mock.Mock()
    def test_page_decides(self):
        self.assertIs(self.api._closing(),False); self.api.heard(); self.api._asked-=60; self.assertIs(self.api._closing(),False)  # the question is open: the window stays
        for _ in range(50):
            if self.api._w.run_js.call_count==2: break
            time.sleep(.02)
        self.api._w.run_js.assert_called_with('askQuit()'); self.api.quit(); self.assertIsNone(self.api._closing())
    def test_page_that_hangs(self):
        self.assertIs(self.api._closing(),False); self.assertIs(self.api._closing(),False)  # a double click is not a second attempt
        self.api._asked-=3; self.assertIsNone(self.api._closing())

class Fallback(unittest.TestCase):
    def setUp(self):
        d=tempfile.TemporaryDirectory(); self.addCleanup(d.cleanup); (Path(d.name)/'.cache').mkdir(); (Path(d.name)/'.cache/port').write_text('8790'); p=mock.patch.object(paths,'ROOT',Path(d.name)); p.start(); self.addCleanup(p.stop)
    def opened(self,**show):
        with mock.patch.object(window,'show',**show) as w, mock.patch.object(server,'open_browser') as b: server.open_window('http://127.0.0.1:8790'); return w.called,b.called
    def test_window_or_browser(self):
        self.assertEqual(self.opened(),(True,False)); self.assertEqual(self.opened(side_effect=RuntimeError('no web view')),(True,True))
        with mock.patch.object(server,'open_browser') as b: server.in_browser(True); b.assert_called_once_with('http://127.0.0.1:8790')
        self.assertEqual(self.opened(),(False,True)); server.in_browser(False); self.assertEqual(self.opened(),(True,False))

if __name__=='__main__': unittest.main()
