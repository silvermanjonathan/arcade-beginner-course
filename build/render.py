"""Build every page of the course. Run: python3 build/render.py

Pages are generated, never hand-edited. The content is in arcade_parts.py and
pygame_parts.py (one list of parts each), bigideas.py and the staged programs in
arcade_programs.py and pygame_programs.py. Every program a page shows is run here,
for real and with no screen, and the pictures on the pages are what those runs drew.
"""
import base64
import difflib
import hashlib
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.environ.get("COURSE_OUT", ROOT)
CACHE = os.path.join(HERE, ".cache")
sys.path.insert(0, HERE)

import harness
from style import (VERSION, page, link, code_block, out_block, toggle, pick_block,
                   check_step, kept_lines)

os.makedirs(CACHE, exist_ok=True)

STUDENT = "Jonathan"
BLOCK_MINUTES = 180
BREAK_MINUTES = 10
VERIFY_LOG = []


# ------------------------------------------------------------------ running programs
def run_program(lib, code, run, fname):
    """Run one program headless and return (pictures, stdout, stderr, returncode).

    run is a dict: frames, shots (frame numbers), keys ([name, first, last] holds),
    probe (an expression printed at the frames in probe_at), seed, error (True when
    the run is meant to stop with an error). Results are cached on the program text
    and the run settings, so an unchanged chunk is not run again.
    """
    cfg = dict(frames=run.get("frames", 30), shots=list(run.get("shots", [])),
               keys=[list(k) for k in run.get("keys", [])], probe=run.get("probe"),
               probe_at=list(run.get("probe_at", [])), seed=run.get("seed", 7))
    key = hashlib.sha256(json.dumps([lib, code, cfg, fname, harness.DRIVERS[lib]],
                                    sort_keys=True).encode()).hexdigest()[:24]
    meta = os.path.join(CACHE, key + ".json")
    if os.path.exists(meta):
        got = json.load(open(meta))
    else:
        paths = [os.path.join(CACHE, "%s-%d.png" % (key, f)) for f in cfg["shots"]]
        out, err, rc = harness.run(lib, code, frames=cfg["frames"],
                                   shots=list(zip(cfg["shots"], paths)), keys=cfg["keys"],
                                   seed=cfg["seed"], probe=cfg["probe"],
                                   probe_at=cfg["probe_at"], fname=fname)
        got = dict(out=out, err=err, rc=rc, shots=paths)
        json.dump(got, open(meta, "w"))
    wants_error = bool(run.get("error"))
    assert (got["rc"] != 0) == wants_error, "%s: return code %d\n%s\n%s" % (
        fname, got["rc"], got["out"][-1500:], got["err"][-1500:])
    if not wants_error:
        assert ("frames run: %d" % cfg["frames"]) in got["out"], fname + ": did not run its frames"
    for p in got["shots"]:
        assert os.path.exists(p), fname + ": no picture " + p
    VERIFY_LOG.append((fname, cfg["frames"], len(got["shots"]), got["rc"]))
    return got


def picture(path, alt, wide):
    data = base64.b64encode(open(path, "rb").read()).decode()
    return ('<img class="shot" style="max-width:min(100%%,%dpx)" alt="%s" src="data:image/png;base64,%s">'
            % (wide, html.escape(alt, quote=True), data))


def probe_lines(out):
    return "\n".join(l for l in out.split("\n") if l.startswith("frame "))


def last_error_line(out):
    lines = [l for l in out.strip().split("\n") if l.strip()]
    return lines[-1]


# ------------------------------------------------------------------ small page parts
def paras(x):
    if isinstance(x, str):
        x = [x]
    block = ("<ol", "<ul", "<div", "<table", "<p>", "<p ", "<pre", "<h3")
    return "".join(p if p.lstrip().startswith(block) else "<p>" + p + "</p>" for p in x)


def choice(sid, label, q, pick, after=""):
    """A question with three choices in words. pick: right, why, wrong [(text, why), (text, why)]."""
    return pick_block(sid, {"q": q}, dict(right=pick["right"], wrong=pick["wrong"],
                                          why=pick["why"], text=True), None, label, after=after)


def line_number(program, line, nth=1):
    lines = program.split("\n")
    hits = [i + 1 for i, l in enumerate(lines) if l == line]
    assert len(hits) >= nth, "line not in the program: %r" % line
    return hits[nth - 1]


def kept(program, a, b, new):
    """Lines a to b (counted from 1) that have no question.

    new lines are shown whole, to type. Lines already in the file are named by their
    numbers; a long run of them shows only its last lines, as the place to find.
    """
    lines = program.split("\n")[a - 1:b]
    while lines and not lines[0].strip():
        lines, a = lines[1:], a + 1
    while lines and not lines[-1].strip():
        lines, b = lines[:-1], b - 1
    if not lines:
        return ""
    where = "Line %d" % a if a == b else "Lines %d to %d" % (a, b)
    if new:
        return ('<p class="note">' + where + ', new. Type ' + ("this line as it is" if a == b else "these lines as they are")
                + '.</p>' + code_block("\n".join(lines), context=program))
    if len(lines) > 4:
        return ('<p class="note">' + where + ' are already in your file. Nothing to type here. The last two of them:</p>'
                + code_block("\n".join(lines[-2:]), context=program))
    return ('<p class="note">' + where + (' is' if a == b else ' are') + ' already in your file. Nothing to type here.</p>'
            + code_block("\n".join(lines), context=program))


def build_ladder(tag, program, steps, start=None):
    """One pass of a build, from the top line of the file to its last line.

    With no start, every line is new: lines with no question are shown to type as
    they are. With a start (the file as it stands before this pass), a line is
    either already in the file or new, and each new line is shown where it goes.
    Each question shows its line with a blank and three choices; a wrong choice says
    why it does not fit.
    """
    program = program.rstrip("\n")
    lines = program.split("\n")
    total = len(lines)
    if start is None:
        is_new = [True] * total
    else:
        sm = difflib.SequenceMatcher(None, start.rstrip("\n").split("\n"), lines, autojunk=False)
        is_new = [True] * total
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            assert op in ("equal", "insert"), tag + ": a pass may only add lines, but it has a " + op
            if op == "equal":
                for j in range(j1, j2):
                    is_new[j] = False

    def between(a, b):
        """Lines a to b, split into runs that are all new or all already there."""
        out, i = [], a
        while i <= b:
            j = i
            while j + 1 <= b and is_new[j] == is_new[i - 1]:
                j += 1
            out.append(kept(program, i, j, is_new[i - 1]))
            i = j + 1
        return "".join(out)

    out, done = [], 0
    for j, st in enumerate(steps):
        first = line_number(program, st["line"].split("\n")[0], st.get("nth", 1))
        count = len(st["line"].split("\n"))
        assert lines[first - 1:first - 1 + count] == st["line"].split("\n"), tag
        assert first > done, tag + ": the questions are out of order at " + st["line"]
        assert all(is_new[first - 1:first - 1 + count]), tag + ": a question asks for a line already in the file"
        label = "Line %d" % first if count == 1 else "Lines %d to %d" % (first, first + count - 1)
        step = dict(q=st["q"], line=st["line"], label=label, note=st.get("note"))
        check_step(step, program, tag)
        if first > done + 1:
            out.append(between(done + 1, first - 1))
        done = first + count - 1
        pick = dict(blank=st["blank"], right=st["right"], wrong=st["wrong"], why=st["why"])
        out.append(pick_block("%s-l%d" % (tag, j + 1), step, pick, program,
                              label + ". What goes next?"))
    if done < total:
        out.append(between(done + 1, total))
    out.append('<div class="whole">' + toggle(tag + "-whole", "Show the whole program",
               "Hide the whole program", code_block(program)) + '</div>')
    return "".join(out)


def header(eyebrow, title, sub, pills):
    b = ['<header class="top"><div class="wrap">', '<p class="eyebrow">' + eyebrow + '</p>',
         '<h1>' + html.escape(title) + '</h1>', '<p class="sub">' + html.escape(sub) + '</p>',
         '<div class="dates">']
    for name, value in pills:
        b.append('<span class="pill"><b>' + name + '</b> ' + value + '</span>')
    b.append('</div></div></header>')
    return "".join(b)


def pager(course, prev_p, next_p):
    b = ['<nav class="pager">']
    b.append('<a href="' + link(prev_p["slug"]) + '">&larr; ' + html.escape(prev_p["title"]) + '</a>'
             if prev_p else '<span></span>')
    b.append('<a href="' + link(course["hub"]) + '">Course home</a>')
    b.append('<a href="' + link(next_p["slug"]) + '">' + html.escape(next_p["title"]) + ' &rarr;</a>'
             if next_p else '<span></span>')
    b.append('</nav>')
    return "".join(b)


def footer(course):
    return ('<footer><div class="wrap"><p>' + course["name"] + '. A three-hour beginner course in four '
            'parts. Every program on these pages was run with ' + course["version_line"]
            + ' when the pages were built, and each picture is what that run drew.</p></div></footer>')


EXTRA_CSS = """
img.shot{display:block; width:100%; height:auto; border:2px solid var(--rule); border-radius:4px; margin:0 0 16px}
.figure{margin:0 0 16px; max-width:560px}
.figure svg{display:block; width:100%; height:auto}
.idea{border:2px solid var(--rule); border-left:8px solid var(--teal); border-radius:5px;
  padding:14px 16px; margin:0 0 16px; background:#FFFDF7}
.idea p:last-child{margin-bottom:0}
ol.plan li{margin-bottom:10px}
"""


def finish(title, body):
    return page(title, body, head_extra='<style>' + EXTRA_CSS + '</style>\n')


# ------------------------------------------------------------------ a part page
def show_run(tag, got, run, tick):
    """What one real run gave: its pictures, what it printed, or the error it stopped with."""
    after = ""
    for path, frame in zip(got["shots"], run.get("shots", [])):
        cap = run.get("caption", "The window after %d %ss" % (frame, tick))
        if run.get("random"):
            cap += ", on one run"
        after += '<p class="outlabel">' + cap + '</p>' + picture(path, cap, run.get("wide", 640))
    if run.get("probe"):
        text = probe_lines(got["out"])
        assert text.strip(), tag + ": the run printed nothing"
        for want in run.get("expect", []):
            assert want in text.split("\n"), tag + ": the run did not print " + want + "\n" + text
        text = "\n".join(re.sub(r"^frame (\d+) ", tick + r" \1: ", l) for l in text.split("\n"))
        after += out_block(text, run.get("probe_label", "What the run printed"))
    if run.get("error"):
        last = last_error_line(got["out"] + "\n" + got["err"])
        assert run["error"] in last, tag + ": the error was " + last
        after += out_block(last, "The last line of the error")
    return after


def render_part(course, part, prev_p, next_p):
    lib, n, total = course["lib"], part["num"], len(course["parts"])
    tagp = "%s-p%d" % (lib, n)
    b = [header(course["name"] + ' &middot; Beginner &middot; Part %d of %d' % (n, total),
                part["title"], part["subtitle"],
                [("Length", "%d minutes" % part["minutes"]),
                 ("New", "%d items" % len(part["new"])),
                 ("Your file", "<code>" + part["file"] + "</code>")])]
    b.append('<main><div class="wrap">')

    b.append('<section><h2>What is new in this part</h2><p>'
             + ", ".join(part["new"]) + '.</p>')
    if part.get("reuse"):
        b.append('<p><b>Used again from earlier today:</b> ' + part["reuse"] + '.</p>')
    b.append('</section>')

    if part.get("setup"):
        b.append(part["setup"])

    ck = part.get("check")
    if ck:
        b.append('<section class="opener"><p class="chunk-no">Quick check &middot; %d minutes</p>'
                 '<h2>%s</h2><p>%s</p>' % (ck["minutes"], html.escape(ck["title"]), ck["body"]))
        for i, q in enumerate(ck["questions"]):
            b.append(choice("%s-ck%d" % (tagp, i + 1), "Check %d." % (i + 1), q["q"], q))
        b.append('</section>')

    for i, ch in enumerate(part["chunks"]):
        tag = "%s-c%d" % (tagp, i + 1)
        run = ch["run"]
        got = run_program(lib, ch["code"], run, part["file"])
        b.append('<section class="chunk"><p class="chunk-no">Chunk %d of %d</p>' % (i + 1, len(part["chunks"])))
        b.append('<h2>' + html.escape(ch["title"]) + '</h2>')
        b.append(paras(ch["teach"]))
        if ch.get("figure"):
            b.append(ch["figure"])
        if ch.get("teach2"):
            b.append(paras(ch["teach2"]))
        b.append(code_block(ch["code"].rstrip("\n")))
        if ch.get("note"):
            b.append('<p class="note">' + ch["note"] + '</p>')
        after = show_run(tag, got, run, course["tick"])
        for extra in ch.get("extra", []):
            got2 = run_program(lib, extra.get("code", ch["code"]), extra["run"], part["file"])
            after += paras(extra["says"]) + show_run(tag, got2, extra["run"], course["tick"])
        if ch.get("after"):
            after += paras(ch["after"])
        b.append(choice(tag, "Predict.", ch["predict"]["q"], ch["predict"], after=after))
        b.append('</section>')

    hg = part["hinge"]
    b.append('<section class="hinge"><p class="chunk-no">Before you build</p><h2>One question for the room</h2>')
    if hg.get("code"):
        b.append(code_block(hg["code"]))
    b.append(choice(tagp + "-hinge", "Question.", hg["q"], hg))
    b.append('</section>')

    bd = part["build"]
    final = bd["passes"][-1]["program"]
    got = run_program(lib, final, bd["run"], part["file"])
    b.append('<section class="brief"><p class="chunk-no">Build &middot; %d minutes</p><h2>%s</h2>'
             % (bd["minutes"], html.escape(bd["title"])))
    b.append(paras(bd["intro"]).replace("FILE", part["file"]))
    b.append(bd.get("before", ""))
    first = bd["passes"][0]
    if first.get("start"):
        srun = dict(frames=120, shots=[120], random=True)
        got0 = run_program(lib, first["start"], srun, part["file"])
        cap = "The starter file after 120 %ss, before you add anything, on one run" % course["tick"]
        b.append(toggle(tagp + "-b-start", "Show what the starter file draws", "Hide the starter window",
                        '<p class="outlabel">' + cap + '</p>' + picture(got0["shots"][0], cap, bd["run"].get("wide", 640))))
    b.append('<p>' + bd.get("how", HOW).replace("FILE", part["file"]) + '</p>')
    if bd.get("layout"):
        b.append(bd["layout"])
    for k, ps in enumerate(bd["passes"]):
        ptag = "%s-b%d" % (tagp, k + 1)
        if ps.get("name"):
            b.append('<h3>' + html.escape(ps["name"]) + '</h3>' + paras(ps["says"]))
        if ps.get("start"):
            run_program(lib, ps["start"], dict(frames=30), part["file"])
        b.append(build_ladder(ptag, ps["program"], ps["steps"], ps.get("start")))
        if ps is not bd["passes"][-1]:
            prun = dict(bd["run"])
            if "LEFT" not in ps["program"]:
                prun["keys"] = []
            f = prun["shots"][0]
            cap = "After %d %ss%s%s" % (f, course["tick"], " with both arrow keys held" if prun.get("keys") else "",
                                        ", on one run" if prun.get("random") else "")
            got1 = run_program(lib, ps["program"], prun, part["file"])
            b.append(toggle(ptag + "-shot", "Show the window after this step", "Hide the window after this step",
                            "".join('<p class="outlabel">' + cap + '</p>' + picture(p, cap, prun.get("wide", 640))
                                    for p in got1["shots"])))
    b.append('<h3>Check your run</h3><p>Fill in the Got column after you run your file.</p>'
             '<table><tr><th>What to check</th><th>Expected</th><th>Got</th></tr>')
    for what, expected in bd["sheet"]:
        b.append('<tr><td>' + what + '</td><td>' + expected + '</td><td class="fill"></td></tr>')
    b.append('</table>')
    shots = "".join('<p class="outlabel">' + cap + '</p>' + picture(p, cap, bd["run"].get("wide", 640))
                    for p, cap in zip(got["shots"], bd["run"]["captions"]))
    if bd["run"].get("terminal"):
        said = [l for l in got["out"].split("\n") if l.strip() and not l.startswith("frame")]
        assert said, tagp + ": the finished program printed nothing"
        shots += out_block("\n".join(said[:bd["run"]["terminal"]]), "The first lines in the terminal, on the same run")
    b.append(toggle(tagp + "-b-shot", "Show the finished window", "Hide the finished window", shots))
    b.append('</section>')

    ex = part["exits"]
    b.append('<section><h2>Where you can stop</h2>'
             '<p>All three are real places to stop. Nobody is behind for finishing at the floor.</p>'
             '<div class="exits">')
    for kind in ("floor", "middle", "stretch"):
        b.append('<div class="exit %s"><p class="tag">%s</p><p>%s</p></div>' % (kind, kind.capitalize(), ex[kind]))
    b.append('</div></section>')

    b.append('<section><h2>Big ideas in this part</h2>')
    for name, says in part["ideas"]:
        b.append('<div class="idea"><p><b>' + name + '.</b> ' + says + '</p></div>')
    b.append('<p><a class="btn quiet" href="' + link(course["ideas"]) + '">All the big ideas, and what '
             'else you can make with them</a></p></section>')

    t = part["teacher"]
    mins = [m for _, m in t["timing"]]
    assert sum(mins) == part["minutes"], "%s: timing rows sum to %d, not %d" % (tagp, sum(mins), part["minutes"])
    b.append('<details class="teacher"><summary>Teacher panel</summary>')
    b.append('<h3>Timing, %d minutes</h3><ul>' % part["minutes"])
    clock = 0
    for what, m in t["timing"]:
        b.append('<li>%d:%02d %s, %d min</li>' % (clock // 60, clock % 60, html.escape(what), m))
        clock += m
    b.append('</ul><p class="note">Pacing: stopping at an exit is a finish. ' + t["pacing"] + '</p>')
    b.append('<h3>What you will see, and what to do</h3><table><tr><th>In the room</th><th>Redirect</th></tr>')
    for a, c in t["see"]:
        b.append('<tr><td>' + a + '</td><td>' + c + '</td></tr>')
    b.append('</table>')
    b.append('<h3>If time runs out</h3><p>' + t["short"] + '</p>')
    b.append('<h3>Files</h3><p>' + t["files"] + '</p>')
    b.append('</details>')

    b.append('</div></main>')
    b.append(pager(course, prev_p, next_p))
    b.append(footer(course))
    return finish(part["title"] + " | " + course["name"], "".join(b))


HOW = ("Make a new file called <code>FILE</code>. Type the program from the top line to the "
       "last line. Some lines are shown for you to type as they are. Each other line is a "
       "question: the line is shown with a blank, and you pick what goes in the blank before "
       "you type the line.")


# ------------------------------------------------------------------ the hub
def render_hub(course):
    parts = course["parts"]
    b = [header(course["name"] + ' &middot; Beginner', course["hub_title"], course["hub_sub"],
                [("Length", "3 hours, one block"), ("Parts", str(len(parts))),
                 ("Library", course["version_line"])])]
    b.append('<main><div class="wrap">')
    b.append('<section><h2>What you will make</h2>' + paras(course["hub_intro"]) + '</section>')
    b.append('<section><h2>The four parts</h2><ul class="sessionlist">')
    clock = 0
    for i, p in enumerate(parts):
        b.append('<li><span class="n">%d</span><div><a href="%s">%s</a><span class="meta">%d:%02d to %d:%02d '
                 '&middot; %d minutes &middot; %s</span>%s</div></li>'
                 % (p["num"], link(p["slug"]), html.escape(p["title"]), clock // 60, clock % 60,
                    (clock + p["minutes"]) // 60, (clock + p["minutes"]) % 60, p["minutes"],
                    "file <code>" + p["file"] + "</code>", html.escape(p["subtitle"])))
        clock += p["minutes"]
        if i == course["break_after"] - 1:
            b.append('<li class="bonus"><span class="n">&middot;</span><div><b>Break</b><span class="meta">%d:%02d to '
                     '%d:%02d &middot; %d minutes</span></div></li>'
                     % (clock // 60, clock % 60, (clock + BREAK_MINUTES) // 60,
                        (clock + BREAK_MINUTES) % 60, BREAK_MINUTES))
            clock += BREAK_MINUTES
    assert clock == BLOCK_MINUTES, "the parts and the break add up to %d minutes" % clock
    b.append('<li class="bonus"><span class="n">&#9733;</span><div><a href="%s">Big ideas</a><span class="meta">'
             'no set time &middot; read after any part</span>The patterns in today&#39;s programs, where '
             'each one appeared, and what else you can make with it.</div></li>' % link(course["ideas"]))
    b.append('</ul></section>')
    b.append('<section><h2>How each part runs</h2>' + paras(course["how"]) + '</section>')
    b.append('<section><h2>What you need to know already</h2>' + paras(course["prereq"]) + '</section>')
    b.append(course["other"])
    b.append('</div></main>')
    b.append(footer(course))
    return finish(course["hub_title"] + " | " + course["name"], "".join(b))


# ------------------------------------------------------------------ the big ideas page
WORDS = {5: "Five", 6: "Six", 7: "Seven", 8: "Eight"}


def render_ideas(course, ideas):
    lib = course["lib"]
    b = [header(course["name"] + ' &middot; Beginner &middot; Big ideas', "Big ideas",
                WORDS[len(ideas)] + " patterns from today's programs, and what else you can make with each one.",
                [("Patterns", str(len(ideas))), ("Use it", "after any part")])]
    b.append('<main><div class="wrap">')
    b.append('<section><h2>What a pattern is</h2>' + paras(course["ideas_intro"]) + '</section>')
    for i, idea in enumerate(ideas):
        tag = "%s-idea%d" % (lib, i + 1)
        b.append('<section class="chunk"><p class="chunk-no">Big idea %d of %d</p><h2>%s</h2>'
                 % (i + 1, len(ideas), html.escape(idea["title"])))
        b.append(paras(idea["what"]))
        have = {l.strip() for l in idea["source"].split("\n")}
        for ln in idea["code"].split("\n"):
            assert not ln.strip() or ln.strip() in have, tag + ": this line is not in the program: " + ln
        b.append('<p class="outlabel">The pattern</p>' + code_block(idea["code"].rstrip("\n")))
        b.append('<h3>Where it appeared today</h3><ul>'
                 + "".join('<li>' + w + '</li>' for w in idea["where"]) + '</ul>')
        b.append('<h3>Make something of your own</h3>' + paras(idea["remix"]))
        if idea.get("program"):
            got = run_program(lib, idea["program"], idea["run"], "%s_remix.py" % STUDENT)
            shots = "".join('<p class="outlabel">' + cap + '</p>' + picture(p, cap, idea["run"].get("wide", 640))
                            for p, cap in zip(got["shots"], idea["run"]["captions"]))
            if idea["run"].get("terminal"):
                said = [l for l in got["out"].split("\n") if l.strip() and not l.startswith("frame")]
                assert said, tag + ": the example printed nothing"
                shots += out_block("\n".join(said[:idea["run"]["terminal"]]), "The first lines in the terminal, on the same run")
            b.append(toggle(tag + "-ex", "Show one way to do it", "Hide this example",
                            paras(idea["program_says"]) + code_block(idea["program"].rstrip("\n")) + shots))
        b.append('</section>')
    b.append('<section class="brief"><h2>Plan your own program</h2>' + paras(course["ideas_plan"]) + '</section>')
    b.append('</div></main>')
    b.append('<nav class="pager"><span></span><a href="' + link(course["hub"]) + '">Course home</a><span></span></nav>')
    b.append(footer(course))
    return finish("Big ideas | " + course["name"], "".join(b))


# ------------------------------------------------------------------ main
def write(name, text):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(text)
    print("wrote", name, "%.0f kB" % (len(text) / 1024))


def build(course, ideas):
    parts = course["parts"]
    write(course["hub"] + ".html", render_hub(course))
    for i, p in enumerate(parts):
        write(p["slug"] + ".html", render_part(course, p, parts[i - 1] if i else None,
                                               parts[i + 1] if i + 1 < len(parts) else None))
    write(course["ideas"] + ".html", render_ideas(course, ideas))
    for name, code, run in course["files"]:
        if run is not None:
            run_program(course["lib"], code, run, name)
        with open(os.path.join(OUT, name), "w") as f:
            f.write(code)
        print("wrote", name)


def main():
    import arcade_parts
    courses = [(arcade_parts.COURSE, arcade_parts.IDEAS)]
    if os.path.exists(os.path.join(HERE, "pygame_parts.py")):
        import pygame_parts
        courses.append((pygame_parts.COURSE, pygame_parts.IDEAS))
    for course, ideas in courses:
        build(course, ideas)
    print("programs run: %d" % len(VERIFY_LOG))


if __name__ == "__main__":
    main()
