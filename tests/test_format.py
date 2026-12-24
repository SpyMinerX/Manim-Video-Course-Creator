import base64, http.client, json, re, shutil, sys, tempfile, threading, unittest, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/'app')]
import course, render, server
GUIDE=(ROOT/'COURSE_FORMAT.md').read_text(encoding='utf-8')
EXAMPLE=re.search(r'```json\n(.*?)\n```',GUIDE,re.S)[1]

class Folder(unittest.TestCase):
    """An empty project folder, so that nothing is written into the real one."""
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name); self.old=render.ROOT; render.ROOT=self.root
    def tearDown(self): render.ROOT=self.old; self.tmp.cleanup()

class FormatTest(Folder):
    def problems(self,change):
        d=json.loads(EXAMPLE); change(d)
        with self.assertRaises(course.CourseError) as e: course.load(json.dumps(d))
        return '\n'.join(e.exception.problems)
    def scene(self,d,i=0): return d['chapters'][0]['episodes'][0]['scenes'][i]
    def test_guide_example(self):
        self.assertEqual((ROOT/'examples/pendulum.course').read_text(encoding='utf-8').strip(),EXAMPLE); c,warnings=course.load(EXAMPLE); self.assertEqual(warnings,[]); course.load('```json\n'+EXAMPLE+'\n```')
        for name in course.VISUALS: self.assertRegex(GUIDE,rf'(?m)^\| `{name}` *\|')
        k,_=render.import_course(EXAMPLE); self.assertEqual(course.pack(k.base),c); self.assertEqual(len(render.select('01',k)),4); self.assertEqual(course.load(render.export_course(k))[0],c)
    def test_all_problems_at_once(self):
        def change(d): self.scene(d,3)['id']='01_01'; self.scene(d,1)['visual']['math']='\frac{a}{b}'; self.scene(d,2).pop('voice'); d['speed']=1
        p=self.problems(change)
        for part in ('unique','control character','"voice" must be text','unknown field "speed"'): self.assertIn(part,p)
    def test_bad_files(self):
        for raw in ('{"format": "course", }','[]','{}','{"format":"course","version":2}',b'\xff\xfe','{"a":"\\pi"}'):
            with self.assertRaises(course.CourseError): course.load(raw)
        for bad in ('../x','a/b','C:x','','con'): self.assertIn('"id"',self.problems(lambda d:d.update(id=bad)))
        for bad in ('../x.py','common.py','x.txt','a/b.py'): self.assertIn('file name',self.problems(lambda d:d['python'].update({bad:['x=1']})))
        self.assertIn('slug',self.problems(lambda d:d['chapters'][0]['episodes'][0].update(slug='../../x'))); self.assertIn('line 2',self.problems(lambda d:d['python'].update({'y.py':['x=1','def']})))
        self.assertIn('starting with #',self.problems(lambda d:self.scene(d).update(voice='Hi.\n## 01_09 — x'))); self.assertIn('WAV',self.problems(lambda d:d.update(music={'01_01':base64.b64encode(b'text').decode()})))
    def test_plot_formula(self):
        self.assertAlmostEqual(course.compile_expr('2*exp(-x/2)+min(x,1)')(2),2*2.718281828**-1+1)
        for bad in ('__import__("os")','x.real','(lambda:1)()','[1]','x if x else 1','open','x=1','x^2'):
            with self.assertRaises(ValueError): course.compile_expr(bad)
        with self.assertRaises(OverflowError): course.compile_expr('9**9**9')(1.)
    def test_missing_animation_is_a_note(self):
        d=json.loads(EXAMPLE); d['python']={}; self.assertIn('v_pendulum_swing',course.load(json.dumps(d))[1][0])
    def test_update_keeps_recordings(self):
        k,_=render.import_course(EXAMPLE); folder=k.videos/'01_oscillations/01_the_simple_pendulum'; take=folder/'voiceover/takes/01_01/take_001.wav'; take.parent.mkdir(parents=True); take.write_bytes(b'voice')
        with self.assertRaises(FileExistsError): render.import_course(EXAMPLE)
        d=json.loads(EXAMPLE); e=d['chapters'][0]['episodes'][0]; e['title']='Pendulums'; e['scenes'][0]['voice']='New text.'; e['scenes'].pop(1); d['chapters'][0]['title']='Waves'; render.import_course(json.dumps(d),True)
        new=k.videos/'01_waves/01_pendulums'; self.assertEqual((new/'voiceover/takes/01_01/take_001.wav').read_bytes(),b'voice'); self.assertFalse((new/'visuals/01_02.json').exists()); self.assertEqual(render.load_scenes(True,k)[0].voice,'New text.')
        self.assertEqual(course.load(next((k.base/'backups').glob('*.course')).read_bytes())[0],course.load(EXAMPLE)[0])
        e['id']='02'
        for s in e['scenes']: s['id']='02'+s['id'][2:]
        render.import_course(json.dumps(d),True); self.assertEqual({s.episode for s in render.load_scenes(True,k)},{'02'}); self.assertEqual(len(list(k.videos.rglob('take_001.wav'))),1)

class FullTest(Folder):
    FILES={'voiceover/01_01.wav':b'voice','voiceover/takes/01_01/take_002.wav':b'take','voiceover/takes/01_01/project.json':b'{"takes":[]}'}
    def make(self):
        """The example with recordings and a video, saved as a full file; the loaded course is then removed."""
        c,_=render.import_course(EXAMPLE); e=c.videos/'01_oscillations/01_the_simple_pendulum'
        for name,data in {**self.FILES,'voiceover/takes/01_01/deleted/x_take_001.wav':b'gone','voiceover/takes/01_01/clean/full/take_002.wav':b'copy'}.items(): (e/name).parent.mkdir(parents=True,exist_ok=True); (e/name).write_bytes(data)
        for q,n in (('final','01_01.mp4'),('final','01_complete.mp4'),('preview_opengl','01_01.mp4')): p=c.out/q/'01'/n; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(b'video')
        full=self.root/'x.course'; self.assertEqual(course.save_full(c,full),5); shutil.rmtree(c.base); return full,e
    def test_round_trip(self):
        full,e=self.make(); c,warnings=render.import_course(full); self.assertEqual(warnings,[]); self.assertEqual({n:(e/n).read_bytes() for n in self.FILES},self.FILES)
        self.assertEqual((c.out/'final/01/01_complete.mp4').read_bytes(),b'video'); self.assertFalse((e/'voiceover/takes/01_01/deleted').exists()); self.assertEqual(render.import_course(full,True)[1],[])
    def test_update_replaces_only_outdated_videos(self):
        """A newer version brings its own videos for the scenes it changed; other videos and all recordings stay."""
        c,_=render.import_course(EXAMPLE); clips={n:c.out/'final/01'/n for n in ('01_01.mp4','01_02.mp4','01_complete.mp4')}; voice=c.videos/'01_oscillations/01_the_simple_pendulum/voiceover/01_01.wav'
        clips['01_01.mp4'].parent.mkdir(parents=True); [p.write_bytes(b'new '+n.encode()) for n,p in clips.items()]; full=self.root/'x.course'
        d=json.loads(EXAMPLE); d['chapters'][0]['episodes'][0]['scenes'][0]['title']='New title'; render.import_course(json.dumps(d),True); [p.unlink() for p in c.work.rglob('*.inputs')]; course.save_full(c,full)
        for own in (False,True):
            with self.subTest(own_recording=own):
                render.import_course(EXAMPLE,True); [p.unlink(missing_ok=True) for p in c.work.rglob('*.inputs')]; [p.write_bytes(b'my '+n.encode()) for n,p in clips.items()]
                if own:
                    voice.parent.mkdir(parents=True,exist_ok=True); voice.write_bytes(b'theirs'); render.import_course(json.dumps(d),True); course.save_full(c,full); render.import_course(EXAMPLE,True); [p.unlink(missing_ok=True) for p in c.work.rglob('*.inputs')]; voice.write_bytes(b'mine')
                    with zipfile.ZipFile(full) as z: files={n:z.read(n) for n in z.namelist()}
                    with zipfile.ZipFile(full,'w') as z: [z.writestr(n,b'new '+n.rsplit('/',1)[1].encode() if n.endswith('.mp4') else b) for n,b in files.items()]
                mine=render.load_scenes(True,c)[1]; m=render.mark_file(mine,'final'); m.parent.mkdir(parents=True,exist_ok=True); m.write_text(render.fingerprint(mine))  # rendered on this computer
                render.import_course(full,True); s=render.load_scenes(True,c)
                self.assertEqual(clips['01_01.mp4'].read_bytes(),b'new 01_01.mp4'); self.assertEqual(render.clip_state(s[0],'final'),'ok'); self.assertEqual(clips['01_02.mp4'].read_bytes(),b'my 01_02.mp4')
                self.assertEqual(clips['01_complete.mp4'].read_bytes(),b'my 01_complete.mp4' if own else b'new 01_complete.mp4')
                if own: self.assertEqual(voice.read_bytes(),b'mine')
    def test_update_replaces_videos_of_an_earlier_file(self):
        """The same script, rendered again by the author: videos from the first file are replaced, those rendered here and all takes stay."""
        c,_=render.import_course(EXAMPLE); clips=[c.out/'final/01'/f'01_0{n}.mp4' for n in (1,2)]; clips[0].parent.mkdir(parents=True); full=self.root/'x.course'
        take=c.videos/'01_oscillations/01_the_simple_pendulum/voiceover/takes/01_01/take_001.wav'; [p.write_bytes(b'second') for p in clips]; course.save_full(c,full)
        [p.write_bytes(b'first') for p in clips]; take.parent.mkdir(parents=True); take.write_bytes(b'mine'); s=render.load_scenes(True,c)[1]; m=render.mark_file(s,'final'); m.parent.mkdir(parents=True,exist_ok=True); m.write_text(render.fingerprint(s))
        render.import_course(full,True); self.assertEqual([p.read_bytes() for p in clips],[b'second',b'first']); self.assertEqual(take.read_bytes(),b'mine')
    def test_own_recordings_stay(self):
        full,e=self.make(); render.import_course(EXAMPLE); own=e/'voiceover/takes/01_01/take_001.wav'; own.parent.mkdir(parents=True); own.write_bytes(b'mine'); voice=e/'voiceover/01_01.mp3'; voice.write_bytes(b'mine')
        _,warnings=render.import_course(full,True); self.assertIn('3 recordings',warnings[0]); self.assertEqual([p.name for p in own.parent.iterdir()],['take_001.wav']); self.assertFalse((e/'voiceover/01_01.wav').exists())
    def test_bad_zip(self):
        full,_=self.make(); raw=full.read_bytes()
        for name in ('../evil.py','takes/01_01/../../x.wav','voice/01_01.exe','/voice/01_01.wav'):
            with zipfile.ZipFile(full,'w') as z: z.writestr('course.json',EXAMPLE); z.writestr(name,b'x')
            with self.assertRaises(course.CourseError): render.import_course(full)
        full.write_bytes(raw[:len(raw)//2])
        with self.assertRaises(course.CourseError): render.import_course(full)
        self.assertFalse((self.root/'courses/pendulum').exists())

class RecorderTest(Folder):
    def setUp(self): super().setUp(); self.httpd=server.ThreadingHTTPServer(('127.0.0.1',0),server.Handler); threading.Thread(target=self.httpd.serve_forever,daemon=True).start()
    def tearDown(self): self.httpd.shutdown(); self.httpd.server_close(); super().tearDown()
    def call(self,method,path,body=None):
        c=http.client.HTTPConnection('127.0.0.1',self.httpd.server_port,timeout=20); c.request(method,path,body); r=c.getresponse(); data=r.read(); c.close(); return r.status,data
    def test_load_and_record(self):
        status,data=self.call('POST','/api/courses',EXAMPLE.encode()); self.assertEqual((status,json.loads(data)['id']),(200,'pendulum')); self.assertEqual(json.loads(self.call('POST','/api/courses',EXAMPLE.encode())[1])['id'],'pendulum')
        other=json.loads(EXAMPLE); other['chapters'][0]['episodes'][0]['scenes'][0]['title']='New'; other=json.dumps(other).encode(); self.assertTrue(json.loads(self.call('POST','/api/courses',other)[1])['ask']); self.assertNotIn('ask',json.loads(self.call('POST','/api/courses?how=file',other)[1])); self.assertEqual(self.call('POST','/api/courses?how=file',EXAMPLE.encode())[0],200)
        self.assertEqual([c['id'] for c in json.loads(self.call('GET','/api/courses')[1])],['pendulum']); self.assertEqual(len(json.loads(self.call('GET','/api/pendulum/scenes')[1])),4)
        wav=b'RIFF\x24\0\0\0WAVEfmt '+b'\0'*28; self.assertEqual(self.call('POST','/api/pendulum/take/01_01',wav)[0],200); self.assertTrue(next(self.root.glob('courses/pendulum/videos/*/*/voiceover/takes/01_01/take_001.wav')))
        self.assertEqual(self.call('POST','/api/other/take/01_01',wav)[0],404); self.assertEqual(self.call('GET','/api/nope/scenes')[0],404)
        self.assertEqual(course.load(self.call('GET','/api/pendulum/file')[1])[0],course.load(EXAMPLE)[0]); self.assertEqual(self.call('GET','/guide.md')[1].decode(),GUIDE.replace('\r\n','\n'))
        made=json.loads(self.call('POST','/api/pendulum/full')[1]); full=self.call('GET','/api/pendulum/full/'+made['file'])[1]; self.assertEqual((made['count'],made['size']),(1,len(full)))
        shutil.rmtree(self.root/'courses/pendulum'); self.assertEqual(self.call('POST','/api/courses',full)[0],200); self.assertEqual(len(json.loads(self.call('GET','/api/pendulum/scene/01_01')[1])['files']),1)
        status,data=self.call('POST','/api/courses',b'{"format":"course","version":1}'); self.assertEqual(status,400); self.assertGreater(len(json.loads(data)['problems']),2)
if __name__=='__main__': unittest.main()
