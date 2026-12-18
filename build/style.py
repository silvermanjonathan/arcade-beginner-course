"""The house look and the page parts: Lecture Light CSS, code colours, indent guides,
reveal buttons, nested hints, and What goes next? questions with three choices.
Taken from the beginner course build so the pages match it."""
import html
import re

from hl import highlight

VERSION = "1"

# ------------------------------------------------------------------ code colors
# The hues VS Code's light theme gives Python tokens, each darkened until it clears
# 7:1 contrast on the white code background (WCAG AAA for body text), so the code
# reads when it is projected in a room with the lights on. The same colors print.
CODE_BG = "#FFFFFF"
CODE_INK = "#1F1F1F"
CODE_COLORS = {
    "hk": "#8A00B0",  # control words: if, for, while, return, import
    "hs": "#0000FF",  # def, True, False, None, and, or, not, in, is, the f of an f-string
    "hf": "#6A4E14",  # functions and methods
    "hc": "#135C70",  # classes, types, modules
    "hv": "#001080",  # variables and parameters
    "hn": "#00579A",  # CAPITAL constants
    "hq": "#A31515",  # strings
    "he": "#B00000",  # escapes inside strings
    "hd": "#035F3E",  # numbers
    "hm": "#006400",  # comments
}


def _luminance(hex_color):
    """Relative luminance of a #RRGGBB color, as WCAG defines it."""
    rgb = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(fg, bg):
    """WCAG contrast ratio between two #RRGGBB colors, from 1 to 21."""
    a, b = _luminance(fg), _luminance(bg)
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


# VS Code draws a thin light-grey line down each step of indentation. On these pages
# the same lines are drawn 6px wide and dark, because a 1px light-grey line vanishes on
# a projector with the lights on. The grey clears 7:1 on white, like the code colors.
GUIDE = "#595959"
GUIDE_WIDTH = "6px"

for _cls, _hex in list(CODE_COLORS.items()) + [("ink", CODE_INK), ("guide", GUIDE)]:
    _ratio = contrast(_hex, CODE_BG)
    assert _ratio >= 7.0, "code color %s %s is only %.2f:1 on %s" % (_cls, _hex, _ratio, CODE_BG)

CSS = """
/* Lecture Light: built for a projector in a room with the lights on.
   Light ground, near-black text, few accents, no hairlines. */
:root{
  --paper:#F4F0E6;
  --card:#FFFDF7;
  --ink:#17181B;
  --ink-soft:#4A4D53;
  --rule:#D3CBB8;
  --teal:#0E4D52;
  --teal-deep:#0A3A3E;
  --clay:#9C2B22;
  --ochre:#8A5A00;
  --ochre-line:#D99B12;
  --ochre-tint:#FBF2DC;
  --green:#1D5B39;
  --green-tint:#E8F1E9;
  --green-ink:#122B1C;
  --code-bg:#EDE7D9;
}
*{box-sizing:border-box}
body{
  margin:0; background:var(--paper); color:var(--ink);
  font-family:'DM Sans',system-ui,sans-serif; font-size:18px; font-weight:500;
  line-height:1.65;
}
header.top{
  background:var(--teal); color:#FFFDF7;
  border-bottom:6px solid var(--ochre-line); padding:30px 22px 26px;
}
.wrap{max-width:1080px; margin:0 auto}
/* prose lines stay at reading length inside the wider column; code gets the width */
p,li{max-width:72ch}
.dates,.sessionlist li,.toolbar,.legend,.exits p,.card p,.stamp,.pill{max-width:none}
.eyebrow{
  font-family:'JetBrains Mono',monospace; font-size:13px; letter-spacing:.14em;
  text-transform:uppercase; color:#F2D89B; margin:0 0 10px; font-weight:700;
}
h1{
  font-family:'Bricolage Grotesque','DM Sans',sans-serif; font-weight:800;
  font-size:clamp(29px,4.8vw,44px); line-height:1.1; margin:0 0 10px;
}
h2{
  font-family:'Bricolage Grotesque','DM Sans',sans-serif; font-weight:700;
  font-size:25px; line-height:1.2; margin:0 0 12px; color:var(--teal-deep);
}
h3{
  font-family:'Bricolage Grotesque','DM Sans',sans-serif; font-weight:700;
  font-size:20px; margin:0 0 8px; color:var(--teal-deep);
}
header.top h1,header.top h2{color:#FFFDF7}
.sub{color:#EAE3D2; margin:0 0 16px; font-size:19px; font-weight:400}
.dates{
  display:flex; flex-wrap:wrap; gap:10px; margin-top:16px;
  font-family:'JetBrains Mono',monospace; font-size:13.5px;
}
.pill{
  border:2px solid rgba(255,253,247,.4); border-radius:999px; padding:5px 13px;
  background:rgba(255,253,247,.08);
}
.pill b{color:#F2D89B; font-weight:700}
main{padding:28px 22px 12px}
section{
  background:var(--card); border:2px solid var(--rule); border-radius:6px;
  padding:22px 24px; margin:0 0 20px;
}
section.opener{border-left:8px solid var(--green)}
.banner{margin:28px 0 18px; padding:22px 26px; border-radius:6px; color:#FFFDF7;
  font-family:'Bricolage Grotesque','DM Sans',sans-serif; font-weight:800;
  font-size:clamp(26px,4.2vw,40px); line-height:1.15; text-align:center}
.banner small{display:block; margin-top:6px; font-family:'DM Sans',sans-serif;
  font-weight:600; font-size:clamp(16px,2.2vw,20px)}
.banner.think{background:var(--teal-deep)}
.banner.type{background:var(--green)}
section.objectives p, section.objectives li{font-size:24px; line-height:1.45}
section.objectives li{margin-bottom:10px}
section.chunk{border-left:8px solid var(--ochre-line)}
section.hinge{border-left:8px solid var(--clay)}
section.brief{border-left:8px solid var(--teal)}
section.extension{border-left:8px solid var(--clay)}
.chunk-no{
  font-family:'JetBrains Mono',monospace; font-size:13px; letter-spacing:.12em;
  text-transform:uppercase; color:var(--ochre); margin:0 0 8px; font-weight:700;
}
/* the label above the first question of each part of a program written line by line */
.chunk-no.part{margin:24px 0 8px}
p{margin:0 0 14px}
ul,ol{margin:0 0 14px; padding-left:24px}
li{margin:0 0 8px}
.sessionlist li{max-width:none}
code,pre{
  /* JetBrains Mono ligatures turn != into a slashed equals and <= into a single
     glyph; students then type a character that does not exist. Keep every
     operator as the keys that produce it. */
  font-variant-ligatures:none; font-feature-settings:"liga" 0,"calt" 0,"dlig" 0;
}
code{
  font-family:'JetBrains Mono',monospace; font-size:.9em; font-weight:700;
  background:var(--code-bg); color:#1E2A2B;
  padding:2px 6px; border-radius:3px;
}
pre{
  /* 19px, a little over the 18px prose, so code reads from the back of the room */
  font-family:'JetBrains Mono',monospace; font-size:19px; line-height:1.6;
  background:var(--code-bg); color:var(--ink); border:2px solid var(--rule);
  border-left:6px solid #B9AF96; border-radius:4px;
  padding:16px 18px; overflow-x:auto; margin:0 0 16px; font-weight:500;
}
pre code{background:none; padding:0; border-radius:0; font-size:inherit; font-weight:inherit; color:inherit}
/* Python code, colored the way VS Code's light theme colors it, on white. Each color
   clears 7:1 on white (render.py checks), and the same colors print. Color only, never
   bold or italic, so every character keeps its width. */
pre.py{background:CODE_BG_HEX; color:CODE_INK_HEX}
CODE_COLOR_RULES
/* Indent guides on every code block, the lines VS Code draws down each step of
   indentation, so even a line shown on its own shows how far in it goes. Each
   four-space step is one box with a thick dark bar down its left edge. The box holds
   the step's four spaces, or on a blank line one space drawn by the CSS and not part
   of the text, so it is exactly as tall as a line wherever it sits and the bars join
   up from line to line. The spaces never wrap, even where the printed worksheets let
   code wrap. A border rather than a shadow, so the bars print. */
pre.py .ig{
  display:inline-block; width:4ch; vertical-align:top; white-space:pre;
  border-left:GUIDE_WIDTH solid GUIDE_HEX;
}
pre.py .ig:empty::before{content:" "}
pre.anatomy{background:#FFFDF7; border-left:6px solid var(--teal)}
pre.anatomy .cond{background:#FBF2DC; border-bottom:3px solid var(--ochre-line); padding:1px 2px}
pre.anatomy .blk{background:#E8F1E9; border-left:3px solid var(--green); padding:1px 2px}
pre.anatomy .nm{background:#E3EDEE; border-bottom:3px solid var(--teal); padding:1px 2px}
pre.anatomy .arg{background:#F7E4E1; border-bottom:3px solid var(--clay); padding:1px 2px}
pre.anatomy .lbl{color:var(--ink-soft); font-weight:700}
pre.anatomy .lbl-n{color:var(--teal)}
pre.anatomy .lbl-a{color:var(--clay)}
.legend i.n{background:#E3EDEE; border-bottom:3px solid var(--teal)}
.legend i.a{background:#F7E4E1; border-bottom:3px solid var(--clay)}
pre.anatomy .lbl-c{color:var(--ochre)}
pre.anatomy .lbl-b{color:var(--green)}
.legend{display:flex; flex-wrap:wrap; gap:10px 22px; font-size:16px; margin:0 0 16px}
.legend span{display:inline-flex; align-items:center; gap:8px; margin-right:18px}
.legend i{display:inline-block; width:22px; height:16px; border-radius:2px; margin-right:8px}
.legend i.c{background:#FBF2DC; border-bottom:3px solid var(--ochre-line)}
.legend i.b{background:#E8F1E9; border-left:3px solid var(--green)}
pre.out{
  background:var(--green-tint); border-color:#A9C6B2;
  border-left:6px solid var(--green); color:var(--green-ink);
}
.outlabel{
  font-family:'JetBrains Mono',monospace; font-size:12.5px; letter-spacing:.1em;
  text-transform:uppercase; color:var(--green); margin:0 0 7px; font-weight:700;
}
.predict{
  border:2px dashed var(--ochre); border-radius:5px;
  padding:16px 18px; margin:0 0 16px; background:var(--ochre-tint);
}
.predict p{margin:0 0 12px}
.predict .q{font-weight:700}
button.rev{
  font-family:'DM Sans',sans-serif; font-size:16px; font-weight:700;
  background:var(--teal); color:#FFFDF7; border:0; border-radius:4px;
  padding:10px 18px; cursor:pointer;
}
button.rev:hover{background:var(--teal-deep)}
button.rev.hint{background:var(--card); color:var(--ochre); border:2px solid var(--ochre-line); margin:0 10px 10px 0}
button.rev.hint:hover{background:var(--ochre-tint)}
.hints .ans{margin:0 0 12px; padding-top:10px; border-top:2px solid var(--ochre-line)}
.ladder .ans{margin:12px 0 0; padding-top:12px; border-top:2px solid var(--ochre-line)}
.ladder .ans p{margin:0 0 12px}
.ladder .ans pre{margin:0 0 12px}
.ladder .q b{color:var(--clay)}
/* a What goes next? question: the line with a blank, then one button for each choice */
.choices button.rev{
  display:block; width:100%; text-align:left; margin:0 0 10px;
  background:var(--card); color:var(--ink); border:2px solid var(--teal);
  font-size:18px; padding:12px 16px; white-space:pre-wrap;
}
.choices.code button.rev{font-family:'JetBrains Mono',monospace; font-variant-ligatures:none}
.choices button.rev:hover{background:var(--ochre-tint)}
.choices button.rev[aria-expanded="true"]{border-width:4px}
.ladder .choices .ans{margin:0 0 14px; padding:10px 0 2px 14px; border-top:0}
.ladder .choices .ans.yes{border-left:8px solid var(--green)}
.ladder .choices .ans.no{border-left:8px solid var(--clay)}
.sofar,.whole{margin:0 0 16px}
.sofar .ans,.whole .ans{margin-top:12px; padding-top:0; border-top:0}
.ans{display:none; margin-top:16px; padding-top:16px; border-top:2px solid var(--rule)}
.ans.open{display:block}
table{border-collapse:collapse; width:100%; margin:0 0 16px; font-size:16.5px}
th,td{border:2px solid var(--rule); padding:9px 11px; text-align:left; vertical-align:top}
th{background:#EFE9DA; font-weight:700; font-size:15px; color:var(--teal-deep)}
td.fill{background:#FBF9F3; min-width:100px}
.exits{display:grid; gap:14px; grid-template-columns:1fr}
@media(min-width:760px){.exits{grid-template-columns:repeat(3,1fr)}}
.exit{border:2px solid var(--rule); border-radius:5px; padding:16px}
.exit .tag{
  font-family:'JetBrains Mono',monospace; font-size:12.5px; letter-spacing:.1em;
  text-transform:uppercase; margin:0 0 8px; font-weight:700;
}
.exit.floor{border-top:6px solid var(--green)}
.exit.floor .tag{color:var(--green)}
.exit.middle{border-top:6px solid var(--ochre-line)}
.exit.middle .tag{color:var(--ochre)}
.exit.stretch{border-top:6px solid var(--clay)}
.exit.stretch .tag{color:var(--clay)}
details.teacher{
  background:var(--card); border:2px solid var(--rule);
  border-left:8px solid var(--clay); border-radius:6px;
  padding:18px 22px; margin:0 0 20px;
}
details.teacher summary{
  cursor:pointer; font-family:'Bricolage Grotesque','DM Sans',sans-serif;
  font-weight:700; font-size:21px; color:var(--clay);
}
details.teacher[open] summary{margin-bottom:14px}
.note{
  font-size:16.5px; color:var(--ink-soft); border-left:4px solid var(--rule);
  padding-left:14px; margin:0 0 14px;
}
.pager{
  max-width:1080px; margin:0 auto; padding:8px 22px 34px;
  display:flex; justify-content:space-between; gap:12px;
  font-family:'JetBrains Mono',monospace; font-size:14px;
}
.pager a{
  color:var(--teal); text-decoration:none; font-weight:700;
  border:2px solid var(--rule); background:var(--card);
  border-radius:4px; padding:10px 14px;
}
.pager a:hover{background:#EFE9DA}
footer{
  background:#EAE4D5; border-top:4px solid var(--teal); padding:22px 22px 36px;
  font-size:15px; color:var(--ink-soft);
}
footer a{color:var(--teal); font-weight:700}
a{color:var(--teal)}
.toolbar{display:flex; gap:12px; flex-wrap:wrap; margin:0 0 20px}
a.btn{
  display:inline-block; font-family:'DM Sans',sans-serif; font-size:17px; font-weight:700;
  background:var(--teal); color:#FFFDF7; text-decoration:none; border-radius:4px;
  padding:12px 20px; border:2px solid var(--teal);
}
a.btn:hover{background:var(--teal-deep)}
a.btn.quiet{background:var(--card); color:var(--teal)}
a.btn.quiet:hover{background:#EFE9DA}
.grid2{display:grid; gap:16px; grid-template-columns:1fr}
@media(min-width:760px){.grid2{grid-template-columns:1fr 1fr}}
.card{border:2px solid var(--rule); border-radius:5px; padding:16px; background:#FFFDF7}
.card h3{margin-bottom:8px}
.sessionlist{list-style:none; padding:0; margin:0}
.sessionlist li{
  border:2px solid var(--rule); border-left:8px solid var(--teal);
  border-radius:5px; margin:0 0 12px; padding:14px 16px;
  display:flex; gap:16px; align-items:flex-start; background:#FFFDF7;
}
.sessionlist .n{
  font-family:'JetBrains Mono',monospace; font-size:24px; font-weight:700;
  color:var(--teal); min-width:38px;
}
.sessionlist a{font-weight:700; text-decoration:none; font-size:19px}
.sessionlist .meta{
  font-family:'JetBrains Mono',monospace; font-size:13px; color:var(--ink-soft);
  display:block; margin-top:4px;
}
.bonus{border-left-color:var(--clay)}
.bonus .n{color:var(--clay)}
.flag{
  background:#F7E4E1; border:2px solid var(--clay); border-left:8px solid var(--clay);
  border-radius:5px; padding:14px 16px; margin:0 0 18px; font-size:16.5px;
  color:#3A1512;
}
.stamp{
  border:3px dashed #BFB49A; border-radius:5px; padding:14px;
  font-size:15px; min-height:100px; background:#FFFDF7;
}
.stampgrid{display:grid; gap:12px; grid-template-columns:1fr 1fr}
@media(min-width:820px){.stampgrid{grid-template-columns:repeat(3,1fr)}}
.stamp .no{
  font-family:'JetBrains Mono',monospace; color:var(--ochre); font-size:12.5px;
  letter-spacing:.1em; text-transform:uppercase; display:block; margin-bottom:6px;
  font-weight:700;
}
@media (max-width:760px){
  pre{font-size:15px}
  /* a wide table scrolls inside itself instead of widening the page */
  table{display:block; overflow-x:auto; max-width:100%}
  table tbody{display:table; width:100%}
}
@media print{
  body{background:#fff; font-size:11pt}
  header.top{background:#fff; color:#111; border-bottom:3px solid #111}
  header.top h1,header.top .sub,header.top .eyebrow,.pill b{color:#111}
  .pill{border-color:#666}
  footer,.pager,details.teacher{background:#fff}
  section,.stamp,.card{background:#fff; break-inside:avoid}
  .noprint,.toolbar{display:none}
  a{color:#111}
  /* printed code keeps its old size, so printed pages and PDFs do not reflow */
  pre{font-size:15.5px}
  pre.py{background:#fff; border:1px solid #999}
}
"""

CSS = (CSS.replace("CODE_BG_HEX", CODE_BG).replace("CODE_INK_HEX", CODE_INK)
       .replace("GUIDE_HEX", GUIDE).replace("GUIDE_WIDTH", GUIDE_WIDTH)
       .replace("CODE_COLOR_RULES", " ".join("pre.py .%s{color:%s}" % kv for kv in CODE_COLORS.items())))

JS = """
document.addEventListener('click', function(e){
  var b = e.target.closest('button.rev');
  if(!b) return;
  var t = document.getElementById(b.getAttribute('data-target'));
  if(!t) return;
  var open = t.classList.toggle('open');
  b.setAttribute('aria-expanded', open ? 'true' : 'false');
  b.textContent = open ? b.getAttribute('data-hide') : b.getAttribute('data-show');
  var group = b.closest('.choices');
  if(!group || !open) return;
  group.querySelectorAll('button.rev').forEach(function(o){
    if(o === b) return;
    var ot = document.getElementById(o.getAttribute('data-target'));
    if(ot){ ot.classList.remove('open'); }
    o.setAttribute('aria-expanded', 'false');
  });
});
"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?'
         'family=Bricolage+Grotesque:opsz,wght@12..96,400..800&'
         'family=DM+Sans:wght@400;500;700&'
         'family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">')


def page(title, body, hub_label="Course home", head_extra=""):
    return (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>' + html.escape(title) + '</title>\n'
        + FONTS + '\n<style>' + CSS + '</style>\n' + head_extra + '</head>\n<body>\n'
        + body +
        '\n<script>' + JS + '</script>\n</body>\n</html>\n'
    )

def link(slug):
    return slug + ".html?v=" + VERSION


def code_block(code, context=None):
    """A block of Python, colored the way VS Code colors it.

    context is the whole program when code is only the part being added, so a name
    is colored by what it is in the whole program. Output boxes (out_block) and the
    expected/got sheets stay plain: they are not code.
    """
    return '<pre class="py"><code>' + indent_guides(highlight(code, context)) + '</code></pre>'


def indent_guides(colored):
    """Put each four-space step of indentation in its own guide span.

    colored is code that hl.py has colored, one line of code per line of text. Each
    step's four spaces go inside <span class="ig">, which the CSS draws as a thick
    bar down its left edge: the indent guides VS Code shows. A blank
    line inside an indented block gets empty guide spans, as many steps as the lines
    above and below it share, so the bars run through it unbroken the way they do in
    VS Code. The spaces stay spaces and nothing is added to the text, so code copied
    from a page pastes with its indentation as it was.
    """
    lines = colored.split("\n")
    steps = [(len(ln) - len(ln.lstrip(" "))) // 4 if ln.strip() else None for ln in lines]
    out = []
    for i, ln in enumerate(lines):
        n = steps[i]
        if n is None:
            above = next((s for s in reversed(steps[:i]) if s is not None), 0)
            below = next((s for s in steps[i + 1:] if s is not None), 0)
            out.append('<span class="ig"></span>' * min(above, below) + ln)
        else:
            out.append('<span class="ig">    </span>' * n + ln[4 * n:])
    return "\n".join(out)


def strip_block(text, width=24):
    """The ledger card's reference strip: code in the left column, a plain gloss in the right.

    Only the code column is colored. The gloss is English, so its words stay in ink
    rather than being read as keywords.
    """
    lines = []
    for ln in text.split("\n"):
        code, gloss = ln[:width], ln[width:]
        lines.append(highlight(code) + html.escape(gloss, quote=False))
    return '<pre class="py"><code>' + "\n".join(lines) + '</code></pre>'


def out_block(text, label="What actually happens"):
    return ('<p class="outlabel">' + label + '</p><pre class="out">'
            + html.escape(text) + '</pre>')


def nest_hints(idx, hints, inner, prefix="-hint", word="Hint"):
    """Wrap inner (a button and its block) in hints that open one inside the next.

    Hint 2's button sits inside hint 1's box, hint 3's inside hint 2's, and inner,
    which is usually the button that shows the answer, sits inside the last hint. So
    the hints come out in order, and the answer cannot be opened before the hints.
    With one hint, its button reads "Show a hint" rather than "Hint 1".
    """
    if not hints:
        return inner
    if isinstance(hints, str):
        hints = [hints]
    for n in range(len(hints), 0, -1):
        hid = idx + prefix + str(n)
        low = word.lower()
        if len(hints) == 1:
            show, hide = "Show a " + low, "Hide the " + low
        else:
            show, hide = word + " " + str(n), "Hide " + low + " " + str(n)
        inner = ('<button class="rev hint" data-target="' + hid + '" aria-controls="' + hid + '" '
                 'aria-expanded="false" data-show="' + show + '" data-hide="' + hide + '">'
                 + show + '</button>'
                 '<div class="ans" id="' + hid + '">' + hint_html(hints[n - 1]) + inner + '</div>')
    return '<div class="hints">' + inner + '</div>'


def hint_html(h):
    """A hint is a string of HTML, or a dict with "text" and/or "code"."""
    if isinstance(h, str):
        return '<p>' + h + '</p>'
    out = ""
    if h.get("text"):
        out += '<p>' + h["text"] + '</p>'
    if h.get("code"):
        out += code_block(h["code"])
    return out


def toggle(idx, show, hide, inner):
    """One button that opens one block."""
    return ('<button class="rev" data-target="' + idx + '" aria-controls="' + idx + '" '
            'aria-expanded="false" data-show="' + show + '" data-hide="' + hide + '">'
            + show + '</button><div class="ans" id="' + idx + '">' + inner + '</div>')


def ladder(idx, question, hints, answer_html, label="What goes next?",
           show="Show the lines", hide="Hide the lines"):
    """A question for the room, with hints that open one inside the next.

    Hint 2's button sits inside hint 1's box, hint 3's inside hint 2's, and the button
    that shows the answer sits inside the last hint, so the hints come out in order and
    nothing below the question is on screen until it is asked for.
    """
    inner = toggle(idx + "-lines", show, hide, answer_html)
    return ('<div class="predict ladder"><p class="q"><b>' + label + '</b> ' + question + '</p>'
            + nest_hints(idx, hints, inner, prefix="-h") + '</div>')


def check_step(step, code, tag):
    """A step's line must be in the chunk's program, at the line number its label names.

    The label is "Line 7", "Lines 18, 21, and 24", or "Lines 9 to 13"; every number in
    it is checked against the program, so a label cannot drift from the code.
    """
    lines = code.split("\n")
    wanted = [ln for ln in step["line"].split("\n") if ln.strip()]
    for ln in wanted:
        assert ln in lines, "%s: step line not in the program: %r" % (tag, ln)
    label = step["label"]
    m = re.fullmatch(r"Lines (\d+) to (\d+)", label)
    if m:
        nums = list(range(int(m.group(1)), int(m.group(2)) + 1))
        assert [lines[n - 1] for n in nums] == wanted, "%s: %s does not match" % (tag, label)
        return
    nums = [int(x) for x in re.findall(r"\d+", label)]
    assert nums, "%s: step label needs a line number: %r" % (tag, label)
    for n in nums:
        assert lines[n - 1] in wanted, "%s: %s names line %d, which is %r" % (tag, label, n, lines[n - 1])


ORDINALS = ["first", "second", "third"]


def fill_blanks(blank, fills):
    """Put one fill in each ____ of a blanked line, in order."""
    parts = blank.split("____")
    assert len(parts) - 1 == len(fills), "%r has %d blanks, not %d" % (blank, len(parts) - 1, len(fills))
    out = parts[0]
    for fill, rest in zip(fills, parts[1:]):
        out += fill + rest
    return out


def pick_block(sid, step, pick, program, label, after=""):
    """A What goes next? question as a line with blanks and three choices.

    A wrong choice opens one sentence that says why it does not fit. The right choice
    opens the finished line, why it is right for this program, and the step's note.
    The build stops unless the right choice gives exactly the step's line and every
    wrong choice gives something else. The choices are put in an order worked out
    from the question's id, so the right one is not always in the same place.
    """
    tuples = lambda f: f if isinstance(f, tuple) else (f,)
    right = tuples(pick["right"])
    wrong = [(tuples(f), why) for f, why in pick["wrong"]]
    assert len(wrong) == 2 and len({right} | {f for f, _ in wrong}) == 3, sid + ": choices repeat"
    for text in [pick["why"]] + [why for _, why in wrong]:
        assert text.strip().endswith((".", "!", "?")), sid + ": " + text
    head = ""
    if pick.get("text"):
        how = "Pick one answer."
    else:
        blank = pick.get("blank")
        if blank is None:
            last = step["hints"][-1]
            blank = last.get("code") if isinstance(last, dict) else None
        if callable(blank):
            blank = blank(step["line"])
        assert blank and "____" in blank, sid + ": no line with a blank"
        assert fill_blanks(blank, right) == step["line"], sid + ": the right choice does not give the line"
        for fills, _ in wrong:
            assert fill_blanks(blank, fills) != step["line"], sid + ": a wrong choice gives the line"
        n = blank.count("____")
        assert n == len(right) and n <= 2, sid + ": at most two blanks"
        head = code_block(blank, context=program)
        how = ("Pick what goes in the blank." if n == 1
               else "Pick what goes in the two blanks.")
    yes = '<p><b>Yes.</b></p>'
    if step.get("line"):
        yes += code_block(step["line"], context=program)
    yes += '<p>' + pick["why"] + '</p>'
    if pick.get("figure"):
        yes += pick["figure"]
    if step.get("note"):
        yes += '<p>' + step["note"] + '</p>'
    yes += after
    options = [(right, "yes", yes)] + [(f, "no", '<p><b>Not this one.</b> ' + why + '</p>') for f, why in wrong]
    shift = sum(ord(c) for c in sid) % 3
    options = options[shift:] + options[:shift]
    buttons = []
    for letter, (fills, kind, body) in zip("ABC", options):
        if len(fills) == 1:
            text = letter + ".  " + fills[0]
        else:
            text = letter + ".  " + "    ".join(ORDINALS[k] + " blank: " + f for k, f in enumerate(fills))
        cid = sid + "-" + letter.lower()
        shown = html.escape(text, quote=True)
        buttons.append('<button class="rev" data-target="' + cid + '" aria-controls="' + cid + '" '
                       'aria-expanded="false" data-show="' + shown + '" data-hide="' + shown + '">'
                       + shown + '</button><div class="ans ' + kind + '" id="' + cid + '">' + body + '</div>')
    return ('<div class="predict ladder"><p class="q"><b>' + label + '</b> ' + step["q"] + '</p>'
            + head + '<p>' + how + '</p><div class="choices' + ("" if pick.get("text") else " code") + '">'
            + "".join(buttons) + '</div></div>')


def kept_lines(program, a, b, typed=False):
    """Lines a to b of the program (counted from 1), already in the file, as a code block."""
    lines = program.split("\n")[a - 1:b]
    while lines and not lines[0].strip():
        lines, a = lines[1:], a + 1
    while lines and not lines[-1].strip():
        lines, b = lines[:-1], b - 1
    if not lines:
        return ""
    where = "Line %d" % a if a == b else "Lines %d to %d" % (a, b)
    says = (', type these lines as they are.' if typed
            else ', already in your file. Nothing to type here.')
    return ('<p class="note">' + where + says + '</p>'
            + code_block("\n".join(lines), context=program))

def reveal(idx, question, answer, qlabel="Predict", extra="",
           show="Show the answer", hide="Hide the answer", hints=None, pick=None):
    if pick:
        # a predict or hinge question with three choices: the right one opens the
        # explanation and then the real output
        return pick_block(idx, {"q": question}, dict(pick, text=True, why=answer), None,
                          qlabel + ".", after=extra)
    inner = toggle(idx, show, hide, extra + '<p>' + answer + '</p>')
    return ('<div class="predict"><p class="q">' + qlabel + ': ' + question + '</p>'
            + nest_hints(idx, hints, inner) + '</div>')
