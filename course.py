"""The .course file: one course (scripts, animations, music) as a single UTF-8 JSON file. Standard library only.

The folders stay the working form; a .course file is what is exchanged. load() checks a file, unpack() writes it to
folders, pack() reads the folders back. A full .course file is a ZIP with the same JSON as course.json plus voice-overs,
takes and videos (save_full, restore_media). Existing recordings and videos are never deleted or overwritten by a file.
The format is described for people and AI agents in COURSE_FORMAT.md."""
from __future__ import annotations
import ast, functools, base64, json, math, os, re, shutil, time, zipfile, zlib
from pathlib import Path
VERSION=1
COLORS=('blue','yellow','green','pink','white','muted')
RESERVED={'common','core','builtin','scenes'}  # the shared engine

class CourseError(ValueError):
    """All problems of a file at once, so they can be fixed (or given back to the agent) in one go."""
    def __init__(self,problems): self.problems=problems; super().__init__('\n'.join(problems))

# ---------- script: sentences, pauses, reading time ----------
ABBREVIATIONS={'bzw.','ca.','etc.','evtl.','ggf.','inkl.','max.','min.','nr.','sog.','usw.','vgl.','abb.','kap.','dr.','prof.','st.','mr.','mrs.','ms.','vs.','fig.','no.','approx.'}
LEAD_TAIL=.6  # silence before the first and after the last sentence of a cut

def split_sentences(paragraph):
    """Split at . ! ? followed by a new sentence; keeps 'z. B.', '3. Kapitel' and known abbreviations together."""
    out=[]; start=0
    for m in re.finditer(r'[.!?…]["“”»)]*\s+(?=["“„«(¿¡]?[^\W_a-zäöüß])',paragraph):
        word=paragraph[start:m.end()].split()[-1]
        if m[0][0]=='.' and (re.fullmatch(r'\W*(\w|\d+)\.',word) or word.lower() in ABBREVIATIONS): continue
        out.append(paragraph[start:m.end()].strip()); start=m.end()
    if paragraph[start:].strip(): out.append(paragraph[start:].strip())
    return out

def sentences(voice,animation='',wpm=130):
    """Sentences with reading time and a suggested pause after each. Scripts contain no pause marks: pauses come from
    punctuation, paragraphs, a request to stop the video, and 'Pause' in the animation notes after a question."""
    segs=[]; quiz=bool(re.search(r'\bPause\b',animation))
    for paragraph in re.split(r'\n\s*\n',voice):
        for text in split_sentences(' '.join(paragraph.split())):
            question=text.rstrip('"“”»)').endswith('?'); stop=bool(re.search(r'\b(Haltet|Pausiert|Stoppt)\b.*\b(Video|an)\b|\b(pause|stop)\b.*\bvideo\b',text) or re.search(r'^(Pause|Stop) the video',text))
            weight,kind=(3.,'think') if stop or (question and quiz) else (1.3,'question') if question else (.6,'sentence')
            segs.append({'text':text,'pause':weight,'kind':kind})
        if segs and segs[-1]['kind']=='sentence': segs[-1].update(pause=1.2,kind='paragraph')
    if segs: segs[-1].update(pause=0.,kind='end')
    for g in segs: g['speech']=max(.6,len(g['text'].split())*60/wpm)
    return segs

def estimate(voice,animation,wpm):
    return max(10,math.ceil(sum(g['speech']+g['pause'] for g in sentences(voice,animation,wpm))+LEAD_TAIL+1))

# ---------- built-in visuals: drawn from data by engine/builtin.py ----------
FUNCTIONS={n:getattr(math,n) for n in ('sin','cos','tan','asin','acos','atan','sinh','cosh','tanh','exp','sqrt','log','log10','floor','ceil')}|{'abs':abs,'min':min,'max':max}
def compile_expr(text):
    """Formula in x for the 'plot' visual. Only arithmetic and the functions above, nothing else is ever evaluated."""
    if not isinstance(text,str) or len(text)>200: raise ValueError('must be a short formula in x')
    try: tree=ast.parse(text,mode='eval')
    except SyntaxError: raise ValueError(f'"{text}" is not a formula in x (use ** for powers)') from None
    for n in ast.walk(tree):
        ok=isinstance(n,(ast.Expression,ast.BinOp,ast.UnaryOp,ast.Add,ast.Sub,ast.Mult,ast.Div,ast.Pow,ast.Mod,ast.USub,ast.UAdd,ast.Load)) or \
           isinstance(n,ast.Constant) and type(n.value) in (int,float) or isinstance(n,ast.Name) and (n.id in FUNCTIONS or n.id in ('x','pi','e')) or \
           isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id in FUNCTIONS and not n.keywords
        if not ok: raise ValueError(f'"{text}": only x, numbers, pi, e, + - * / ** and {", ".join(sorted(FUNCTIONS))} are allowed')
    for n in ast.walk(tree):
        if isinstance(n,ast.Constant): n.value=float(n.value)  # 9**9**9 overflows instead of running for ever
    code=compile(tree,'<plot>','eval'); return lambda x:float(eval(code,{'__builtins__':{},'pi':math.pi,'e':math.e,**FUNCTIONS},{'x':x}))

def _text(v): return None if isinstance(v,str) and v.strip() else 'must be text'
def _math(v): return _text(v) or (None if not re.search(r'[\x00-\x1f]',v) else 'contains a control character: write every LaTeX backslash twice (\\\\frac)') or (None if v.count('{')==v.count('}') else 'has unbalanced braces')
def _color(v): return None if v in COLORS else 'must be one of '+', '.join(COLORS)
def _at(v): return None if _number(v) is None and 0<=v<=1 else 'must be a number from 0 (start of the scene) to 1 (end)'
def _number(v): return None if isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) else 'must be a number'
def _range(v): return None if isinstance(v,list) and len(v)==3 and not any(map(_number,v)) and v[0]<v[1] and 0<v[2]<=v[1]-v[0] and (v[1]-v[0])/v[2]<=50 else 'must be [min, max, step]'
def _expr(v):
    try: compile_expr(v)
    except ValueError as e: return str(e)
def _obj(required,optional={}):
    fields={**required,**optional}  # the attribute .schema describes the fields to the editor
    def check(v,where=''):
        if not isinstance(v,dict): return ['must be an object {…}']
        out=[f'"{k}" is missing' for k in required if k not in v]+[f'unknown field "{k}"' for k in v if k not in fields]
        for k,f in fields.items():
            if k in v: out+=[f'"{k}" {e}' if not e.startswith('[') else f'"{k}"{e}' for e in _run(f,v[k])]
        return out
    check.schema={'kind':'obj','fields':{k:{**schema(f),'required':k in required} for k,f in fields.items()}}; return check
def _list(item,low,high):
    def check(v):
        if not isinstance(v,list) or not low<=len(v)<=high: return [f'must be a list with {low} to {high} entries']
        return [f'[{i+1}] {e}' for i,x in enumerate(v) for e in _run(item,x)]
    check.schema={'kind':'list','min':low,'max':high,'of':schema(item)}; return check
def schema(f): return getattr(f,'schema',None) or {'kind':f.__name__.strip('_')}
def _run(f,v): r=f(v); return r if isinstance(r,list) else [r] if r else []
def _item(v):  # "text" or {"text"|"math", "color", "at"}
    if isinstance(v,str): return _text(v)
    if isinstance(v,dict) and ('text' in v)==('math' in v): return ['needs either "text" or "math"']
    return _run(_obj({},{'text':_text,'math':_math,'color':_color,'at':_at}),v)
def _row(v): return _run(_list(lambda c:None if isinstance(c,str) else 'must be text',1,6),v)
VISUALS={
    'title':_obj({},{'title':_text,'subtitle':_text,'author':_text}),
    'steps':_obj({'items':_list(_item,1,8)}),
    'cards':_obj({'cards':_list(_obj({'title':_text,'lines':_list(_item,1,5)},{'color':_color,'at':_at}),2,4)}),
    'flow':_obj({'boxes':_list(_item,2,8)}),
    'formula':_obj({'math':_math},{'terms':_list(_obj({'math':_math,'text':_text},{'color':_color,'at':_at}),1,5),'color':_color}),
    'derivation':_obj({'lines':_list(_obj({'math':_math},{'note':_text,'color':_color,'at':_at}),1,6)}),
    'plot':_obj({'x':_range,'y':_range,'curves':_list(_obj({'expr':_expr},{'label':_text,'color':_color,'at':_at}),1,4)},{'xlabel':_text,'ylabel':_text,'points':_list(_obj({'x':_number,'y':_number},{'label':_text,'color':_color,'at':_at}),1,6)}),
    'table':_obj({'headers':_row,'rows':_list(_row,1,7)}),
    'diagram':_obj({'nodes':_list(_obj({'id':_text,'x':_number,'y':_number},{'text':_text,'math':_math,'color':_color,'at':_at}),1,12)},{'edges':_list(_obj({'from':_text,'to':_text},{'label':_text,'color':_color,'at':_at}),1,20)}),
    'quiz':_obj({'question':_text,'answer':_list(_item,1,5)},{'answer_at':_at}),
    'teaser':_obj({'next':_text}),
}
def check_visual(v):
    if not isinstance(v,dict) or v.get('type') not in VISUALS: return ['"visual" needs a "type": '+', '.join(VISUALS)]
    out=VISUALS[v['type']]({k:x for k,x in v.items() if k!='type'})
    if out: return out
    if v['type']=='table' and any(len(r)!=len(v['headers']) for r in v['rows']): out.append('every table row needs as many cells as there are headers')
    if v['type']=='diagram':
        ids=[n['id'] for n in v['nodes']]
        if len(set(ids))!=len(ids): out.append('node ids must be unique')
        out+=[f'node "{n["id"]}": x must be within -5.5…5.5 and y within -2.6…2.3' for n in v['nodes'] if not (-5.5<=n['x']<=5.5 and -2.6<=n['y']<=2.3)]
        out+=[f'edge {e["from"]} → {e["to"]} names an unknown node' for e in v.get('edges',[]) if e['from'] not in ids or e['to'] not in ids]
    return out

# ---------- reading a file ----------
@functools.lru_cache(maxsize=256)
def animations(code):
    """({method: (first line - 1, last line)} of the v_... methods in Python code, syntax error or None). Does not run it."""
    try: tree=ast.parse(code)
    except (SyntaxError,ValueError) as e: return {},f'line {getattr(e,"lineno","?")}: {getattr(e,"msg",e)}'
    found=[n for k in tree.body for n in (k.body if isinstance(k,ast.ClassDef) else [k]) if isinstance(n,ast.FunctionDef) and n.name.startswith('v_')]
    return {n.name:(min([n.lineno]+[d.lineno for d in n.decorator_list])-1,n.end_lineno) for n in found},None

def joined(v,sep): return sep.join(v) if isinstance(v,list) and all(isinstance(x,str) for x in v) else v

def load(raw):
    """bytes/str -> (course dict in normal form, warnings). Raises CourseError with every problem found. Never runs code."""
    if isinstance(raw,bytes):
        try: raw=raw.decode('utf-8-sig')
        except UnicodeDecodeError: raise CourseError(['The file is not UTF-8 text.']) from None
    fence=re.fullmatch(r'\s*```\w*\n(.*?)\n```\s*',raw,re.S)  # saved with the Markdown fence of a chat
    try: d=json.loads(fence[1] if fence else raw)
    except json.JSONDecodeError as e: raise CourseError([f'Not valid JSON, line {e.lineno}, column {e.colno}: {e.msg}.'+(' In JSON every backslash must be written twice (\\\\frac).' if 'escape' in e.msg else '')]) from None
    if not isinstance(d,dict) or d.get('format')!='course': raise CourseError(['This is not a course file: "format": "course" is missing.'])
    if d.get('version')!=VERSION: raise CourseError([f'Version {d.get("version")} is not supported, this program reads version {VERSION}.'])
    err=[]; warn=[]; bad=err.append
    def text(o,k,where,required=True,default=''):
        v=o.get(k,default)
        if not isinstance(v,str) or (required and not v.strip()): bad(f'{where}: "{k}" must be text'); return default
        if re.search(r'[\x00-\x09\x0b-\x1f]',v): bad(f'{where}: "{k}" contains a control character (a single backslash before b, f, r or t?)')
        return v.strip()
    known={'format','version','id','title','language','author','tagline','footer','links','wpm','intro','chapters','python','music'}
    for k in d.keys()-known: bad(f'Course: unknown field "{k}"')
    c={k:text(d,k,'Course',k in ('id','title','language')) for k in ('id','title','language','author','tagline','footer')}
    for k in ('title','author','tagline','footer'): c[k]=' '.join(c[k].split())
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,39}',c['id']): bad('Course: "id" may contain lower case letters, digits and hyphens only (max. 40)')
    if re.fullmatch(r'(con|prn|aux|nul|com\d|lpt\d)',c['id']): bad('Course: this "id" is reserved by Windows')
    if not re.fullmatch(r'[a-z]{2}',c['language']): bad('Course: "language" must be a two-letter code such as "de" or "en"')
    links=d.get('links',[]); c['links']=links
    if not isinstance(links,list) or len(links)>2 or any(not isinstance(l,list) or len(l)!=2 or any(map(_text,l)) for l in links): bad('Course: "links" must be up to two pairs ["label", "address"]'); c['links']=[]
    c['wpm']=d.get('wpm',150)
    if _number(c['wpm']) or not 60<=c['wpm']<=260: bad('Course: "wpm" must be a number from 60 to 260'); c['wpm']=150
    python={}; methods=set(); src=d.get('python',{})
    if not isinstance(src,dict): bad('"python" must be an object {"name.py": [lines]}'); src={}
    for name,code in src.items():
        if not re.fullmatch(r'[a-z][a-z0-9_]{0,39}\.py',name) or name[:-3] in RESERVED: bad(f'python: "{name}" is not allowed as a file name (lower case, ending in .py, not {", ".join(sorted(RESERVED))})'); continue
        if isinstance(code,list) and any(isinstance(x,str) and '\n' in x for x in code): bad(f'python/{name}: a line contains a line break (write \\\\n and \\\\nu with two backslashes)'); continue
        code=joined(code,'\n')
        if not isinstance(code,str): bad(f'python/{name}: must be a list of lines'); continue
        if re.search(r'[\x00-\x09\x0b-\x1f]',code): bad(f'python/{name}: contains a control character (LaTeX backslashes must be written twice, indentation must be spaces)'); continue
        code=code.rstrip('\n')+'\n'; found,error=animations(code)
        if error: bad(f'python/{name}, {error}'); continue
        methods|={n[2:] for n in found}; python[name]=code
    c['chapters']=[]; episodes={}; scenes={}; slug=lambda v:isinstance(v,str) and re.fullmatch(r'[a-z0-9][a-z0-9_]{0,59}',v); folders=set()
    chapters=d.get('chapters')
    if not isinstance(chapters,list) or not chapters: bad('"chapters" must be a list with at least one chapter'); chapters=[]
    for i,ch in enumerate(chapters):
        where=f'Chapter {i+1}'
        if not isinstance(ch,dict): bad(f'{where}: must be an object'); continue
        cid=ch.get('id'); where=f'Chapter {cid or i+1}'
        for k in ch.keys()-{'id','slug','title','episodes'}: bad(f'{where}: unknown field "{k}"')
        if not isinstance(cid,str) or not re.fullmatch(r'\d\d',cid) or cid in [x['id'] for x in c['chapters']]: bad(f'{where}: "id" must be a unique two-digit text such as "01"'); continue
        chapter={'id':cid,'slug':ch.get('slug') or make_slug(ch.get('title','')),'title':text(ch,'title',where),'episodes':[]}; c['chapters'].append(chapter)
        if not slug(chapter['slug']): bad(f'{where}: "slug" may contain a-z, 0-9 and _ only')
        for j,ep in enumerate(ch['episodes'] if isinstance(ch.get('episodes'),list) and ch['episodes'] else bad(f'{where}: "episodes" is missing') or []):
            if not isinstance(ep,dict): bad(f'{where}: episode {j+1} must be an object'); continue
            eid=ep.get('id'); w=f'Episode {eid or j+1}'
            for k in ep.keys()-{'id','slug','title','note','scenes'}: bad(f'{w}: unknown field "{k}"')
            if not isinstance(eid,str) or not re.fullmatch(r'\d\d',eid) or eid in episodes: bad(f'{w}: "id" must be a two-digit text, unique in the whole course'); continue
            e={'id':eid,'slug':ep.get('slug') or make_slug(ep.get('title','')),'title':' '.join(text(ep,'title',w).split()),'note':text(ep,'note',w,False),'scenes':[]}; episodes[eid]=e; chapter['episodes'].append(e)
            if not slug(e['slug']): bad(f'{w}: "slug" may contain a-z, 0-9 and _ only')
            if re.search(r'^#',e['note'],re.M): bad(f'{w}: "note" must not contain lines starting with #')
            for n,sc in enumerate(ep['scenes'] if isinstance(ep.get('scenes'),list) and ep['scenes'] else bad(f'{w}: "scenes" is missing') or []):
                if not isinstance(sc,dict): bad(f'{w}: scene {n+1} must be an object'); continue
                sid=sc.get('id'); w2=f'Scene {sid or f"{eid}, number {n+1}"}'
                for k in sc.keys()-{'id','title','duration','visual','animation','voice'}: bad(f'{w2}: unknown field "{k}"')
                if not isinstance(sid,str) or not re.fullmatch(eid+r'_\d\d',sid) or sid in scenes: bad(f'{w2}: "id" must be "{eid}_" and two digits, and unique'); continue
                voice={**sc,'voice':joined(sc.get('voice',''),'\n\n')}; s={'id':sid,'title':' '.join(text(sc,'title',w2).split()),'animation':text(sc,'animation',w2),'voice':text(voice,'voice',w2)}
                for k in ('animation','voice'):
                    if re.search(r'^#',s[k],re.M): bad(f'{w2}: "{k}" must not contain lines starting with #')
                dur=sc.get('duration'); s['duration']=estimate(s['voice'],s['animation'],c['wpm']) if dur is None else dur
                if type(s['duration']) is not int or not 10<=s['duration']<=3600: bad(f'{w2}: "duration" must be a whole number of seconds, at least 10 (or left out)'); s['duration']=10
                need=sum(g['speech'] for g in sentences(s['voice'],s['animation'],c['wpm']))
                if dur is not None and need>s['duration']*1.15: warn.append(f'{w2}: {need:.0f} s of text at {c["wpm"]} words per minute, but only {s["duration"]} s planned')
                v=sc.get('visual'); s['visual']=v
                if isinstance(v,str):
                    if not re.fullmatch(r'[a-z0-9_]+',v) or v=='builtin': bad(f'{w2}: "visual" must be an object with a "type", or the name of a v_… method')
                    elif v not in methods: warn.append(f'{w2}: the animation v_{v} is missing in "python". Recording works, rendering does not.')
                else: err.extend(f'{w2}: {p}' for p in check_visual(v))
                scenes[sid]=s; e['scenes'].append(s)
    c['intro']=d.get('intro')
    if c['intro'] is not None and c['intro'] not in scenes: bad('Course: "intro" must be the id of a scene, or left out')
    music={}; src=d.get('music',{})
    if not isinstance(src,dict): bad('"music" must be an object'); src={}
    for sid,m in src.items():
        if sid not in scenes: bad(f'music: there is no scene "{sid}"'); continue
        try:
            b=base64.b64decode(joined(m,''),validate=True); z=zlib.decompressobj(); data=z.decompress(b,200*1024*1024) if b[:1]==b'\x78' else b
            if data[:4]!=b'RIFF': raise ValueError
            music[sid]=data
        except Exception: bad(f'music/{sid}: must be a WAV file in base64')
    if err: raise CourseError(err)
    c['python']=python; c['music']=music; return c,warn

def make_slug(t):
    t=str(t).lower()
    for a,b in {'ä':'ae','ö':'oe','ü':'ue','ß':'ss'}.items(): t=t.replace(a,b)
    return re.sub(r'[^a-z0-9]+','_',t).strip('_')[:40].strip('_') or 'x'

def dump(c):
    """Normal form -> text of a .course file. Code as lists of lines and paragraphs as lists keep it readable."""
    scene=lambda s:{'id':s['id'],'title':s['title'],'duration':s['duration'],'visual':s['visual'],'animation':s['animation'],'voice':p if len(p:=re.split(r'\n\s*\n',s['voice']))>1 else s['voice']}
    d={'format':'course','version':VERSION,**{k:c[k] for k in ('id','title','language','author','tagline','footer','links','wpm','intro')},
       'chapters':[{**ch,'episodes':[{**e,'scenes':[scene(s) for s in e['scenes']]} for e in ch['episodes']]} for ch in c['chapters']],
       'python':{k:v.rstrip('\n').split('\n') for k,v in c['python'].items()},
       'music':{k:base64.b64encode(zlib.compress(v,9)).decode() for k,v in c['music'].items()}}
    return json.dumps(d,ensure_ascii=False,indent=1)+'\n'

# ---------- folders ----------
META=('id','title','language','author','tagline','footer','links','wpm','intro')
def meta(base):
    p=Path(base)/'course.json'; return json.loads(p.read_text(encoding='utf-8')) if p.is_file() else {}

def episode_folder(videos,ch,e): return videos/f'{e["id"]}_{e["slug"]}' if ch['id']=='00' else videos/f'{ch["id"]}_{ch["slug"]}'/f'{e["id"]}_{e["slug"]}'

def scenes_md(e):
    head=f'# {e["id"]} · {e["title"]}\n\n'+(e['note']+'\n\n' if e['note'] else '')
    return head+'\n'.join(f'## {s["id"]} — {s["title"]}\n\nDuration: {s["duration"]}\nVisual: {s["visual"] if isinstance(s["visual"],str) else "builtin"}\n\n### Animation\n\n{s["animation"]}\n\n### Voice-over\n\n{s["voice"]}\n' for s in e['scenes'])

def write(p,data):
    p.parent.mkdir(parents=True,exist_ok=True); data=data if isinstance(data,bytes) else data.encode('utf-8')
    if p.is_file() and p.read_bytes()==data: return
    tmp=p.with_name(p.name+'.tmp'); tmp.write_bytes(data); os.replace(tmp,p)

def write_meta(base,c): write(base/'course.json',json.dumps({**{k:c[k] for k in META},'chapters':{ch['id']:ch['title'] for ch in c['chapters']}},ensure_ascii=False,indent=2)+'\n')

def unpack(c,base):
    """Write a loaded course to base. An existing course is updated: recordings and takes stay with their episode number,
    the old scripts are kept in backups/, episodes that are gone lose only their scenes.md (renamed)."""
    base=Path(base); videos=base/'videos'
    if (base/'course.json').is_file(): write(base/'backups'/f'{time.strftime("%Y%m%d-%H%M%S")}.course',dump(pack(base)))
    present={p.parent.name[:2]:p.parent for p in videos.rglob('scenes.md')}; keep=set()
    for ch in c['chapters']:
        for e in ch['episodes']:
            folder=episode_folder(videos,ch,e); old=present.get(e['id']); keep.add(e['id'])
            if old and old!=folder:
                if folder.exists(): raise CourseError([f'{folder} already exists'])
                folder.parent.mkdir(parents=True,exist_ok=True); os.replace(old,folder)
            write(folder/'scenes.md',scenes_md(e)); (folder/'voiceover').mkdir(exist_ok=True); specs={s['id']:s['visual'] for s in e['scenes'] if isinstance(s['visual'],dict)}
            for sid,v in specs.items(): write(folder/'visuals'/f'{sid}.json',json.dumps(v,ensure_ascii=False,indent=1)+'\n')
            for p in (folder/'visuals').glob('*.json'):
                if p.stem not in specs: p.unlink()
            for s in e['scenes']:
                p=folder/'music'/f'{s["id"]}.wav'
                if s['id'] in c['music']: write(p,c['music'][s['id']])
                else: p.unlink(missing_ok=True)
    for eid,folder in present.items():
        if eid not in keep: os.replace(folder/'scenes.md',folder/'scenes.removed.md')
    for name,code in c['python'].items(): write(base/'engine'/name,code)
    for p in (base/'engine').glob('*.py'):
        if p.name not in c['python']: p.unlink()
    write_meta(base,c)

def pack(base,music=True):
    """Folders -> normal form."""
    import render
    base=Path(base); videos=base/'videos'; m=meta(base); c={k:m.get(k,'') for k in META}; c['links']=m.get('links',[]); c['wpm']=m.get('wpm',150); c['intro']=m.get('intro'); chapters={}; c['music']={}
    for md in sorted(videos.rglob('scenes.md')):
        folder=md.parent; top=folder.parent==videos; cid='00' if top else folder.parent.name[:2]; raw=md.read_text(encoding='utf-8'); head=raw.split('\n## ',1)[0].split('\n',1)
        ch=chapters.setdefault(cid,{'id':cid,'slug':'x' if top else folder.parent.name[3:],'title':m.get('chapters',{}).get(cid) or head[0].split('·',1)[-1].strip(),'episodes':[]}); e={'id':folder.name[:2],'slug':folder.name[3:],'title':head[0].split('·',1)[1].strip(),'note':head[1].strip() if len(head)>1 else '','scenes':[]}; ch['episodes'].append(e)
        for s in render.parse_scenes(md,None):
            spec=folder/'visuals'/f'{s.id}.json'; e['scenes'].append({'id':s.id,'title':s.title,'animation':s.animation,'voice':s.voice,'duration':s.duration,'visual':json.loads(spec.read_text(encoding='utf-8')) if s.visual=='builtin' else s.visual})
            wav=folder/'music'/f'{s.id}.wav'
            if music and wav.is_file(): c['music'][s.id]=wav.read_bytes()
    c['chapters']=[chapters[k] for k in sorted(chapters)]; c['python']={p.name:p.read_text(encoding='utf-8').rstrip('\n')+'\n' for p in sorted((base/'engine').glob('*.py')) if p.stem not in RESERVED}; return c

# ---------- full file: ZIP with recordings and videos ----------
MEDIA=re.compile(r'voice/(?P<voice>\d\d_\d\d)\.(?:wav|flac|m4a|mp3)|takes/(?P<take>\d\d_\d\d)/(?:take_\d{3}\.wav|project\.json|export\.json|replaced_[\w-]+\.\w{3,4})|renders/(?:final|medium|preview)/(?P<episode>\d\d)/(?P=episode)_(?:\d\d|complete|\d\d_voiced)\.(?:mp4|csv)')

def is_full(path):
    with open(path,'rb') as f: return f.read(4)==b'PK\x03\x04'

def read_full(path):
    """JSON text of a full file. Checks the names of all entries before anything is written."""
    try:
        with zipfile.ZipFile(path) as z:
            names=z.namelist(); bad=[n for n in names if n!='course.json' and not MEDIA.fullmatch(n)]
            if 'course.json' not in names: raise CourseError(['This ZIP is not a course file: course.json is missing.'])
            if bad or len(set(names))!=len(names): raise CourseError([f'Unexpected entry in the file: {n}' for n in bad[:20]] or ['The file contains an entry twice.'])
            if z.getinfo('course.json').file_size>512*1024*1024: raise CourseError(['course.json is too large.'])
            return z.read('course.json')
    except (zipfile.BadZipFile,EOFError,zlib.error,NotImplementedError,RuntimeError) as e: raise CourseError([f'The file is damaged or incomplete ({e}).']) from None

def media_files(c,scenes):
    """(name in the ZIP, path) of every recording and video. Deleted takes and cleaned copies are left out."""
    found=[]
    for s in scenes:
        if s.audio: found.append((f'voice/{s.audio.name}',s.audio))
        found+=[(f'takes/{s.id}/{p.name}',p) for p in sorted((s.folder/'voiceover/takes'/s.id).glob('*'))]
    for q in ('final','medium','preview'): found+=[(f'renders/{q}/{p.parent.name}/{p.name}',p) for p in sorted((c.out/q).glob('*/*'))]
    ids={s.id for s in scenes}; episodes={s.episode for s in scenes}
    def wanted(name):
        m=MEDIA.fullmatch(name); return m and (m['voice'] or m['take'] or m['episode']) in ids|episodes
    return [(n,p) for n,p in found if p.is_file() and wanted(n)]

def save_full(c,path):
    """Write a full file. c: render.Course. Returns the number of recordings and videos in it."""
    import render
    path=Path(path); tmp=path.with_name(path.name+'.tmp'); files=media_files(c,render.load_scenes(False,c))
    try:
        with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=1) as z:
            z.writestr('course.json',dump(pack(c.base)))
            for name,p in files: z.write(p,name,zipfile.ZIP_STORED if p.suffix in ('.mp4','.mp3','.m4a','.flac') else None)
        os.replace(tmp,path)
    finally: tmp.unlink(missing_ok=True)
    return len(files)

def restore_media(c,path,loose=()):
    """Recordings and videos of a full file -> folders of the loaded course. What is already there stays as it is; takes
    belong together with their cut, so a scene that has takes keeps all of its own. Only videos are replaced: of scenes that this
    version changed (they show the old script), and those in loose, which came from an earlier file themselves. Returns notes for the user."""
    import render
    scenes={s.id:s for s in render.load_scenes(False,c)}; new=kept=0
    has_takes={i for i,s in scenes.items() if any((s.folder/'voiceover/takes'/i).glob('take_*.wav'))}; has_voice={i for i,s in scenes.items() if s.audio}
    old={(q,i) for q in render.QUALITY for i,s in scenes.items() if render.clip_state(s,q)=='old'}|set(loose); own=set()  # own: episodes with recordings that are not in the file
    with zipfile.ZipFile(path) as z:
        infos=[i for i in z.infolist() if i.filename!='course.json']; need=sum(i.file_size for i in infos)
        if need>shutil.disk_usage(c.base).free-200*1024*1024: raise CourseError([f'Not enough disk space: the recordings and videos need {need/1e9:.1f} GB.'])
        for i in infos:
            m=MEDIA.fullmatch(i.filename); parts=i.filename.split('/'); sid=m['voice'] or m['take']
            if sid and sid not in scenes: continue
            target=scenes[sid].folder/'voiceover'/parts[-1] if m['voice'] else scenes[sid].folder/'voiceover/takes'/sid/parts[-1] if m['take'] else c.out.joinpath(*parts[1:])
            clip=(parts[1],parts[-1][:5]) if not sid and '_complete' not in parts[-1] and '_voiced' not in parts[-1] else None
            stale=not sid and (clip in old if clip else m['episode'] not in own and any(q==parts[1] and s[:2]==m['episode'] for q,s in old))
            if target.exists() and not stale or m['voice'] and sid in has_voice or m['take'] and sid in has_takes:
                same=target.is_file() and target.stat().st_size==i.file_size and zlib_crc(target)==i.CRC; kept+=not same
                if sid and not same: own.add(sid[:2])
                continue
            target.parent.mkdir(parents=True,exist_ok=True); tmp=target.with_name(target.name+'.tmp')
            try:
                with z.open(i) as src, tmp.open('wb') as dst: shutil.copyfileobj(src,dst,1<<20)  # also checks the CRC
                render.replace(tmp,target); new+=1
                if clip in old: render.mark_file(scenes[clip[1]],clip[0]).unlink(missing_ok=True)
            except (zipfile.BadZipFile,EOFError,zlib.error): raise CourseError([f'{i.filename} is damaged. The scripts and the files before it were loaded.']) from None
            finally: tmp.unlink(missing_ok=True)
    return new,[f'{kept} recordings or videos in the file differ from yours. Yours were kept.'] if kept else []

def zlib_crc(p):
    crc=0
    with p.open('rb') as f:
        while b:=f.read(1<<20): crc=zlib.crc32(b,crc)
    return crc
