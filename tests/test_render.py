import shutil, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import render
EXAMPLE=Path(__file__).resolve().parents[1]/'examples/pendulum.course'

class RenderTest(unittest.TestCase):
    def setUp(self): self.tmp=tempfile.TemporaryDirectory(); self.old=render.ROOT; render.ROOT=Path(self.tmp.name)
    def tearDown(self): render.ROOT=self.old; self.tmp.cleanup()
    def test_choice_of_course(self):
        with self.assertRaisesRegex(ValueError,'No course loaded'): render.get_course()
        c,_=render.import_course(EXAMPLE); self.assertEqual(render.get_course(),c)
        render.import_course(EXAMPLE.read_text(encoding='utf-8').replace('"pendulum"','"second"',1))
        with self.assertRaisesRegex(ValueError,'pendulum, second'): render.get_course()
        for bad in ('../pendulum','nope'):
            with self.assertRaises(ValueError): render.get_course(bad)
    def test_select(self):
        c,_=render.import_course(EXAMPLE); self.assertEqual([len(render.select(t,c)) for t in ('all','chapter1','01','01_02')],[4,4,4,1]); self.assertEqual({s.visual for s in render.select('all',c)}-{'builtin'},render.visual_methods(c))
        with self.assertRaises(ValueError): render.select('09',c)
    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'),'FFmpeg unavailable')
    def test_mux(self):
        ff=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','lavfi','-i']; c,_=render.import_course(EXAMPLE); scenes=render.select('01',c)
        for s in scenes: p=render.clip_path(s,'preview'); p.parent.mkdir(parents=True,exist_ok=True); render.run([*ff,'color=c=blue:s=320x180:r=15:d=0.5','-c:v','libx264','-pix_fmt','yuv420p',p])
        voice=scenes[1].folder/'voiceover'/f'{scenes[1].id}.wav'; voice.parent.mkdir(exist_ok=True); render.run([*ff,'sine=frequency=440:duration=1.2',voice])
        render.assemble(scenes,'preview'); out=c.out/'preview/01/01_complete.mp4'; self.assertTrue(out.with_suffix('.csv').exists()); self.assertGreater(render.duration(out),2.2)
if __name__=='__main__': unittest.main()
