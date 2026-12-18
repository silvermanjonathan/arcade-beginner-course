"""Programs that grow in stages.

A source is one program with a tag on the lines that are not in every stage:
`  #@3` at the end of a line means the line is there from stage 3 on, and `  #@2-4`
means stages 2 to 4 only. A line that is only a tag is a blank line with that range.
stage(src, n) gives the program as it stands at stage n.
"""
import re

_TAG = re.compile(r"\s*#@(\d+)(?:-(\d+))?$")


def stage(src, n):
    out = []
    for ln in src.strip("\n").split("\n"):
        m = _TAG.search(ln)
        if m:
            a = int(m.group(1))
            b = int(m.group(2)) if m.group(2) else 99
            if not a <= n <= b:
                continue
            ln = ln[:m.start()]
        out.append(ln)
    text = "\n".join(out)
    assert "#@" not in text
    assert "\n\n\n\n" not in text, "three blank lines in a row at stage %d" % n
    return text + "\n"
