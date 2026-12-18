"""The drawn figures. Every arrow and mark also carries a text label."""

INK = "#17181B"
TEAL = "#0E4D52"
CLAY = "#9C2B22"
FONT = "font-family=\"'JetBrains Mono',monospace\" font-weight=\"700\""


def coords(y_up, width=800, height=600, px=650, py=480, name="the moon"):
    """The window with its four corners labelled and one point marked.

    y_up is True where y is counted from the bottom edge (arcade) and False where it
    is counted from the top edge (pygame).
    """
    s = 0.5
    ox, oy = 90, 50
    w, h = width * s, height * s
    bottom, top = (0, height) if y_up else (height, 0)
    mx = ox + px * s
    my = oy + (height - py) * s if y_up else oy + py * s
    zero_y = oy + h if y_up else oy
    t = ['<div class="figure"><svg viewBox="0 0 600 420" role="img" aria-label="The window with its '
         'corners labelled. The point (0, 0) is the %s left corner.">' % ("bottom" if y_up else "top")]
    t.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#191970" stroke="%s" stroke-width="3"/>'
             % (ox, oy, w, h, INK))
    corners = [(ox, oy, "(0, %d)" % top, "end", -8, -8), (ox + w, oy, "(%d, %d)" % (width, top), "start", 8, -8),
               (ox, oy + h, "(0, %d)" % bottom, "end", -8, 20), (ox + w, oy + h, "(%d, %d)" % (width, bottom), "start", 8, 20)]
    for x, y, label, anchor, dx, dy in corners:
        t.append('<circle cx="%d" cy="%d" r="5" fill="%s"/>' % (x, y, CLAY))
        t.append('<text x="%d" y="%d" text-anchor="%s" font-size="15" fill="%s" %s>%s</text>'
                 % (x + dx, y + dy, anchor, INK, FONT, label))
    # the marked point, with a dashed line for its x and one for its y
    t.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#FFFDF7" stroke-width="2" stroke-dasharray="6 5"/>'
             % (ox, my, mx, my))
    t.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#FFFDF7" stroke-width="2" stroke-dasharray="6 5"/>'
             % (mx, zero_y, mx, my))
    t.append('<circle cx="%d" cy="%d" r="9" fill="#FFFFE0"/>' % (mx, my))
    t.append('<text x="%d" y="%d" text-anchor="middle" font-size="14" fill="#FFFDF7" %s>x = %d</text>'
             % ((ox + mx) / 2, my - 8, FONT, px))
    t.append('<text x="%d" y="%d" text-anchor="end" font-size="14" fill="#FFFDF7" %s>y = %d</text>'
             % (mx - 8, (zero_y + my) / 2 + 5, FONT, py))
    t.append('<text x="%d" y="%d" text-anchor="middle" font-size="14" fill="#FFFDF7" %s>%s (%d, %d)</text>'
             % (mx - 20, my - 30 if y_up else my + 34, FONT, name, px, py))
    t.append('<text x="300" y="400" text-anchor="middle" font-size="15" fill="%s" %s>x is counted from the left '
             'edge. y is counted from the %s edge.</text>' % (TEAL, FONT, "bottom" if y_up else "top"))
    t.append('</svg></div>')
    return "".join(t)


def touching():
    """A ball and a bumper, with the distance between their centres and both radii labelled."""
    t = ['<div class="figure"><svg viewBox="0 0 600 300" role="img" aria-label="A ball and a bumper. '
         'They touch when the distance between their centres is less than the two radii added together.">']
    t.append('<circle cx="190" cy="150" r="90" fill="#FFA500" stroke="%s" stroke-width="3"/>' % INK)
    t.append('<circle cx="400" cy="150" r="30" fill="#C0C0C0" stroke="%s" stroke-width="3"/>' % INK)
    t.append('<line x1="190" y1="150" x2="400" y2="150" stroke="%s" stroke-width="4"/>' % INK)
    t.append('<circle cx="190" cy="150" r="5" fill="%s"/><circle cx="400" cy="150" r="5" fill="%s"/>' % (INK, INK))
    t.append('<text x="295" y="140" text-anchor="middle" font-size="16" fill="%s" %s>gap</text>' % (INK, FONT))
    t.append('<line x1="190" y1="190" x2="280" y2="190" stroke="%s" stroke-width="4"/>' % CLAY)
    t.append('<text x="235" y="212" text-anchor="middle" font-size="14" fill="%s" %s>bumper radius</text>' % (CLAY, FONT))
    t.append('<line x1="370" y1="200" x2="400" y2="200" stroke="%s" stroke-width="4"/>' % TEAL)
    t.append('<text x="420" y="222" text-anchor="middle" font-size="14" fill="%s" %s>BALL_R</text>' % (TEAL, FONT))
    t.append('<text x="300" y="280" text-anchor="middle" font-size="15" fill="%s" %s>Here gap is more than the two '
             'radii added together, so they are not touching.</text>' % (TEAL, FONT))
    t.append('</svg></div>')
    return "".join(t)
