"""Opening and saving course files, and the times in own animations."""
import json, os, re, subprocess, sys, tempfile, unittest
from pathlib import Path
from unittest import mock
ROOT=Path(__file__).resolve().parents[1]; sys.path[:0]=[str(ROOT),str(ROOT/'app')]
import course, edit, files, render
EXAMPLE=ROOT/'examples/pendulum.course'

class FileTest(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory(ignore_cleanup_errors=True); self.addCleanup(t.cleanup); self.root=Path(t.name); p=mock.patch.object(render,'ROOT',self.root); p.start(); self.addCleanup(p.stop)
        self.file=self.root/'mine.course'; self.file.write_bytes(EXAMPLE.read_bytes()); self.c,_,ours=files.load(self.file); self.assertTrue(ours); files.link(self.c,self.file,False)
    def title(self,c=None): return render.load_scenes(False,c or self.c)[0].title
    def rename(self,title): i=edit.scene_info(self.c,'01_01'); edit.save_scene(self.c,'01_01',{'base':i['base'],'scene':{**i['scene'],'title':title},'source':None})
    def test_state_follows_changes(self):
        self.assertTrue(files.state(self.c)['saved']); self.rename('Changed'); self.assertFalse(files.state(self.c)['saved'])
        files.save(self.c,self.file,False); self.assertTrue(files.state(self.c)['saved']); self.assertIn('Changed',self.file.read_text(encoding='utf-8')); self.assertEqual([p.name for p in self.root.glob('*.tmp')],[])
        self.file.unlink(); self.assertFalse(files.state(self.c)['saved'])
    def test_own_file_opens_with_the_unsaved_work(self):
        self.rename('Not in the file'); _,_,equal=files.load(self.file); self.assertFalse(equal); self.assertEqual(self.title(),'Not in the file')
    def test_other_version_asks(self):
        self.rename('Mine'); other=self.root/'other.course'; other.write_bytes(EXAMPLE.read_bytes())
        with self.assertRaises(files.Differs): files.load(other)
        files.load(other,'mine'); self.assertEqual(self.title(),'Mine'); files.load(other,'file'); self.assertNotEqual(self.title(),'Mine')
    def test_changed_file_asks(self):
        d=json.loads(EXAMPLE.read_text(encoding='utf-8')); d['chapters'][0]['episodes'][0]['scenes'][0]['title']='From the agent'; self.file.write_text(json.dumps(d),encoding='utf-8')
        with self.assertRaises(files.Differs): files.load(self.file)
        self.assertEqual(self.title(files.load(self.file,'file')[0]),'From the agent')
    def test_scripts_never_replace_recordings(self):
        voice=render.load_scenes(False,self.c)[0]; p=voice.folder/'voiceover'/f'{voice.id}.wav'; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(b'voice'); full=self.root/'full.course'; self.assertEqual(files.save(self.c,full,True),1); before=full.read_bytes()
        with self.assertRaises(ValueError): files.save(self.c,full,False)
        self.assertEqual(before,full.read_bytes())
    def test_failed_save_keeps_the_old_file(self):
        before=self.file.read_bytes()
        with mock.patch.object(os,'replace',side_effect=OSError), self.assertRaises(OSError): files.save(self.c,self.file,False)
        self.assertEqual(before,self.file.read_bytes()); self.assertEqual(list(self.root.glob('*.tmp')),[])
    def test_name_gets_the_ending(self):
        for system in ('_windows','_mac','_linux'): p=mock.patch.object(files,system,return_value=str(self.root/'v1.2')); p.start(); self.addCleanup(p.stop)
        self.assertEqual(files.ask(True).name,'v1.2.course')
    @unittest.skipUnless(sys.platform=='darwin','macOS only')
    def test_macos_dialogs_are_valid(self):
        for save in (True,False):
            for folder in (None,'/tmp/a "b"'): r=subprocess.run(['osacompile','-o',str(self.root/'x.scpt'),'-e','activate','-e',f'POSIX path of ({files._script(save,"Prüfung",folder)})'],capture_output=True,text=True); self.assertEqual(r.returncode,0,r.stderr)

class CueTest(unittest.TestCase):
    CODE='''from common import *
class Visuals:
    def _show(self, parts, cues):
        for p, f in zip(parts, cues): self.cue(f); self.a(FadeIn(p))
    def _one(self, p, at=.5): self._show([p], [at])
    def v_x(self):
        a = txt("Größe äöü", 30); self.cue(0.1); self.a(Write(a))
        self._show([a, a], [.25, 0.5]); self._one(a, at=.75); self.wait(3)
'''
    def test_times_are_found_at_their_place(self):
        python={'own.py':self.CODE}; source=edit.methods(python)['x']['source']; found=edit.cues(python,source)
        self.assertEqual([c['at'] for c in found],[.1,.25,.5,.75]); self.assertEqual([source[c['from']:c['to']] for c in found],['0.1','.25','0.5','.75'])
    def test_unfinished_code(self): self.assertEqual(edit.cues({'own.py':self.CODE},'    def v_x(self:\n'),[])

class PageTest(unittest.TestCase):
    def test_no_name_is_used_twice(self):
        """All scripts of the page share one space for names: a second function with the same name replaces the first without a word."""
        page=(ROOT/'app/index.html').read_text(encoding='utf-8'); seen={}
        for name in re.findall(r'<script src="/([a-z]+\.js)"',page):
            for line in (ROOT/'app'/name).read_text(encoding='utf-8').splitlines():
                m=re.match(r'(?:async )?function (\w+)|(?:const|let|class) (\w+)',line); names=[m[1] or m[2]] if m else []
                if m and m[2] and not line.startswith('class'): names+=re.findall(r', (\w+) = ',re.sub(r"'[^']*'|\([^()]*\)|\[[^\]]*\]|\{[^{}]*\}",'',line.split('=>')[0]))
                for n in names: self.assertNotIn(n,seen,f'{n} is in {name} and in {seen.get(n)}'); seen[n]=name
        self.assertGreater(len(seen),150)
    def test_moving_lines(self):
        code="require('./app/dsp.js'); const D=DSP; console.log(JSON.stringify([D.moveLine([.3,1,1],1,.5),D.moveLine([.3,1,1],1,.5,true),D.moveLine([.3,1,1],1,3),D.moveLine([.3,1,1],1,-5),D.moveLine([.3,1],1,2),[0,5,10,15,20].map(t=>D.warp(t,[0,10,20],[0,20,25]))]))"
        try: r=subprocess.run(['node','-e',code],cwd=ROOT,capture_output=True,text=True)
        except FileNotFoundError: self.skipTest('Node is not installed')
        self.assertEqual(json.loads(r.stdout),[[.3,1.5,.5],[.3,1.5,1],[.3,4,0],[.3,0,2],[.3,3],[0,10,20,22.5,25]],r.stderr)

if __name__=='__main__': unittest.main()
