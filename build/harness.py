"""Run a pygame program for real, with no screen, and save what its window shows.

The program runs unchanged. A few pygame functions are swapped first, so that the frame
loop stops after the frames asked for, keys are held down for the frames asked for, and
the picture of each frame asked for is saved.
"""
import json
import os
import subprocess
import sys
import tempfile

SEED = "import random as _r\n_r.seed({seed})\n"


PYGAME_PREAMBLE = '''
import os as _os
_os.environ["SDL_VIDEODRIVER"] = "dummy"
_os.environ["SDL_AUDIODRIVER"] = "dummy"
import json as _json, sys as _sys
import pygame
_cfg = _json.loads({cfg!r})
_state = {{"n": 0}}
_real_flip = pygame.display.flip

def _get(*a, **k):
    # one call of pygame.event.get() is one trip round the frame loop
    if _state["n"] >= _cfg["frames"]:
        return [pygame.event.Event(pygame.QUIT)]
    _state["n"] += 1
    return []

class _Keys:
    def __init__(self, held):
        self.held = held
    def __getitem__(self, k):
        return k in self.held

def _pressed(*a, **k):
    held = set()
    for name, a, b in _cfg["keys"]:
        if a <= _state["n"] <= b:
            held.add(getattr(pygame, "K_" + name))
    return _Keys(held)

def _flip(*a, **k):
    _real_flip()
    main = _sys.modules["__main__"].__dict__
    if _state.get("seen") == _state["n"]:
        return
    _state["seen"] = _state["n"]
    for at, path in _cfg["shots"]:
        if _state["n"] == at:
            pygame.image.save(pygame.display.get_surface(), path)
    if _cfg.get("probe") and _state["n"] in _cfg["probe_at"]:
        print("frame", _state["n"], eval(_cfg["probe"], main))

class _FastClock:
    # a clock that does not wait; nothing a page shows depends on the wait
    def tick(self, *a, **k):
        return 0

pygame.event.get = _get
pygame.key.get_pressed = _pressed
pygame.display.flip = _flip
pygame.time.Clock = _FastClock
'''

PYGAME_END = '''
print("frames run:", _state["n"])
'''

DRIVER = PYGAME_PREAMBLE + PYGAME_END
LAST_LINE = "pygame.quit()"


def clean(text):
    # lines the machine with no sound card and no graphics card adds; not the program's
    skip = ("ALSA", "antialiasing", "PerformanceWarning", "warnings.warn(", "pygame-ce", "pygame 2",
            "Hello from the pygame", "pkg_resources", "from pkg_resources")
    return "\n".join(l for l in text.split("\n") if l.strip() and not any(s in l for s in skip))


def run(code, frames=30, shots=(), keys=(), seed=7, probe=None, probe_at=(), fname="program.py"):
    """Run code headless. Returns (stdout, stderr, returncode)."""
    assert code.rstrip().endswith(LAST_LINE), "program must end with " + LAST_LINE
    cfg = json.dumps({"frames": frames, "shots": list(shots), "keys": list(keys),
                      "probe": probe, "probe_at": list(probe_at)})
    # the student's file is saved unchanged and run by a short runner, so a traceback
    # names the student's file and its own line numbers
    pre = SEED.format(seed=seed) + PYGAME_PREAMBLE.format(cfg=cfg)
    runner = ("import sys\nexec(%r)\n_path = sys.argv[1]\n"
              "exec(compile(open(_path).read(), _path, 'exec'))\n" % pre) + PYGAME_END
    cmd = [sys.executable, "-c", runner]
    d = tempfile.mkdtemp()
    path = os.path.join(d, fname)
    with open(path, "w") as f:
        f.write(code)
    env = dict(os.environ, SDL_AUDIODRIVER="dummy")
    p = subprocess.run(cmd + [path], capture_output=True, text=True, timeout=300, cwd=d, env=env)
    return clean(p.stdout), clean(p.stderr), p.returncode


if __name__ == "__main__":
    src = open(sys.argv[1]).read()
    out = sys.argv[2]
    frames = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    keys = json.loads(sys.argv[4]) if len(sys.argv) > 4 else []
    print(run(src, frames=frames, shots=[(frames, out)], keys=keys))
