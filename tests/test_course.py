import ast, math, shutil, tempfile, unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import render

class CourseTest(unittest.TestCase):
    def test_manifest(self):
        scenes=render.load_scenes(); self.assertEqual(len(scenes),379); self.assertEqual(sum(s.duration for s in scenes),21674); self.assertEqual(len(render.select('chapter1')),56)
        methods={n.name[2:] for n in ast.walk(ast.parse('\n'.join(f.read_text() for f in sorted(render.ENGINE.parent.glob('*.py'))))) if isinstance(n,ast.FunctionDef) and n.name.startswith('v_')}
        self.assertEqual({s.visual for s in scenes},methods)
    def test_episode_runtime(self):
        # 6-8 min is a guideline; lessons may run longer when the material needs it (see DESIGN.md)
        for ep in range(1,41):
            g=render.select(f"{ep:02d}"); t=sum(s.duration for s in g)
            self.assertTrue(300<=t<=900, (ep,t))
            self.assertTrue(85<=sum(len(s.voice.split()) for s in g)*60/t<=140, ep)
    def test_distance(self):
        def dist(a,b,c,d):
            a,b,c,d=map(math.radians,(a,b,c,d)); return 6378.137*math.acos(math.sin(a)*math.sin(c)+math.cos(a)*math.cos(c)*math.cos(d-b))
        self.assertAlmostEqual(dist(40.644,-73.722,51.471,.453),5602.0635,places=3)
        self.assertAlmostEqual(dist(49+29.92/60,11+4.69/60,50+17.33/60,11+51.30/60),104.1169,places=3)
    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'),'FFmpeg unavailable')
    def test_mux(self):
        oldroot,oldout=render.ROOT,render.OUT
        with tempfile.TemporaryDirectory() as td:
            try:
                render.ROOT=Path(td); render.OUT=render.ROOT/'renders'; group=[]
                for i,s in enumerate(render.select('00')):
                    folder=render.ROOT/'voice'; (folder/'voiceover').mkdir(parents=True,exist_ok=True)
                    scene=render.SceneSpec(s.id,s.title,s.duration,s.visual,s.voice,s.animation,s.episode,folder); group.append(scene)
                    p=render.clip_path(scene,'preview'); p.parent.mkdir(parents=True,exist_ok=True)
                    render.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','lavfi','-i','color=c=blue:s=320x180:r=15:d=0.5','-c:v','libx264','-pix_fmt','yuv420p',p]);
                    if i==1: render.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','lavfi','-i','sine=frequency=440:duration=1.2',folder/'voiceover'/f'{s.id}.wav'])
                render.assemble(group,'preview'); out=render.OUT/'preview/00/00_complete.mp4'; self.assertTrue(out.exists()); self.assertTrue(out.with_suffix('.csv').exists()); self.assertGreater(render.duration(out),2.2)
            finally: render.ROOT,render.OUT=oldroot,oldout
if __name__=='__main__': unittest.main()
