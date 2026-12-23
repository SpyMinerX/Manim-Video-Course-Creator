"""Offline helpers of the recorder: speech recognition (Vosk) that notices when a line has been read, and noise and
key click removal (DeepFilterNet). Both are optional; install them with tools/recorder/setup_audio.py."""
from __future__ import annotations
import array, json, os, re, shutil, subprocess, sys, tempfile, threading, wave
from pathlib import Path
TOOLS=Path(__file__).resolve().parents[2]/'.tools'
MODEL=TOOLS/'vosk/vosk-model-small-de-0.15'
FILTER=TOOLS/'deepfilter'/('deep-filter.exe' if os.name=='nt' else 'deep-filter')
LANGUAGE='de'  # of the speech model
SETUP='Run: python tools/recorder/setup_audio.py'

# ---------- has the line been read? ----------
QUIET=.35        # s after the last word when the end of the line was recognised
QUIET_UNSURE=1.  # s when only most of the line was recognised (technical terms are not in the vocabulary)

def letters(text): return re.sub(r'[^a-zäöüß0-9]','',text.lower())

def distances(heard,line):
    """Edit distance rows: rows[i][j] = cost of turning the first i heard letters into the first j letters of the line."""
    rows=[list(range(len(line)+1))]
    for i,h in enumerate(heard,1):
        prev=rows[-1]; row=[i]
        for j,l in enumerate(line,1): row.append(min(prev[j]+1,row[-1]+1,prev[j-1]+(h!=l)))
        rows.append(row)
    return rows

def similar(a,b): return 1-distances(a,b)[-1][-1]/max(len(a),len(b),1)

def match_line(text,words,now,sound=False):
    """words: [{word,start,end}] heard since the line began. Returns (done, end time of its last word, share read).
    Letters are compared instead of words, so 'miss weisung' still counts as 'Missweisung'."""
    line=letters(text); heard=''; ends=[]
    for w in words: heard+=letters(w['word']); ends.append(len(heard))
    if not heard or not line: return False,None,0.
    rows=distances(heard,line); n=len(line); tail=max(5,len(letters(text.split()[-1])))
    def position(i): return min(range(n+1),key=lambda j:(rows[i][j],-j))
    share=position(len(heard))/n; best=None
    for k,i in enumerate(ends):
        if rows[i][n]>.45*n or n-position(i)>max(3,.35*tail): continue
        s=max(similar(heard[max(0,i-m):i],line[-tail:]) for m in (tail-1,tail,tail+1))
        if s>=.55 and (best is None or rows[i][n]<best[0]): best=(rows[i][n],k)
    if best:
        k=best[1]; following=sum(len(letters(w['word'])) for w in words[k+1:])
        if now-words[k]['end']>=QUIET and (following==0 or following>=6 or now-words[-1]['end']>=QUIET): return True,words[k]['end'],1.
    elif share>=.75 and rows[-1][position(len(heard))]<=.5*n and not sound and now-words[-1]['end']>=QUIET_UNSURE: return True,words[-1]['end'],share
    return False,None,share

class Listener:
    """One recording. Audio arrives as 16 kHz 16-bit mono from the first recorded sample on, so times match the take."""
    model=None; lock=threading.Lock()
    @classmethod
    def load(cls):
        with cls.lock:
            if cls.model is None:
                import vosk; vosk.SetLogLevel(-1); cls.model=vosk.Model(str(MODEL))
        return cls.model
    def __init__(self):
        import vosk
        self.rec=vosk.KaldiRecognizer(self.load(),16000); self.rec.SetWords(True)
        self.final=[]; self.partial=[]; self.samples=0; self.levels=[]
    @property
    def now(self): return self.samples/16000
    @property
    def words(self): return self.final+self.partial
    def feed(self,pcm):
        a=array.array('h',pcm); self.samples+=len(a)
        for i in range(0,len(a)-319,320): self.levels.append((sum(v*v for v in a[i:i+320:4])/80)**.5)
        if self.rec.AcceptWaveform(pcm): self.final+=json.loads(self.rec.Result()).get('result',[]); self.partial=[]
        else: self.guess(json.loads(self.rec.PartialResult())['partial'].split())
    def guess(self,words):
        """Live words have no times (asking Vosk for them delays it by a second), so use the moment they appeared.
        The exact times replace them as soon as Vosk finishes the phrase."""
        old=self.partial; self.partial=[]
        for i,w in enumerate(words):
            if i<len(old) and old[i]['word']==w: self.partial.append(old[i])
            else: end=self.now-.2-.2*(len(words)-1-i); self.partial.append({'word':w,'start':end-.2,'end':end})
    def finish(self):
        self.final+=json.loads(self.rec.FinalResult()).get('result',[]); self.partial=[]; return self.final
    def sound(self):
        """Is somebody still speaking? A key click is too short to count."""
        if not self.levels: return False
        loud=sorted(self.levels)[int(len(self.levels)*.95)]; last=self.levels[-30:]
        return sum(v>max(loud*.12,60) for v in last)>.4*len(last)
    def check(self,text,since):
        words=[w for w in self.words if (w['start']+w['end'])/2>=since]
        done,end,share=match_line(text,words,self.now,self.sound())
        return {'done':done,'end':end,'share':round(share,2),'heard':' '.join(w['word'] for w in words[-5:])}

# ---------- noise and key clicks ----------
STRENGTH={'gentle':'24','full':'100'}  # attenuation limit in dB, it limits the click removal as well
CLEANING=threading.Lock()

def recognise(pcm):
    """Words of a whole take (48 kHz array), or None without speech recognition."""
    if features()['listen'] is not True: return None
    ear=Listener(); x=array.array('h',[(a+b+c)//3 for a,b,c in zip(pcm[0::3],pcm[1::3],pcm[2::3])])
    for i in range(0,len(x),8000): ear.rec.AcceptWaveform(x[i:i+8000].tobytes()) and ear.final.extend(json.loads(ear.rec.Result()).get('result',[]))
    return ear.finish()

def mute_clicks(x,words,rate=48000):
    """The filter only lowers key clicks. Short sounds that stand alone between recognised words are turned down to nothing;
    whatever touches a word, or lasts longer than half a second, stays as it is. Changes x, returns the muted (start, end)."""
    n=rate//100; env=[(sum(v*v for v in x[i:i+n:4])*4/n)**.5 for i in range(0,len(x),n)]
    if not env: return []
    thr=max(12.,sorted(env)[len(env)//10]*3); events=[]
    for f,e in enumerate(env):
        if e<=thr: continue
        if events and f-events[-1][1]<=6: events[-1][1]=f+1  # up to 60 ms of quiet inside one sound
        else: events.append([f,f+1])
    muted=[]
    for a,b in events:
        if b-a>50 or any(w['start']-.05<b/100 and w['end']+.05>a/100 for w in words): continue
        lo,hi=max(0,(a-2)*n),min(len(x),(b+2)*n); fade=n
        for i in range(lo,hi): x[i]=int(x[i]*max(.02,1-min(i-lo,hi-1-i)/fade))
        muted.append((a/100,b/100))
    return muted

def clean(take,strength,language='de'):
    """Cleaned copy of a take, cached in clean/<strength>/ next to it. The recording itself is never changed."""
    out=take.parent/'clean'/strength/take.name
    with CLEANING:
        if out.is_file() and out.stat().st_mtime>=take.stat().st_mtime: return out
        with wave.open(str(take)) as w:
            if (w.getnchannels(),w.getframerate())!=(1,48000) or w.getsampwidth() not in (2,3): raise ValueError(f'{take.name}: expected 48 kHz mono')
            n=w.getnframes(); raw=w.readframes(n)
            if w.getsampwidth()==3: pcm=bytearray(2*n); pcm[0::2]=raw[1::3]; pcm[1::2]=raw[2::3]  # the filter cannot read 24 bit
            else: pcm=bytearray(raw)
        with tempfile.TemporaryDirectory() as td:
            src=Path(td)/take.name; res=Path(td)/'out'
            write_wav(src,bytes(pcm)+bytes(2*4800))  # the filter drops the last 30 ms
            words=[]; hear=threading.Thread(target=lambda:words.append(recognise(array.array('h',bytes(pcm))) if language==LANGUAGE else None)); hear.start()  # without words mute_clicks could silence speech
            r=subprocess.run([str(FILTER),'-D','-a',STRENGTH[strength],'-o',str(res),str(src)],capture_output=True,text=True,errors='replace')
            if r.returncode or not (res/take.name).is_file(): raise RuntimeError('Noise removal failed: '+(r.stderr or r.stdout).strip()[-300:])
            with wave.open(str(res/take.name)) as w: data=w.readframes(n)
        hear.join(); x=array.array('h',data.ljust(2*n,b'\0'))
        if words and words[0] is not None: mute_clicks(x,words[0])
        out.parent.mkdir(parents=True,exist_ok=True); tmp=out.with_suffix('.tmp'); write_wav(tmp,x.tobytes()); os.replace(tmp,out)
    return out

def write_wav(p,data):
    with wave.open(str(p),'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes(data)

def features():
    """True or the reason why not, shown in the page."""
    try: import vosk; listen=True if MODEL.is_dir() else SETUP
    except ImportError: listen=SETUP
    return {'listen':listen,'clean':True if FILTER.is_file() else SETUP}
