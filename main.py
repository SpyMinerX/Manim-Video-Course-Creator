#!/usr/bin/env python3
"""Start the app: python main.py

Opens the window of the app (app/window.py), or the browser if the system has no web view. The same program also runs Manim for
the renderer: main.py --manim <arguments of manim>."""
import sys

def manim():
    sys.argv=['manim']+sys.argv[2:]
    import paths
    if paths.FROZEN: sys.path.append(str(paths.HERE))
    from manim.__main__ import main as run
    run()

if __name__=='__main__':
    if sys.argv[1:2]==['--manim']: manim()
    else:
        from pathlib import Path
        sys.path.append(str(Path(__file__).resolve().parent/'app'))
        import server
        server.main()
