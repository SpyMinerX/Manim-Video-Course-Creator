import array, http.client, json, math, random, shutil, subprocess, sys, tempfile, threading, unittest, wave
from pathlib import Path
from unittest import mock
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/'app')]
import audio, course, render, server

WAV=b'RIFF\x24\x00\x00\x00WAVEfmt '+b'\0'*28

class ScriptTest(unittest.TestCase):
    def test_sentences(self):
        self.assertEqual(course.split_sentences('Das gilt z. B. In der Luft. Stimmt das? Ja, am 3. Mai.'),['Das gilt z. B. In der Luft.','Stimmt das?','Ja, am 3. Mai.'])
    def test_no_text_lost(self):
        for ch in course.load((ROOT/'examples/pendulum.course').read_bytes())[0]['chapters']:
            for s in (s for e in ch['episodes'] for s in e['scenes']):
                segs=course.sentences(s['voice'],s['animation'],150); self.assertEqual(' '.join(g['text'] for g in segs),' '.join(s['voice'].split()),s['id']); self.assertEqual(segs[-1]['pause'],0)

class ServerTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.old=render.ROOT; render.ROOT=Path(self.tmp.name); c,_=render.import_course(ROOT/'examples/pendulum.course')
        self.voice=c.videos/'01_oscillations/01_the_simple_pendulum/voiceover'; self.httpd=server.ThreadingHTTPServer(('127.0.0.1',0),server.Handler); threading.Thread(target=self.httpd.serve_forever,daemon=True).start()
    def tearDown(self):
        self.httpd.shutdown(); self.httpd.server_close(); render.ROOT=self.old; self.tmp.cleanup()
    def call(self,method,path,body=None,**headers):
        c=http.client.HTTPConnection('127.0.0.1',self.httpd.server_port,timeout=10); c.request(method,path,body,headers); r=c.getresponse(); data=r.read(); c.close(); return r.status,data
    def test_takes(self):
        self.assertEqual(json.loads(self.call('POST','/api/pendulum/take/01_01',WAV)[1])['file'],'take_001.wav')
        self.assertEqual(self.call('DELETE','/api/pendulum/take/01_01/take_001.wav')[0],200)
        self.assertEqual(json.loads(self.call('POST','/api/pendulum/take/01_01',WAV)[1])['file'],'take_002.wav')  # number not reused
        self.assertEqual(len(list((self.voice/'takes/01_01/deleted').iterdir())),1)
        gone=next((self.voice/'takes/01_01/deleted').iterdir()).name
        self.assertEqual(self.call('POST',f'/api/pendulum/restore/01_01/{gone}')[0],200); self.assertTrue((self.voice/'takes/01_01/take_001.wav').is_file())
        self.assertGreaterEqual(self.call('POST',f'/api/pendulum/restore/01_01/{gone}')[0],400)
        self.assertEqual(self.call('GET','/api/pendulum/take/01_01/take_002.wav',Range='bytes=0-3'),(206,b'RIFF'))
        self.assertEqual(self.call('POST','/api/pendulum/take/01_01',b'nonsense')[0],400)
    def test_export_keeps_foreign_recording(self):
        foreign=self.voice/'01_01.mp3'; foreign.write_bytes(b'mine')
        self.assertEqual(self.call('POST','/api/pendulum/export/01_01',WAV)[0],409); self.assertEqual(foreign.read_bytes(),b'mine')
        self.assertEqual(self.call('POST','/api/pendulum/export/01_01?overwrite=1',WAV)[0],200)
        self.assertFalse(foreign.exists()); self.assertEqual(next((self.voice/'takes/01_01').glob('replaced_*.mp3')).read_bytes(),b'mine')
        self.assertEqual(self.call('POST','/api/pendulum/export/01_01',WAV+b'x')[0],200)  # own export: no question
    def test_other_sites_blocked(self):
        self.assertEqual(self.call('GET','/api/pendulum/scenes',Origin='http://evil.example')[0],403); self.assertEqual(self.call('GET','/api/pendulum/scenes',Host='evil.example')[0],403)
        self.assertEqual(self.call('GET','/../render.py')[0],404)

def spoken(text,start=0.):
    out=[]
    for w in text.split(): out.append({'word':w,'start':start,'end':start+.4}); start+=.4
    return out

class MatchTest(unittest.TestCase):
    LINE='Danach korrigieren wir die Missweisung und erhalten mit der Deviation den Kompasskurs.'
    def done(self,heard,quiet,line=LINE,**k): w=spoken(heard); return audio.match_line(line,w,w[-1]['end']+quiet if w else 9,**k)
    def test_real_recognition(self):  # what Vosk made of a real reading
        self.assertTrue(self.done('von messwert so verständnis',.4,'Vom Messwert zum Verständnis.')[0]); self.assertTrue(self.done('technischen systeme flugzeug',.4,'Technische Systeme im Flugzeug.')[0])
    def test_technical_terms(self):
        self.assertTrue(self.done('danach korrigieren wir die miss weisung und erhalten mit der division den kompass kurs',.4)[0])
        self.assertTrue(self.done('danach korrigieren wir die miss weisung und erhalten mit der division den',1.1)[0])  # last word not recognised: longer pause
        self.assertFalse(self.done('danach korrigieren wir die miss weisung und erhalten mit der division den',1.1,sound=True)[0])  # still speaking
    def test_not_too_early(self):
        full='danach korrigieren wir die missweisung und erhalten mit der deviation den kompasskurs'.split()
        for n in range(1,len(full)-3): self.assertFalse(self.done(' '.join(full[:n]),5)[0],full[:n])  # any pause within the line
        self.assertFalse(self.done(' '.join(full),.1)[0]); self.assertFalse(audio.match_line(self.LINE,[],60)[0])
    def test_run_on(self):  # next line started without a pause: the end is that of this line
        ok,end,_=self.done('vom messwert zum verständnis ein flugzeug',.05,'Vom Messwert zum Verständnis.'); self.assertTrue(ok); self.assertAlmostEqual(end,1.6)

class MuteTest(unittest.TestCase):
    def test_only_isolated_clicks(self):
        R=48000; x=array.array('h',[random.Random(2).randint(-3,3)]*(4*R)); sound=[(.5,1.2),(1.5,1.7),(2.,2.1),(2.6,3.4)]  # word, click, end of a word, long unknown sound
        for a,b in sound:
            for i in range(int(a*R),int(b*R)): x[i]=int(6000*math.sin(i*.05))
        old=x[:]; muted=audio.mute_clicks(x,[{'start':.5,'end':1.2},{'start':1.85,'end':2.05}]); self.assertEqual(len(muted),1); self.assertAlmostEqual(muted[0][0],1.5,delta=.02)
        self.assertLess(max(map(abs,x[int(1.5*R):int(1.7*R)])),200)
        for a,b in (sound[0],sound[2],sound[3]): self.assertEqual(x[int(a*R):int(b*R)],old[int(a*R):int(b*R)])

@unittest.skipUnless(audio.FILTER.is_file(),'Noise filter not installed')
class CleanTest(unittest.TestCase):
    def test_clean(self):
        rng=random.Random(1); R=48000; x=[rng.gauss(0,60) for _ in range(2*R)]
        for i in range(1500): x[R+i]+=9000*math.exp(-i/300)*rng.uniform(-1,1)  # a click
        with tempfile.TemporaryDirectory() as td:
            take=Path(td)/'take_001.wav'
            with wave.open(str(take),'wb') as w: w.setnchannels(1); w.setsampwidth(3); w.setframerate(R); w.writeframes(b''.join(int(v*256).to_bytes(3,'little',signed=True) for v in x))
            before=take.read_bytes(); out=audio.clean(take,'full'); self.assertEqual(take.read_bytes(),before)
            with wave.open(str(out)) as w: self.assertEqual(w.getnframes(),2*R); y=array.array('h',w.readframes(2*R))
            rms=lambda v:math.sqrt(sum(s*s for s in v)/len(v)); self.assertLess(rms(y[3*R//2:]),.3*rms(x[3*R//2:]))  # background
            self.assertLess(max(map(abs,y[R:R+2000])),.7*max(map(abs,x[R:R+2000])))  # artificial click; real ones drop much further

@unittest.skipUnless(shutil.which('node'),'Node unavailable')
class DspTest(unittest.TestCase):
    def test_boundaries_and_cut(self):
        js=r"""
require(process.argv[1]); const R=48000, x=new Float32Array(6*R), a=require('assert');
for (let i=0;i<x.length;i++) { const t=i/R; x[i]=((t>1&&t<2.5)||(t>3.3&&t<5) ? .3*Math.sin(t*1500) : 0)+(Math.random()-.5)*.001; }
const m=DSP.refineMarks(x,[{seg:0,start:.9,end:3.2},{seg:1,start:3.2,end:5.8},{seg:2,start:5.8,end:6}]); // key pressed late
a.equal(m.length,2); [[m[0].start,.9],[m[0].end,2.68],[m[1].start,3.2],[m[1].end,5.18]].forEach(([p,q])=>a.ok(Math.abs(p-q)<.06,p+' '+q));
// Key press (35 ms) and release 100 ms later in the pauses must not count as speech, a 250 ms word must.
const y=new Float32Array(6*R), on=[[1,2],[3,3.25],[4.2,5]], clicks=[2.5,2.635,3.7,3.835,5.5,5.635];
for (let i=0;i<y.length;i++) { const t=i/R; y[i]=(on.some(([p,q])=>t>p&&t<q)||clicks.some(p=>t>p&&t<p+.035) ? .3*Math.sin(t*1500) : 0)+(Math.random()-.5)*.001; }
const k=DSP.refineMarks(y,[{seg:0,start:.5,end:2.5},{seg:1,start:2.5,end:3.7},{seg:2,start:3.7,end:5.7},{seg:3,start:5.7,end:6}]);
a.equal(k.length,3); on.forEach(([p,q],i)=>{ a.ok(Math.abs(k[i].start-p+.1)<.03,'start '+k[i].start); a.ok(Math.abs(k[i].end-q-.18)<.03,'end '+k[i].end); });
// Recognised words: a long rattling key press (300 ms) after the last word is no line, and is not part of the line before.
const z=new Float32Array(5*R); for (let i=0;i<z.length;i++) { const t=i/R; z[i]=((t>1&&t<2.5)||(t>3&&t<3.3) ? .3*Math.sin(t*1500) : 0)+(Math.random()-.5)*.001; }
const q=DSP.refineMarks(z,[{seg:0,start:.5,end:2.95},{seg:1,start:2.95,end:4}],[{start:1,end:1.7},{start:1.7,end:2.5}]); a.equal(q.length,1); a.ok(Math.abs(q[0].end-2.68)<.05,'end '+q[0].end);
const tone=DSP.roomTone(x); a.ok(tone);
const c=DSP.renderCut([{pieces:[{x,...m[0]}],pause:1},{pieces:[{x,...m[1]}],pause:9}],{tone}), want=.6+m[0].end-m[0].start+1+m[1].end-m[1].start;
a.ok(Math.abs(c.audio.length/R-want)<.001); a.ok(c.audio.every(v=>Math.abs(v)<=.32));
const g=c.audio.slice((c.lines[0].end+.2)*R,(c.lines[0].end+.8)*R); a.ok(g.some(v=>v!==0)&&g.every(v=>Math.abs(v)<.002)); // pause has room sound only
const o=DSP.cutOut([{file:'t',start:1,end:3},{file:'t',start:4,end:5}],2,2.4); a.deepEqual(o,[{file:'t',start:1,end:2},{file:'t',start:2.4,end:3},{file:'t',start:4,end:5}]);
a.deepEqual(DSP.cutOut(o,.5,2.98),[{file:'t',start:4,end:5}]); a.deepEqual(DSP.cutOut(o,2.8,4.5),[{file:'t',start:1,end:2},{file:'t',start:2.4,end:2.8},{file:'t',start:4.5,end:5}]);
const w=new DataView(DSP.encodeWav(new Float32Array([0,1,-1]))); a.equal(w.byteLength,53); a.equal(w.getUint8(49)<<16|w.getUint8(48)<<8|w.getUint8(47),8388607);
"""
        r=subprocess.run(['node','-e',js,str(ROOT/'app/dsp.js')],capture_output=True,text=True); self.assertEqual(r.returncode,0,r.stderr)

class ServerStart(unittest.TestCase):
    def test_start_does_not_search_the_network(self):
        with mock.patch('socket.getfqdn',side_effect=AssertionError('name lookup')): s=server.open_server(0)
        try: self.assertEqual((s.server_name,s.server_port),s.server_address); self.assertGreater(s.server_port,0)
        finally: s.server_close()

if __name__=='__main__': unittest.main()
