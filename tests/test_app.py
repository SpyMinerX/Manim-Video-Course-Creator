"""Editor, render queue and what decides whether a clip is up to date."""
import json, sys, tempfile, time, unittest
from pathlib import Path
from unittest import mock
ROOT=Path(__file__).resolve().parents[1]; sys.path[:0]=[str(ROOT)]
import course, edit, jobs, render
EXAMPLE=ROOT/'examples/pendulum.course'

class AppTest(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory(ignore_cleanup_errors=True); self.addCleanup(t.cleanup); p=mock.patch.object(render,'ROOT',Path(t.name)); p.start(); self.addCleanup(p.stop); self.c,_=render.import_course(EXAMPLE); edit.UNDO.clear()
    def files(self): return {p.relative_to(self.c.base).as_posix():p.read_bytes() for p in self.c.base.rglob('*') if p.is_file() and '.work' not in p.parts}
    def scene(self,sid): return next(s for s in render.load_scenes(False,self.c) if s.id==sid)
    def body(self,sid,**change): i=edit.scene_info(self.c,sid); return {'base':i['base'],'scene':{**i['scene'],**change},'source':i['source']}
    def clip(self,sid,q='preview'): s=self.scene(sid); p=render.clip_path(s,q); p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(b'video'); return s

    def test_saving_a_scene_changes_only_its_files(self):
        before=self.files(); edit.save_scene(self.c,'01_02',self.body('01_02',voice='A new text. It has two lines.',duration=None)); now=self.files(); changed={k for k in before|now if before.get(k)!=now.get(k)}
        self.assertEqual({Path(k).name for k in changed}-{'course.json'},{'scenes.md'}); s=self.scene('01_02'); self.assertEqual(s.voice,'A new text. It has two lines.'); self.assertGreaterEqual(s.duration,10)
    def test_bad_input_writes_nothing(self):
        before=self.files()
        for change in ({'visual':{'type':'steps','items':[]}},{'voice':''}):
            with self.assertRaises(course.CourseError): edit.save_scene(self.c,'01_01',self.body('01_01',**change))
        self.assertEqual(before,self.files())
    def test_second_window_does_not_overwrite(self):
        old=self.body('01_01',title='Second'); edit.save_scene(self.c,'01_01',self.body('01_01',title='First'))
        with self.assertRaises(edit.Conflict): edit.save_scene(self.c,'01_01',old)
        self.assertEqual(self.scene('01_01').title,'First')
    def test_own_animation(self):
        code='    def v_mine(self):\n        # kommentar äöü\n        self.a(Write(txt("Hi", 40, Y)))'; b=self.body('01_01',visual='mine'); b['source']=code; edit.save_scene(self.c,'01_01',b)
        i=edit.scene_info(self.c,'01_01'); self.assertEqual((i['source'],i['used']['mine'],self.scene('01_01').visual),(code,1,'mine')); self.assertTrue(edit.trusted(self.c))
        for bad in ('    def v_other(self): pass','    def v_mine(self):\n  x=(','import os'):
            b=self.body('01_01'); b['source']=bad
            with self.assertRaises(course.CourseError): edit.save_scene(self.c,'01_01',b)
    def test_scenes_are_never_renumbered_and_recordings_stay(self):
        s=self.scene('01_04'); take=s.folder/'voiceover/takes/01_04/take_001.wav'; take.parent.mkdir(parents=True); take.write_bytes(b'voice')
        edit.change(self.c,'delete_scene',{'id':'01_04'}); self.assertTrue(take.is_file()); self.assertEqual(edit.change(self.c,'add_scene',{'id':'01_01'}),'01_05')
        self.assertEqual([x.id for x in render.load_scenes(False,self.c)],['01_01','01_05','01_02','01_03']); edit.change(self.c,'move_scene',{'id':'01_05','by':1}); self.assertEqual([x.id for x in render.load_scenes(False,self.c)],['01_01','01_02','01_05','01_03'])
        with self.assertRaises(ValueError): edit.change(self.c,'undo',{})
    def test_undo_restores_everything(self):
        before=self.files(); edit.change(self.c,'delete_scene',{'id':'01_02'}); self.assertTrue(edit.outline(self.c)['undo']); edit.change(self.c,'undo',{}); self.assertEqual(before,self.files())
        new=edit.change(self.c,'add_episode',{'title':'Énergie & more','chapter':'01'}); self.assertEqual(new,'02_01'); before=self.files(); edit.change(self.c,'delete_episode',{'id':'02'}); self.assertNotIn('02_01',[s.id for s in render.load_scenes(False,self.c)]); edit.change(self.c,'undo',{}); self.assertEqual(before,self.files())
        edit.change(self.c,'delete_episode',{'id':'02'}); self.assertEqual(edit.change(self.c,'add_episode',{'title':'Next','chapter':'','chapterTitle':'Two'}),'03_01')
    def test_new_course(self):
        a,b=(edit.create({'title':'Größe & Maß','language':'de'}) for _ in range(2)); self.assertNotEqual(a.id,b.id); self.assertEqual(len(render.load_scenes(True,a)),1); self.assertEqual(edit.create({'title':'CON'}).id,'course-con')
    def test_settings(self):
        edit.change(self.c,'settings',{'title':'New','wpm':120,'intro':'01_01','links':[['Web','example.org']]}); c=render.get_course('pendulum'); self.assertEqual((c.meta['title'],c.intro,c.meta['wpm']),('New','01_01',120))
        with self.assertRaises(course.CourseError): edit.change(self.c,'settings',{'intro':'09_09'})

    def test_clip_state(self):
        for i in ('01_01','01_02'): self.clip(i)
        self.assertEqual(render.clip_state(self.scene('01_01'),'preview'),'ok')
        edit.save_scene(self.c,'01_01',self.body('01_01',voice='Other text, same length of the scene.')); self.assertEqual(render.clip_state(self.scene('01_01'),'preview'),'ok')  # the text is not in the picture
        edit.save_scene(self.c,'01_01',self.body('01_01',title='Other')); self.assertEqual([render.clip_state(self.scene(i),'preview') for i in ('01_01','01_02','01_03')],['old','ok','none'])
        edit.change(self.c,'settings',{'footer':'NEW'}); self.assertEqual(render.clip_state(render.load_scenes(False,render.get_course('pendulum'))[1],'preview'),'old')
    def test_changed_animation_code_affects_only_its_scenes(self):
        own=next(s.id for s in render.load_scenes(False,self.c) if s.visual!='builtin'); b=self.body('01_01',visual='extra'); b['source']='    def v_extra(self):\n        self.hold()'; edit.save_scene(self.c,'01_01',b); [self.clip(i) for i in (own,'01_01')]
        b=self.body('01_01'); b['source']+='\n        self.hold()'; edit.save_scene(self.c,'01_01',b); self.assertEqual([render.clip_state(self.scene(i),'preview') for i in (own,'01_01')],['ok','old'])
    def test_voice_state(self):
        s=self.scene('01_01'); p=s.folder/'voiceover'; (p/'takes/01_01').mkdir(parents=True); (p/'01_01.wav').write_bytes(b'x'); (p/'takes/01_01/export.json').write_text('{"sha256":"x"}'); self.assertEqual(edit.voice_state(self.scene('01_01')),'ok')
        edit.save_scene(self.c,'01_01',self.body('01_01',voice='Something else is said here now.')); self.assertEqual(edit.voice_state(self.scene('01_01')),'old')

    def test_queue(self):
        done=[]
        def fake(s,q,backend='local',force=False):
            if s.id=='01_02': raise RuntimeError('broken')
            done.append(s.id); return 1
        def wait(j):
            for _ in range(200):
                if j.state not in ('waiting','running'): return j
                time.sleep(.02)
            self.fail('queue hangs')
        with mock.patch.object(render,'render',fake),mock.patch.object(render,'assemble') as make:
            j=wait(jobs.start(self.c,{'episodes':['01'],'quality':'preview'})); self.assertEqual((j.state,sorted(done),make.called),('error',['01_01','01_03','01_04'],False)); self.assertIn('01_02',j.videos[0]['error'])
            j=wait(jobs.start(self.c,{'scenes':['01_01'],'quality':'preview'})); self.assertEqual(j.state,'done')
    def test_stopping_ends_the_program(self):
        c=render.Control(); render.CONTROL.now=c
        try:
            import threading; threading.Timer(.5,c.stop).start(); t=time.time()
            with self.assertRaises(render.Cancelled): render.run([sys.executable,'-c','import time;time.sleep(30)'])
            self.assertLess(time.time()-t,8)
        finally: render.CONTROL.now=None
    @unittest.skipUnless(sys.platform=='win32','Windows only')
    def test_short_windows_names_are_expanded_for_latex(self):
        import ctypes; long=self.c.base/'a rather long folder name'; long.mkdir(); b=ctypes.create_unicode_buffer(1000); ctypes.windll.kernel32.GetShortPathNameW(str(long),b,1000)
        if '~' not in Path(b.value).name: self.skipTest('no short names on this drive')
        with mock.patch.object(render,'run') as run:
            with self.assertRaises(RuntimeError): render.manim({},'preview',Path(b.value),'x',self.c.base/'log.txt')
        self.assertNotIn('~',' '.join(run.call_args[0][0]))
    def test_unknown_code_is_not_trusted(self):
        self.assertTrue(edit.trusted(self.c)); (self.c.visuals/'extra.py').write_text('x=1'); self.assertFalse(edit.trusted(self.c)); edit.trust(self.c); self.assertTrue(edit.trusted(self.c))

class ServerTests(unittest.TestCase):
    def test_start_does_not_search_the_network(self):
        with mock.patch('socket.getfqdn',side_effect=AssertionError('name lookup')): s=server.open_server(0)
        try: self.assertEqual((s.server_name,s.server_port),s.server_address); self.assertGreater(s.server_port,0)
        finally: s.server_close()

if __name__=='__main__': unittest.main()
