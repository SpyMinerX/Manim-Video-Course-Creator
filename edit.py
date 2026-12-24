"""Changes made in the editor. Every change is checked as a whole course (course.load) before anything is written, and only
the files that really changed are written. IDs never change and recordings are never deleted: they belong to the scene ID."""
from __future__ import annotations
import ast, copy, functools, hashlib, json, re
import course as cf, paths, render
UNDO={}  # course id -> (hash after the change, course before it), for structural changes
class Conflict(Exception): pass

def digest(x): return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True).encode()).hexdigest()[:16]
def doc(c): return cf.pack(c.base,music=False)
def all_scenes(d): return [(e,s) for ch in d['chapters'] for e in ch['episodes'] for s in e['scenes']]
def find(items,key,what):
    for x in items:
        if x['id']==key: return x
    raise ValueError(f'{what} {key} does not exist any more. Reload the page.')
def scene_of(d,sid):
    for e,s in all_scenes(d):
        if s['id']==sid: return e,s
    raise ValueError(f'Scene {sid} does not exist any more. Reload the page.')
def episode_of(d,eid): return find([e for ch in d['chapters'] for e in ch['episodes']],eid,'Episode')

# ---------- own animations: v_... methods in the Python files ----------
def methods(python):
    """{name: {file, first and last line, source}}"""
    out={}
    for file,text in python.items():
        lines=text.split('\n')
        for name,(a,b) in cf.animations(text)[0].items(): out[name[2:]]={'file':file,'from':a,'to':b,'source':'\n'.join(lines[a:b])}
    return out

NEW_METHOD='''    def v_{0}(self):
        title = txt("Hello", 48, Y)
        self.a(Write(title))
        self.cue(0.5)
        self.a(title.animate.shift(UP))'''
def put_method(python,name,source):
    """Replace the method in its file, or add it to own.py."""
    if not re.fullmatch(r'[a-z0-9_]{1,60}',name): raise cf.CourseError(['The name of an animation may contain a-z, 0-9 and _ only.'])
    source=source.replace('\r\n','\n').rstrip()
    try: body=ast.parse('class A:\n'+source).body
    except SyntaxError as e: raise cf.CourseError([f'Animation, line {max(1,(e.lineno or 2)-1)}: {e.msg}']) from None
    if len(body)!=1 or [n.name for n in body[0].body if isinstance(n,ast.FunctionDef) and n.name.startswith('v_')]!=['v_'+name]: raise cf.CourseError([f'The code must contain exactly one method v_{name}, indented by 4 spaces.'])
    old=methods(python).get(name)
    if old: lines=python[old['file']].split('\n'); lines[old['from']:old['to']]=source.split('\n'); python[old['file']]='\n'.join(lines)
    else: text=python.get('own.py') or '"""Own animations, one method per scene."""\nfrom common import *\n\nclass Own:'; python['own.py']=text.rstrip('\n')+'\n'+source+'\n'

# ---------- times in the code of an animation ----------
LISTS={'cues','times','starts'}  # parameters with these names take a list of times
def _call(n):
    """(name, arguments without self) of self.name(...) or name(self, ...)"""
    if isinstance(n,ast.Call):
        if isinstance(n.func,ast.Attribute) and isinstance(n.func.value,ast.Name) and n.func.value.id=='self': return n.func.attr,n.args
        if isinstance(n.func,ast.Name) and n.args and isinstance(n.args[0],ast.Name) and n.args[0].id=='self': return n.func.id,n.args[1:]
    return None,[]
def _given(n,args,names): return [(k,a) for k,a in zip(names,args)]+[(k.arg,k.value) for k in n.keywords if k.arg]
def helpers(python): return _helpers(tuple(sorted(python.values())))
@functools.lru_cache(maxsize=4)
def _helpers(texts):
    """{method: (names of its parameters, those that end up as a time in self.cue)}, also through other helpers"""
    known={'cue':(['f'],{'f'})}; found=[]
    for text in texts:
        for f in ast.walk(ast.parse(text)):
            if isinstance(f,ast.FunctionDef) and f.args.args and f.args.args[0].arg=='self':
                names=[a.arg for a in f.args.args[1:]]; every=names+[a.arg for a in f.args.kwonlyargs]; known.setdefault(f.name,(names,LISTS&set(every))); found.append((f,set(every),[n for n in ast.walk(f) if _call(n)[0]]))
    more=True
    while more:
        more=False
        for f,every,calls in found:
            for n in calls:
                name,args=_call(n)
                if name in known:
                    new={x.id for k,a in _given(n,args,known[name][0]) if k in known[name][1] for x in (a.elts if isinstance(a,(ast.List,ast.Tuple)) else [a]) if isinstance(x,ast.Name) and x.id in every}-known[f.name][1]
                    if new: known[f.name][1].update(new); more=True
    return known
def cues(python,source):
    """Times written as plain numbers in an animation: self.cue(0.4), helpers that pass the number on, lists of times and
    self.cues = [...]. [{at, from, to, text}] with from and to as positions in the source. Nothing is executed."""
    try: tree=ast.parse('class A:\n'+source); known=helpers(python)
    except SyntaxError: return []
    lines=source.split('\n'); start=[0]
    for l in lines: start.append(start[-1]+len(l)+1)
    place=lambda line,col:start[line-2]+len(lines[line-2].encode()[:col].decode())  # ast counts bytes, the page characters
    is_time=lambda a:isinstance(a,ast.Constant) and type(a.value) in (int,float) and 0<=a.value<=1; found={}
    for n in ast.walk(tree):
        name,args=_call(n); given=[a for k,a in _given(n,args,known[name][0]) if k in known[name][1]] if name in known else []
        if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Attribute) and n.targets[0].attr=='cues': given=[n.value]
        for a in given:
            for x in ([a] if is_time(a) else a.elts if isinstance(a,(ast.List,ast.Tuple)) and all(map(is_time,a.elts)) else []): found[place(x.lineno,x.col_offset)]=(place(x.end_lineno,x.end_col_offset),float(x.value))
    texts=sorted((place(n.lineno,n.col_offset),n.value) for n in ast.walk(tree) if isinstance(n,ast.Constant) and isinstance(n.value,str) and re.search(r'[^\W\d_]{3}',n.value)); order=sorted(found)
    return [{'at':found[a][1],'from':a,'to':found[a][0],'text':next((t for p,t in texts if a<p<(order[i+1] if i+1<len(order) else 1e9)),'')[:60]} for i,a in enumerate(order)]

# ---------- writing ----------
def sync(c,old,new):
    """Write the difference between two courses."""
    was=trusted(c); render.remember_clips(c); base=c.base; videos=base/'videos'; before={e['id']:(cf.episode_folder(videos,ch,e),e) for ch in old['chapters'] for e in ch['episodes']}; after=set()
    for ch in new['chapters']:
        for e in ch['episodes']:
            folder=cf.episode_folder(videos,ch,e); after.add(e['id'])
            if e['id'] in before and before[e['id']]==(folder,e): continue
            for s in render.parse_scenes(folder/'scenes.md',c) if (folder/'scenes.md').is_file() else []: remember_voice(s)
            cf.write(folder/'scenes.md',cf.scenes_md(e)); (folder/'voiceover').mkdir(exist_ok=True); (folder/'scenes.removed.md').unlink(missing_ok=True); specs={s['id']:s['visual'] for s in e['scenes'] if isinstance(s['visual'],dict)}
            for sid,v in specs.items(): cf.write(folder/'visuals'/f'{sid}.json',json.dumps(v,ensure_ascii=False,indent=1)+'\n')
            for p in (folder/'visuals').glob('*.json'):
                if p.stem not in specs: p.unlink()
    for eid,(folder,_) in before.items():
        if eid not in after: (folder/'scenes.md').replace(folder/'scenes.removed.md')
    for name,code in new['python'].items():
        if old['python'].get(name)!=code: cf.write(base/'engine'/name,code)
    for name in old['python']:
        if name not in new['python']: (base/'engine'/name).unlink(missing_ok=True)
    cf.write_meta(base,new)
    if was: trust(c)

def apply(c,change,undo=False):
    """change(course) edits a copy; the result is checked, written and returned."""
    old=doc(c); new=copy.deepcopy(old); result=change(new); new,_=cf.load(cf.dump(new)); sync(c,old,new); now=digest(doc(c))
    if undo: UNDO[c.id]=(now,old)
    return result

def remember_voice(s):
    """The saved voice-over belongs to the text it was made from; note that text before it changes."""
    p=s.folder/'voiceover/takes'/s.id/'export.json'
    if s.audio and p.is_file():
        d=json.loads(p.read_text(encoding='utf-8'))
        if 'text' not in d: cf.write(p,json.dumps({**d,'text':s.voice},ensure_ascii=False))
def voice_state(s):
    """'none', 'old' (the text changed since it was saved) or 'ok'."""
    if not s.audio: return 'none'
    try: text=json.loads((s.folder/'voiceover/takes'/s.id/'export.json').read_text(encoding='utf-8')).get('text')
    except (OSError,ValueError): text=None
    return 'old' if text is not None and text.split()!=s.voice.split() else 'ok'

# ---------- is the Python code of a loaded file allowed to run? ----------
def code_hash(c): return digest({p.name:p.read_text(encoding='utf-8') for p in sorted(c.visuals.glob('*.py'))})
@functools.lru_cache
def _example(): return digest(cf.load((paths.HERE/'examples/pendulum.course').read_bytes())[0]['python'])  # comes with the program
def trusted(c):
    if not any(c.visuals.glob('*.py')): return True
    p=c.work/'trusted'; now=code_hash(c); return p.is_file() and p.read_text()==now or now==_example()
def trust(c): cf.write(c.work/'trusted',code_hash(c))

# ---------- changes ----------
def scene_info(c,sid,d=None):
    """What the editor needs for one scene."""
    d=d or doc(c); e,s=scene_of(d,sid); m=methods(d['python']); used={}
    for _,x in all_scenes(d):
        if isinstance(x['visual'],str): used.setdefault(x['visual'],[]).append(x['id'])
    own=m.get(s['visual']) if isinstance(s['visual'],str) else None
    return {'scene':s,'base':digest([s,own and own['source']]),'source':own and own['source'],'file':own and own['file'],'used':{k:len(used.get(k,[])) for k in sorted(m)},'newName':'scene_'+sid,'newMethod':NEW_METHOD.format('scene_'+sid)}

def merged(d,sid,body):
    """Put the editor's version of a scene into the course."""
    e,s=scene_of(d,sid); s.update({k:body['scene'][k] for k in ('title','animation','voice','visual') if k in body['scene']}); s['duration']=body['scene'].get('duration')
    if isinstance(s['visual'],str) and body.get('source') is not None: put_method(d['python'],s['visual'],body['source'])
    return s

def save_scene(c,sid,body):
    def change(d):
        if scene_info(c,sid,d)['base']!=body['base']: raise Conflict('This scene was changed somewhere else in the meantime, for example in a second window.')
        merged(d,sid,body)
    apply(c,change)

def outline(c):
    d=doc(c); return {'meta':{k:d[k] for k in cf.META},'chapters':[{'id':ch['id'],'title':ch['title'],'episodes':[{k:e[k] for k in ('id','title','note')} for e in ch['episodes']]} for ch in d['chapters']],'python':sorted(d['python']),'undo':c.id in UNDO and UNDO[c.id][0]==digest(d)}

def new_scene_id(c,d,e):
    used={s['id'] for s in e['scenes']}|{m[0] for p in c.videos.rglob(e['id']+'_[0-9][0-9]*') if (m:=re.match(r'\d\d_\d\d(?=\.|$)',p.name))}; n=max((int(i[3:]) for i in used),default=-1)+1
    if n>99: raise ValueError('An episode can have at most 100 scenes.')
    return f'{e["id"]}_{max(1,n):02d}'
def new_scene(sid,title='New scene',text='Write the spoken text here.'): return {'id':sid,'title':title,'duration':None,'visual':{'type':'steps','items':['First point','Second point']},'animation':'Two points appear one after the other.','voice':text}

def change(c,op,b):
    """Structural changes. Returns the scene to open afterwards, or None."""
    def scene_op(d):
        e,s=scene_of(d,b['id']); i=e['scenes'].index(s)
        if op=='add_scene': n=new_scene(new_scene_id(c,d,e)); e['scenes'].insert(i+1,n); return n['id']
        if op=='copy_scene': n={**copy.deepcopy(s),'id':new_scene_id(c,d,e)}; e['scenes'].insert(i+1,n); return n['id']
        if op=='move_scene': j=max(0,min(len(e['scenes'])-1,i+int(b['by']))); e['scenes'].insert(j,e['scenes'].pop(i)); return s['id']
        if len(e['scenes'])==1: raise ValueError('This is the only scene of the episode. Delete the episode instead.')
        e['scenes'].pop(i); d['intro']=None if d['intro']==s['id'] else d['intro']; return e['scenes'][min(i,len(e['scenes'])-1)]['id']
    def episode_op(d):
        if op=='add_episode':
            used={p.name[:2] for p in c.videos.rglob('[0-9][0-9]_*') if p.is_dir() and (p.parent==c.videos and p.name.startswith('00') or p.parent.parent==c.videos)}|{e['id'] for ch in d['chapters'] for e in ch['episodes']}; n=max([int(i) for i in used]+[0])+1
            if n>99: raise ValueError('A course can have at most 99 episodes.')
            if b.get('chapter'): ch=find(d['chapters'],b['chapter'],'Chapter')
            else:
                k=max([int(x['id']) for x in d['chapters']]+[0])+1; ch={'id':f'{k:02d}','slug':cf.make_slug(b['chapterTitle']),'title':b['chapterTitle'],'episodes':[]}; d['chapters'].append(ch)
            eid=f'{n:02d}'; ch['episodes'].append({'id':eid,'slug':cf.make_slug(b['title']),'title':b['title'],'note':'','scenes':[new_scene(eid+'_01')]}); return eid+'_01'
        e=episode_of(d,b['id'])
        if op=='edit_episode': e['title'],e['note']=b['title'],b.get('note','').strip(); return None
        if sum(len(ch['episodes']) for ch in d['chapters'])==1: raise ValueError('A course needs at least one episode.')
        for ch in d['chapters']:
            if e in ch['episodes']: ch['episodes'].remove(e)
        d['chapters']=[ch for ch in d['chapters'] if ch['episodes']]; d['intro']=None if (d['intro'] or '')[:2]==e['id'] else d['intro']; return all_scenes(d)[0][1]['id']
    def course_op(d):
        if op=='edit_chapter': find(d['chapters'],b['id'],'Chapter')['title']=b['title']
        if op=='settings': d.update({k:b[k] for k in cf.META if k in b and k!='id'}); d['intro']=d['intro'] or None
        if op=='file':
            if b.get('base') is not None and d['python'].get(b['name'])!=b['base']: raise Conflict('This file was changed somewhere else in the meantime.')
            if b.get('text') is None: d['python'].pop(b['name'],None)
            else: d['python'][b['name']]=b['text'].replace('\r\n','\n')
    if op=='undo':
        state=UNDO.pop(c.id,None); now=doc(c)
        if not state or state[0]!=digest(now): raise ValueError('This cannot be undone any more, because the course changed afterwards.')
        sync(c,now,state[1]); return None
    f=scene_op if op.endswith('_scene') else episode_op if op.endswith('_episode') else course_op if op in ('edit_chapter','settings','file') else None
    if not f: raise ValueError('Unknown change')
    return apply(c,f,undo=op.startswith('delete'))

def create(b):
    """A new course with one episode and one scene."""
    base=cf.make_slug(b['title']).replace('_','-')[:36].strip('-') or 'course'; ids={c.id for c in render.courses()}; cid=next(i for i in [base]+[f'{base}-{n}' for n in range(2,99)] if i not in ids and not (render.ROOT/'courses'/i).exists())
    if re.fullmatch(r'(con|prn|aux|nul|com\d|lpt\d)',cid): cid='course-'+cid
    d={'format':'course','version':cf.VERSION,'id':cid,'title':b['title'],'language':b.get('language','en'),'author':b.get('author',''),'wpm':b.get('wpm',150),'chapters':[{'id':'01','title':b.get('chapter') or b['title'],'episodes':[{'id':'01','title':b.get('episode') or 'First episode','scenes':[new_scene('01_01')]}]}]}
    return render.import_course(json.dumps(d))[0]
