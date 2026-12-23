"""Entry point for Manim. LectureScene = core.py + built-in visuals (builtin.py) + the visuals of the course:
every class with v_... methods in the course's own Python files (here engine/ch00.py to ch07.py)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from core import Lecture
from builtin import Builtin
import importlib.util, traceback
from pathlib import Path

def _visuals(folder):
    # A broken file only breaks its own scenes, not the whole course.
    found=[]; sys.path.append(str(folder))
    for p in sorted(Path(folder).glob('*.py')):
        if p.stem in ('common','core','builtin','scenes'): continue
        try:
            spec=importlib.util.spec_from_file_location(p.stem,p); module=importlib.util.module_from_spec(spec); sys.modules[p.stem]=module; spec.loader.exec_module(module)
            found+=[c for c in vars(module).values() if isinstance(c,type) and c.__module__==p.stem and any(n.startswith('v_') for n in vars(c))]
        except Exception: print(f'WARNING: {p} failed to import:',file=sys.stderr); traceback.print_exc()
    return found

class LectureScene(*_visuals(os.environ.get('TSF_VISUALS') or Path(__file__).resolve().parent), Builtin, Lecture, Scene):
    pass
