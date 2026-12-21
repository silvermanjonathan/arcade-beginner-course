"""Run an arcade program for real, with no screen, and save what its window shows.

The program's last line, arcade.run(), is swapped for a loop driver: it counts the
frames arcade updates, holds keys down for the frames asked for, saves the picture
of the frame asked for, and then closes the window. Everything above that line is
the student's program, unchanged, run by the real arcade library.
"""
import json
import os
import subprocess
import sys
import tempfile

ARCADE_DRIVER = '''
import json as _json, random as _random
_cfg = _json.loads({cfg!r})
_state = {{"n": 0, "shots": 0}}
_user_update = window.on_update
_user_draw = window.on_draw
_probe = _cfg.get("probe")

def _update(dt):
    _state["n"] += 1
    for name, a, b in _cfg["keys"]:
        k = getattr(arcade.key, name)
        # pressed again on any frame where the window has dropped it: a window that gains
        # focus after it opens clears its held keys, at a moment that differs from run to run
        if a <= _state["n"] <= b and not window.keyboard[k]:
            window.dispatch_event("on_key_press", k, 0)
        if _state["n"] == b + 1:
            window.dispatch_event("on_key_release", k, 0)
    _user_update(1 / 60)
    if _probe and _state["n"] in _cfg["probe_at"]:
        print("frame", _state["n"], eval(_probe))

def _draw():
    _user_draw()
    for i, (at, path) in enumerate(_cfg["shots"]):
        if _state["n"] == at and _state["shots"] == i:
            arcade.get_image().save(path)
            _state["shots"] += 1
    if _state["n"] >= _cfg["frames"]:
        arcade.exit()

window.on_update = _update
window.on_draw = _draw
arcade.run()
print("frames run:", _state["n"])
'''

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

DRIVERS = {"arcade": ARCADE_DRIVER, "pygame": PYGAME_PREAMBLE + PYGAME_END}
LAST_LINE = {"arcade": "arcade.run()", "pygame": "pygame.quit()"}


def clean(text):
    # lines the machine with no sound card and no graphics card adds; not the program's
    skip = ("ALSA", "antialiasing", "PerformanceWarning", "warnings.warn(", "pygame-ce", "pygame 2",
            "Hello from the pygame", "pkg_resources", "from pkg_resources")
    return "\n".join(l for l in text.split("\n") if l.strip() and not any(s in l for s in skip))


def run(lib, code, frames=30, shots=(), keys=(), seed=7, probe=None, probe_at=(), fname="program.py"):
    """Run code headless. Returns (stdout, stderr, returncode)."""
    last = LAST_LINE[lib]
    assert code.rstrip().endswith(last), "program must end with " + last
    cfg = json.dumps({"frames": frames, "shots": list(shots), "keys": list(keys),
                      "probe": probe, "probe_at": list(probe_at)})
    if lib == "arcade":
        body = code.rstrip()[: -len(last)]
        full = SEED.format(seed=seed) + body + ARCADE_DRIVER.format(cfg=cfg)
        cmd = ["xvfb-run", "-a", "-s", "-screen 0 1280x1024x24", sys.executable]
    else:
        # the student's file is saved unchanged and run by a short runner, so a traceback
        # names the student's file and its own line numbers
        pre = SEED.format(seed=seed) + PYGAME_PREAMBLE.format(cfg=cfg)
        runner = ("import sys\nexec(%r)\n_path = sys.argv[1]\n"
                  "exec(compile(open(_path).read(), _path, 'exec'))\n" % pre) + PYGAME_END
        full = code
        cmd = [sys.executable, "-c", runner]
    d = tempfile.mkdtemp()
    path = os.path.join(d, fname)
    with open(path, "w") as f:
        f.write(full)
    env = dict(os.environ, SDL_AUDIODRIVER="dummy")
    p = subprocess.run(cmd + [path], capture_output=True, text=True, timeout=300, cwd=d, env=env)
    return clean(p.stdout), clean(p.stderr), p.returncode


if __name__ == "__main__":
    src = open(sys.argv[1]).read()
    out = sys.argv[2]
    frames = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    keys = json.loads(sys.argv[4]) if len(sys.argv) > 4 else []
    print(run("arcade", src, frames=frames, shots=[(frames, out)], keys=keys))
