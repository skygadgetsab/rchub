#!/usr/bin/env python3
"""Draw the connection diagrams of the user manual: media/manual/connect-*.svg.

Usage: python3 tools/connect_diagrams.py
"""
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "media", "manual")

INK, ORANGE, DARK_ORANGE, BLUE, GREY = "#333", "#e87818", "#c4600c", "#3b78d8", "#555"

# Icons, centered on 0,0, about 120 px across.
ICONS = {
    "stick": f'''<g fill="{INK}">
  <rect x="-42" y="28" width="84" height="22" rx="8"/>
  <rect x="-7" y="-20" width="14" height="50" rx="5"/>
  <rect x="-16" y="-50" width="32" height="38" rx="12"/>
  <circle cx="9" cy="-42" r="5" fill="{ORANGE}"/></g>''',
    "rchub": f'''<g>
  <rect x="-38" y="-60" width="76" height="118" rx="8" fill="{ORANGE}"/>
  <g fill="{DARK_ORANGE}"><rect x="-17" y="-53" width="9" height="10" rx="2"/><rect x="-4" y="-53" width="9" height="10" rx="2"/><rect x="9" y="-53" width="9" height="10" rx="2"/></g>
  <rect x="-24" y="-36" width="48" height="44" rx="2" fill="#111"/>
  <g fill="{ORANGE}"><rect x="-20" y="-28" width="20" height="3"/><rect x="-2" y="-22" width="16" height="3"/><rect x="-14" y="-16" width="14" height="3"/><rect x="-2" y="-10" width="10" height="3"/></g>
  <circle cx="0" cy="34" r="7" fill="{INK}"/></g>''',
    "radio": f'''<g fill="{INK}">
  <rect x="-3" y="-66" width="6" height="30" rx="3"/>
  <rect x="-55" y="-40" width="110" height="80" rx="14"/>
  <circle cx="-27" cy="0" r="17" fill="#666"/><circle cx="27" cy="0" r="17" fill="#666"/>
  <circle cx="-27" cy="0" r="5" fill="#ccc"/><circle cx="27" cy="0" r="5" fill="#ccc"/>
  <rect x="-14" y="-32" width="28" height="12" rx="2" fill="#5b8fd6"/></g>''',
    "plane": f'''<g fill="{INK}" transform="scale(-1,1)">
  <path d="M-60,0 C-40,-8 40,-8 60,-3 L60,3 C40,8 -40,8 -60,0 z"/>
  <path d="M-8,-4 L6,-55 L20,-55 L12,-4 z"/><path d="M-8,4 L6,55 L20,55 L12,4 z"/>
  <path d="M44,-2 L54,-24 L62,-24 L58,-2 z"/><path d="M44,2 L54,24 L62,24 L58,2 z"/></g>''',
    "headtracker": f'''<g>
  <path d="M-56,-2 C-70,-2 -70,26 -56,26" fill="none" stroke="{INK}" stroke-width="6"/>
  <path d="M56,-2 C70,-2 70,26 56,26" fill="none" stroke="{INK}" stroke-width="6"/>
  <rect x="-56" y="-14" width="112" height="50" rx="14" fill="{INK}"/>
  <rect x="-44" y="-4" width="36" height="28" rx="8" fill="#666"/><rect x="8" y="-4" width="36" height="28" rx="8" fill="#666"/>
  <rect x="-18" y="-38" width="36" height="24" rx="5" fill="{BLUE}"/>
  <path d="M-4,-33 L6,-26 L-1,-21 L6,-16 L-4,-9 M-4,-33 L-4,-9 M-9,-28 L1,-21 M-9,-14 L1,-21" fill="none" stroke="#fff" stroke-width="2.2" stroke-linejoin="round" transform="translate(1,-2)"/></g>''',
    "wheel": f'''<g>
  <circle cx="0" cy="-6" r="42" fill="none" stroke="{INK}" stroke-width="12"/>
  <circle cx="0" cy="-6" r="12" fill="{INK}"/>
  <rect x="-42" y="-10" width="84" height="9" fill="{INK}"/>
  <rect x="-5" y="-6" width="10" height="42" fill="{INK}"/>
  <rect x="-4" y="-50" width="8" height="10" fill="{ORANGE}"/>
  <rect x="-30" y="42" width="60" height="12" rx="4" fill="{INK}"/></g>''',
    "pedals": f'''<g fill="{INK}">
  <rect x="-58" y="22" width="116" height="16" rx="6"/>
  <g transform="translate(-34,0) rotate(-12)"><rect x="-12" y="-36" width="24" height="56" rx="5"/></g>
  <g transform="translate(0,0) rotate(-12)"><rect x="-12" y="-36" width="24" height="56" rx="5"/></g>
  <g transform="translate(34,0) rotate(-12)"><rect x="-12" y="-36" width="24" height="56" rx="5"/></g></g>''',
    "car": f'''<g>
  <path d="M-62,12 L-62,-6 L-44,-10 L-22,-30 L24,-30 L42,-10 L62,-6 L62,12 z" fill="{INK}"/>
  <path d="M-16,-25 L-2,-25 L-2,-12 L-31,-12 z M4,-25 L20,-25 L33,-12 L4,-12 z" fill="#9ab"/>
  <circle cx="-36" cy="14" r="16" fill="#111"/><circle cx="-36" cy="14" r="6" fill="#aaa"/>
  <circle cx="38" cy="14" r="16" fill="#111"/><circle cx="38" cy="14" r="6" fill="#aaa"/></g>''',
    "excavator": f'''<g>
  <rect x="-64" y="22" width="92" height="22" rx="11" fill="{INK}"/>
  <g fill="#888"><circle cx="-52" cy="33" r="6"/><circle cx="-18" cy="33" r="6"/><circle cx="16" cy="33" r="6"/></g>
  <rect x="-56" y="4" width="76" height="18" rx="3" fill="{ORANGE}"/>
  <path d="M-48,4 L-48,-28 L-22,-28 L-14,4 z" fill="{ORANGE}"/>
  <rect x="-43" y="-22" width="18" height="14" fill="#9ab"/>
  <path d="M8,4 L40,-42 L68,-12" fill="none" stroke="{DARK_ORANGE}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>
  <path d="M60,-14 L76,-2 L70,16 L54,8 z" fill="{INK}"/></g>''',
    "throttle": f'''<g>
  <path d="M-56,14 L-46,-4 L46,-4 L56,14 L56,40 L-56,40 z" fill="{INK}"/>
  <g>
    <rect x="-18" y="-32" width="9" height="34" rx="3" fill="{INK}"/><rect x="9" y="-32" width="9" height="34" rx="3" fill="{INK}"/>
    <rect x="-33" y="-58" width="66" height="30" rx="11" fill="{INK}"/>
    <circle cx="-20" cy="-43" r="5" fill="{ORANGE}"/></g>
  <rect x="-36" y="10" width="72" height="5" rx="2" fill="#666"/></g>''',
    "rudder": f'''<g>
  <rect x="-60" y="26" width="120" height="14" rx="6" fill="{INK}"/>
  <rect x="-6" y="-6" width="12" height="34" fill="#666"/>
  <rect x="-50" y="-10" width="100" height="8" rx="4" fill="#666"/>
  <g transform="translate(-34,0)"><rect x="-18" y="-40" width="36" height="58" rx="8" fill="{INK}"/><rect x="-12" y="-32" width="24" height="5" rx="2" fill="#666"/><rect x="-12" y="-22" width="24" height="5" rx="2" fill="#666"/></g>
  <g transform="translate(34,0)"><rect x="-18" y="-40" width="36" height="58" rx="8" fill="{INK}"/><rect x="-12" y="-32" width="24" height="5" rx="2" fill="#666"/><rect x="-12" y="-22" width="24" height="5" rx="2" fill="#666"/></g></g>''',
    "gamepad": f'''<g>
  <path d="M-36,-30 L36,-30 C56,-30 62,-14 66,8 C70,30 62,44 50,44 C40,44 34,32 26,24 L-26,24 C-34,32 -40,44 -50,44 C-62,44 -70,30 -66,8 C-62,-14 -56,-30 -36,-30 z" fill="{INK}"/>
  <rect x="-48" y="-12" width="22" height="7" rx="2" fill="#888"/><rect x="-40.5" y="-19.5" width="7" height="22" rx="2" fill="#888"/>
  <circle cx="38" cy="-17" r="5" fill="#e8c33a"/><circle cx="38" cy="-1" r="5" fill="#5bb04f"/><circle cx="30" cy="-9" r="5" fill="#3b78d8"/><circle cx="46" cy="-9" r="5" fill="#d9453a"/>
  <circle cx="-16" cy="10" r="10" fill="#666"/><circle cx="16" cy="10" r="10" fill="#666"/>
  <circle cx="-16" cy="10" r="4" fill="#999"/><circle cx="16" cy="10" r="4" fill="#999"/></g>''',
    "boat": f'''<g>
  <path d="M-66,4 L58,4 L70,-8 L66,12 C60,24 50,28 40,28 L-52,28 C-60,28 -64,18 -66,4 z" fill="{INK}"/>
  <path d="M-34,4 L-24,-22 L16,-22 L36,4 z" fill="{INK}"/>
  <path d="M-20,-16 L-14,-2 L8,-2 L-2,-16 z" fill="#9ab"/><path d="M4,-16 L14,-2 L28,-2 L14,-16 z" fill="#9ab"/>
  <rect x="-62" y="10" width="124" height="5" fill="{ORANGE}"/>
  <rect x="-4" y="-40" width="4" height="20" fill="{INK}"/></g>'''
}


def icon(name, x, y, scale=1.0):
    return f'<g transform="translate({x},{y}) scale({scale})">{ICONS[name]}</g>'


def label(x, y, text, sub=None, size=21):
    s = f'<text x="{x}" y="{y}" font-size="{size}" font-weight="700" fill="#222" text-anchor="middle">{text}</text>'
    if sub:
        s += f'<text x="{x}" y="{y + 23}" font-size="17" fill="#666" text-anchor="middle">{sub}</text>'
    return s


def arrow(x1, y1, x2, y2, text=None, side=-1, wavy=False):
    """A cable (straight) or a wireless link (wavy) from x1,y1 to x2,y2, text beside its middle."""
    if wavy:
        dx, dy = x2 - x1, y2 - y1
        n = math.hypot(dx, dy)
        ux, uy, px, py = dx / n, dy / n, -dy / n, dx / n
        waves = max(2, round(n / 22))
        pts = []
        for i in range(waves * 8 + 1):
            t = i / (waves * 8)
            a = 7 * math.sin(t * waves * 2 * math.pi) * min(1, t * 6, (1 - t) * 6)
            pts.append(f"{x1 + dx * t + px * a:.1f},{y1 + dy * t + py * a:.1f}")
        d = "M" + " L".join(pts)
    else:
        d = f"M{x1},{y1} L{x2},{y2}"
    s = f'<path d="{d}" fill="none" stroke="{GREY}" stroke-width="4" stroke-linejoin="round" marker-end="url(#arrow)"/>'
    if text:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        lines = text.split("\n")
        if x1 == x2:  # vertical: text to the side
            anchor, tx = ("end", mx - 14) if side < 0 else ("start", mx + 14)
            ty = my - 8 * (len(lines) - 1) + 5
        else:
            anchor, tx = "middle", mx
            ty = my - 12 - 16 * (len(lines) - 1) if side < 0 else my + 24
        for i, line in enumerate(lines):
            s += f'<text x="{tx:.0f}" y="{ty + 20 * i:.0f}" font-size="17" fill="#444" text-anchor="{anchor}">{line}</text>'
    return s


def signal(x, y, angle, text=None, tx=None, ty=None, anchor="start"):
    """Wireless: a dot and three arcs at x,y fanning out towards angle (degrees, 0 = right, -90 = up)."""
    s = f'<circle cx="{x}" cy="{y}" r="5" fill="{GREY}"/>'
    for r in (14, 25, 36):
        a1, a2 = math.radians(angle - 40), math.radians(angle + 40)
        x1, y1 = x + r * math.cos(a1), y + r * math.sin(a1)
        x2, y2 = x + r * math.cos(a2), y + r * math.sin(a2)
        s += f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 0 1 {x2:.1f},{y2:.1f}" fill="none" stroke="{GREY}" stroke-width="4" stroke-linecap="round"/>'
    if text:
        for i, line in enumerate(text.split("\n")):
            s += f'<text x="{tx}" y="{ty + 20 * i}" font-size="17" fill="#444" text-anchor="{anchor}">{line}</text>'
    return s


def svg(w, h, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="'PT Sans', Helvetica, Arial, sans-serif">
<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="3.6" markerHeight="3.6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{GREY}"/></marker></defs>
<rect width="{w}" height="{h}" fill="#fff"/>
{body}
</svg>
'''


def hub_note(rx, y, what):
    return (f'<text x="{rx}" y="{y}" font-size="17" fill="#666" text-anchor="middle">RCHub Go: connect {what} through a USB hub</text>'
            f'<text x="{rx}" y="{y + 22}" font-size="17" fill="#666" text-anchor="middle">RCHub X: connect directly</text>')


def rchub_at(x, y):
    return f'<rect x="{x - 70}" y="{y - 78}" width="140" height="176" rx="18" fill="#fff3e8" stroke="{ORANGE}" stroke-width="2"/>' + icon("rchub", x, y - 4) + label(x, y + 86, "RCHub")


def plane():
    rx, ry = 330, 330  # RCHub
    return svg(880, 590, "".join([
        icon("plane", 570, 80), label(570, 160, "RC plane"),
        icon("headtracker", rx, 90), label(rx, 158, "Head tracker"),
        icon("stick", 95, 158), label(95, 240, "Flight stick"),
        icon("throttle", 95, 330), label(95, 402, "Throttle quadrant"),
        icon("rudder", 95, 495), label(95, 562, "Rudder pedals"),
        rchub_at(rx, ry),
        icon("radio", 570, ry + 6), label(570, ry + 82, "Radio", "Trainer mode: Master"),
        arrow(160, 160, 252, 284, "USB"),
        arrow(160, ry, 252, ry, "USB"),
        arrow(160, 490, 252, 376, "USB", side=1),
        signal(rx, 186, 90, "Bluetooth", rx + 46, 216),
        arrow(408, ry, 506, ry, "AUX cable\n→ trainer port"),
        signal(570, 268, -90, "2.4 GHz or\n900 MHz link", 614, 236),
        hub_note(450, ry + 160, "all three"),
    ]))


def boat():
    rx, ry = 330, 330
    return svg(880, 590, "".join([
        icon("boat", 570, 96), label(570, 160, "RC boat"),
        icon("gamepad", 95, ry), label(95, ry + 82, "Gamepad"),
        rchub_at(rx, ry),
        icon("radio", 570, ry + 6), label(570, ry + 82, "Radio", "Trainer mode: Master"),
        arrow(170, ry, 252, ry, "USB"),
        arrow(408, ry, 506, ry, "AUX cable\n→ trainer port"),
        signal(570, 268, -90, "2.4 GHz or\n900 MHz link", 614, 236),
    ]))


def car():
    rx, ry = 330, 200
    return svg(880, 410, "".join([
        icon("wheel", 95, 90), label(95, 172, "Steering wheel"),
        icon("pedals", 95, 290), label(95, 352, "Pedals"),
        rchub_at(rx, ry),
        icon("radio", 570, ry + 6), label(570, ry + 82, "Radio", "Trainer mode: Master"),
        icon("car", 770, ry + 4), label(770, ry + 82, "RC car"),
        arrow(150, 105, 252, 170, "USB"),
        arrow(150, 282, 252, 232, "USB", side=1),
        arrow(408, ry, 506, ry, "AUX cable\n→ trainer port"),
        signal(570, ry - 60, -10, "2.4 GHz or\n900 MHz link", 614, ry - 62),
        hub_note(rx, ry + 150, "both"),
    ]))


def excavator():
    rx, ry = 330, 200
    return svg(880, 410, "".join([
        icon("stick", 95, 95), label(95, 172, "Left stick"),
        icon("stick", 95, 285), label(95, 352, "Right stick"),
        rchub_at(rx, ry),
        icon("radio", 570, ry + 6), label(570, ry + 82, "Radio", "Trainer mode: Master"),
        icon("excavator", 770, ry + 4), label(770, ry + 82, "RC excavator"),
        arrow(150, 105, 252, 170, "USB"),
        arrow(150, 282, 252, 232, "USB", side=1),
        arrow(408, ry, 506, ry, "AUX cable\n→ trainer port"),
        signal(570, ry - 60, -10, "2.4 GHz or\n900 MHz link", 614, ry - 62),
        hub_note(rx, ry + 150, "both"),
    ]))


def main():
    for name, f in (("plane", plane), ("boat", boat), ("car", car), ("excavator", excavator)):
        path = os.path.join(OUT, f"connect-{name}.svg")
        open(path, "w", encoding="utf-8").write(f())
        print(path)


if __name__ == "__main__":
    main()
