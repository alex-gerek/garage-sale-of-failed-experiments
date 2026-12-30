"""Draws the comic strips as SVG. Own drawing code, no outside software.

  python tools/comic_art.py        writes comic/stories/*.svg
"""
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INK, PAPER, WHITE, RED, TEAL, GOLD, BLUE, GREY = "#2f2926", "#f6eedd", "#fffdf7", "#b23f30", "#2f5a60", "#dc9a3e", "#6f9fb5", "#b8ad99"


def text(x, y, s, size=17, anchor="middle", color=INK, bold=False):
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}"'
            + (' font-weight="700"' if bold else "") + f">{s}</text>")


def lines(x, y, rows, size=17, step=None, **kw):
    return "".join(text(x, y + i * (step or size * 1.32), r, size, **kw) for i, r in enumerate(rows))


def shape(d, fill="none", w=3, color=INK):
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def box(x, y, w, h, fill=WHITE, r=8, sw=3):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'


def dot(x, y, r, fill=INK, sw=0):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'


def panel(x, y, w, h, n, caption, fill=PAPER):
    """Frame, floor and the caption on top. Captions are one or two short lines."""
    ch = 22 + 23 * len(caption)
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="4"/>'
            + f'<rect x="{x}" y="{y}" width="{w}" height="{ch}" fill="{WHITE}" stroke="{INK}" stroke-width="4"/>'
            + dot(x + 26, y + ch / 2, 15, TEAL) + text(x + 26, y + ch / 2 + 6, str(n), 17, color=WHITE, bold=True)
            + lines(x + 54, y + 29, caption, 18, 23, anchor="start"))


def wave(x, y, w, amp, color, seed=0, n=26):
    out = []
    for i in range(n):
        a = amp * (0.25 + 0.75 * abs(math.sin(i * 0.71 + seed) * math.cos(i * 0.29 + seed * 2)))
        px = x + i * w / n
        out.append(f"M{px:.1f} {y - a:.1f}V{y + a:.1f}")
    return shape("".join(out), w=4.5, color=color)


def face(x, y, mood="ok", gap=13):
    mouth = {"ok": f"M{x - 9} {y + 12}Q{x} {y + 20} {x + 9} {y + 12}", "sad": f"M{x - 9} {y + 18}Q{x} {y + 9} {x + 9} {y + 18}",
             "oh": f"M{x - 4} {y + 14}a4 5 0 1 0 8 0a4 5 0 1 0 -8 0"}[mood]
    return dot(x - gap, y, 4) + dot(x + gap, y, 4) + shape(mouth, w=3)


def clue(x, y, kind, mood="ok"):
    """A small creature that stands for one clue. (x, y) is the point between its feet."""
    body = {"stereo": BLUE, "attack": GOLD, "slow": "#9cb27f"}[kind]
    out = shape(f"M{x - 14} {y - 22}V{y}h-8M{x + 14} {y - 22}V{y}h8")
    out += shape(f"M{x - 38} {y - 22}V{y - 74}Q{x - 38} {y - 104} {x} {y - 104}Q{x + 38} {y - 104} {x + 38} {y - 74}V{y - 22}Z", body)
    out += face(x, y - 78, mood)
    if kind == "stereo":  # headphones
        out += shape(f"M{x - 41} {y - 76}Q{x - 41} {y - 116} {x} {y - 116}Q{x + 41} {y - 116} {x + 41} {y - 76}", w=5)
        out += box(x - 50, y - 86, 14, 26, RED, 5) + box(x + 36, y - 86, 14, 26, RED, 5)
        out += text(x, y - 32, "L  R", 17, bold=True)
    elif kind == "attack":  # a sharp hit that fades
        out += shape(f"M{x - 25} {y - 32}h9L{x - 9} {y - 52}Q{x - 2} {y - 34} {x + 25} {y - 32}", w=3.5)
    else:  # a slow swell
        out += shape(f"M{x - 26} {y - 38}q13 -16 26 0t26 0", w=3.5)
    return out


def sheet(x, y, mood="ok", w=78, h=112):
    """The clue made from the true error."""
    l, t = x - w / 2, y - 22 - h
    out = shape(f"M{x - 16} {y - 22}V{y}h-8M{x + 16} {y - 22}V{y}h8")
    out += shape(f"M{l} {t}h{w - 20}l20 20v{h - 20}h{-w}Z", WHITE) + shape(f"M{l + w - 20} {t}v20h20", "#e8dfcb")
    return out + face(x, t + 42, mood) + text(x, t + 82, "TRUE", 14, color=RED, bold=True) + text(x, t + 98, "ERROR", 14, color=RED, bold=True)


def gate(x, y, sign, h=190, w=120, is_open=False):
    """A striped gate. (x, y) is the middle of its foot."""
    out = ""
    for s in (-1, 1):
        px = x + s * w / 2 - 10
        out += box(px, y - h, 20, h, RED, 0)
        out += "".join(f'<rect x="{px + 1.5}" y="{y - h + 22 + k * 44}" width="17" height="22" fill="{PAPER}"/>' for k in range(int(h / 44)))
        out += f'<rect x="{px}" y="{y - h}" width="20" height="{h}" fill="none" stroke="{INK}" stroke-width="3"/>'
    if is_open:
        out += shape(f"M{x - w / 2 + 10} {y - 66}L{x - w / 2 + 70} {y - 134}", w=14) + shape(f"M{x - w / 2 + 10} {y - 66}L{x - w / 2 + 70} {y - 134}", w=8, color=GOLD)
    else:
        out += box(x - w / 2 + 10, y - 78, w - 20, 18, GOLD, 0)
    sw = max(w + 56, max(len(s) for s in sign) * 11.5 + 26)
    sh = 18 + 24 * len(sign)
    return out + box(x - sw / 2, y - h - sh + 8, sw, sh, TEAL, 8) + lines(x, y - h - sh + 33, sign, 18, 24, color=WHITE, bold=True)


def bubble(x, y, rows, tip, size=16):
    w, h = max(len(r) for r in rows) * size * 0.61 + 28, 18 + 21 * len(rows)
    l, t = x - w / 2, y - h / 2
    b = min(max(tip[0], l + 30), l + w - 30)  # the tail starts above its tip
    return (box(l, t, w, h, WHITE, 12) + shape(f"M{b - 9} {t + h}L{tip[0]} {tip[1]}L{b + 11} {t + h}", WHITE)
            + f'<path d="M{b - 7} {t + h}H{b + 9}" stroke="{WHITE}" stroke-width="5"/>' + lines(x, t + 25, rows, size, 21))


def stamp(x, y, s="NO", color=RED, angle=-10, size=27):
    w = len(s) * size * 0.78 + 20
    return (f'<g transform="rotate({angle} {x} {y})"><rect x="{x - w / 2}" y="{y - size * .78}" width="{w}" height="{size * 1.5}" rx="5" '
            f'fill="{WHITE}" stroke="{color}" stroke-width="4"/>' + text(x, y + size * .38, s, size, color=color, bold=True) + "</g>")


def robot(x, y, mood="ok"):
    return (box(x - 46, y - 104, 92, 88, "#d8d2c4", 12) + shape(f"M{x - 22} {y - 16}V{y}M{x + 22} {y - 16}V{y}M{x} {y - 104}V{y - 122}")
            + dot(x, y - 126, 6, RED, 3) + box(x - 33, y - 90, 66, 44, WHITE, 8) + face(x, y - 74, mood) + dot(x - 16, y - 32, 5, GOLD, 2) + dot(x + 2, y - 32, 5, BLUE, 2) + dot(x + 20, y - 32, 5, RED, 2))


def wool(cx, cy, rx, ry, n=11):
    """A cloud with n bumps."""
    pts = [(cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n)]
    r = math.dist(pts[0], pts[1]) * 0.56
    return shape(f"M{pts[0][0]:.1f} {pts[0][1]:.1f}" + "".join(f"A{r:.1f} {r:.1f} 0 0 1 {x:.1f} {y:.1f}" for x, y in pts[1:] + pts[:1]) + "Z", WHITE)


def scissors(x, y, angle=0):
    """Open scissors. (x, y) is the screw; they point up."""
    return (f'<g transform="translate({x} {y}) rotate({angle})">' + shape("M-3 10L10 -40L3 6ZM3 10L-10 -40L-3 6Z", "#cfd6d8", 2.5)
            + f'<circle cx="-10" cy="19" r="9" fill="none" stroke="{RED}" stroke-width="5"/><circle cx="10" cy="19" r="9" fill="none" stroke="{RED}" stroke-width="5"/>'
            + dot(0, 2, 2.5) + "</g>")


def sheep_head(x, y):
    """(x, y) is the middle of the face."""
    skin = "#4a423d"
    out = "".join(shape(f"M{x + s * 20} {y - 8}q{s * 26} -8 {s * 30} 8q{s * -14} 12 {s * -30} 4Z", skin) for s in (-1, 1))
    out += shape(f"M{x - 23} {y - 12}Q{x - 21} {y + 32} {x} {y + 34}Q{x + 21} {y + 32} {x + 23} {y - 12}Z", skin) + wool(x, y - 18, 21, 11, 8)
    out += "".join(dot(x + s * 9, y + 2, 6, WHITE) + dot(x + s * 9 + 2, y + 3, 2.8) for s in (-1, 1))
    return out + shape(f"M{x - 6} {y + 21}Q{x} {y + 26} {x + 6} {y + 21}", w=2.5, color=WHITE)


def sheep_in_box(x, y):
    """The box that is not for sale. (x, y) is the middle of its foot."""
    out = shape(f"M{x - 62} {y - 80}L{x - 88} {y - 104}M{x + 62} {y - 80}L{x + 88} {y - 104}", w=9) + shape(f"M{x - 62} {y - 80}L{x - 86} {y - 102}M{x + 62} {y - 80}L{x + 86} {y - 102}", w=4, color="#c99f6a")
    out += scissors(x + 42, y - 104, 14) + sheep_head(x - 10, y - 116)
    return out + box(x - 66, y - 82, 132, 82, "#c99f6a", 3) + stamp(x, y - 40, "NOT FOR SALE", angle=-4, size=13)


def closing(y, n, h=292, is_open=False):
    """The last panel of every story: where the failures come from. is_open: the project is open, so is the door."""
    f = y + h - 26
    out = panel(4, y, 952, h, n, ["This one comes from an open workshop. Go in and look, the sheep will not mind." if is_open else "Where do all these things come from? Do not ask the sheep."])
    # the laboratory
    out += box(70, f - 190, 130, 190, "#7d8f93", 0) + box(82, f - 178, 106, 178, "#93a5a8", 0, 2) + dot(174, f - 84, 6, GOLD, 2.5)
    out += box(90, f - 166, 90, 72, GOLD, 4) + lines(135, f - 145, ["OPEN", "PLEASE", "COME IN"] if is_open else ["LAB", "DO NOT", "ENTER"], 15, 20, bold=True)
    out += shape(f"M206 {f}V{f - 186}", w=5, color=GOLD) + shape(f"M30 {f}H930", w=3)
    # the sheep with the rubbish
    x = 420
    out += shape(f"M{x - 92} {f - 32}L{x - 98} {f}M{x - 62} {f - 28}L{x - 56} {f}M{x + 4} {f - 28}L{x - 4} {f}M{x + 32} {f - 32}L{x + 40} {f}", w=7)
    out += wool(x - 30, f - 66, 66, 36, 13) + sheep_head(x + 58, f - 92) + scissors(x - 24, f - 72, 62)
    out += shape(f"M{x + 60} {f - 68}Q{x + 96} {f - 66} {x + 126} {f - 82}", w=5)
    out += shape(f"M{x + 124} {f - 74}q-10 -12 -4 -16h22q6 4 -4 16q48 14 38 60q-4 14 -46 14q-44 0 -48 -14q-8 -46 42 -60Z", "#5b6168")
    out += text(x + 131, f - 28, "FAILED", 14, color=WHITE, bold=True)
    # the sale
    out += box(700, f - 84, 214, 12, "#c99f6a", 0) + shape(f"M716 {f - 72}V{f}M898 {f - 72}V{f}", w=6)
    out += box(690, f - 190, 234, 38, TEAL, 6) + text(807, f - 165, "GARAGE SALE", 20, color=WHITE, bold=True) + shape(f"M716 {f - 152}V{f - 84}M898 {f - 152}V{f - 84}", w=4)
    return out + box(732, f - 118, 34, 34, RED, 3) + dot(806, f - 104, 19, BLUE, 3) + shape(f"M846 {f - 85}l20 -40l20 40Z", GOLD)


def story_01():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["This program takes the voice out of a song.", "It still makes mistakes."]))
    a(wave(24, 200, 112, 36, BLUE, 1) + wave(27, 200, 112, 24, RED, 4) + text(80, 266, "the song"))
    a(shape("M146 200h26m-9 -8l9 8l-9 8") + robot(232, 256) + shape("M292 186l24 -28m-11 3l11 -3l-2 12M292 210l24 28m-2 -12l2 12l-11 -3"))
    a(wave(330, 140, 124, 28, BLUE, 1) + shape("M368 131v18M373 126v26M421 130v20", w=4.5, color=RED) + text(392, 190, "music + bits of voice", 13))
    a(wave(330, 244, 124, 24, RED, 4) + text(392, 292, "voice", 14))
    # 2
    a(panel(486, 4, 470, 316, 2, ["Three new clues might help it.", "A full test of one takes 6 to 8 hours."]))
    for x, k, t in ((566, "stereo", ["left or right?"]), (721, "attack", ["how sharp?"]), (876, "slow", ["how does the", "loudness sway?"])):
        a(clue(x, 246, k) + lines(x, 276, t, 15, 19))
    # 3
    a(panel(4, 332, 470, 336, 3, ["So we build a quick gate. A clue gets in", "if it can fix enough of the mistakes."]))
    a(gate(378, 650, ["QUICK TEST"], 168, 104))
    for x, k in ((58, "slow"), (152, "attack"), (246, "stereo")):
        a(clue(x, 644, k, "sad") + stamp(x, 498))
    # 4
    a(panel(486, 332, 470, 336, 4, ["Is the gate all right? We send in a clue", "made of the true mistakes. This must pass."]))
    a(gate(862, 650, ["QUICK TEST"], 168, 104) + sheet(640, 644, "oh") + bubble(636, 436, ["But I know", "the answers!"], (640, 500)) + stamp(764, 560, "NO", size=34))
    # 5
    a(panel(4, 680, 952, 352, 5, ["Why nobody could pass: the gate asked for more than there was."]))
    for i in range(100):
        r, c = divmod(i, 10)
        x, y = 62 + c * 25, 764 + r * 25
        a(dot(x, y, 9, RED, 2.5) if i >= 94 else f'<circle cx="{x}" cy="{y}" r="8" fill="none" stroke="{GREY}" stroke-width="2"/>')
    a(lines(342, 790, ["Start: 100 points of error."], 20, anchor="start", bold=True))
    a(lines(342, 826, ["The program had already removed 94."], 20, anchor="start", color="#756b5b"))
    a(lines(342, 862, ["Only 6 were left."], 20, anchor="start", color=RED, bold=True))
    a(lines(342, 912, ["Our test clue removed 2 of them.", "The gate asked every clue for 9."], 20, 36, anchor="start"))
    a(gate(850, 1014, ["REMOVE 9", "OF THE LAST 6"], 170, 104))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["The mistake: we set the bar by what was already fixed, not by what was left.", "With a new bar, chosen after this test, the test clue gets in. The others do not."]))
    a(gate(490, 1380, ["REMOVE 5 %", "OF WHAT IS LEFT"], 170, 116, True))
    a(sheet(652, 1374) + bubble(712, 1176, ["I removed a third", "of it. Hello!"], (676, 1236)))
    for x, k in ((70, "slow"), (170, "attack"), (270, "stereo")):
        a(clue(x, 1374, k, "sad"))
    a(bubble(170, 1196, ["We did not help.", "Nobody knows why yet."], (170, 1258)))
    a(sheep_in_box(836, 1376))
    a(closing(1412, 7))
    return W, 1708, "The Gate Nobody Could Pass", (
        "Seven panels. 1: a program takes the voice out of a song and still makes mistakes. 2: three new clues might help; a full test of one takes 6 to 8 hours. "
        "3: a quick test rejects all three. 4: it also rejects a clue made from the true mistakes. 5: of 100 points of error the program had removed 94 and 6 were left, "
        "but the test asked every clue to remove 9. 6: with a new bar, chosen after this test, the test clue passes and the three others still fail; why is not known. In the corner a sheep with scissors looks out of a box marked not for sale. "
        "7: the sheep carries a bag marked failed out of a laboratory nobody may enter, towards a garage sale."), o


def compass(x, y, angle, mood="ok"):
    """A compass with a face. (x, y) is the point between its feet; the needle turns by angle."""
    out = shape(f"M{x - 16} {y - 20}V{y}h-8M{x + 16} {y - 20}V{y}h8") + box(x - 9, y - 134, 18, 18, GOLD, 4)
    out += dot(x, y - 68, 52, GOLD, 3) + dot(x, y - 68, 41, WHITE, 3)
    out += (f'<g transform="translate({x} {y - 84}) rotate({angle})">' + shape("M-9 0L0 -33L9 0Z", RED, 2.5) + shape("M-9 0L0 26L9 0Z", "#cfd6d8", 2.5) + "</g>")
    return out + face(x, y - 58, mood, 17)


def signpost(x, y, top, bottom):
    """Two arrows on a pole: the upper one points left, the lower one right."""
    out = box(x - 6, y - 196, 12, 196, "#c99f6a", 0)
    out += shape(f"M{x + 78} {y - 186}H{x - 78}l-22 19l22 19H{x + 78}Z", RED) + text(x - 6, y - 161, top, 15, color=WHITE, bold=True)
    return out + shape(f"M{x - 78} {y - 136}H{x + 78}l22 19l-22 19H{x - 78}Z", TEAL) + text(x + 6, y - 111, bottom, 15, color=WHITE, bold=True)


def story_02():
    W, o = 960, []
    a = o.append
    early = lambda x, y, m="ok": robot(x, y, m) + text(x, y + 24, "COPY 5", 15, bold=True)
    late = lambda x, y, m="ok": robot(x, y, m) + text(x, y + 24, "COPY 40", 15, bold=True)
    # 1
    a(panel(4, 4, 470, 316, 1, ["This program learns to take the voice out", "of songs. It saves 40 copies on the way."]))
    a(robot(92, 236) + shape("M150 180h22m-9 -8l9 8l-9 8"))
    for i in range(40):
        r, c = divmod(i, 8)
        x, y = 204 + c * 33, 112 + r * 34
        hot = i in (4, 39)
        a(box(x - 13, y - 13, 26, 26, GOLD if hot else WHITE, 5, 2.5) + text(x, y + 5, str(i + 1), 12, bold=hot))
    a(text(320, 298, "first copy to last copy", 15))
    # 2
    a(panel(486, 4, 470, 316, 2, ["Which copy is the best? We test them on", "other songs. Copy 5 makes the least error."]))
    a(early(560, 262) + compass(721, 272, -90) + late(882, 262))
    a(box(512, 88, 96, 38, WHITE, 6) + text(560, 113, "error 93", 16, color=TEAL, bold=True))
    a(box(832, 88, 100, 38, WHITE, 6) + text(882, 113, "error 100", 16, bold=True))
    a(bubble(721, 106, ["That way!"], (721, 136)))
    # 3
    a(panel(4, 332, 470, 336, 3, ["Then the real exam: other songs. Now we", "measure the sound, not the error."]))
    for y, r, bits in ((520, early, (3, 6, 8, 11, 14, 17, 20)), (640, late, (6, 15))):
        a(f'<g transform="translate(78 {y - 6}) scale(.68)">' + (robot(0, 0)) + "</g>" + text(78, y + 14, "COPY 5" if r is early else "COPY 40", 13, bold=True))
        a(shape(f"M132 {y - 52}h22m-9 -8l9 8l-9 8") + wave(172, y - 52, 180, 30, BLUE, 1, 24))
        a(shape("".join(f"M{172 + b * 7.5:.1f} {y - 66}v28" for b in bits), w=4.5, color=RED))
        a(lines(410, y - 56, ["more voice", "left"] if r is early else ["less voice", "left"], 14, 18, color=RED if r is early else TEAL, bold=True))
    # 4
    a(panel(486, 332, 470, 336, 4, ["Copy 5 left too much voice in the music", "in 5 of 8 groups of songs. It is out."]))
    a(early(580, 620, "sad") + stamp(580, 478, "OUT", size=30))
    for i in range(8):
        r, c = divmod(i, 4)
        x, y = 704 + c * 62, 478 + r * 70
        bad = i < 5
        a(box(x - 24, y - 24, 48, 48, RED if bad else WHITE, 6) + shape(f"M{x - 6} {y + 9}V{y - 11}l15 -4V{y + 5}", w=3, color=WHITE if bad else INK) + dot(x - 10, y + 9, 5, WHITE if bad else INK) + dot(x + 5, y + 5, 5, WHITE if bad else INK))
    a(text(797, 610, "dark: too much voice left", 15))
    # 5
    a(panel(4, 680, 952, 352, 5, ["How can that happen? The error adds up all mistakes. It does not say which kind."]))
    a(text(480, 762, "Invented, with mistakes of equal size. What happened in our own copies we did not find out.", 16, color="#756b5b"))
    for y, name, red, blue, verdict, good in ((834, "COPY 5", 4, 4, ["8 mistakes: the error likes it.", "But 4 are voice in the music."], False),
                                              (924, "COPY 40", 1, 8, ["9 mistakes: the error frowns.", "But only 1 is voice in the music."], True)):
        a(box(30, y - 40, 900, 78, WHITE, 8) + text(92, y + 6, name, 19, bold=True))
        for i in range(red + blue):
            a(dot(176 + i * 42, y, 15, RED if i < red else BLUE, 3))
        a(lines(570, y - 6, verdict, 18, 26, anchor="start", color=INK))
    a(dot(190, 996, 10, RED, 2.5) + text(208, 1002, "voice left in the music", 16, anchor="start") + dot(520, 996, 10, BLUE, 2.5) + text(538, 1002, "music taken away with the voice", 16, anchor="start"))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["Our mistake: we let the error choose. It was a hint, not the goal.", "Now the sound has the last word. Copy 40 stays."]))
    a(compass(120, 1374, -90, "oh") + bubble(168, 1172, ["You asked for the least", "error. Nobody said \"sound\"."], (124, 1232)))
    a(signpost(430, 1376, "LEAST ERROR", "CLEAN SOUND") + late(622, 1350))
    a(sheep_in_box(836, 1376) + closing(1412, 7))
    return W, 1708, "The Compass That Points at Itself", (
        "Seven panels. 1: a program learns to take the voice out of songs and saves 40 copies on the way. 2: on other songs copy 5 makes the least error, 93 against 100 for the last copy; a compass points to it. "
        "3: on other songs the sound is measured, and copy 5 leaves more voice in the music. 4: it leaves too much in 5 of 8 groups of songs and is out. "
        "5: an invented example with mistakes of equal size: 8 mistakes, 4 of them voice in the music, against 9 mistakes, only 1 of them voice in the music. The error adds up mistakes and not their kind. "
        "6: the compass says it was asked for the least error, not for sound; now the sound decides, and copy 40 stays. 7: the sheep carries a bag marked failed out of the closed laboratory."), o


def hint(x, y, r, fill, mood="ok"):
    """A small hint in the sound: a round creature. (x, y) is the point between its feet."""
    out = shape(f"M{x - r * .4:.1f} {y - r * .3:.1f}V{y}M{x + r * .4:.1f} {y - r * .3:.1f}V{y}", w=max(2, r * .11)) + dot(x, y - r * 1.2, r, fill, max(2, r * .09))
    if r < 12:
        return out + dot(x - r * .35, y - r * 1.3, 1.6) + dot(x + r * .35, y - r * 1.3, 1.6)
    if mood == "shout":
        return out + dot(x - r * .4, y - r * 1.5, r * .11) + dot(x + r * .4, y - r * 1.5, r * .11) + f'<ellipse cx="{x}" cy="{y - r * .85:.1f}" rx="{r * .34:.1f}" ry="{r * .38:.1f}" fill="{INK}"/>'
    return out + f'<g transform="translate({x} {y - r * 1.35:.1f}) scale({r / 34:.2f})">' + face(0, 0, mood) + "</g>"


def iron(x, y, mood="ok", k=1.0):
    """The very good iron. (x, y) is the middle of its sole."""
    handle = "M-20 -96Q-6 -150 44 -150H82Q112 -150 108 -96"
    return (f'<g transform="translate({x} {y}) scale({k})">' + shape("M-130 0Q-104 -92 20 -96H120V0Z", "#cfd6d8", 4) + shape("M-136 0H126", w=10)
            + shape(handle, w=22) + shape(handle, w=14, color=RED) + face(28, -58, mood, 18) + "</g>")


def steam(x, y, n=3):
    return "".join(shape(f"M{x - k * 18} {y}q-8 -11 0 -21t0 -21", w=3, color=GREY) for k in range(n))


# whiten-001: error with ironed inputs, if the error with the usual inputs at the same moment is 100.
# Mean of two trainings, 41 evenly spaced checks. Measured, not invented.
IRON_NEW = [100, 117.9, 119.4, 119.7, 123.7, 126.0, 124.6, 124.7, 125.4, 129.6, 128.8, 125.2, 129.8, 129.3, 124.7, 128.2, 129.0, 128.7, 131.0, 125.5, 128.1,
            130.7, 130.3, 131.3, 131.9, 128.0, 129.3, 131.0, 130.3, 130.1, 130.7, 130.7, 130.3, 130.6, 130.0, 131.2, 130.9, 130.1, 130.6, 130.8, 130.8]
IRON_KNOWN = [100, 75.6, 73.4, 72.1, 77.1, 76.8, 77.6, 74.2, 81.4, 79.6, 80.4, 80.6, 81.8, 82.2, 79.9, 83.3, 83.5, 84.0, 83.1, 80.3, 84.9,
              85.4, 85.8, 85.6, 85.6, 85.8, 85.8, 86.3, 85.8, 86.4, 87.5, 87.1, 87.5, 87.7, 88.0, 87.9, 88.1, 88.4, 88.3, 88.4, 88.2]


def story_03():
    W, o = 960, []
    a = o.append
    kinds = (BLUE, GOLD, "#9cb27f")
    small = [(x, 9 if i % 3 else 7, kinds[(i * 2) % 3]) for i, x in enumerate(range(0, 216, 24))]
    # 1
    a(panel(4, 4, 470, 316, 1, ["This program takes the voice out of a song.", "It uses many small hints in the sound."]))
    a(wave(28, 190, 104, 34, BLUE, 1) + wave(31, 190, 104, 22, RED, 4) + text(82, 262, "the song"))
    a(shape("M148 190h24m-9 -8l9 8l-9 8"))
    for i in range(12):
        r, c = divmod(i, 3)
        a(hint(206 + c * 34, 134 + r * 42, 11 + (i * 5) % 4, kinds[(i + r) % 3]))
    a(text(240, 288, "the hints") + shape("M312 190h24m-9 -8l9 8l-9 8") + robot(400, 246) + text(400, 276, "voice or music?", 15))
    # 2
    a(panel(486, 4, 470, 316, 2, ["The hints are uneven. A few shout, the rest", "whisper, and many say the same thing."]))
    for x, c in ((540, BLUE), (634, BLUE), (728, GOLD)):
        a(hint(x, 290, 40, c, "shout"))
    a(bubble(545, 150, ["LOW!"], (542, 194), 19) + bubble(634, 112, ["LOW!"], (634, 194), 19) + bubble(728, 150, ["DRUM!"], (728, 194), 19))
    for i, (x, r, c) in enumerate(small[:8]):
        a(hint(792 + (i % 4) * 40, 238 + (i // 4) * 48, r, c))
    a(text(852, 206, "psst... psst...", 15, color="#756b5b"))
    # 3
    a(panel(4, 332, 470, 336, 3, ["So we iron them: nearly equal, with hardly", "any repeats. Learning should get easier."]))
    a(shape("M30 610H448", w=10, color="#c99f6a") + shape("M120 616L200 656M360 616L280 656", w=6))
    for i, (r, c) in enumerate(((30, BLUE), (7, GOLD), (9, "#9cb27f"))):
        a(hint((70, 112, 138)[i], 604, r, c, "oh" if i == 0 else "ok"))
    a(iron(258, 602, k=.66) + steam(168, 550, 2))
    for i in range(3):
        a(hint(378 + i * 28, 604, 13, kinds[i]))
    a(bubble(240, 444, ["Smooth everything?", "With pleasure!"], (272, 496)))
    # 4
    a(panel(486, 332, 470, 336, 4, ["First look: hooray! On the songs it learns", "from, the error is 11 to 12 % lower."]))
    for x, v, c, t in ((568, 100, GREY, ["not", "ironed"]), (668, 88.2, BLUE, ["ironed", ""])):
        a(box(x - 32, 616 - v * 1.6, 64, v * 1.6, c, 0) + text(x, 604 - v * 1.6, "100" if v == 100 else "88", 20, bold=True) + lines(x, 634, t, 14, 17))
    a(shape("M520 616H716", w=3) + iron(838, 616, k=.74) + bubble(838, 448, ["Told you!"], (856, 500), 18))
    # 5
    a(panel(4, 680, 952, 352, 5, ["Then songs that were new to it. There the error was higher, at every single check."]))
    X, Y = lambda i: 96 + i * 13.6, lambda v: 878 - (v - 100) * 3.6
    a(shape(f"M96 {Y(100)}H640", w=3, color="#756b5b") + "".join(text(84, Y(v) + 6, str(v), 15, anchor="end") for v in (80, 100, 120)))
    for d, c in ((IRON_NEW, RED), (IRON_KNOWN, BLUE)):
        a(shape("M" + "L".join(f"{X(i):.1f} {Y(v):.1f}" for i, v in enumerate(d)), w=3, color=c) + "".join(dot(round(X(i), 1), round(Y(v), 1), 4.5, c, 1.5) for i, v in enumerate(d)))
    a(lines(664, Y(130.8) + 2, ["SONGS NEW TO IT", "30 to 32 % more error"], 19, 25, anchor="start", color=RED, bold=True))
    a(text(664, Y(100) + 6, "100 = the same without ironing", 16, anchor="start", color="#756b5b"))
    a(lines(664, Y(88.2) + 6, ["SONGS IT LEARNS FROM", "11 to 12 % less error"], 19, 25, anchor="start", color="#3f6f86", bold=True))
    a(text(28, 762, "error", 15, anchor="start"))
    a(text(96, 1010, "start of the training", 15, anchor="start") + text(640, 1010, "end", 15, anchor="end"))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["Why? We do not know. Our guess: ironing made whispers nearly as loud as shouts,", "and some whispers were only small accidents of the songs it learned from."]))
    for i, (x, c) in enumerate(((66, BLUE), (150, "#9cb27f"), (234, GOLD), (318, "#9cb27f"))):
        a(hint(x, 1376, 32, c, "shout"))
    a(bubble(66, 1232, ["LOW!"], (66, 1292), 19) + bubble(150, 1170, ["CREAK!"], (150, 1292), 19) + bubble(234, 1232, ["DRUM!"], (234, 1292), 19) + bubble(318, 1170, ["ACHOO!"], (318, 1292), 19))
    a(iron(556, 1376, "oh", .84) + bubble(560, 1184, ["You said:", "smooth everything."], (578, 1246)))
    a(sheep_in_box(836, 1376) + closing(1412, 7))
    return W, 1708, "The Very Good Iron", (
        "Seven panels. 1: a program takes the voice out of a song and works from many small hints in the sound. 2: the hints are uneven: a few shout, the rest whisper, many say the same. "
        "3: a smiling iron makes them almost equally loud. 4: on the songs the program learns from, the error is 11 to 12 percent lower. "
        "5: a chart with real measurements: on songs new to the program the error is 30 to 32 percent higher at the end, and higher at every check after the start. "
        "6: why is not known; the guess is that whispers which were only accidents of the training songs now shout nearly as loudly as the useful hints. The iron says: you said, smooth everything. "
        "7: the sheep carries a bag marked failed out of the closed laboratory."), o


def notes(x0, x1, y, sag, n, now=None):
    """A line with n notes pegged to it. The note number `now` is marked."""
    o = [shape(f"M{x0} {y}Q{(x0 + x1) / 2} {y + 2 * sag} {x1} {y}", w=3, color=RED)]
    for k in range(n):
        t = (k + .5) / n
        x, h = round(x0 + (x1 - x0) * t), round(y + 4 * sag * t * (1 - t))
        o.append(f'<g transform="rotate({(k * 37) % 13 - 6} {x} {h})">' + box(x - 17, h, 34, 42, GOLD if k == now else WHITE, 3)
                 + shape(f"M{x - 9} {h + 14}h18M{x - 9} {h + 25}h12", w=2.5) + dot(x, h + 1, 4, RED, 2) + "</g>")
    return "".join(o)


# tempctx-001: change of the sound quality in dB, with the memory minus without it, in the 8 groups of the deciding set.
# Mean of two trainings: (the music, the voice). Measured, not invented.
MEMORY = [(-1.087, -1.017), (-.437, -.438), (-.322, -.317), (-.130, -.154), (-.071, -.086), (-.069, -.081), (.030, .039), (.218, .257)]
# Strength (norm) of the link between the memory and the network at 9 checks of the training, mean of two trainings.
LINK = [0, 7.28, 9.38, 10.53, 11.17, 11.49, 11.64, 11.73, 11.78]


def story_04():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["This program takes the voice out of a song.", "It decides moment by moment."]))
    a(wave(30, 168, 420, 40, BLUE, 1, 60) + wave(33, 168, 420, 26, RED, 4, 60))
    a(f'<rect x="214" y="112" width="34" height="112" rx="6" fill="{GOLD}" fill-opacity=".35" stroke="{INK}" stroke-width="4"/>' + shape("M231 224V246", w=4))
    a(f'<g transform="translate(231 312) scale(.52)">' + robot(0, 0) + "</g>" + text(356, 284, "voice or music, now?", 15) + text(120, 284, "one moment", 15))
    # 2
    a(panel(486, 4, 470, 316, 2, ["But a voice comes in words and phrases. So", "it gets a memory: before, now and after."]))
    a(notes(506, 936, 104, 12, 11, 5) + robot(721, 296, "oh"))
    a(text(560, 206, "before", 16) + text(884, 206, "after", 16) + lines(566, 258, ["31 notes,", "1.5 seconds"], 15, 20) + text(884, 268, "(11 shown)", 13, color="#756b5b"))
    # 3
    a(panel(4, 332, 470, 336, 3, ["During the training, the link between the", "program and its notes grows and grows."]))
    for i, v in enumerate(LINK):
        a(box(30 + i * 27, 622 - v * 11, 20, v * 11, GOLD, 0, 2.5) if v else "")
    a(shape("M24 622H276", w=3) + text(26, 646, "start", 14, anchor="start") + text(274, 646, "end", 14, anchor="end") + text(150, 470, "strength of the link", 14))
    a(robot(378, 636) + bubble(378, 462, ["I love", "my notes!"], (378, 504)))
    # 4
    a(panel(486, 332, 470, 336, 4, ["First set of songs: no clear change. One", "training got a bit better, one a bit worse."]))
    for x, m, t, c, b in ((600, "ok", "+0.14 dB", TEAL, "Better!"), (842, "sad", "\u22120.14 dB", RED, "Worse!")):
        a(robot(x, 612, m) + bubble(x, 446, [b], (x, 478)) + text(x, 644, t, 18, color=c, bold=True))
    a(text(721, 560, "= 0", 34, bold=True) + text(721, 588, "on average", 14))
    # 5
    a(panel(4, 680, 952, 352, 5, ["Second set: the program left less voice in the music. But the sound itself got worse."]))
    y0 = 796
    for i, pair in enumerate(MEMORY):
        for j, v in enumerate(pair):
            h = abs(v) * 170
            a(box(84 + i * 66 + j * 23, round(y0 - h if v > 0 else y0, 1), 22, round(h, 1), (BLUE, RED)[j], 0, 2.5))
    a(shape(f"M66 {y0}H616", w=4) + text(56, y0 + 6, "0", 15, anchor="end") + text(56, y0 + 176, "\u22121 dB", 15, anchor="end") + shape(f"M62 {y0 + 170}h10", w=3))
    a(text(56, 758, "better", 14, anchor="end") + text(340, 1014, "8 groups of songs, two bars each", 15))
    a(dot(292, 930, 9, BLUE, 2.5) + text(308, 936, "quality of the music", 16, anchor="start") + dot(292, 960, 9, RED, 2.5) + text(308, 966, "quality of the voice", 16, anchor="start"))
    a(box(640, 750, 296, 84, WHITE, 8) + dot(668, 792, 13, TEAL, 2.5) + shape("M661 792l5 6l9 -12", w=3.5, color=WHITE) + lines(692, 786, ["Voice left in the music:", "0.47 dB less. Good!"], 16, 24, anchor="start"))
    for k, t in enumerate((["Quality of the music:", "0.23 dB worse."], ["Quality of the voice:", "0.23 dB worse."])):
        y = 844 + k * 88
        a(box(640, y, 296, 78, WHITE, 8) + dot(668, y + 39, 13, RED, 2.5) + shape(f"M662 {y + 33}l12 12m0 -12l-12 12", w=3.5, color=WHITE) + lines(692, y + 33, t, 16, 24, anchor="start"))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["Why? We do not know. But the rule was written before the test, and it is out.", "Notes of another kind may still help. This kind goes on the table."]))
    a(notes(26, 296, 1262, 10, 6) + robot(160, 1380, "sad") + bubble(166, 1176, ["But I remembered", "everything!"], (160, 1246)))
    a(box(372, 1152, 270, 196, WHITE, 6) + shape("M430 1348V1380M584 1348V1380", w=7) + text(507, 1186, "THE RULE", 20, bold=True) + shape("M396 1200H618", w=3)
      + lines(507, 1230, ["If the music or the voice", "gets 0.1 dB worse: OUT.", "One good number does", "not pay for it."], 16, 26))
    a(sheep_in_box(836, 1376) + closing(1412, 7))
    return W, 1708, "The Longer Memory", (
        "Seven panels. 1: a program takes the voice out of a song and decides moment by moment. 2: it gets a memory: 31 notes that span about 1.5 seconds, centred on the present. "
        "3: measured bars show that the link to the notes grows during the training. 4: on the first set of songs one training got 0.14 dB better and one 0.14 dB worse, zero on average. "
        "5: a chart with real measurements for 8 groups of songs: less voice was left in the music, 0.47 dB, but the quality of the music and of the voice both fell by 0.23 dB, and in 6 of 8 groups both were worse. "
        "6: why is not known. The rule was written before the test: if the music or the voice gets 0.1 dB worse, it is out. The robot says: but I remembered everything. "
        "7: the sheep carries a bag marked failed out of the closed laboratory."), o


def brush(x, y, mood="ok", paint=GOLD, angle=0, k=1.0, hat=False):
    """A paintbrush with a face. (x, y) is the tip of its hair."""
    o = shape("M-34 -68Q-40 -28 -8 0Q34 -20 34 -68Z", paint) + shape("M-16 -64Q-18 -38 -8 -18M4 -64V-22M20 -64Q20 -42 12 -26", w=2.5)
    o += box(-13, -212, 26, 92, RED, 12) + box(-36, -126, 72, 58, "#cfd6d8", 6) + face(0, -106, mood, 15)
    if hat:  # the fussy one wears glasses
        o += "".join(f'<circle cx="{s * 15}" cy="-106" r="11" fill="none" stroke="{INK}" stroke-width="3"/>' for s in (-1, 1)) + shape("M-4 -106h8", w=3)
    return f'<g transform="translate({x} {y}) rotate({angle}) scale({k})">{o}</g>'


def ladder(x, y, w, widths, fills, step=26):
    """The tones of one sung note, one above the other. widths: how loud each tone is, 0 to 1."""
    out = shape(f"M{x} {y + 6}V{y - step * len(widths) + 8}M{x + w} {y + 6}V{y - step * len(widths) + 8}", w=4, color=GREY)
    for i, (v, c) in enumerate(zip(widths, fills)):
        h = 5 + 13 * v
        out += box(x, round(y - i * step - h / 2 - 6, 1), w, round(h, 1), c, 3, 2.5)
    return out


# cellfill-001: voice left in the music, the fussy brush minus the plain one, dB, at three grades of fussiness. Two sets of 35 excerpts. Measured.
FUSSY = [(6.20, 6.03), (6.70, 5.58), (5.29, 4.69)]
# Share of the painted spots where the voice is louder than the music, percent: all spots, then the three grades. Four sets of songs. Measured.
VOICE_LED = [(61, 63, 59, 50), (61, 63, 59, 50), (54, 51, 46, 37), (53, 52, 49, 41)]


def story_05():
    W, o = 960, []
    a = o.append
    loud = (.9, .35, .75, .2, .55, .15)
    # 1
    a(panel(4, 4, 470, 316, 1, ["This program takes the voice out of a song.", "A little of the voice stays in the music."]))
    a(robot(100, 236) + shape("M160 160L206 132m-12 -2l12 2l-4 12M160 200L206 228m-6 -12l6 12l-13 1"))
    a(wave(222, 132, 220, 24, RED, 4, 30) + text(332, 176, "the voice", 15))
    a(wave(222, 234, 220, 32, BLUE, 1, 30) + "".join(shape(f"M{x} {234 - h}V{234 + h}", w=5, color=RED) for x, h in ((266, 12), (302, 16), (352, 11), (406, 15))))
    a(text(332, 292, "the music, with bits of voice", 15))
    # 2
    a(panel(486, 4, 470, 316, 2, ["A sung note is a ladder of tones. So we", "know on which steps to look for the rest."]))
    a(ladder(530, 278, 150, loud, [RED] * 6) + text(605, 308, "one sung note", 15))
    a(shape("M700 196h44m-10 -8l10 8l-10 8") + lines(846, 156, ["Paint a step, and", "its sound moves", "from the music", "to the voice."], 17, 26))
    # 3
    a(panel(4, 332, 470, 336, 3, ["Two brushes. One paints every step. One", "paints only the steps that stand out."]))
    a(ladder(26, 640, 104, loud, [GOLD] * 6) + brush(182, 640, "ok", GOLD, 0, .82) + text(182, 448, "plain", 17, bold=True))
    a(ladder(262, 640, 104, loud, [GOLD if v > .5 else WHITE for v in loud]) + brush(420, 640, "ok", GOLD, 0, .82, True) + text(420, 448, "fussy", 17, bold=True))
    # 4
    a(panel(486, 332, 470, 336, 4, ["A fair race: both get the same amount", "of paint. The fussy one is sure to win."]))
    a(shape("M721 640V520M660 640H782M590 520H852", w=7) + dot(721, 520, 9, GOLD, 3))
    for x in (590, 852):
        a(shape(f"M{x} 520L{x - 40} 580M{x} 520L{x + 40} 580", w=3) + shape(f"M{x - 52} 580H{x + 52}", w=6) + brush(x, 568, "ok", GOLD, 0, .42, x > 721) + box(x - 28, 538, 56, 42, "#cfd6d8", 3) + f'<rect x="{x - 26}" y="540" width="52" height="13" fill="{GOLD}"/>')
    a(bubble(850, 436, ["Every spot?", "How careless."], (852, 480)) + text(590, 616, "plain", 15) + text(852, 616, "fussy", 15) + lines(590, 436, ["the same", "planned paint"], 16))
    # 5
    a(panel(4, 680, 952, 352, 5, ["The fussy brush left more voice in the music. In every excerpt. At every grade of fussiness."]))
    a(shape("M60 960H560", w=4) + text(310, 750, "voice left in the music, compared with the plain brush", 15))
    for i, pair in enumerate(FUSSY):
        for j, v in enumerate(pair):
            x, h = 88 + i * 158 + j * 62, v * 24
            a(box(x, round(960 - h, 1), 56, round(h, 1), (RED, GOLD)[j], 0, 2.5) + text(x + 28, round(951 - h, 1), f"+{v:.1f}", 16, bold=True) + text(x + 28, 950, "AB"[j], 16, color=(WHITE, INK)[j], bold=True))
        a(text(147 + i * 158, 984, ("a bit fussy", "fussy", "very fussy")[i], 16))
    a(text(310, 1014, "decibels; A and B are two sets of songs", 14, color="#756b5b"))
    for k, (ok, t) in enumerate(((0, ["More voice left behind:", "35 of 35 in A, 35 of 35 in B."]), (1, ["A little less music taken by", "mistake: 0.2 to 0.8 dB."]), (0, ["Good enough for our program?", "Neither of the two."]))):
        y = 748 + k * 92
        a(box(600, y, 336, 80, WHITE, 8) + dot(628, y + 40, 13, TEAL if ok else RED, 2.5)
          + (shape(f"M621 {y + 40}l5 6l9 -12", w=3.5, color=WHITE) if ok else shape(f"M622 {y + 34}l12 12m0 -12l-12 12", w=3.5, color=WHITE)) + lines(652, y + 34, t, 16, 24, anchor="start"))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["We looked at what it picked. The very fussy choice hit an instrument more often than", "painting everywhere did. And every skipped step keeps all its voice."]))
    X, Y = lambda i: 112 + i * 108, lambda v: 1344 - (v - 30) * 5
    a(shape(f"M112 {Y(50)}H436", w=3, color="#756b5b") + "".join(text(100, Y(v) + 6, f"{v} %", 15, anchor="end") for v in (40, 50, 60)))
    a(text(28, 1158, "painted spots where the voice is the louder part", 15, anchor="start"))
    for d in VOICE_LED[1:]:
        a(shape("M" + "L".join(f"{X(i)} {Y(v)}" for i, v in enumerate(d)), w=4, color=RED) + "".join(dot(X(i), Y(v), 6, RED, 2) for i, v in enumerate(d)))
    a("".join(lines(X(i), 1366, [t], 14) for i, t in enumerate(("every spot", "a bit fussy", "fussy", "very fussy"))))
    a(lines(452, Y(50) - 4, ["50 on two", "of the sets"], 14, 18, anchor="start") + text(452, Y(41) + 5, "41", 14, anchor="start") + text(452, Y(37) + 5, "37", 14, anchor="start"))
    a(brush(640, 1378, "oh", GOLD, 0, .86, True) + bubble(632, 1156, ["But it was so", "loud and clear!"], (640, 1200)))
    a(sheep_in_box(836, 1376) + closing(1412, 7))
    return W, 1708, "The Fussy Paintbrush", (
        "Seven panels. 1: a program takes the voice out of a song, and a little of the voice stays in the music. 2: a sung note is a ladder of tones; painting a step moves its sound from the music to the voice. "
        "3: a plain brush paints every step, a fussy brush with glasses paints only the steps that stand out. 4: both get the same amount of paint; the fussy one says: every spot? how careless. "
        "5: a chart with real measurements: the fussy brush left 4.7 to 6.7 decibels more voice in the music than the plain one, in all 35 excerpts of both sets, and took a little less music by mistake; neither brush was good enough. "
        "6: a chart with real measurements: with every spot painted, the voice is the louder part in 53 to 61 percent of the painted spots; with the very fussy choice only in 37 to 50 percent; a skipped step keeps all its voice. The brush says: but it was so loud and clear. "
        "7: the sheep carries a bag marked failed out of the closed laboratory."), o


def hunter(x, y, mood="ok", k=1.0, glasses=False, flip=1):
    """The Melody Hunter: a round creature with a hat and a net. (x, y) is the point between its feet."""
    o = shape("M-14 -20V0h-8M14 -20V0h8", w=4) + shape("M-34 -20V-62Q-34 -92 0 -92Q34 -92 34 -62V-20Z", "#9cb27f", 3.5) + face(0, -62, mood)
    o += shape("M-50 -84Q0 -98 50 -84Q26 -90 24 -92Q22 -118 0 -118Q-22 -118 -24 -92Q-26 -90 -50 -84Z", "#c99f6a", 3)
    if glasses:
        o += "".join(f'<circle cx="{s * 13}" cy="-62" r="10" fill="none" stroke="{INK}" stroke-width="3"/>' for s in (-1, 1)) + shape("M-3 -62h6", w=3)
    net = shape("M34 -44L78 -92", w=6, color="#8a6a42") + shape("M70 -84Q64 -122 96 -124Q124 -122 114 -92Q104 -62 70 -84Z", WHITE, 3) + shape("M80 -116L108 -80M96 -122L114 -96M72 -98L96 -76M78 -78L108 -116M72 -96L92 -122", w=1.5, color=GREY)
    return f'<g transform="translate({x} {y}) scale({k * flip} {k})">{net}</g><g transform="translate({x} {y}) scale({k})">{o}</g>'


def thread(x0, x1, y, amp, color, seed=0.0, w=6):
    """A melody as a thread."""
    pts = [(x0 + (x1 - x0) * i / 40, y + amp * (math.sin(i * .33 + seed) + .5 * math.sin(i * .81 + seed * 2)) / 1.5) for i in range(41)]
    return shape("M" + "L".join(f"{px:.1f} {py:.1f}" for px, py in pts), w=w, color=color)


# tracker-v2: change of the quality of the rest of the music, dB, mean of 10 excerpts. Measured.
HUNT = [("melody by the hunter,", "moments by the hunter", -2.07), ("true melody,", "true moments", .66), ("melody by the hunter,", "true moments", .49), ("only the moments with", "no clear sung note", -2.55)]


def story_06():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["Another program of ours takes a song apart:", "voice, drums, bass, and all the rest."]))
    a(wave(26, 190, 96, 44, BLUE, 1, 13) + wave(29, 190, 96, 26, RED, 4, 13) + shape("M134 190h26m-9 -8l9 8l-9 8") + robot(216, 246))
    for i, (t, c) in enumerate((("voice", RED), ("drums", GOLD), ("bass", TEAL), ("the rest", BLUE))):
        a(shape(f"M270 190L300 {112 + i * 50}", w=2.5) + wave(308, 112 + i * 50, 76, 15, c, i + 1, 11) + text(394, 117 + i * 50, t, 15, anchor="start"))
    a(shape("M330 246V278M352 252V272", w=5, color=RED) + text(300, 306, "some voice is still in the rest", 14))
    # 2
    a(panel(486, 4, 470, 316, 2, ["A melody is a thread through the song. Hold", "it, and you can pull the voice out."]))
    a(wave(510, 170, 420, 44, BLUE, 1, 58) + thread(510, 934, 170, 26, INK, 0, 11) + thread(510, 934, 170, 26, RED, 0, 6))
    a(lines(721, 258, ["With the melody read from the clean voice,", "the voice came out 5 dB better. A great plan!"], 15, 24))
    # 3
    a(panel(4, 332, 470, 336, 3, ["Only nobody hands you the clean voice. So", "we sent the Melody Hunter into the song."]))
    a(thread(30, 450, 440, 16, RED, 0) + text(446, 486, "the singer", 14, anchor="end", color=RED) + thread(196, 450, 552, 18, BLUE, 2, 8) + text(446, 600, "a synthesizer", 14, anchor="end", color="#3f6f86"))
    a(hunter(110, 640, "ok", .85) + bubble(110, 498, ["Got you!"], (110, 536)))
    # 4
    a(panel(486, 332, 470, 336, 4, ["It caught the singer 40 % of the time.", "Glasses? No help. A different hunter: 52 %."]))
    for i, (v, t) in enumerate(((40.2, ["in the full", "song"]), (39.3, ["the same,", "with glasses"]), (52.3, ["another hunter, on", "the split-off voice"]))):
        x = 560 + i * 154
        a(box(x - 34, round(596 - v * 2.0, 1), 68, round(v * 2.0, 1), (GREY, GREY, GOLD)[i], 0) + text(x, round(586 - v * 2.0, 1), f"{v:.0f} %", 19, bold=True) + lines(x, 620, t, 14, 19))
    a(shape("M500 596H942", w=3) + text(721, 428, "sung moments with the right note", 15))
    # 5
    a(panel(4, 680, 952, 352, 5, ["We cut along the thread of the best hunter. The rest of the music got worse. Why?"]))
    y0 = 836
    a(text(30, 756, "quality of the rest", 15, anchor="start") + shape(f"M30 {y0}H690", w=4))
    for i, (t, u, v) in enumerate(HUNT):
        x, h = 108 + i * 166, abs(v) * 46
        a(box(x - 40, round(y0 - h if v > 0 else y0, 1), 80, round(h, 1), TEAL if v > 0 else RED, 0) + text(x, round(y0 - h - 9 if v > 0 else y0 + h + 21, 1), f"{v:+.2f} dB".replace("-", "\u2212"), 18, bold=True)
          + lines(x, 994, [t, u], 13, 18))
    a(box(716, 750, 224, 258, WHITE, 8) + lines(828, 782, ["Cut only at the true", "moments, and its own", "melody is good enough", "to help."], 16, 25) + shape("M740 876H916", w=2.5) + lines(828, 906, ["Cuts where there was", "no clear sung note", "did great harm."], 16, 25, bold=True))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["So the hunter could follow a melody. It often did not know when there was none.", "Where there was no clear sung note, we cut anyway, and that hurt the music."]))
    for y, t, segs, c in ((1168, "clear sung notes", ((190, 90), (430, 60)), RED), (1226, "the hunter: \u201cVoice!\u201d", ((190, 90), (306, 72), (396, 130), (556, 66)), GOLD)):
        a(text(30, y + 5, t, 14, anchor="start") + shape(f"M190 {y}H640", w=3, color=GREY) + "".join(box(x, y - 14, w, 28, c, 4) for x, w in segs))
    a("".join(scissors(x, 1280, 0) for x in (342, 411, 508, 589)) + text(30, 1282, "cuts without a note", 14, anchor="start") + text(415, 1330, "(a sketch, not a measurement)", 13, color="#756b5b"))
    a(hunter(850, 1380, "oh", 1.0, flip=-1) + bubble(806, 1186, ["There! And there!", "And there! No?"], (850, 1256)))
    a(lines(30, 1362, ["New question: when does somebody sing? We tried 33 rules.", "None was good enough. That is another table in this garage."], 15, 22, anchor="start"))
    a(closing(1412, 7, is_open=True))
    return W, 1708, "The Melody Hunter", (
        "Seven panels. 1: a program takes a song apart into voice, drums, bass and the rest; some voice is still in the rest. 2: a melody is a thread; with the melody read from the clean voice, the voice came out 5 decibels better. "
        "3: a small hunter with a hat and a net goes into the song and says: got you, but the thread nearest to its net is a synthesizer. 4: a chart with real measurements: the right note in 40 percent of the sung moments, 39 with glasses, 52 for a different hunter that listened to the voice already split off. "
        "5: a chart with real measurements: cutting along its melody makes the rest of the music 2.07 decibels worse; with the true melody and the true moments it gains 0.66; with its own melody at the true moments it gains 0.49; cutting only where there is no clear sung note loses 2.55. "
        "6: the hunter could follow a melody but often did not know when there was none, and cuts at such moments hurt the music. The new question is when somebody sings; 33 rules were tried and none was good enough. "
        "7: the sheep carries a bag marked failed out of a workshop whose door is open."), o


def fork(x, y, mood="ok", k=1.0, ring=True):
    """A tuning fork with a face. (x, y) is the foot of its handle."""
    d = "M-34 -210V-126Q-34 -94 0 -94Q34 -94 34 -126V-210M0 -94V0"
    o = shape(d, w=24) + shape(d, w=16, color="#cfd6d8") + dot(0, -86, 30, "#cfd6d8", 3) + face(0, -92, mood, 11)
    if ring:
        o += shape("M-62 -196q-12 18 0 36M-80 -204q-18 26 0 52M62 -196q12 18 0 36M80 -204q18 26 0 52", w=4, color=TEAL)
    return f'<g transform="translate({x} {y}) scale({k})">{o}</g>'


# softfill-001: music pulled into the voice, dB, when the steps are filled at 1/8, 1/4, 1/2 or full strength. Measured, two sets of 35 excerpts.
PULL_TRUE = ((.24, .46, .86, 1.50), (.80, 1.46, 2.54, 4.08))
PULL_GUESS = ((.86, 1.62, 2.92, 4.90), (1.12, 2.06, 3.57, 5.74))


def story_07():
    W, o = 960, []
    a = o.append
    loud = (.9, .35, .75, .2, .55, .15)
    # 1
    a(panel(4, 4, 470, 316, 1, ["This program takes the voice out of a song.", "A little of the voice stays in the music."]))
    a(robot(100, 236) + shape("M160 160L206 132m-12 -2l12 2l-4 12M160 200L206 228m-6 -12l6 12l-13 1"))
    a(wave(222, 132, 220, 24, RED, 4, 30) + text(332, 176, "the voice", 15))
    a(wave(222, 234, 220, 32, BLUE, 1, 30) + "".join(shape(f"M{x} {234 - h}V{234 + h}", w=5, color=RED) for x, h in ((266, 12), (302, 16), (352, 11), (406, 15))))
    a(text(332, 292, "the music, with bits of voice", 15))
    # 2
    a(panel(486, 4, 470, 316, 2, ["A sung note is a ladder of tones. If only", "somebody could tell us the right note!"]))
    a(ladder(530, 278, 150, loud, [RED] * 6) + text(605, 308, "one sung note", 15))
    a(fork(842, 306, "ok", .82) + bubble(752, 108, ["I can!"], (806, 176)))
    # 3
    a(panel(4, 332, 470, 336, 3, ["In a test we can cheat: we own the clean", "voice. The fork reads the note from it."]))
    a(box(28, 450, 210, 96, WHITE, 8) + wave(44, 498, 180, 28, RED, 4, 22) + text(133, 574, "the clean voice", 15))
    a(shape("M250 498h46m-10 -8l10 8l-10 8") + fork(376, 646, "ok", .84) + text(133, 622, "(no real song comes with this)", 14, color="#756b5b"))
    # 4
    a(panel(486, 332, 470, 336, 4, ["We fill those steps up for the voice. Look", "how little of it stays in the music!"]))
    for i, (t, v) in enumerate((("songs A", "16 dB less"), ("songs B", "26 dB less"))):
        y = 474 + i * 92
        a(text(506, y + 6, t, 16, anchor="start", bold=True) + box(590, y - 24, 130, 48, RED, 3) + shape(f"M732 {y}h34m-9 -8l9 8l-9 8") + box(780, y - 24, (130 * 10 ** (-(16, 26)[i] / 20)), 48, RED, 2, 2) + text(812, y + 6, v, 17, anchor="start", bold=True))
    a(text(721, 640, "voice left in the music, to scale, full filling", 14, color="#756b5b"))
    # 5
    a(panel(4, 680, 952, 352, 5, ["But music came along. So we filled less and less. It was nearly always too much."]))
    X, Y = lambda i: 128 + i * 130, lambda v: 966 - v * 32
    a(shape(f"M96 {Y(0)}H556", w=4) + "".join(text(84, Y(v) + 6, str(v), 15, anchor="end") for v in (0, 2, 4, 6)) + text(28, 754, "music pulled into the voice, dB", 15, anchor="start"))
    a(f'<path d="M96 {Y(.3):.1f}H556" stroke="{TEAL}" stroke-width="4" stroke-dasharray="10 7" fill="none"/>')
    # white squares and full circles, so that the two are also different without colour
    spot = {GREY: lambda x, y: box(x - 6, round(y - 6, 1), 12, 12, WHITE, 0, 2.5), GOLD: lambda x, y: dot(x, round(y, 1), 6, GOLD, 2)}
    for rows, c in ((PULL_GUESS, GREY), (PULL_TRUE, GOLD)):
        for r, mark in zip(rows, "AB"):
            a(shape("M" + "L".join(f"{X(i)} {Y(v):.1f}" for i, v in enumerate(r)), w=4, color=c) + "".join(spot[c](X(i), Y(v)) for i, v in enumerate(r)) + text(X(3) + 16, round(Y(r[3]) + 6, 1), mark, 16, anchor="start", bold=True))
    a("".join(text(X(i), 992, t, 15) for i, t in enumerate(("one eighth", "a quarter", "half", "full"))) + text(323, 1016, "how strongly we filled the steps", 14, color="#756b5b"))
    for i, (c, t) in enumerate(((GREY, ["our own guess of the note"]), (GOLD, ["the note from the clean voice"]), (TEAL, ["the limit: 0.3 dB"]))):
        line = f'<path d="M598 {762 + i * 28}h37" stroke="{c}" stroke-width="4" stroke-dasharray="10 7" fill="none"/>' if c == TEAL else shape(f"M600 {762 + i * 28}h34", w=4, color=c) + spot[c](617, 762 + i * 28)
        a(line + text(646, 768 + i * 28, t[0], 16, anchor="start"))
    a(box(600, 846, 336, 162, WHITE, 8) + lines(768, 876, ["The fork did much better.", "But only one of its points is", "inside the limit: one eighth", "in songs A. In songs B the same", "point is outside."], 16, 27))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["The right note says where to look. It does not say how much there is voice.", "Our reading: singer and piano often stand on the same step."]))
    a(shape("M44 1180V1376M394 1180V1376", w=5, color=GREY))
    for i, v in enumerate((.7, .35, .85, .5)):
        y = 1352 - i * 46
        a(f'<rect x="44" y="{y - 13}" width="{350 * v:.0f}" height="26" fill="{RED}"/><rect x="{44 + 350 * v:.0f}" y="{y - 13}" width="{350 * (1 - v):.0f}" height="26" fill="{BLUE}"/>' + box(44, y - 13, 350, 26, "none", 3))
    a(dot(424, 1220, 9, RED, 2.5) + text(442, 1226, "voice", 16, anchor="start") + dot(424, 1250, 9, BLUE, 2.5) + text(442, 1256, "piano", 16, anchor="start") + lines(424, 1316, ["a sketch, not", "a measurement"], 14, 18, anchor="start", color="#756b5b"))
    a(fork(640, 1384, "oh", .84, False) + bubble(640, 1156, ["Right note!", "Wrong question?"], (640, 1200)))
    a(sheep_in_box(836, 1376) + closing(1412, 7))
    return W, 1708, "The Perfect Pitch", (
        "Seven panels. 1: a program takes the voice out of a song, and a little of the voice stays in the music. 2: a sung note is a ladder of tones; if only somebody could tell us the right note. A tuning fork says: I can. "
        "3: in a test the fork may listen to the clean voice, so it can read the note; no real song comes with that. 4: the steps are filled up for the voice, and 16 and 26 decibels less voice stay in the music. "
        "5: a chart with real measurements: the stronger the filling, the more music is pulled into the voice; with the note from the clean voice much less than with our own guess, but only one point, one eighth in songs A, stays inside the limit of 0.3 decibels. "
        "6: the right note says where to look, not how much there is voice; singer and piano often stand on the same step, drawn as shared bars. The fork says: right note, wrong question? "
        "7: the sheep carries a bag marked failed out of the closed laboratory."), o


def ear(x, y, mood="ok", k=1.0, color=TEAL, horns=1):
    """A listener with a big horn on its head, or with three. (x, y) is the point between its feet."""
    horn = shape("M6 -84Q10 -112 34 -128L22 -164Q74 -150 84 -96L50 -110Q28 -104 22 -80Z", GOLD, 3.5)
    more = f'<g transform="scale(-1 1)">{horn}</g><g transform="rotate(-48 0 -76)">{horn}</g>' if horns == 3 else ""
    return (f'<g transform="translate({x} {y}) scale({k})">' + shape("M-14 -20V0h-8M14 -20V0h8", w=4) + more + horn
            + shape("M-34 -20V-58Q-34 -88 0 -88Q34 -88 34 -58V-20Z", color, 3.5) + "".join(dot(s * 13, -58, 8, WHITE) + dot(s * 13, -57, 3.5) for s in (-1, 1))
            + shape({"ok": "M-9 -38Q0 -31 9 -38", "sad": "M-9 -33Q0 -41 9 -33", "oh": "M-4 -36a4 5 0 1 0 8 0a4 5 0 1 0 -8 0"}[mood], w=3, color=WHITE) + "</g>")


# gw170814-h1: score and bar of the three detectors; for Virgo the best score near the wave, then the best score anywhere in the four seconds. Measured.
WAVE = [("Livingston", 8.892, 2.240), ("Hanford", 1.145, 2.591), ("Virgo", .664, 4.007)]
VIRGO_LATE = 3.619


def story_08():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["This program listens for unusual signals.", "Nobody tells it what they look like."]))
    a(ear(110, 296, "ok", 1.0) + wave(214, 230, 236, 20, GREY, 2, 30) + shape("M330 178V282M338 160V296M346 188V270", w=5, color=RED) + bubble(330, 112, ["What was that?"], (338, 150)))
    # 2
    a(panel(486, 4, 470, 316, 2, ["On 14 August 2017 a wave from two black", "holes ran through the Earth."]))
    a(f'<rect x="488" y="74" width="466" height="244" fill="#2b3338"/>')
    for r in (40, 66, 92):
        a(f'<circle cx="630" cy="172" r="{r}" fill="none" stroke="{GOLD}" stroke-width="3" stroke-opacity="{1 - r / 190:.2f}"/>')
    a(dot(616, 170, 15, "#0f1214") + dot(646, 170, 13, "#0f1214") + f'<circle cx="616" cy="170" r="15" fill="none" stroke="{WHITE}" stroke-width="2"/><circle cx="646" cy="170" r="13" fill="none" stroke="{WHITE}" stroke-width="2"/>')
    a(dot(866, 170, 40, BLUE, 3) + shape("M840 156q14 -18 28 -8t22 -6M846 188q16 -12 30 2", w=5, color="#9cb27f") + lines(721, 284, ["Three detectors on Earth felt it, and", "the researchers found it."], 15, 21, color=WHITE))
    # 3
    a(panel(4, 332, 470, 336, 3, ["The recordings are public. We played them", "to our program. All of us knew the answer."]))
    a(box(32, 470, 170, 110, "#5b6168", 8) + dot(78, 520, 24, WHITE, 3) + dot(156, 520, 24, WHITE, 3) + dot(78, 520, 6) + dot(156, 520, 6) + text(117, 568, "14.8.2017", 14, color=WHITE))
    a(shape("M216 524h44m-10 -8l10 8l-10 8") + ear(330, 646, "ok", 1.0) + bubble(318, 444, ["Anything unusual?", "Let me listen."], (318, 540)))
    # 4
    a(panel(486, 332, 470, 336, 4, ["First it learns the noise of each place. The", "noise sets a bar. An alarm must jump it."]))
    a(shape("M514 640H930", w=3) + wave(520, 612, 190, 24, GREY, 5, 26) + text(615, 660, "only noise", 14))
    a(shape("M508 560H736", w=7, color=TEAL) + text(622, 546, "the bar", 16, bold=True, color=TEAL))
    a(shape("M806 640V470M906 640V470", w=6) + shape("M800 560H912", w=8, color=TEAL) + shape("M764 632Q800 380 890 506", w=3, color="#756b5b") + dot(890, 512, 17, RED, 3) + dot(884, 508, 2.5) + dot(896, 508, 2.5) + shape("M884 517q6 5 12 0", w=2.5) + text(856, 446, "Alarm!", 17, bold=True, color=RED))
    # 5
    a(panel(4, 680, 952, 352, 5, ["In Livingston it jumped high over the bar. In Hanford and at Virgo we missed it."]))
    y0 = 984
    a(shape(f"M40 {y0}H620", w=4) + text(180, 760, "how unusual it was", 15, anchor="start"))
    for i, (t, v, bar) in enumerate(WAVE):
        x = 108 + i * 186
        a(box(x - 44, round(y0 - v * 23, 1), 88 if i < 2 else 56, round(v * 23, 1), TEAL if v > bar else RED, 0) + shape(f"M{x - 60} {y0 - bar * 23:.1f}H{x + (60 if i < 2 else 88)}", w=6, color=GOLD)
          + text(x + (0 if i < 2 else 16), 1014, t, 17, bold=True) + text(x - (0 if i < 2 else 16), round(y0 - max(v, bar if i else 0) * 23 - 10, 1), f"{v:.1f}", 17, bold=True))
    x = 480
    a(f'<rect x="{x + 20}" y="{y0 - VIRGO_LATE * 23:.1f}" width="56" height="{VIRGO_LATE * 23:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="3" stroke-dasharray="7 5"/>' + text(x + 48, round(y0 - WAVE[2][2] * 23 - 10, 1), "3.6", 17, bold=True) + text(x + 48, 944, "?", 26, bold=True))
    a(shape("M452 786h34", w=6, color=GOLD) + text(496, 792, "the bar", 16, anchor="start"))
    a(box(644, 750, 292, 258, WHITE, 8) + lines(790, 780, ["Virgo seemed to be close:", "3.6, and the bar is at 4.0."], 16, 25, bold=True) + shape("M668 822H912", w=2.5)
      + lines(790, 850, ["But that was something else,", "1.6 seconds later and much", "higher in pitch. We do not", "know what it was. Near the", "wave Virgo had only 0.7."], 16, 27))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["Why did we miss it? We do not know. Two repairs did not help. And the easy one is", "forbidden: a bar that you lower after you know the answer proves nothing."]))
    for i, t in enumerate((["Join the broken", "pieces of a signal"], ["Start listening", "at another second"])):
        x = 122 + i * 218
        a(box(x - 98, 1160, 196, 150, WHITE, 6) + lines(x, 1194, t, 17, 25) + stamp(x, 1268, "STILL MISSED", size=17, angle=-5))
    a(shape("M516 1376V1150M656 1376V1150", w=6) + shape("M508 1210H664", w=8, color=TEAL) + f'<path d="M508 1310H664" stroke="{RED}" stroke-width="6" stroke-dasharray="10 7" fill="none"/>' + shape("M586 1226V1290m-9 -10l9 10l9 -10", w=4, color=RED) + stamp(586, 1346, "NO", size=22))
    a(ear(810, 1380, "sad", 1.0) + bubble(776, 1172, ["If I lower it a bit,", "I can hear it too!"], (800, 1276)))
    a(closing(1412, 7, is_open=True))
    return W, 1708, "The Wave We Missed", (
        "Seven panels. 1: a small listener with a horn listens for unusual signals; nobody tells it what they look like. 2: on 14 August 2017 a wave from two black holes ran through the Earth; three detectors felt it. "
        "3: the recordings are public and are played to the program. 4: it learns the noise of each place; the noise sets a bar, and an alarm must jump it. "
        "5: a chart with real measurements: Livingston 8.9 with the bar at 2.2, found; Hanford 1.1 with the bar at 2.6, missed; Virgo 0.7 near the wave with the bar at 4.0, missed. Something else in Virgo reached 3.6, but 1.6 seconds later and much higher. "
        "6: why it was missed is not known. Joining broken pieces and starting to listen at another second did not help. Lowering the bar after the answer is known is forbidden, because it proves nothing. "
        "7: the sheep carries a bag marked failed out of a workshop whose door is open."), o


def bench(x, y, w, label="", fill="#c99f6a"):
    """A seat. (x, y) is the middle of its top edge."""
    out = shape(f"M{x - w / 2 + 14} {y + 18}V{y + 58}M{x + w / 2 - 14} {y + 18}V{y + 58}", w=7) + box(x - w / 2, y, w, 20, fill, 4)
    return out + (text(x, y + 42, label, 13, bold=True) if label else "")


def singer(x, y, mood="ok", r=30):
    """The voice: red and round, with a microphone."""
    c = y - 1.2 * r  # the middle of the body
    return hint(x, y, r, RED, mood) + shape(f"M{x + r - 2} {c + r * .4:.1f}l{r * .4:.1f} {-r * .45:.1f}", w=max(3, r * .15)) + dot(x + round(r * 1.45), round(c - r * .2, 1), round(r * .27, 1), GREY, 2.5)


# stage1-001: quality of the music (SI-SDR, dB), medians of 12 songs per set: untouched mix, after the rule, needed. Measured.
SEAT = [("a live voice,", "exactly in the middle", .6, 1.9, 4.6), ("the songs' own", "voices", 1.9, 1.3, 4.2)]


def story_09():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["This program takes the voice out of songs.", "First it must know: who is the singer?"]))
    a(robot(96, 304, "oh") + bubble(180, 112, ["Which one is it?"], (112, 172)))
    for k, c in enumerate((BLUE, RED, GOLD, "#9cb27f")):
        a(hint(212 + k * 68, 304, 28, c, "ok") + text(212 + k * 68, 232, "?", 20, bold=True))
    # 2
    a(panel(486, 4, 470, 316, 2, ["There is an old hint: in many songs the", "singer is in the middle, between the ears."]))
    a(bench(572, 246, 110, "LEFT") + bench(721, 246, 110, "MIDDLE") + bench(870, 246, 110, "RIGHT"))
    a(hint(572, 246, 28, "#9cb27f", "ok") + singer(721, 246) + hint(870, 246, 28, "#a58bb0", "ok"))
    a(shape("M600 126Q721 72 842 126", w=5) + box(588, 122, 24, 38, TEAL, 8) + box(830, 122, 24, 38, TEAL, 8) + text(721, 134, "stereo", 15))
    # 3
    a(panel(4, 332, 470, 336, 3, ["So we made a simple rule: whoever sits in", "the middle is the singer. Please come out!"]))
    a(clue(96, 636, "stereo") + bubble(156, 446, ["Middle seat?", "Out, please!"], (112, 512)))
    a(bench(330, 574, 230, "MIDDLE") + f'<rect x="222" y="482" width="216" height="90" rx="10" fill="{GREY}" fill-opacity=".45" stroke="{INK}" stroke-width="3" stroke-dasharray="8 6"/>' + text(330, 520, "whoever", 17, bold=True) + text(330, 544, "sits here", 17, bold=True))
    # 4
    a(panel(486, 332, 470, 336, 4, ["It looked like a triumph. In our easiest test", "almost no voice was left in the music."]))
    a(text(612, 436, "voice in the music", 15) + box(520, 452, 84, 170, RED, 0) + text(562, 648, "before", 16) + box(652, 614.2, 84, 7.8, RED, 0) + text(694, 648, "after", 16) + shape("M508 622H750", w=4))
    a(clue(850, 640, "stereo") + bubble(850, 454, ["All gone!"], (850, 516)))
    # 5
    a(panel(4, 680, 952, 352, 5, ["Then we measured the music. Part of it had gone out with the voice. In both tests the", "result stayed far below what we needed."]))
    a(bench(230, 940, 330, "RESERVED FOR SINGER"))
    a(singer(230, 940, "ok") + hint(122, 940, 30, BLUE, "sad") + hint(342, 940, 30, GOLD, "sad"))
    a(text(122, 862, "bass", 16, bold=True) + text(342, 862, "drums", 16, bold=True) + text(230, 822, "Who else may sit in the middle?", 17, bold=True) + text(230, 1018, "(an example)", 14))
    y0 = 962
    a(text(694, 768, "quality of the music, in dB: more is better", 16, bold=True) + shape(f"M480 {y0}H930", w=4))
    for i, (t, u, before, after, need) in enumerate(SEAT):
        x = 590 + i * 226
        a(box(x - 68, round(y0 - before * 32, 1), 60, round(before * 32, 1), GREY, 0) + box(x + 8, round(y0 - after * 32, 1), 60, round(after * 32, 1), BLUE, 0)
          + shape(f"M{x - 84} {y0 - need * 32:.1f}H{x + 84}", w=6, color=GOLD) + text(x, round(y0 - need * 32 - 10, 1), f"needed {need}", 16, bold=True)
          + text(x - 38, round(y0 - before * 32 - 8, 1), f"{before}", 16, bold=True) + text(x + 38, round(y0 - after * 32 - 8, 1), f"{after}", 16, bold=True)
          + text(x - 38, y0 + 18, "before", 14) + text(x + 38, y0 + 18, "after", 14) + lines(x, y0 + 40, [t + " " + u], 15))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["Why? A seat says where a sound is. It does not say whose sound it is.", "And a voice that is wide in stereo does not fit on one seat."]))
    a(box(28, 1130, 280, 250, WHITE, 8) + text(168, 1160, "One seat, many guests", 17, bold=True) + bench(168, 1290, 220, "MIDDLE") + hint(96, 1290, 26, BLUE) + singer(162, 1290, r=26) + hint(240, 1290, 26, GOLD) + text(168, 1370, "The rule takes them all.", 15))
    a(box(322, 1130, 316, 250, WHITE, 8) + text(480, 1160, "One guest, many seats", 17, bold=True))
    a("".join(bench(390 + k * 90, 1290, 80) for k in range(3)) + f'<ellipse cx="480" cy="1254" rx="128" ry="34" fill="{RED}" stroke="{INK}" stroke-width="3"/>' + face(480, 1248, "oh") + text(480, 1370, "The rule leaves the edges behind.", 15))
    a(box(652, 1130, 280, 250, WHITE, 8) + text(792, 1160, "Together with another clue", 17, bold=True) + clue(724, 1296, "slow", "sad") + clue(850, 1296, "stereo", "oh") + text(786, 1264, "×", 32, bold=True)
      + lines(792, 1324, ["With the songs' own voices,", "more voice stayed than", "without it: 18 of 18 songs."], 15, 21))
    a(closing(1412, 7))
    return W, 1708, "The Middle Seat", (
        "Seven panels. 1: a program that takes the voice out of songs asks who the singer is. 2: an old hint says that in many songs the singer is in the middle, between the ears. "
        "3: a rule is made: whoever sits in the middle is the singer and has to go out. 4: in the easiest test almost no voice is left in the music, which looks like a triumph. "
        "5: part of the music has gone out as well; bass and drums on the bench are an example of who else may sit in the middle. A chart with real measurements shows the quality of the music in dB. With a live voice exactly in the middle: 0.6 before, 1.9 after, 4.6 needed. With the songs' own voices: 1.9 before, 1.3 after, 4.2 needed. "
        "6: a seat says where a sound is and not whose it is, and a voice that is wide in stereo does not fit on one seat. Together with another clue, more voice stayed than without the rule in 18 of 18 songs with their own voices. "
        "7: the sheep carries a bag marked failed out of the laboratory."), o


def witness(x, y, mood="ok", muffs=False, k=1.0):
    """The voice stem, asked what it knows about the drums. With muffs it does not hear loud hits. (x, y) is the point between its feet."""
    out = shape("M-18 -20V0h-9M18 -20V0h9") + shape("M-42 -20V-86Q-42 -118 0 -118Q42 -118 42 -86V-20Z", "#cf8a7c") + face(0, -86, mood)
    out += shape("M0 -46l-17 -9v18ZM0 -46l17 -9v18Z", INK, 2)
    if muffs:
        out += shape("M-46 -86Q-46 -132 0 -132Q46 -132 46 -86", w=7, color=TEAL) + box(-58, -100, 20, 34, TEAL, 8) + box(38, -100, 20, 34, TEAL, 8)
    else:
        out += shape("M-34 -112H34M-22 -112V-134H22V-112", "#5b6168", 4)
    return f'<g transform="translate({x} {y}) scale({k})">{out}</g>'


def drum(x, y, k=1.0):
    """(x, y) is the middle of its foot."""
    return f'<g transform="translate({x} {y}) scale({k})">' + box(-40, -58, 80, 58, GOLD, 6) + shape("M-40 -44L-20 -12L0 -44L20 -12L40 -44", w=3) + f'<ellipse cx="0" cy="-58" rx="40" ry="11" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>' + shape("M-22 -98L-6 -62M30 -100L10 -62", w=5) + "</g>"


# leak-002, whole songs: voice in the drums of two real songs, dB below the drums: plain witness, witness with muffs. Measured.
WITNESS = [("Song 1", 23.9, 92.5), ("Song 2", 25.0, 43.2)]
HITS = (0, 3, 6, 9)


def hits(x, y, even):
    """Twelve moments: loud drum hits and quiet gaps, and where the voice (red) hides."""
    out = shape(f"M{x} {y}H{x + 264}", w=3)
    for i in range(12):
        loud = i in HITS
        h, r = (74 if loud else 16), (9 if even else (22 if loud else 0))
        out += box(x + 3 + i * 22, y - h, 17, h, GOLD, 0, 2)
        if r:
            out += box(x + 3 + i * 22, y - r, 17, r, RED, 0, 2)
    return out


def story_10():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["A program has split a song into parts. But a", "little voice still hides in the drums."]))
    a(box(40, 150, 160, 130, WHITE, 8) + text(120, 306, "voice", 17, bold=True) + wave(58, 215, 128, 40, RED, 1, 15))
    a(box(270, 150, 160, 130, WHITE, 8) + text(350, 306, "drums", 17, bold=True) + drum(340, 266, 1.1) + singer(404, 268, "oh", 14) + text(406, 226, "Pst!", 15, bold=True, color=RED))
    # 2
    a(panel(486, 4, 470, 316, 2, ["How much? We ask a witness: the voice part", "of the same song. It knows its own sound."]))
    a(witness(600, 304, "ok") + bubble(664, 116, ["I know my own voice."], (610, 160)) + drum(846, 300, 1.4) + text(846, 184, "?", 30, bold=True))
    # 3
    a(panel(4, 332, 470, 336, 3, ["Can we trust it? We made a test: a voice", "from another song, hidden at a known level."]))
    a(drum(130, 618, 1.2) + singer(130, 488, "ok", 18) + shape("M130 498V534m-8 -9l8 9l8 -9", w=4, color=RED) + text(130, 646, "drums of song A", 15) + text(130, 432, "voice of song B", 15))
    a(box(262, 446, 186, 176, WHITE, 6) + text(355, 474, "THE ANSWER KEY", 15, bold=True) + shape("M276 486H434", w=2.5) + lines(355, 516, ["We know how much", "we have hidden.", "So we can check", "every answer."], 16, 26))
    # 4
    a(panel(486, 332, 470, 336, 4, ["Loud drums confuse a witness. This one", "covers its ears then. It passed every test."]))
    a(witness(594, 646, "ok", True, 1.15) + drum(706, 646, .8) + bubble(612, 448, ["I listen in the gaps."], (598, 490)))
    a(box(766, 440, 172, 200, WHITE, 6) + text(852, 468, "REPORT", 17, bold=True) + shape("M780 480H924", w=2.5))
    for i, t in enumerate(("no false alarm", "finds weak voice", "right level")):
        a(shape(f"M780 {508 + i * 30}l6 8l10 -16", w=4, color=TEAL) + text(804, 514 + i * 30, t, 14, anchor="start"))
    a(stamp(852, 610, "PASSED", TEAL, -6, 20))
    # 5
    a(panel(4, 680, 952, 352, 5, ["Then came real songs. Two witnesses, the same drums, and two very different answers."]))
    a(shape("M330 770H930", w=5) + text(616, 794, "as loud as the drums", 14))
    for i, (t, p, m) in enumerate(WITNESS):
        x = 466 + i * 300
        for dx, v, c, n in ((-52, p, "#cf8a7c", round(10 ** (p / 20))), (52, m, TEAL, round(10 ** (m / 20), -3 if m > 80 else 0 if m < 40 else -1))):
            a(shape(f"M{x + dx} 772V{770 + v * 1.85:.1f}", w=14, color=c) + shape(f"M{x + dx - 26} {770 + v * 1.85:.1f}h52", w=6) + lines(x + dx, round(770 + v * 1.85 + 22, 1), [f"{int(n):,} times", "quieter"], 14, 18, bold=True))
        a(text(x, 1018, t, 17, bold=True) + text(x - 52, 758, "plain", 14) + text(x + 52, 758, "covered", 14))
    a(witness(96, 852, "ok", False, .62) + lines(150, 806, ["plain witness", "(it listens all the time)"], 15, 21, anchor="start") + witness(96, 962, "ok", True, .62) + lines(150, 916, ["witness with", "covered ears"], 15, 21, anchor="start"))
    a(lines(36, 1000, ["Nobody knows the right answer here."], 15, anchor="start", bold=True))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["Why? We suspect that the voice hides under the loud hits. Our test had spread it", "evenly. Then the witness covers its ears at the wrong moments."]))
    for x, t, even, s in ((28, "Our test", True, "Easy to find in the gaps"), (330, "In real songs, we suspect", False, "Nothing to find in the gaps")):
        a(box(x, 1130, 288, 172, WHITE, 8) + text(x + 144, 1158, t, 17, bold=True) + hits(x + 12, 1262, even) + text(x + 144, 1288, s, 14))
    a(box(40, 1310, 22, 22, GOLD, 0, 2) + text(72, 1327, "drums", 15, anchor="start") + box(146, 1310, 22, 22, RED, 0, 2) + text(178, 1327, "voice", 15, anchor="start") + text(260, 1327, "(a sketch)", 14, anchor="start"))
    a(lines(40, 1358, ["Our own rule said: take this witness. We did not,", "and wrote down that we broke the rule."], 16, 23, anchor="start", bold=True))
    a(box(636, 1130, 300, 250, WHITE, 8) + text(786, 1158, "A new test, under the hits", 17, bold=True) + text(786, 1192, "Hidden: 32 times quieter", 16) + text(786, 1218, "Its answer: 17,000 times", 16, bold=True, color=RED) + witness(716, 1370, "sad", True, .95) + stamp(852, 1310, "FAILED", size=22))
    a(closing(1412, 7, is_open=True))
    return W, 1708, "The Witness", (
        "Seven panels. 1: a program has split a song into its parts, but a little voice still hides in the drums. 2: to find out how much, the voice part of the same song is asked as a witness. "
        "3: to test the witness, the voice of another song is hidden in the drums at a known level. 4: one witness covers its ears at the loud drum hits and listens in the gaps; it passes every test. "
        "5: a chart with real measurements. Song 1: the plain witness says the voice is 16 times quieter than the drums, the one with covered ears says 42,000 times. Song 2: 18 times and 140 times. Nobody knows the right answer here. "
        "6: a sketch of the reason: we suspect that in real songs the voice hides under the loud hits, and the test had spread it evenly. The rule fixed before said to take this witness; it was not taken, and the broken rule was written down. In a new test with the voice under the hits, 32 times quieter was hidden, and the answer was 17,000 times. "
        "7: the sheep carries a bag marked failed out of a workshop whose door is open."), o



def sieve(x, y, mood="ok", k=1.0, tag="", grains=(), drops=()):
    """A sieve. (x, y) is the middle of its bottom. grains lie in it, drops fall out of it: colours."""
    out = "".join(dot(-34 + i % 5 * 17, -80 - i // 5 * 14 - (i % 2) * 5, 8, c, 2) for i, c in enumerate(grains))
    out += shape("M-58 -72H58L44 0H-44Z", "#c99f6a") + shape("".join(f"M{-40 + i * 16} 0v9" for i in range(6)), w=3) + face(0, -46, mood) + (text(0, -10, tag, 13, bold=True) if tag else "")
    out += "".join(dot(-26 + i * 26, 28 + (i % 2) * 12, 7, c, 2) for i, c in enumerate(drops))
    return f'<g transform="translate({x} {y}) scale({k})">{out}</g>'


# stage1-011 (medians, 12 songs per set) and ceiling-001-nmf (means over singer groups): voice left in the music, minus Snip of that time, dB. Measured.
SIEVES = [("sieve 1", (6.1, 3.8)), ("sieve 2", (1.4, 5.1)), ("sieve 2, true music", (2.4, 7.1))]


def story_11():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["This program takes the voice out of songs.", "What if a simple sieve could do it?"]))
    a(robot(100, 304, "ok") + bubble(196, 114, ["Music here, voice there."], (116, 172)) + sieve(350, 262, "ok", 1.1, "", (BLUE, RED, GOLD, BLUE, GOLD, RED, BLUE, GOLD), (RED, RED, RED)))
    # 2
    a(panel(486, 4, 470, 316, 2, ["The idea: music is made of a few patterns", "that return. A voice does something new."]))
    a(text(536, 146, "music", 16, bold=True) + text(536, 246, "voice", 16, bold=True))
    for i in range(8):
        a(box(580 + i * 44, 124, 36, 36, (BLUE, GOLD)[i % 2], 4))
    a(shape("M582 244q18 -52 44 -8t40 -14q18 -34 40 12t50 -26q26 -20 38 22t44 -30q30 -14 46 20t42 -18", w=8, color=RED))
    a(text(740, 188, "the same again and again", 14) + text(740, 292, "never quite the same", 14))
    # 3
    a(panel(4, 332, 470, 336, 3, ["Sieve 1 looks for few patterns by itself.", "What does not fit should fall through."]))
    a(sieve(150, 580, "sad", 1.35, "", (BLUE, RED, GOLD, RED, BLUE, RED, GOLD, RED, BLUE, GOLD), (BLUE,)) + bubble(350, 462, ["The voice", "stays in!"], (312, 540)) + singer(300, 632, "ok", 28))
    # 4
    a(panel(486, 332, 470, 336, 4, ["Sieve 2 learns 48 patterns of this very song", "in the moments when nobody sings."]))
    a(sieve(596, 600, "ok", 1.35, "48", (BLUE, GOLD, BLUE, GOLD, BLUE)) + box(736, 430, 200, 206, WHITE, 6) + text(836, 458, "OUR HELP", 16, bold=True) + shape("M750 470H922", w=2.5)
      + lines(836, 500, ["We know the true", "voice of the test", "song. So we tell the", "sieve exactly when", "nobody sings."], 15, 25))
    # 5
    a(panel(4, 680, 952, 352, 5, ["Every sieve left more voice in the music than our program did at that time. Even the", "one that was allowed to learn its patterns from the true music of the song."]))
    y0 = 978
    a(text(40, 772, "more voice left than with our program, in dB", 15, anchor="start", bold=True) + shape(f"M40 {y0}H930", w=5) + text(46, y0 - 10, "our program = 0", 15, anchor="start"))
    for i, (t, v) in enumerate(SIEVES):
        x = 290 + i * 246
        for dx, b, c, s in ((-46, v[0], BLUE, "songs A" if i == 0 else "songs C"), (46, v[1], GOLD, "songs B" if i == 0 else "songs D")):
            a(box(x + dx - 34, round(y0 - b * 22, 1), 68, round(b * 22, 1), c, 0) + text(x + dx, round(y0 - b * 22 - 9, 1), f"+{b}", 17, bold=True) + text(x + dx, y0 + 19, s, 13))
        a(text(x, y0 + 42, t, 17, bold=True))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["Why? Sieve 1 did not get by with a few patterns, and the voice stayed in with them.", "Sieve 2 learned from the true music, and it still did not pass."]))
    a(box(28, 1130, 440, 250, WHITE, 8) + text(248, 1160, "Sieve 1: how many patterns?", 17, bold=True))
    a(text(52, 1200, "hoped for: a few", 15, anchor="start") + box(52, 1210, 14, 28, TEAL, 0) + text(52, 1270, "used: 124 of about 280", 15, anchor="start") + box(52, 1280, 392, 28, WHITE, 0) + box(52, 1280, 174, 28, RED, 0))
    a(lines(248, 1340, ["How many the true music needs,", "we did not measure."], 15, 21))
    a(box(486, 1130, 446, 250, WHITE, 8) + text(709, 1160, "Sieve 2: a test with help", 17, bold=True) + sieve(566, 1300, "sad", 1.0, "48", (BLUE, GOLD, RED, BLUE, GOLD), ()) + stamp(566, 1358, "FAILED", size=17, angle=-4))
    a(lines(778, 1204, ["We wanted to build a", "detector for the moments", "without a voice."], 15, 22) + lines(778, 1286, ["It failed with the true", "moments. A detector", "cannot know them better."], 15, 22, bold=True) + text(778, 1362, "So we did not build it.", 15))
    a(closing(1412, 7))
    return W, 1708, "The Two Sieves", (
        "Seven panels. 1: a program that takes the voice out of songs wonders if a simple sieve could do it. 2: the idea is that music is made of a few patterns that return, while a voice does something new. "
        "3: sieve 1 looks for few patterns by itself, but the voice stays in it. 4: sieve 2 learns 48 patterns of the song in the moments when nobody sings; as a help it is told exactly when that is. "
        "5: a chart with real measurements: every sieve left more voice in the music than the program did at that time. Sieve 1: 6.1 and 3.8 dB more. Sieve 2: 1.4 and 5.1 dB more. Sieve 2 that learned from the true music: 2.4 and 7.1 dB more. "
        "6: sieve 1 was to use a few patterns and used 124 of about 280, and voice stayed in with them; how many the true music needs was not measured. Sieve 2 failed even when it was told the true moments without a voice, so the detector for moments without a voice was not built. "
        "7: the sheep carries a bag marked failed out of the laboratory."), o


def meter(x, y, mood="ok", k=1.0, new=False):
    """A round meter with a needle. (x, y) is the point between its feet."""
    out = shape("M-20 -14V0h-9M20 -14V0h9") + dot(0, -58, 48, "#9cb27f" if new else "#d8d2c4", 3.5) + shape("M-30 -74A34 34 0 0 1 30 -74", w=3) + shape(f"M0 -74L{-12 if new else 20} -92", w=4, color=RED) + face(0, -56, mood)
    return f'<g transform="translate({x} {y}) scale({k})">{out}</g>'


def spectrum(x, y, w, peaks, h=60):
    """A calm line with peaks: (position 0..1, height, half width)."""
    pts = []
    for i in range(161):
        u = i / 160
        v = 14 + 5 * math.sin(u * 21) + 3 * math.sin(u * 47) + sum(p * math.exp(-((u - c) / s) ** 2) for c, p, s in peaks)
        pts.append(f"{x + u * w:.1f} {y - v:.1f}")
    return shape("M" + "L".join(pts), w=3.5) + shape(f"M{x} {y}H{x + w}", w=2.5, color=GREY)


def story_12():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["This program cares for finished songs. Some", "have a fault: a steady, metallic ring."]))
    a(wave(40, 212, 250, 58, TEAL, 3, 28) + shape("M40 126q8 -14 16 0" + "t16 0" * 15, w=3, color=RED) + text(300, 110, "ring", 16, bold=True, color=RED) + meter(386, 304, "oh", 1.15))
    # 2
    a(panel(486, 4, 470, 316, 2, ["The plan of our first meter: average a whole", "minute, then take the sharpest peak."]))
    a(spectrum(520, 288, 400, ((.18, 40, .02), (.40, 104, .012), (.66, 52, .012), (.86, 34, .02))) + bubble(690, 108, ["That one!"], (681, 156)) + text(560, 312, "low", 14) + text(890, 312, "high", 14))
    # 3
    a(panel(4, 332, 470, 336, 3, ["In one song it found a very strong peak", "and called it the worst fault."]))
    a(meter(110, 640, "ok", 1.3) + bubble(150, 446, ["Found the fault!"], (112, 506)) + box(236, 520, 212, 84, WHITE, 8) + text(342, 552, "WORST FAULT", 16, bold=True, color=RED) + text(342, 584, "2,094 hertz", 21, bold=True))
    # 4
    a(panel(486, 332, 470, 336, 4, ["But only 1 hertz away lives a note:", "a high C. Is it the fault, or the song?"]))
    a("".join(box(508 + i * 60, 520, 60, 124, GOLD if i == 3 else WHITE, 3) for i in range(7)) + "".join(box(549 + i * 60, 520, 38, 70, INK, 3) for i in (0, 1, 3, 4)) + text(718, 634, "C", 22, bold=True) + hint(718, 517, 21, GOLD, "sad") + bubble(718, 430, ["Maybe that was me?"], (718, 468)))
    # 5
    a(panel(4, 680, 952, 352, 5, ["Why? In an average over a minute, a long note and a fault can look alike. The", "difference is in the shape, and in what happens over time."]))
    for x, t in ((28, "a note"), (330, "a fault"), (632, "one average of it all")):
        a(box(x, 768, 292, 210, WHITE, 8) + text(x + 146, 794, t, 17, bold=True))
    a(spectrum(50, 900, 248, ((.45, 78, .012),)) + shape("M50 936h44M128 936h26M192 936h70", w=7, color=GOLD) + text(174, 966, "thin, comes and goes", 14))
    a(spectrum(352, 900, 248, ((.45, 48, .09),)) + shape("M352 936h248", w=7, color=RED) + text(476, 966, "wide, colours everything", 14))
    a(spectrum(654, 936, 248, ((.30, 78, .014), (.72, 62, .05))) + text(728, 838, "?", 24, bold=True) + text(833, 848, "?", 24, bold=True) + text(778, 966, "which one is the fault?", 14) + text(480, 1010, "(a sketch)", 14))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["So we made songs with a known answer: some without a fault, some with one that we", "had put in (6 dB). The old meter against a new one that watches shape and time."]))
    a(meter(330, 1236, "sad", .82) + text(330, 1258, "old meter", 15, bold=True) + meter(480, 1236, "ok", .82, True) + text(480, 1258, "new meter", 15, bold=True))
    for i, (t, p, q) in enumerate((("false alarm, no fault there", "12 of 12", "0 of 12"), ("added and found, clean songs", "4 of 36", "32 of 36"), ("added and found, real songs", "0 of 30", "22 of 30"))):
        y = 1292 + i * 34
        a(text(28, y, t, 15, anchor="start") + text(330, y, p, 18, bold=True, color=RED) + text(480, y, q, 18, bold=True, color=TEAL) + shape(f"M28 {y + 11}H548", w=1.5, color=GREY))
    a(box(580, 1130, 352, 250, WHITE, 8) + lines(756, 1162, ["Our program had already", "trusted this kind of meter."], 16, 23, bold=True) + "".join(box(624 + i * 44, 1236, 36, 72, WHITE, 3) for i in range(6)) + box(712, 1286, 36, 22, GOLD, 3) + scissors(730, 1262, 0)
      + lines(756, 1340, ["In 6 of 6 clean test songs it", "cut a note by 8 to 10 dB."], 16, 23))
    a(closing(1412, 7, is_open=True))
    return W, 1708, "Fault or C7?", (
        "Seven panels. 1: a program that cares for finished songs hunts for a fault, a steady metallic ring. 2: the first meter averages a whole minute and takes the sharpest peak. 3: it calls a peak at 2,094 hertz the worst fault of a song. "
        "4: only 1 hertz away is a note, a high C, and the note asks: maybe that was me? 5: sketches: a note is thin and comes and goes; a fault is wide and colours everything; in one average they can look alike. "
        "6: in test songs with a known answer the old meter raised a false alarm in 12 of 12 songs without a fault, the new one in none. Of faults put in at 6 dB the old one found 4 of 36, the new one 32 of 36; of faults added to real songs 0 and 22 of 30. The program had already trusted this kind of meter and cut a note by 8 to 10 dB in 6 of 6 clean test songs. "
        "7: the sheep carries a bag marked failed out of a workshop whose door is open."), o


def hum(x, y, w, seed, dash="", color=RED, sw=5):
    """A sung line. Another seed gives a slightly different one."""
    pts = [f"{x + i * w / 60:.1f} {y - 22 * math.sin(i * .21) - 9 * math.sin(i * .47 + seed) - 7 * math.sin(seed * 3 + i * .1):.1f}" for i in range(61)]
    return f'<path d="M{"L".join(pts)}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"


def hill(x, y, w, h, color, dash=""):
    """A bell curve on the ground line. (x, y) is the middle of its foot."""
    pts = [f"{x + (i - 20) * w / 40:.1f} {y - h * math.exp(-((i - 20) / 8) ** 2):.1f}" for i in range(41)]
    return f'<path d="M{"L".join(pts)}Z" fill="{color}" fill-opacity=".45" stroke="{INK}" stroke-width="3"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"


# stage1-012: energy-weighted AUC of the spread between repeats, times 100. Measured.
CHORUS = [("12 songs", 66.7), ("6 later songs", 70.0), ("12 songs", 62.7), ("5 later songs", 60.6)]


def story_13():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["This program takes the voice out of songs.", "One old hint: music repeats itself."]))
    a(robot(100, 304, "ok") + bubble(150, 122, ["Again? Music!"], (112, 172)))
    for i in range(6):
        a(box(196 + i * 43, 214, 36, 36, (BLUE, GOLD)[i % 2], 4) + text(214 + i * 43, 239, "AB"[i % 2], 18, bold=True))
    a(text(322, 280, "the same again and again", 15))
    # 2
    a(panel(486, 4, 470, 316, 2, ["But the singer comes back as well. In every", "chorus: the same words, the same tune."]))
    for i in range(3):
        a(singer(672 + i * 104, 274, "ok", 30) + text(672 + i * 104, 304, f"chorus {i + 1}", 14) + text(672 + i * 104, 194, "la la la", 15, bold=True))
    a(robot(556, 304, "oh") + bubble(618, 122, ["Again? Music!"], (570, 172)))
    # 3
    a(panel(4, 332, 470, 336, 3, ["Our idea: a machine repeats exactly. But", "nobody sings a line twice in the same way."]))
    a(text(28, 440, "a machine, three times", 15, anchor="start", bold=True) + shape("M40 510h50v-34h50v52h50v-34h50v34h50v-52h50v34h50v16h42", w=7, color=BLUE))
    a(text(28, 564, "a singer, three times", 15, anchor="start", bold=True) + hum(40, 612, 392, 0) + hum(40, 612, 392, 1.6, "14 9", GOLD) + hum(40, 612, 392, 3.4, "3 9", INK, 4) + text(436, 440, "(a sketch)", 13, anchor="end"))
    # 4
    a(panel(486, 332, 470, 336, 4, ["So we built a meter for the difference. On a", "small loop of our own, it worked."]))
    a(meter(590, 640, "ok", 1.3, True) + bubble(610, 448, ["I can see it!"], (592, 508)))
    a(box(706, 440, 228, 88, WHITE, 6) + text(820, 470, "repeats exactly", 16) + text(820, 506, "difference 0.0", 18, bold=True))
    a(box(706, 544, 228, 88, WHITE, 6) + text(820, 574, "moves a little each time", 16) + text(820, 610, "difference 2.7", 18, bold=True))
    # 5
    a(panel(4, 680, 952, 352, 5, ["Then came songs, and a quiz: one bit of voice, one bit of music. Which is the voice?", "A coin is right 50 times in 100. We needed 75."]))
    y0, k = 962, 6.4
    a(shape(f"M40 {y0}H660", w=5) + text(46, y0 - 10, "coin: 50", 15, anchor="start", bold=True))
    a(f'<path d="M40 {y0 - 25 * k:.1f}H660" stroke="{INK}" stroke-width="4" stroke-dasharray="12 8" fill="none"/>' + text(46, y0 - 25 * k - 10, "needed: 75", 15, anchor="start", bold=True))
    for i, (t, v) in enumerate(CHORUS):
        x = 190 + i * 112 + (i // 2) * 50
        a(box(x - 38, round(y0 - (v - 50) * k, 1), 76, round((v - 50) * k, 1), BLUE if i < 2 else GOLD, 0) + text(x, round(y0 - (v - 50) * k - 9, 1), f"{v:.0f}", 18, bold=True) + text(x, y0 + 20, t, 13))
    a(text(246, y0 + 46, "a live voice", 16, bold=True) + text(520, y0 + 46, "the songs' own voices", 16, bold=True))
    a(meter(800, 1006, "sad", 1.3, True) + bubble(800, 804, ["It leans the right way.", "But it is only a little", "better than a coin."], (800, 874)))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["Why? Voice and music overlap too much. With the songs' own voices, the music varied more", "than the voice in about 37 of 100 comparisons (loud sounds count more)."]))
    a(box(28, 1130, 290, 250, WHITE, 8) + text(173, 1160, "What we had hoped", 17, bold=True) + hill(106, 1310, 130, 110, BLUE) + hill(242, 1310, 130, 110, RED, "9 6") + shape("M44 1310H302", w=3) + text(106, 1336, "music", 15) + text(242, 1336, "voice", 15) + text(173, 1366, "difference between repeats", 14))
    a(box(334, 1130, 290, 250, WHITE, 8) + text(479, 1160, "What we got", 17, bold=True) + hill(473, 1310, 190, 100, BLUE) + hill(485, 1310, 190, 100, RED, "9 6") + shape("M350 1310H608", w=3) + text(479, 1336, "music and voice", 15) + text(479, 1366, "(both are sketches)", 14))
    a(box(640, 1130, 292, 250, WHITE, 8) + text(786, 1160, "One song: 36 of 100", 17, bold=True) + "".join(singer(706 + i * 76, 1262, "ok", 24) for i in range(3))
      + lines(786, 1292, ["Worse than a coin. Here the voice", "tended to vary less than the music.", "Was its chorus almost a copy?", "We suspect it. We did not check."], 14, 23))
    a(closing(1412, 7))
    return W, 1708, "The Chorus That Came Back", (
        "Seven panels. 1: a program that takes the voice out of songs uses an old hint: music repeats itself. 2: but the singer comes back in every chorus with the same words and the same tune, and is taken for music. "
        "3: a sketch of the idea: a machine repeats exactly, while a singer never sings a line twice in quite the same way. 4: a meter for the difference works on a small loop made by us: 0.0 for exact repeats, 2.7 for a tone that moves each time. "
        "5: a chart with real measurements. How often does the meter tell a bit of voice from a bit of music, in 100 pairs? A coin gets 50, needed were 75. With a live voice 67 and 70, with the songs' own voices 63 and 61. "
        "6: voice and music overlap too much: with the songs' own voices the music varied more than the voice in about 37 of 100 comparisons, in which loud sounds count more. Two sketches show two hills far apart, as hoped, and two hills that lie almost on top of each other, as we got them. In one song the meter was right in only 36 of 100 pairs, worse than a coin, because the voice tended to vary less than the music; perhaps its chorus was almost a copy, but this was not checked. "
        "7: the sheep carries a bag marked failed out of the laboratory."), o


# v02-holdout: pieces with an alarm and no known wave, old and new version. Measured; the split comes from holdout_comparison.csv.
ALARMS = [("all 11 recordings", "4,277 pieces", 69, 110), ("Hanford, half an hour", "422 pieces", 26, 65), ("the ten others", "3,855 pieces", 43, 45)]


def story_14():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["This program listens for unusual signals. We", "made a new version: it listens in three ways."]))
    a(ear(120, 278, "ok", 1.0) + text(120, 306, "old", 17, bold=True) + ear(330, 278, "ok", 1.0, horns=3) + text(330, 306, "new", 17, bold=True))
    # 2
    a(panel(486, 4, 470, 316, 2, ["Four real waves from space had waited in a", "closed box. It may be opened only once."]))
    a(box(614, 160, 214, 134, "#c99f6a", 4) + shape("M614 196H828", w=4) + stamp(721, 236, "OPEN ONCE", angle=-4, size=22) + text(721, 282, "4 waves", 16, bold=True))
    a(box(700, 176, 42, 36, GOLD, 5) + shape("M708 176V162a13 13 0 0 1 26 0V176", w=5) + ear(894, 294, "ok", .6, horns=3) + ear(544, 294, "ok", .6))
    # 3
    a(panel(4, 332, 470, 336, 3, ["First, recordings that we knew. No known", "wave in them, and both were equally calm."]))
    for x, h, t, n in ((124, 1, "old", 36), (346, 3, "new", 37)):
        a(ear(x, 566, "ok", .88, horns=h) + text(x, 594, t, 17, bold=True) + text(x, 624, f"{n} alarms", 17, bold=True) + text(x, 648, "in 6,412 pieces", 15))
    # 4
    a(panel(486, 332, 470, 336, 4, ["Then we opened the box. The old one found", "one wave of four. The new one found two!"]))
    for r, (t, hit) in enumerate((("old", (1,)), ("new", (1, 3)))):
        y = 478 + r * 104
        a(text(522, y + 7, t, 18, bold=True))
        for i in range(4):
            x = 582 + i * 64
            a(box(x - 27, y - 34, 54, 68, WHITE, 6) + (shape(f"M{x - 16} {y + 2}l11 13l21 -30", w=7, color=TEAL) if i in hit else shape(f"M{x - 12} {y}h24", w=5, color=GREY)))
    a(ear(878, 640, "ok", .75, horns=3) + bubble(880, 458, ["Twice as", "many!"], (878, 510)))
    # 5
    a(panel(4, 680, 952, 352, 5, ["But how often did they cry out when no known wave was there? The new one did it more", "often. And nearly all of the difference came from one place, in one half hour."]))
    y0, k = 968, 1.3
    a(shape(f"M40 {y0}H640", w=5) + text(40, 780, "pieces with an alarm", 15, anchor="start", bold=True))
    for i, (t, u, p, q) in enumerate(ALARMS):
        x = 132 + i * 206
        for dx, v, c, s in ((-36, p, GREY, "old"), (36, q, TEAL, "new")):
            a(box(x + dx - 30, round(y0 - v * k, 1), 60, round(v * k, 1), c, 0) + text(x + dx, round(y0 - v * k - 8, 1), str(v), 17, bold=True) + text(x + dx, y0 + 18, s, 14))
        a(text(x, y0 + 38, t, 14, bold=True) + text(x, y0 + 56, u, 13))
    a(ear(792, 1014, "oh", 1.0, horns=3) + bubble(792, 798, ["Alarm! Alarm!", "Alarm! Alarm!"], (792, 842), 17))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["Why? The bar for an alarm was learned from earlier noise. In Hanford it no longer fitted.", "Perhaps the noise had changed. Our test did not prove it."]))
    a(box(28, 1130, 300, 250, WHITE, 8) + text(178, 1160, "What we suspect", 17, bold=True) + wave(46, 1262, 130, 26, GREY, 5, 18) + wave(182, 1262, 130, 66, GREY, 2, 18))
    a(shape("M44 1226H314", w=6, color=TEAL) + f'<path d="M178 1186V1330" stroke="{INK}" stroke-width="3" stroke-dasharray="7 6"/>' + text(108, 1216, "the bar", 14, bold=True) + text(108, 1348, "learned here", 14) + text(246, 1348, "used here", 14) + text(178, 1370, "(a sketch)", 13))
    a(box(344, 1130, 280, 250, WHITE, 8) + text(484, 1160, "Loud is not watchful", 17, bold=True) + ear(422, 1366, "oh", .8, horns=3) + lines(556, 1208, ["In that half", "hour: 65", "alarms. But", "the wave of", "that hour it", "did not find", "there."], 15, 23))
    a(box(640, 1130, 292, 250, WHITE, 8) + text(786, 1160, "A rule from before", 17, bold=True) + lines(786, 1188, ["Test signals of our own,", "with a rising pitch"], 15, 21) + text(660, 1248, "it may lose", 15, anchor="start") + text(912, 1248, "2 in 100", 17, anchor="end", bold=True)
      + text(660, 1278, "it lost", 15, anchor="start") + text(912, 1278, "3.5 in 100", 17, anchor="end", bold=True) + shape("M660 1257H912M660 1287H912", w=1.5, color=GREY) + stamp(786, 1324, "NOT PASSED", size=18, angle=-4) + text(786, 1368, "It did not replace the old one.", 14))
    a(closing(1412, 7, is_open=True))
    return W, 1708, "Two of Four", (
        "Seven panels. 1: a small listener with a horn listens for unusual signals; its new version has three horns and listens in three ways. 2: four real waves from space have waited in a closed box that may be opened only once. "
        "3: on known recordings without a known wave both are equally calm: 36 and 37 alarms in 6,412 pieces. 4: then the box is opened. The old one finds one wave of four, the new one two. "
        "5: a chart with real measurements: pieces with an alarm where no known wave was. All recordings: old 69, new 110 of 4,277. The Hanford detector in one half hour: 26 and 65 of 422. The ten other recordings: 43 and 45 of 3,855. "
        "6: the bar for an alarm was learned from earlier noise and no longer fitted; a sketch shows our suspicion that the noise had changed, which the test did not prove. In that half hour the new version raised 65 alarms and did not find the wave of that hour there. A rule from before allowed a loss of 2 in 100 on our own test signals with a rising pitch; the new version lost 3.5. It did not replace the old one. "
        "7: the sheep carries a bag marked failed out of a workshop whose door is open."), o


def synth(x, y, mood="ok", k=1.0, costume=False):
    """A small synthesizer; with a costume it wears a sheet and holds a microphone. (x, y) is the point between its feet."""
    if costume:
        out = shape("M-34 -10V0h-9M34 -10V0h9", w=4) + box(-52, -44, 104, 36, BLUE, 5) + box(-46, -28, 92, 17, WHITE, 2, 2.5) + shape("M-31 -28V-11M-16 -28V-11M-1 -28V-11M14 -28V-11M29 -28V-11", w=2)
        out += shape("M-60 -34Q-54 -122 0 -128Q54 -122 60 -34l-20 -9l-20 11l-20 -11l-20 11l-20 -11Z", WHITE, 3.5) + face(0, -86, mood)
        out += shape("M54 -40l14 -16", w=5) + dot(72, -62, 10, GREY, 3)
    else:
        out = shape("M-34 -20V0h-9M34 -20V0h9", w=4) + box(-52, -84, 104, 66, BLUE, 6) + face(0, -66, mood) + box(-46, -38, 92, 18, WHITE, 2, 2.5) + shape("M-31 -38V-20M-16 -38V-20M-1 -38V-20M14 -38V-20M29 -38V-20", w=2)
    return f'<g transform="translate({x} {y}) scale({k})">{out}</g>'


def hat(x, y, k=1.0, mood="ok"):
    """A hi-hat with a face. (x, y) is the middle of its foot."""
    return (f'<g transform="translate({x} {y}) scale({k})">' + shape("M0 -96V0M0 -20L-22 0M0 -20L22 0", w=4) + shape("M-46 -78Q0 -66 46 -78Q0 -58 -46 -78Z", GOLD)
            + shape("M-46 -84Q0 -104 46 -84Q0 -74 -46 -84Z", GOLD) + dot(0, -46, 21, WHITE, 3) + face(0, -50, mood, 8) + "</g>")


# stage1-005: true and measured slope of four tones, dB per octave. Measured.
COSTUME = [("like a voice", 4, "4.0"), ("the same, with quiet noise", 4, "4.0"), ("like a synth", 13, "12.8"), ("the same, with quiet noise", 13, "3.9")]


def story_15():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["This program takes the voice out of songs.", "But voice and synth share the same notes."]))
    a(singer(92, 292, "ok", 34) + synth(230, 292, "ok", 1.05) + text(92, 194, "laaa", 17, bold=True) + text(230, 194, "laaa", 17, bold=True))
    a(robot(392, 304, "oh") + bubble(372, 120, ["Who was that?"], (392, 172)))
    # 2
    a(panel(486, 4, 470, 316, 2, ["Our idea: listen higher up. A voice hisses", "and breathes. A synth gets dark there."]))
    a(shape("M520 278V96M520 278H820", w=3) + text(670, 304, "higher sounds", 14) + text(528, 92, "loud", 14, anchor="start"))
    a(shape("M524 122L812 168", w=6, color=RED) + f'<path d="M524 122L734 272" stroke="{BLUE}" stroke-width="6" stroke-dasharray="14 9" fill="none"/>')
    a(text(696, 128, "voice", 16, anchor="start", bold=True) + text(590, 238, "synth", 16, anchor="end", bold=True) + singer(866, 184, "ok", 24) + synth(872, 284, "sad", .7) + text(812, 90, "(a sketch)", 13))
    # 3
    a(panel(4, 332, 470, 336, 3, ["Before the first song, we tested the meter", "on four tones of our own."]))
    a(text(302, 432, "true", 15, bold=True) + text(388, 432, "meter says", 15, bold=True) + text(28, 432, "loss per octave, in dB", 14, anchor="start"))
    for i, (t, u, v) in enumerate(COSTUME):
        y = 472 + i * 40
        a(text(28, y, t, 15, anchor="start", bold=i == 3) + text(302, y, str(u), 18) + text(388, y, v, 18, bold=True) + shape(f"M28 {y + 13}H444", w=1.5, color=GREY))
    a(f'<ellipse cx="388" cy="586" rx="38" ry="19" fill="none" stroke="{RED}" stroke-width="4"/>' + stamp(236, 640, "NOT PASSED", size=19, angle=-3))
    # 4
    a(panel(486, 332, 470, 336, 4, ["A little quiet noise was enough. And the", "synth looked just like a singer."]))
    a(synth(622, 646, "ok", 1.35, True) + meter(842, 646, "ok", 1.25) + bubble(826, 454, ["Good evening,", "dear singer!"], (842, 512)) + text(596, 446, "sss...", 20, bold=True))
    # 5
    a(panel(4, 680, 952, 352, 5, ["Why? The dark tone soon sinks below the noise. From there on, the meter measures the noise,", "not the tone. And noise does not get darker."]))
    a(shape("M44 992V764M44 992H560", w=3) + text(302, 1016, "higher sounds", 14) + text(52, 762, "loud", 14, anchor="start") + text(560, 762, "(a sketch)", 13, anchor="end"))
    a(f'<rect x="46" y="914" width="512" height="76" fill="{GREY}" fill-opacity=".45"/>' + shape("M46 914" + "".join(f"L{46 + i * 16} {914 + (6 if i % 2 else -5)}" for i in range(1, 33)), w=3) + text(420, 962, "quiet noise", 17, bold=True))
    a(f'<path d="M60 782L256 988" stroke="{BLUE}" stroke-width="7" stroke-dasharray="14 9" fill="none"/>' + text(56, 890, "the tone", 15, anchor="start", bold=True))
    a(shape("M60 836L556 904", w=5, color=RED) + text(558, 838, "the line that the meter draws", 15, anchor="end", bold=True))
    a(box(588, 760, 344, 254, WHITE, 8) + text(760, 790, "Songs: voice or instrument?", 17, bold=True) + shape("M612 960H908", w=4))
    for x, v, t, c in ((676, 50, "a coin", GREY), (806, 47, "our meter", TEAL)):
        a(box(x - 42, 960 - v * 2.4, 84, v * 2.4, c, 0) + text(x, round(960 - v * 2.4 - 9, 1), str(v), 19, bold=True) + text(x, 982, t, 15))
    a(text(760, 1004, "right answers in 100", 14))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["Second try: consonants against drums. An \u201cs\u201d is noise, and a cymbal is noise too.", "We used seven clues together."]))
    a(box(28, 1130, 270, 250, WHITE, 8) + text(163, 1160, "Who is hissing?", 17, bold=True) + singer(92, 1354, "ok", 32) + hat(226, 1360, 1.05) + text(92, 1240, "sss", 20, bold=True) + text(226, 1220, "tss", 20, bold=True))
    a(box(314, 1130, 300, 250, WHITE, 8) + text(464, 1160, "Better than a coin ...", 17, bold=True) + shape("M334 1338H594", w=4))
    for x, v, t, c in ((382, 50, "a coin", GREY), (464, 70, "our clues", TEAL), (546, 80, "needed", WHITE)):
        a(box(x - 32, 1338 - v * 1.7, 64, v * 1.7, c, 0) + text(x, round(1338 - v * 1.7 - 8, 1), str(v), 18, bold=True) + text(x, 1360, t, 14))
    a(box(630, 1130, 302, 250, WHITE, 8) + text(781, 1160, "... and still worse scissors", 17, bold=True) + scissors(690, 1236, 24).replace("translate(690 1236)", "translate(690 1236) scale(1.5)")
      + lines(836, 1206, ["In the high range,", "the voice left in", "the music got", "worse by 2.9 dB."], 15, 22) + lines(781, 1318, ["In the end, loud pieces count", "more. Did we fail on those?", "We suspect it. We did not test it."], 14, 22))
    a(closing(1412, 7))
    return W, 1708, "The Noise Costume", (
        "Seven panels. 1: a program that takes the voice out of songs cannot tell a singer from a synthesizer, because they share the same notes. 2: a sketch of the idea: towards higher sounds the voice gets quieter slowly, because it hisses and breathes, and the synthesizer quickly. "
        "3: a table with real measurements on four tones made by us. Like a voice: true loss 4 dB per octave, measured 4.0, with quiet noise also 4.0. Like a synthesizer: true loss 13, measured 12.8, but with quiet noise 3.9. Not passed. 4: the synthesizer wears a white sheet, holds a microphone and hisses; the meter greets it as a singer. "
        "5: a sketch shows why: the dark tone soon sinks below the quiet noise, and from there on the meter measures the noise. Beside it a chart with real measurements: voice or instrument? In songs the meter is right in 47 of 100, a coin in 50. "
        "6: a second try with consonants against drums, because both are noise. Seven clues together are right in 70 of 100, a coin in 50, needed were 80. Used for the separation they made the voice left in the high range of the music worse by 2.9 dB. Loud pieces count more in the end; we suspect that the clues failed on those, but did not test it. "
        "7: the sheep carries a bag marked failed out of the laboratory."), o


# bands-001: wrong answers in 100, one curve and three curves added; the better of two methods each. Measured.
HABITS = [("as first written", "", 6.6, 1.9, "1,920"), ("habit 1", "taken out", 4.9, 2.2, "1,840"), ("habits 1 and 2", "taken out", 4.5, 4.3, "1,760")]


def ticks(x, y, w, n, first=1):
    """A row of hits; every first-th one is louder."""
    return "".join(box(round(x + i * w / n, 1), y - (34 if i % first == 0 else 18), 9, 34 if i % first == 0 else 18, GOLD, 0, 2) for i in range(n)) + shape(f"M{x - 4} {y}H{x + w}", w=2.5)


def story_16():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["This program taps along to music, but at", "times only half as fast, or twice as fast."]))
    a(ear(116, 296, "ok", 1.15) + drum(400, 304, .55) + text(320, 122, "the beat", 15, bold=True) + text(320, 204, "the program", 15, bold=True))
    a("".join(dot(222 + i * 28, 146, 8, INK) for i in range(8)) + "".join(dot(222 + i * 56, 226, 8, WHITE, 4) for i in range(4)))
    # 2
    a(panel(486, 4, 470, 316, 2, ["Our idea: do not listen to the whole kit at", "once. Listen to low, middle and high apart."]))
    a(drum(572, 262, 1.15) + drum(722, 262, .8) + hat(868, 262, 1.1) + text(572, 296, "low", 17, bold=True) + text(722, 296, "middle", 17, bold=True) + text(868, 296, "high", 17, bold=True))
    a(text(572, 122, "boom", 18, bold=True) + text(722, 122, "tak", 18, bold=True) + text(868, 122, "tss", 18, bold=True))
    # 3
    a(panel(4, 332, 470, 336, 3, ["To know the right answer, we built our own", "drummer. It played 1,920 little pieces."]))
    a(robot(132, 640, "ok") + drum(262, 640, 1.0) + hat(380, 640, 1.15) + bubble(172, 446, ["Boom tss tak tss!"], (132, 504)))
    # 4
    a(panel(486, 332, 470, 336, 4, ["It worked! Wrong answers fell from about", "7 in 100 to about 2."]))
    a(ear(596, 646, "ok", 1.05, horns=3) + bubble(812, 452, ["Low, middle, high:", "now I hear the beat!"], (694, 530)) + box(782, 540, 148, 92, WHITE, 6) + text(856, 570, "right answers", 15) + text(856, 610, "98 in 100", 20, bold=True))
    # 5
    a(panel(4, 680, 952, 352, 5, ["But we had built the drummer, and it had two habits. We took them out. Then the better of", "our two methods gained nothing. The weaker one still did, but it only caught up."]))
    y0, k = 932, 18
    a(text(40, 776, "wrong answers in 100, best score (fewer is better)", 15, anchor="start", bold=True) + shape(f"M40 {y0}H660", w=5))
    for i, (t, u, p, q, n) in enumerate(HABITS):
        x = 138 + i * 208
        for dx, v, c in ((-36, p, GREY), (36, q, TEAL)):
            a(box(x + dx - 32, round(y0 - v * k, 1), 64, round(v * k, 1), c, 0) + text(x + dx, round(y0 - v * k - 8, 1), f"{v}", 17, bold=True) + text(x + dx, y0 + 18, "whole" if dx < 0 else "apart", 13))
        a(text(x, y0 + 36, t, 14, bold=True) + text(x, y0 + 52, u, 14, bold=True) + text(x, y0 + 70, f"{n} pieces", 13))
    a(text(40, 1023, "Pieces that sound the same with both beats were left out.", 13, anchor="start"))
    a(ear(744, 1010, "sad", .84, horns=3) + robot(882, 1010, "oh") + bubble(822, 800, ["Did I say too much?"], (882, 878)))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["The high drum had given the answer away, twice. And a second improvement of that day", "did not hold up on new sounds."]))
    a(box(28, 1130, 290, 250, WHITE, 8) + text(173, 1160, "Habit 1", 17, bold=True) + ticks(66, 1238, 228, 12, 4) + "".join(text(71 + i * 76, 1260, "beat", 14, bold=True) for i in range(3)) + lines(173, 1302, ["On every beat, the high", "drum was a bit louder."], 15, 23))
    a(box(334, 1130, 290, 250, WHITE, 8) + text(479, 1160, "Habit 2", 17, bold=True) + ticks(394, 1206, 208, 4) + ticks(394, 1262, 208, 16) + text(346, 1202, "slow", 14, anchor="start") + text(346, 1258, "fast", 14, anchor="start")
      + lines(479, 1294, ["The widest gaps came only with", "the slow beat, the narrowest only", "with the fast one. No need", "to look for the beat."], 14, 22))
    a(box(640, 1130, 292, 250, WHITE, 8) + text(786, 1160, "The other improvement", 17, bold=True) + text(850, 1190, "before", 13, bold=True) + text(902, 1190, "after", 13, bold=True) + text(656, 1218, "sounds we knew", 15, anchor="start") + text(656, 1238, "(520)", 13, anchor="start") + text(850, 1222, "505", 18, bold=True) + text(902, 1222, "510", 18, bold=True)
      + shape("M656 1250H918M656 1304H918", w=1.5, color=GREY) + text(656, 1274, "new sounds", 15, anchor="start") + text(656, 1294, "(200)", 13, anchor="start") + text(850, 1278, "188", 18, bold=True) + text(902, 1278, "188", 18, bold=True) + lines(786, 1332, ["Five more right answers.", "On new sounds: none."], 15, 23))
    a(closing(1412, 7, is_open=True))
    return W, 1708, "The Better Beat", (
        "Seven panels. 1: a small listener taps along to a drum, but only on every second beat. 2: the idea: listen to the low, middle and high drums apart. 3: a robot drummer, built by us so that the right answer is known, plays 1,920 little pieces. "
        "4: it works: wrong answers fall from about 7 in 100 to about 2, and the listener with three horns is proud. "
        "5: a chart with real measurements, wrong answers in 100, listening to the whole and to the drums apart. As first written: 6.6 and 1.9. With habit 1 of our drummer taken out: 4.9 and 2.2. With both habits taken out: 4.5 and 4.3. The scored pieces are 1,920, 1,840 and 1,760, because pieces that sound the same with both beats were left out. The better of two methods gained nothing any more; the weaker one still did, but only caught up. "
        "6: the habits: the high drum was louder on every beat, and its widest gaps came only with the slow beat, its narrowest only with the fast one. Another improvement of that day gave 510 instead of 505 right answers on 520 sounds that we knew, and 188 against 188 on 200 new ones. "
        "7: the sheep carries a bag marked failed out of a workshop whose door is open."), o


def stats(x, y, w, h, title, rows):
    """A white box with a title; rows are drawn by the caller."""
    return box(x, y, w, h, WHITE, 8) + text(x + w / 2, y + 30, title, 17, bold=True) + rows


def guitar(x, y, mood="ok", k=1.0):
    """(x, y) is the middle of its foot."""
    out = box(-5, -138, 10, 62, "#7a5638", 2) + box(-10, -152, 20, 18, "#7a5638", 3) + shape("M0 -88C-30 -88 -30 -62 -24 -56C-44 -48 -46 0 0 0C46 0 44 -48 24 -56C30 -62 30 -88 0 -88Z", GOLD, 3.5)
    return f'<g transform="translate({x} {y}) scale({k})">' + out + face(0, -38, mood) + "</g>"


def suspects(x, y, w, n, mood="sad"):
    """Backing singers in a line-up. (x, y) is the left end of the floor."""
    out = "".join(shape(f"M{x} {y - d}H{x + w}", w=2, color=GREY) for d in (40, 70, 100))
    for i in range(n):
        cx = x + w * (i + .5) / n - 6
        out += singer(cx, y, mood, 28) + box(cx - 18, y - 20, 36, 22, WHITE, 2, 2.5) + text(cx, y - 4, str(i + 1), 15, bold=True)
    return out


def story_17():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["The program took the voice out of a song.", "But a quiet voice was still in the music."]))
    a(robot(96, 304, "oh") + bubble(120, 124, ["That was not me!"], (100, 170)) + box(206, 196, 150, 84, BLUE, 8) + text(281, 226, "the music", 17, bold=True) + text(281, 260, "la la la", 15) + ear(400, 300, "oh", .72))
    # 2
    a(panel(486, 4, 470, 316, 2, ["Our first suspects: the backing singers.", "They are quiet, and they stand at the sides."]))
    a(suspects(506, 290, 430, 3))
    # 3
    a(panel(4, 332, 470, 336, 3, ["So we measured in 18 songs how much of", "each voice had stayed in the music."]))
    a(shape("M54 604H424", w=5) + text(239, 432, "share that stayed (middle value)", 15, bold=True))
    for x, v, t, c in ((154, .31, "lead singer", RED), (324, .26, "backing singers", GOLD)):
        a(box(x - 50, 604 - v * 440, 100, v * 440, c, 0) + text(x, round(604 - v * 440 - 9), f"{v}", 19, bold=True) + text(x, 630, t, 16))
    a(text(239, 656, "0 = nothing left, 1 = all of it", 13))
    # 4
    a(panel(486, 332, 470, 336, 4, ["No difference to speak of. Most of what", "was left came from the lead singer."]))
    a(suspects(500, 646, 250, 3, "ok") + stamp(624, 466, "FREE TO GO", TEAL, -5, 23) + singer(850, 646, "oh", 44) + bubble(842, 484, ["Me?"], (846, 536), 18))
    # 5
    a(panel(4, 680, 952, 352, 5, ["The second suspect: a guitar that comes in while a voice holds a note. We compared with", "moments when nothing comes in. Nine groups of songs, and no agreement."]))
    a(text(340, 786, "After the entry, the voice lost ...", 17, bold=True))
    for x, n, t, u, d, c in ((40, 2, "clearly", "more", 1, RED), (180, 1, "more, but", "not counted*", 1, GREY), (322, 2, "a little", "more", 0, GREY), (464, 4, "less", "", -1, TEAL)):
        w = 128 if n < 4 else 176
        a(box(x, 806, w, 172, WHITE, 8) + text(x + w / 2, 926, t, 15, bold=True) + text(x + w / 2, 946, u, 15, bold=True) + text(x + w / 2, 968, f"{n} group{'s' * (n > 1)}", 14))
        for i in range(n):
            cx = x + w / 2 + (i - (n - 1) / 2) * 38
            a(shape(f"M{cx} 834V894" + (f"M{cx - 12} 848L{cx} 832L{cx + 12} 848" if d >= 0 else f"M{cx - 12} 880L{cx} 896L{cx + 12} 880") if d else f"M{cx} 868V894M{cx - 9} 878L{cx} 866L{cx + 9} 878", w=7 if d else 5, color=c))
    a(text(40, 1010, "* the blind test showed the same", 14, anchor="start"))
    a(singer(746, 1006, "ok", 34) + text(740, 916, "laaaaaaa", 16, bold=True) + guitar(878, 1008, "oh", 1.05) + bubble(832, 790, ["I only came in!"], (876, 842)))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["It sounded so convincing. But two questions were missing: is it really worse there? And how", "much of the whole damage lies there?"]))
    a(stats(28, 1130, 290, 250, "Two of nine", lines(173, 1196, ["Only two groups lost clearly", "more when something came in.", "Four groups lost less.", "", "We had asked for nine."], 15, 25)))
    dots = "".join(dot(360 + i % 20 * 12.6, 1186 + i // 20 * 20, 4.6, RED if i < 2 else WHITE, 3 if i < 2 else 1.5) for i in range(100))
    a(stats(334, 1130, 290, 250, "2 of 100", dots + lines(479, 1306, ["Of 100 parts of lost voice,", "only 2 were at such moments."], 15, 23) + text(479, 1364, "(rounded)", 13)))
    a(stats(640, 1130, 292, 250, "One trace", lines(786, 1196, ["Backing voices that repeated", "with the music stayed more.", "", "We had not asked for that. So", "it is a hint and not a proof.", "Story 13 follows it."], 15, 25)))
    a(closing(1412, 7))
    return W, 1708, "The Wrong Suspects", (
        "Seven panels. 1: a program has taken the voice out of a song, but a quiet voice is still in the music. 2: the first suspects are the backing singers; three of them stand in a line-up with numbers. "
        "3: a chart with real measurements from 18 songs: the share that stayed in the music is 0.31 for the lead singer and 0.26 for the backing singers. 4: the backing singers are free to go; most of what was left came from the surprised lead singer. "
        "5: the second suspect is a guitar that comes in while a voice holds a note. Nine groups of songs: after the entry, two lost clearly more voice, one lost more but does not count, because a blind test showed the same, two lost a little more, and four lost less. "
        "6: only two of nine groups lost clearly more, four lost less, and only 2 of 100 parts of the lost voice were at such moments. One trace remains: backing voices that repeated with the music stayed more, a hint and not a proof. "
        "7: the sheep carries a bag marked failed out of the laboratory."), o


# tape-loudness-reference: distortion of eight songs, dB; the fourth is the guitar. As they came, all at -18 LUFS, all with the 99.9 % peak at -12 dB. Measured.
TAPE = [("as they came", "", (-37.8, -36.9, -32.1, -30.0, -33.3, -35.7, -35.3, -36.3), "7.8"), ("equally loud", "", (-43.3, -40.1, -41.6, -31.9, -41.2, -40.9, -40.4, -42.2), "11.4"),
        ("equal peaks", "", (-44.5, -44.4, -43.9, -43.1, -44.1, -44.1, -44.3, -44.3), "1.4")]


def tape(x, y, mood="ok", k=1.0):
    """A tape machine; the reels are its eyes. (x, y) is the point between its feet."""
    out = shape("M-40 -14V0h-9M40 -14V0h9", w=4) + box(-72, -104, 144, 90, "#d8d2c4", 10) + "".join(dot(s * 34, -68, 24, WHITE, 3.5) + dot(s * 34, -66, 8) + shape(f"M{s * 34} -92v8M{s * 34 - 20} -56l7 -4M{s * 34 + 20} -56l-7 -4", w=3) for s in (-1, 1))
    out += shape({"ok": "M-14 -34Q0 -24 14 -34", "sad": "M-14 -26Q0 -36 14 -26", "grr": "M-20 -34l7 8l7 -8l6 8l6 -8l7 8l7 -8"}[mood], w=3)
    return f'<g transform="translate({x} {y}) scale({k})">{out}</g>'


def disc(x, y, color, mood="ok", r=24):
    """A song as a round record with a face. (x, y) is the point between its feet."""
    return shape(f"M{x - 9} {y - 10}V{y}h-6M{x + 9} {y - 10}V{y}h6", w=3.5) + dot(x, y - 8 - r, r, color, 3.5) + face(x, y - 12 - r, mood, 9)


def peaks(x, y, w, tall, step, low, color):
    """A wave: low bars, and every step-th one is tall."""
    d = "".join(f"M{x + i * w / 24:.1f} {y - v:.1f}V{y + v:.1f}" for i in range(24) for v in [tall if i % step == step // 2 else low + 3 * math.sin(i * 1.9)])
    return shape(d, w=5.5, color=color)


def story_18():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["This program works like an old tape", "machine. If a song is loud, the tape growls."]))
    a(disc(108, 296, BLUE, "ok", 38) + shape("M170 240h56m-12 -10l12 10l-12 10", w=5) + tape(346, 296, "grr", 1.15) + text(346, 142, "grrr!", 22, bold=True))
    # 2
    a(panel(486, 4, 470, 316, 2, ["How much it growled depended on the song.", "Some got much more of it than others."]))
    for x, r, t in ((560, 22, "g"), (664, 28, "grr"), (784, 36, "GRRR")):
        a(disc(x, 292, BLUE, "sad" if r > 30 else "ok", r) + text(x, 292 - 2 * r - 30, t, r - 4, bold=True))
    a(guitar(896, 292, "sad", .95) + text(896, 124, "GRRRR", 26, bold=True))
    # 3
    a(panel(4, 332, 470, 336, 3, ["Our idea of a fair start: before the tape,", "we make all songs equally loud."]))
    for i in range(3):
        a(disc(82 + i * 98, 622, BLUE, "ok", 28) + shape(f"M{34 + i * 98} 638h96", w=7, color=(RED, GOLD, TEAL)[i]))
    a(guitar(394, 622, "ok", .95) + shape("M328 638h122", w=7, color=INK) + bubble(230, 454, ["Now everybody is equal!"], (180, 528)))
    # 4
    a(panel(486, 332, 470, 336, 4, ["And the songs came out less alike than", "before. The guitar fell far behind."]))
    a("".join(disc(544 + i * 76, 640, BLUE, "ok", 24) for i in range(3)) + guitar(862, 640, "sad", 1.1) + text(862, 452, "GRRRR", 26, bold=True) + text(620, 550, "g", 20, bold=True))
    # 5
    a(panel(4, 680, 952, 352, 5, ["Eight songs. How far apart are the cleanest and the dirtiest? Equal loudness made the gap", "wider. Equal peaks closed it."]))
    pos = lambda v: round(214 + (v + 46) * 33, 1)
    a(text(pos(-46), 778, "\u25c0 less growling", 14, anchor="start") + text(pos(-29.5), 778, "more growling \u25b6", 14, anchor="end") + text(866, 778, "gap", 16, bold=True))
    for r, (t, u, vals, gap) in enumerate(TAPE):
        y = 826 + r * 70
        a(text(28, y + 6, t, 17, anchor="start", bold=True) + shape(f"M{pos(-46)} {y}H{pos(-29.2)}", w=2, color=GREY) + shape(f"M{pos(min(vals))} {y + 22}H{pos(max(vals))}M{pos(min(vals))} {y + 15}v14M{pos(max(vals))} {y + 15}v14", w=3))
        a("".join(dot(pos(v), y, 9, WHITE, 3) for i, v in enumerate(vals) if i != 3) + shape(f"M{pos(vals[3])} {y - 13}l13 23h-26Z", GOLD, 3) + text(866, y + 8, f"{gap} dB", 21, bold=True))
    a(shape("M330 1004l9 16h-18Z", GOLD, 2.5) + text(346, 1019, "the guitar", 14, anchor="start") + dot(480, 1012, 7, WHITE, 2.5) + text(494, 1019, "the other seven songs", 14, anchor="start"))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["Why? A tape does not feel how loud a song is on average. It feels only the highest peaks.", "And a guitar has very high ones."]))
    a(stats(28, 1130, 440, 250, "Equally loud, but not equally tall", ""))
    a(shape("M46 1194H450M46 1322H450", w=3, color=RED) + text(48, 1186, "from here on, the tape growls", 14, anchor="start") + peaks(56, 1258, 176, 38, 1, 38, BLUE) + peaks(262, 1258, 180, 88, 8, 15, GOLD) + text(140, 1364, "a dense song", 15) + text(350, 1364, "a guitar", 15))
    a(stats(484, 1130, 448, 250, "What worked", lines(708, 1190, ["Make the highest peaks equal,", "not the loudness."], 17, 25, bold=True) + shape("M510 1236H906", w=1.5, color=GREY)
            + lines(708, 1264, ["In our test at equal loudness, the gap", "among the other seven became smaller.", "The guitar made the whole gap wider.", "", "(The waves are sketches.)"], 15, 23)))
    a(closing(1412, 7, is_open=True))
    return W, 1708, "The Fair Start", (
        "Seven panels. 1: a program works like an old tape machine; if a song is loud, the tape growls. 2: how much it growls depends on the song; the guitar gets the most. 3: the idea of a fair start: all songs are made equally loud before the tape. "
        "4: the songs come out less alike than before, and the guitar falls far behind. "
        "5: a chart with real measurements for eight songs, the gap between the cleanest and the dirtiest: as they came 7.8 dB, equally loud 11.4 dB, with equal peaks 1.4 dB. With equal loudness the guitar stands far apart from the other seven. "
        "6: two sketches of waves show why: a dense song and a guitar can be equally loud, but the guitar has much higher peaks, and only the peaks make the tape growl. Equal peaks worked. In the test at equal loudness, the gap among the other seven songs became smaller; the guitar made the whole gap wider. "
        "7: the sheep carries a bag marked failed out of a workshop whose door is open."), o


def profile(x, y, vals, color, w=20):
    """Mistakes per band of pitch. (x, y) is the left end of the ground line."""
    return "".join(box(x + 4 + i * (w + 6), y - v, w, v, color, 0, 2.5) for i, v in enumerate(vals)) + shape(f"M{x} {y}H{x + 6 + len(vals) * (w + 6)}", w=3.5)


def story_19():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["This program puts the voice on its own", "track. But some music always slips in."]))
    a(robot(98, 304, "ok") + shape("M160 236h40m-11 -9l11 9l-11 9", w=4) + box(218, 166, 232, 120, WHITE, 8) + text(334, 194, "the voice track", 16, bold=True) + singer(280, 274, "ok", 24) + drum(362, 274, .6) + hat(416, 274, .6))
    # 2
    a(panel(486, 4, 470, 316, 2, ["Our idea: listen where nobody sings. All", "that is on the voice track there is a mistake."]))
    a(box(506, 158, 172, 132, WHITE, 8) + text(592, 184, "nobody sings", 15, bold=True) + drum(554, 276, .75) + hat(628, 276, .8) + robot(862, 304, "ok") + bubble(806, 118, ["Aha! That does not", "belong here."], (860, 172)))
    # 3
    a(panel(4, 332, 470, 336, 3, ["We note at which pitches the mistakes are.", "A little rehearsal without the singer!"]))
    a(profile(42, 594, (92, 70, 104, 48, 36, 22, 14), GREY, 28) + text(166, 620, "low \u2192 high", 15) + text(166, 440, "mistakes per pitch", 15, bold=True) + text(166, 648, "(a sketch)", 13) + robot(382, 634, "ok") + shape("M320 560l-18 -26", w=5) + box(312, 552, 30, 40, WHITE, 3, 2.5))
    # 4
    a(panel(486, 332, 470, 336, 4, ["The plan: use the same list to correct the", "places where somebody sings."]))
    a(profile(508, 594, (76, 60, 86, 40, 30, 18), GREY) + text(588, 620, "rehearsal", 15, bold=True) + text(720, 552, "= ?", 34, bold=True) + profile(764, 594, (40, 74, 52, 96, 34, 62), RED) + text(844, 620, "concert", 15, bold=True) + singer(716, 646, "ok", 22) + text(870, 650, "(sketches)", 13))
    # 5
    a(panel(4, 680, 952, 352, 5, ["That works only if the list is the same in both places. We checked two sets of mixes, and we", "had asked for a good match in both."]))
    for x, t, r, ys in ((40, "Set 1", "PASSED", (822, 834, 830, 912, 948)), (384, "Set 2", "FAILED", (830, 884, 876, 928, 940))):
        a(box(x, 768, 320, 246, WHITE, 8) + text(x + 60, 796, t, 18, bold=True) + f'<path d="M{x + 16} 856H{x + 304}" stroke="{INK}" stroke-width="4" stroke-dasharray="12 8" fill="none"/>')
        a("".join(dot(x + 40 + i * (240 / (len(ys) - 1)), y, 9, TEAL if y < 856 else GOLD, 3) for i, y in enumerate(ys)) + stamp(x + 238, 990, r, TEAL if r == "PASSED" else RED, -4, 19))
        a(text(x + 18, 998, "dots: single mixes", 13, anchor="start") + (text(x + 302, 846, "needed", 14, anchor="end", bold=True)))
    a(text(846, 798, "(a sketch, not measured)", 13))
    a(robot(846, 1012, "sad") + bubble(836, 840, ["For some songs yes,", "for others no."], (846, 886)))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["Why? We do not know for sure. But while somebody sang, the mistakes made a different", "pattern."]))
    a(stats(28, 1130, 290, 250, "More slips in", text(92, 1366, "without", 14) + text(92, 1348, "", 14) + drum(92, 1340, .55) + text(230, 1366, "with singer", 14) + drum(204, 1340, .85) + drum(272, 1340, .85) + lines(173, 1190, ["While somebody sang, more", "music got into the voice track."], 15, 23)))
    rows = "".join(shape(f"M360 {1200 + i * 26}H600", w=2.5, color=GREY) for i in range(4)) + "".join(dot(400 + i * 54, 1278 - (i % 3) * 26, 10, RED, 3) + shape(f"M{416 + i * 54} {1278 - (i % 3) * 26 - 7}h14v14h-14Z", GOLD, 2.5) for i in range(4))
    a(stats(334, 1130, 290, 250, "On the same notes", rows + lines(479, 1318, ["The music that slipped in", "overlapped with the singer's", "notes. Is that the cause? Open."], 15, 22)))
    a(stats(640, 1130, 292, 250, "What was missing", singer(700, 1262, "ok", 28) + lines(836, 1206, ["At the", "rehearsal,", "nobody sang."], 16, 24) + lines(786, 1306, ["A quiet passage did not", "reliably tell what goes wrong", "in a sung one."], 15, 23)))
    a(closing(1412, 7))
    return W, 1708, "The Quiet Rehearsal", (
        "Seven panels. 1: a program puts the voice on its own track, but some music slips in. 2: the idea: where nobody sings, everything on the voice track is a mistake. 3: a robot notes at which pitches the mistakes are, like a rehearsal without the singer. 4: the plan is to use the same list for the places where somebody sings; two sketches show that the two lists might differ. "
        "5: a sketch of two sets of mixes with the line that was needed: the first set passes, the second fails, and in both the single mixes lie far apart. For some songs yes, says the robot, for others no. "
        "6: we do not know for sure why. While somebody sang, the mistakes made a different pattern, more music slipped in, and it overlapped with the notes of the singer; whether that is the cause is open. A quiet passage did not reliably tell what goes wrong in a sung one. "
        "7: the sheep carries a bag marked failed out of the laboratory."), o


def watchman(x, y, mood="ok", k=1.0, tag=""):
    """The one with the cap and the lamp. (x, y) is the point between its feet."""
    out = shape("M-14 -20V0h-8M14 -20V0h8", w=4) + shape("M-34 -20V-58Q-34 -88 0 -88Q34 -88 34 -58V-20Z", TEAL, 3.5) + "".join(dot(s * 13, -58, 8, WHITE) + dot(s * 13, -57, 3.5) for s in (-1, 1))
    out += shape({"ok": "M-9 -38Q0 -31 9 -38", "sad": "M-9 -33Q0 -41 9 -33", "oh": "M-4 -36a4 5 0 1 0 8 0a4 5 0 1 0 -8 0"}[mood], w=3, color=WHITE)
    out += shape("M-34 -76Q-38 -112 0 -112Q38 -112 34 -76Z", "#5b6168", 3.5) + shape("M-46 -76H46", w=6) + dot(0, -93, 8, GOLD, 2.5)
    out += shape("M34 -44L54 -52", w=5) + shape("M54 -66V-52", w=3) + box(44, -52, 20, 28, "#f3dfae", 3, 3)
    return f'<g transform="translate({x} {y}) scale({k})">{out}' + (dot(-28, -25, 10, WHITE, 2.5) + text(-28, -20.5, tag, 13, bold=True) if tag else "") + "</g>"


def story_20():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["This listener looks for unusual signals. In", "one recording it cried out all the time."]))
    a(ear(106, 300, "oh", .92, horns=3) + bubble(110, 106, ["Alarm! Alarm!"], (106, 146)) + watchman(376, 298, "ok", 1.3) + lines(340, 98, ["Did the noise change?", "We hired a watchman."], 16, 22, bold=True))
    # 2
    a(panel(486, 4, 470, 316, 2, ["The first one closed the shop whenever the", "noise changed. That was very calm."]))
    a(box(512, 126, 164, 150, "#8a9296", 4) + "".join(shape(f"M514 {150 + i * 24}H674", w=2) for i in range(5)) + stamp(594, 204, "CLOSED", size=24, angle=-5) + watchman(738, 296, "ok", .95, "1"))
    a(lines(872, 118, ["alarms in", "Hanford"], 14, 19) + text(872, 166, "15.4 \u2192 3.1 %", 17, bold=True) + shape("M800 184H944", w=1.5, color=GREY) + lines(872, 208, ["but open only"], 14, 19) + text(872, 234, "54 %", 19, bold=True) + text(872, 256, "of the time", 14))
    # 3
    a(panel(4, 332, 470, 336, 3, ["But a long signal is a change as well. It", "threw most of our 80-second tone away."]))
    a("".join(box(44 + i % 10 * 39, 416 + i // 10 * 42, 32, 34, TEAL if i < 6 else WHITE, 3, 2.5) + ("" if i < 6 else shape(f"M{52 + i % 10 * 39} {425 + i // 10 * 42}l16 16m0 -16l-16 16", w=3, color=RED)) for i in range(20)))
    a(text(44, 614, "6 of 20 pieces were left", 17, anchor="start", bold=True) + watchman(386, 654, "oh", .88, "1") + bubble(330, 516, ["But it was different!"], (386, 552)))
    # 4
    a(panel(486, 332, 470, 336, 4, ["The second one learned the new noise by", "itself, and it kept the long tone. All of it."]))
    a(watchman(586, 646, "ok", 1.35, "2") + bubble(606, 450, ["I know you by now."], (590, 488)) + box(716, 500, 220, 132, WHITE, 8) + lines(826, 530, ["80-second tone:", "20 of 20 pieces kept"], 15, 23) + shape("M732 566H920", w=1.5, color=GREY) + lines(826, 592, ["But 3 of 6 rules", "were broken."], 16, 24, bold=True))
    # 5
    a(panel(4, 680, 952, 352, 5, ["The third one learned more slowly and watched more things. After a change it trusted", "nothing any more. We hid ten short signals in the new noise. How many were accepted?"]))
    y0, k = 966, 15
    a(text(245, 790, "original reports", 15, bold=True) + text(245, 809, "(not all in the same test)", 13) + text(530, 790, "later replay", 15, bold=True) + f'<path d="M455 776V1000" stroke="{INK}" stroke-width="2.5" stroke-dasharray="4 6" fill="none"/>')
    a(shape(f"M40 {y0}H600", w=5) + f'<path d="M40 {y0 - 9 * k}H600" stroke="{INK}" stroke-width="4" stroke-dasharray="12 8" fill="none"/>' + text(36, y0 - 9 * k - 8, "needed: 9", 15, anchor="start", bold=True))
    for x, v, t, u, c in ((105, 8, "second", "watchman", GREY), (245, 0, "third", "watchman", TEAL), (385, 5, "third,", "repaired", GOLD), (530, 3, "third,", "repaired", GOLD)):
        a((box(x - 42, y0 - v * k, 84, v * k, c, 0) if v else "") + text(x, y0 - v * k + (30 if v else -10), str(v), 22, bold=True) + text(x, y0 + 22, t, 15, bold=True) + text(x, y0 + 41, u, 15, bold=True))
    a(watchman(716, 1010, "sad", 1.25, "3") + bubble(736, 806, ["All of this is", "suspicious!"], (716, 858)) + "".join(disc(832 + i * 50, 1010, WHITE, "oh", 18) for i in range(2)) + text(858, 944, "signals", 14))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["Why? Each of them failed in its own way. Learning new noise by oneself is hard, and three", "things went wrong."]))
    a(stats(28, 1130, 290, 250, "An old picture", box(52, 1176, 74, 66, WHITE, 2, 3) + wave(60, 1210, 60, 13, GREY, 1, 10) + text(89, 1262, "old noise", 13) + text(160, 1218, "\u2260", 30, bold=True) + box(194, 1176, 98, 66, WHITE, 2, 3) + wave(202, 1210, 84, 28, INK, 4, 14) + text(243, 1262, "new noise", 13)
            + lines(173, 1294, ["The third learned a new bar, but", "it still compared with an old", "picture. So all the new noise", "looked like trouble."], 14, 21)))
    a(stats(334, 1130, 290, 250, "Too few examples", lines(479, 1192, ["The second set its bar by the", "highest of 45 pieces. Expect", "one false alarm in 46:"], 15, 23) + text(479, 1284, "2.2 %", 26, bold=True) + lines(479, 1318, ["We had asked for 1.5 %. That", "needs at least 66 pieces."], 15, 23)))
    a(stats(640, 1130, 292, 250, "Two searches at once", lines(786, 1192, ["The third looked for short and", "long signals. For that, the bar", "had to be higher."], 15, 23) + lines(786, 1284, ["2 of 3 known", "recordings missed"], 18, 25, bold=True) + text(786, 1348, "(The repair found them again.)", 14)))
    a(closing(1412, 7, is_open=True))
    return W, 1708, "The Watchman Who Kept Learning", (
        "Seven panels. 1: a listener looks for unusual signals and cries out all the time in one recording. Did the noise change? A watchman with a cap and a lamp is hired. 2: the first watchman closes the shop whenever the noise changes: alarms in Hanford fall from 15.4 to 3.1 %, but the shop is open only 54 % of the time. "
        "3: a long signal is a change as well: of an 80-second tone only 6 of 20 pieces are left. 4: the second watchman learns the new noise by itself and keeps all 20 pieces, but breaks 3 of 6 rules. "
        "5: a chart from the original reports, not all from the same test: of ten short signals hidden in the new noise, the second watchman accepts 8, the third 0, the third after a repair 5, and only 3 in a later replay. Needed were 9. "
        "6: three reasons: the third watchman compared the new noise with an old picture; the second had set its bar by the highest of only 45 pieces, so one false alarm in 46 or 2.2 % is to be expected, while the 1.5 % that had been asked for needs at least 66; and two searches at once needed a higher bar, so 2 of 3 known recordings were missed until the repair. "
        "7: the sheep carries a bag marked failed out of a workshop whose door is open."), o


def stack(x, y, w, n, amp, color, step=24, dash=""):
    """The tones of one sound, one above the other; amp: how far they move. The upper ones move further."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return "".join('<path d="M' + "L".join(f"{x + i * w / 48:.1f} {y - k * step - amp * (1 + k * .22) * math.sin(i / 48 * 4 * math.pi):.1f}" for i in range(49)) + f'" fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round"{d}/>' for k in range(n))


def heart(x, y, k=1.0):
    return f'<g transform="translate({x} {y}) scale({k})">' + shape("M0 -8q-14 -16 -26 0q0 14 26 30q26 -16 26 -30q-12 -16 -26 0Z", RED, 3) + "</g>"


def noise(x, y, w, h, n=150):
    """Grains without any order."""
    r = random.Random(21)
    return "".join(dot(round(x + r.random() * w, 1), round(y + r.random() * h, 1), 2 + i % 3) for i in range(n))


# comic/stories/21_meter_toy.py, voice moves by 50 cents. The 0.96 of Snip's own meter is from the catalogue.
TOY = [("the voice", "itself", 1.00), ("white", "noise", .96), ("not listening", "at all", .99)]


def story_21():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["A sung note is a stack of tones. When the", "voice moves, they all move together."]))
    a(singer(92, 292, "ok", 36) + stack(190, 262, 250, 5, 9, RED, 30))
    # 2
    a(panel(486, 4, 470, 316, 2, ["Music often moves in another way. So we", "built a meter: does it move with the voice?"]))
    a(meter(590, 298, "ok", 1.35) + stack(700, 162, 220, 3, 7, RED, 20) + text(810, 192, "like the voice", 16, bold=True) + stack(700, 268, 220, 3, 0, TEAL, 20) + text(810, 296, "not like the voice", 16, bold=True))
    # 3
    a(panel(4, 332, 470, 336, 3, ["Its first tests were perfect. Tones that", "moved: yes! Tones that stood still: no."]))
    a(stack(34, 472, 130, 3, 6, RED, 18) + text(100, 506, "almost 1", 18, bold=True) + stack(34, 584, 130, 3, 0, TEAL, 18) + text(100, 618, "almost 0", 18, bold=True))
    a(meter(292, 646, "ok", 1.35) + heart(402, 520, .9) + bubble(318, 440, ["I know my voices!"], (296, 502)))
    # 4
    a(panel(486, 332, 470, 336, 4, ["Then a real song. It loved the voice. And it", "loved the music without the voice, too."]))
    a(singer(560, 644, "ok", 30) + text(560, 560, "almost 1", 17, bold=True) + guitar(872, 644, "ok", .8) + text(872, 486, "also almost 1", 17, bold=True))
    a(meter(706, 646, "ok", 1.25) + heart(618, 512, .8) + heart(794, 540, .8) + bubble(706, 448, ["All voices!"], (706, 510)))
    # 5
    a(panel(4, 680, 952, 352, 5, ["So we gave it pure noise. There is no voice in noise, and nothing in it moves with one.", "It scored 0.96 out of 1."]))
    a(box(28, 770, 210, 236, WHITE, 6) + noise(38, 780, 190, 216) + heart(276, 846, 1.1) + meter(372, 1010, "ok", 1.7) + bubble(404, 790, ["Such a lovely voice!"], (376, 830)))
    a(box(560, 766, 380, 250, WHITE, 8) + text(750, 790, "A toy with the same mistake (1 = loves it)", 14, bold=True) + shape("M580 960H922", w=4))
    for i, (t, u, v) in enumerate(TOY):
        x = 634 + i * 116
        a(box(x - 32, round(960 - v * 130, 1), 64, round(v * 130, 1), (RED, GREY, WHITE)[i], 0) + text(x, round(960 - v * 130 - 7, 1), f"{v:.2f}", 17, bold=True) + text(x, 980, t, 14, bold=True) + text(x, 997, u, 14, bold=True))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["What had happened? We had told the meter where to look, and we had moved", "with the voice. Our own steps alone could make the score."]))
    a(box(28, 1130, 290, 250, WHITE, 8) + text(173, 1160, "Look where the voice is", 17, bold=True))
    for i in range(5):
        a(box(60, 1176 + i * 22, 226, 22, PAPER, 0, 1.5))
    a('<path d="M' + "L".join(f"{66 + i * 4.4:.1f} {1231 - 42 * math.sin(i / 49 * 3 * math.pi):.1f}" for i in range(50)) + f'" fill="none" stroke="{RED}" stroke-width="5"/>' + lines(173, 1314, ["The voice goes up and down.", "So we open one drawer", "after the other."], 15, 23))
    a(box(334, 1130, 290, 250, WHITE, 8) + text(479, 1160, "Every drawer is narrow", 17, bold=True))
    for i in range(5):
        a(box(366, 1176 + i * 22, 226, 22, PAPER, 0, 1.5))
    step = [round(42 * math.sin(i / 24 * 3 * math.pi) / 22) for i in range(25)]
    a("".join(dot(372 + i * 8.9, 1231 - v * 22 + (-4, 3, 0, 5, -2)[i % 5], 4) for i, v in enumerate(step)) + lines(479, 1314, ["Whatever is inside, even noise,", "sounds about like the place", "of the drawer."], 15, 23))
    a(box(640, 1130, 292, 250, WHITE, 8) + text(786, 1160, "Our steps could make it", 17, bold=True) + meter(786, 1294, "sad", .58) + bubble(786, 1191, ["I followed you."], (786, 1232)) + lines(786, 1314, ["We stopped before the real run.", "Now noise comes first,", "and it must score low."], 15, 23))
    a(closing(1412, 7))
    return W, 1708, "The Meter That Loved Noise", (
        "Seven panels. 1: a singer and five lines above each other that rise and fall together: the tones of one sung note. 2: a round meter is built to tell lines that move like the voice from lines that stand still. "
        "3: the first tests are perfect: moving tones get almost 1, still tones almost 0. The meter says: I know my voices! 4: on a real song the voice gets almost 1, but a guitar without any voice gets almost 1 as well. "
        "5: the meter looks at pure noise with a heart and says: such a lovely voice! It scored 0.96 out of 1. A chart from a small toy program that makes the same mistake: the voice itself 1.00, white noise 0.96, and 0.99 without listening at all. "
        "6: the reason, as a drawing: the place to look moves up and down with the voice, from drawer to drawer. Whatever is in a narrow drawer sounds about like the place of the drawer. So our own steps alone can make a high score. The meter is sad and says: I followed you. We stopped before the real run, and now noise comes first. "
        "7: the sheep carries a bag marked failed out of a workshop that nobody may enter."), o


def shoe(x, y, k=1.0, up=False):
    """A tapping foot. (x, y) is the point under the heel."""
    return f'<g transform="translate({x} {y}) scale({k})">' + (shape("M66 -44q12 -4 16 -14M78 -30q14 -2 22 -12", w=3.5) if up else "") + f'<g transform="rotate({-16 if up else 0})">' + shape("M-14 -92V-34H22V-92", BLUE, 3.5) + shape("M-18 -2V-38H24Q34 -24 62 -20Q74 -16 72 -2Z", GOLD, 3.5) + shape("M-20 0H74", w=6) + shape("M30 -26l-6 9M42 -21l-5 9", w=3) + "</g></g>"


# tapping-001: 12 tracks, how the program's answer relates to the tapped beat: "" the same. Old version, new versions (both gave the same). Measured.
FOOT = [("Old", [""] * 9 + ["\u00d72", "\u00d72", "\u00bd"]), ("New 1", [""] * 7 + ["\u00d73", "\u00d72"] + ["\u00d72"] * 3), ("New 2", [""] * 7 + ["\u00d73", "\u00d72"] + ["\u00d72"] * 3)]


def story_22():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["Our beat finder had a new version. On 200", "computer sounds it was much better."]))
    a(robot(92, 298, "ok") + box(180, 100, 270, 200, WHITE, 8) + text(315, 126, "right answers of 200", 15, bold=True) + shape("M200 268H430", w=4))
    for x, v, t, c in ((258, 153, "old", GREY), (372, 188, "new", TEAL)):
        a(box(x - 36, round(268 - v * .58, 1), 72, round(v * .58, 1), c, 0) + text(x, round(268 - v * .58 - 7, 1), str(v), 18, bold=True) + text(x, 288, t, 16, bold=True))
    # 2
    a(panel(486, 4, 470, 316, 2, ["But who knows where the beat is? A person", "does. So a listener tapped along."]))
    a(shoe(580, 292, 1.35, True) + box(724, 112, 206, 96, WHITE, 8) + text(827, 144, "Track 7", 20, bold=True) + lines(827, 170, ["no name, no speed,", "no hints"], 15, 21) + "".join(dot(716 + i * 42, 270, 8) for i in range(6)) + text(821, 304, "tap  tap  tap", 16, bold=True))
    # 3
    a(panel(4, 332, 470, 336, 3, ["A trap: on one track, the foot followed the", "drums. Twice the same, and still no beat."]))
    a(shoe(66, 646, 1.1, True) + drum(400, 648, .95))
    for y, t in ((472, "round 1"), (520, "round 2")):
        a(text(36, y + 5, t, 15, anchor="start", bold=True) + "".join(dot(x, y, 7) for x in (126, 146, 166, 236, 256, 276, 346, 366, 386)))
    a(text(256, 578, "They agree!", 18, bold=True) + text(256, 426, "quick taps, a pause, quick taps", 14))
    # 4
    a(panel(486, 332, 470, 336, 4, ["That track was left out. For 12 others we got", "a beat. We expected the new one to win."]))
    a(robot(576, 646, "sad") + text(576, 500, "old", 18, bold=True) + robot(722, 646, "ok") + text(722, 500, "new", 18, bold=True) + shoe(858, 646, 1.05) + bubble(742, 438, ["This will be easy."], (724, 480)))
    # 5
    a(panel(4, 680, 952, 352, 5, ["The old one agreed with the foot on 9 of 12 tracks, the new ones on 7. Too few tracks to say", "who is better. But look at the misses: about twice, three times or half the speed."]))
    a(text(118, 778, "12 tracks", 15, anchor="start", bold=True) + text(806, 778, "same as the foot", 15, bold=True))
    for r, (t, row) in enumerate(FOOT):
        y = 792 + r * 62
        a(text(102, y + 32, t, 18, anchor="end", bold=True) + text(806, y + 34, f"{row.count('')} of 12", 22, bold=True))
        for i, v in enumerate(row):
            x = 118 + i * 50
            a(box(x, y, 44, 50, WHITE if v else "#9cb27f", 4) + (text(x + 22, y + 33, v, 20, color=RED, bold=True) if v else shape(f"M{x + 11} {y + 26}l8 10l15 -22", w=5)))
    a(box(118, 990, 26, 26, "#9cb27f", 3) + shape("M124 1003l5 6l9 -13", w=3.5) + text(152, 1009, "the same speed", 15, anchor="start") + text(330, 1009, "\u00d72 twice as fast", 15, anchor="start") + text(500, 1009, "\u00d73 three times", 15, anchor="start") + text(650, 1009, "\u00bd half as fast", 15, anchor="start"))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["These were not just any numbers. Music repeats on several levels at once,", "and this foot often chose a slower one than the new versions."]))
    a(box(28, 1130, 290, 250, WHITE, 8) + text(173, 1160, "A waltz", 17, bold=True) + text(48, 1194, "foot: 62", 15, anchor="start", bold=True) + "".join(dot(58 + i * 78, 1214, 9) for i in range(4)) + text(48, 1250, "new versions: 182", 15, anchor="start", bold=True) + "".join(dot(58 + i * 26, 1270, 9 if i % 3 == 0 else 6, INK if i % 3 == 0 else WHITE, 3) for i in range(10)) + lines(173, 1318, ["One tap in each bar,", "or all three beats? Another", "foot might choose differently."], 15, 23))
    a(box(334, 1130, 290, 250, WHITE, 8) + text(479, 1160, "An order is not a speed", 17, bold=True) + "".join(text(354, 1194 + i * 32, t, 16, anchor="start") + text(604, 1194 + i * 32, v, 18, anchor="end", bold=True) for i, (t, v) in enumerate((("ordered", "80"), ("foot", "121"), ("all versions", "122")))) + lines(479, 1302, ["We had ordered this track from", "a music generator. The foot and", "the program agreed. Only the", "order said something else."], 15, 22))
    a(box(640, 1130, 292, 250, WHITE, 8) + text(786, 1160, "So we changed the question", 17, bold=True) + shape("M704 1180V1292M866 1180V1292", w=6) + "".join(shape(f"M704 {1196 + i * 28}H866", w=5) + box(752, 1184 + i * 28, 66, 23, WHITE, 3, 0) + text(785, 1202 + i * 28, t, 15, bold=True) for i, t in enumerate(("fast", "beat", "half", "bar"))) + lines(786, 1318, ["The program now shows all the", "steps it can confirm. The old", "version stayed."], 15, 23))
    a(closing(1412, 7, is_open=True))
    return W, 1708, "The Listener's Foot", (
        "Seven panels. 1: a robot finds the beat of music. Its new version gives 188 right answers on 200 computer sounds, the old one 153. 2: a person taps along to tracks without names, speeds or hints. "
        "3: a trap: on one track the foot follows the drums, quick taps and pauses. Two rounds agree, but it is no beat. 4: this track is left out. For 12 others there is a beat. The new version is sure to win. "
        "5: a chart with real measurements for 12 tracks. The old version has the same speed as the foot on 9 tracks; its misses are twice, twice and half the speed. Both new versions have the same speed on 7 tracks; their misses are three times the speed once and twice the speed four times. That is too little to say who is better. "
        "6: the misses were related levels and not just any numbers: in a waltz the foot tapped 62 times per minute, once in each bar, and the new versions counted all three beats, 182. A track ordered at 80 beats per minute was tapped at 121, and all versions found 122. So the program now shows a ladder with all the speeds it can confirm, and the old version stayed. "
        "7: the sheep carries a bag marked failed out of a workshop whose door is open."), o


# gmix-001 and gmix-002: change of the remaining error in percent (minus: less error). From the catalogue.
EAR = [("ear in the mix", .3, GREY), ("ear on the clean voice", -.9, TEAL), ("what we needed", -5, WHITE)]


def story_23():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["The new meter does not fall for noise. But it", "has a question: how does the voice move?"]))
    a(meter(140, 298, "ok", 1.12, new=True) + bubble(250, 118, ["Does this move with", "the voice? Which voice?"], (150, 176)) + stack(290, 262, 150, 3, 7, RED, 26))
    # 2
    a(panel(486, 4, 470, 316, 2, ["In the laboratory, the clean voice gave the", "answer. A real song comes all in one."]))
    a(box(500, 92, 200, 214, WHITE, 8) + text(600, 120, "laboratory", 17, bold=True) + singer(592, 280, "ok", 36))
    a(box(716, 92, 226, 214, WHITE, 8) + text(829, 120, "real song", 17, bold=True) + guitar(764, 288, "ok", .8) + singer(818, 288, "ok", 20) + drum(896, 288, .72))
    # 3
    a(panel(4, 332, 470, 336, 3, ["So we borrowed an ear. It listened to the", "whole song and told the meter."]))
    a(ear(196, 646, "ok", 1.15) + bubble(120, 444, ["There! A voice!"], (178, 548)) + guitar(62, 646, "oh", .8) + meter(376, 646, "ok", 1.05, new=True) + shape("M262 590H312M302 580L314 590L302 600", w=4.5))
    # 4
    a(panel(486, 332, 470, 336, 4, ["The meter believed it. The result did not get", "better on average. Was it the ear?"]))
    a(meter(596, 646, "sad", 1.25, new=True) + bubble(640, 446, ["But it said so!"], (606, 510)) + ear(764, 646, "sad", 1.15) + text(906, 580, "?", 64, bold=True))
    # 5
    a(panel(4, 680, 952, 352, 5, ["We compared. When the ear in the mix said \u201cvoice\u201d, the reference found no sung note", "in 54 of 100 moments. Then we lent the meter a better ear. It helped a little."]))
    a(text(208, 782, "100 times \u201cvoice\u201d", 16, bold=True))
    for i in range(100):
        x, y = 100 + i % 10 * 24, 804 + i // 10 * 18.5
        a(dot(x, y, 6.5, TEAL, 1.5) if i < 46 else shape(f"M{x - 5} {y - 5}l10 10M{x + 5} {y - 5}l-10 10", w=3.2))
    a(dot(48, 1006, 6.5, TEAL, 1.5) + text(62, 1011, "46 finds a sung note", 14, anchor="start") + shape("M223 1001l10 10M233 1001l-10 10", w=3.2) + text(242, 1011, "54 finds no sung note", 14, anchor="start"))
    a(box(440, 766, 500, 252, WHITE, 8) + text(690, 794, "remaining error of our splitter", 16, bold=True) + shape("M650 808V994", w=3) + text(640, 1008, "less", 13, anchor="end") + text(660, 1008, "more", 13, anchor="start"))
    for i, (t, v, c) in enumerate(EAR):
        y, w = 818 + i * 60, abs(v) * 36
        a(box(650 - w if v < 0 else 650, y, w, 38, c, 0) + (text(690, y + 17, t, 14, anchor="start", bold=True) + text(690, y + 36, f"{abs(v)} % {'more' if v > 0 else 'less'}", 16, anchor="start", bold=True)))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["The better ear can hear the voice alone. Nobody has that at home. And even with it,", "we stayed far below the bar."]))
    a(box(28, 1130, 290, 250, WHITE, 8) + text(173, 1160, "Often, but too little", 17, bold=True) + "".join(dot(68 + i % 8 * 30, 1192 + i // 8 * 30, 10, TEAL if i < 14 else WHITE, 3) for i in range(16)) + lines(173, 1262, ["With the better ear it helped", "in 14 of 16 groups of songs.", "But only about 1 % of the", "error went away. The bar", "was 5 %."], 15, 23))
    a(box(334, 1130, 290, 250, WHITE, 8) + text(479, 1160, "A chain of guesses", 17, bold=True) + "".join(box(352 + i * 90, 1182, 74, 44, PAPER, 6) + text(389 + i * 90, 1210, "8 of 10", 15, bold=True) for i in range(3)) + shape("M426 1204h14M516 1204h14", w=5) + text(479, 1256, "all three right: 5 of 10", 16, bold=True) + lines(479, 1288, ["Invented numbers. They hold", "if the mistakes have nothing", "to do with each other."], 15, 23))
    a(box(640, 1130, 292, 250, WHITE, 8) + text(786, 1160, "Poor or guilty?", 17, bold=True) + lines(786, 1190, ["The first ear was poor. That did", "not yet make it the reason.", "So we changed only the ear.", "The result changed a little,", "not enough. What else holds the", "chain back, we do not know."], 15, 25))
    a(closing(1412, 7))
    return W, 1708, "The Borrowed Ear", (
        "Seven panels. 1: a new meter that does not fall for noise asks: does this move with the voice? Which voice? 2: in the laboratory the voice stands alone; in a real song voice, guitar and drum come together. "
        "3: so the meter borrows an ear, a small listener with a horn that hears the whole song and says: there, a voice! Next to it stands a guitar. 4: the meter believed it, and the result did not get better on average. Was it the ear? "
        "5: measured: of 100 moments where the ear in the mix said voice, the reference found no sung note in 54. A chart of the remaining error of our splitter: with the ear in the mix 0.3 % more, with an ear on the clean voice 0.9 % less, needed was 5 % less. "
        "6: with the better ear it helped in 14 of 16 groups of songs, but only by about 1 %. An example with invented numbers: three guesses in a row, each right 8 times of 10, are all right only 5 times of 10. The first ear was poor, but that did not make it the reason, so we changed only the ear: the result changed a little, not enough, and what else holds the chain back we do not know. "
        "7: the sheep carries a bag marked failed out of a workshop that nobody may enter."), o


def hill_wave(x, y, w, amp, color, turns=2, turn=0.0, sw=5):
    """A smooth wave."""
    return shape("M" + "L".join(f"{x + i * w / 60:.1f} {y - amp * math.sin(i / 60 * turns * 2 * math.pi + turn):.1f}" for i in range(61)), w=sw, color=color)


def half(x, y, t, mood, fill, left=True):
    """One half of the bass, torn on one side. (x, y) is the left end of its foot."""
    zig = "l-9 -14l9 -14l-9 -14l9 -14l-9 -14l9 -14" if left else "l9 -14l-9 -14l9 -14l-9 -14l9 -14l-9 -14"
    body = f"M{x + 130} {y}{zig}H{x}V{y}Z" if left else f"M{x} {y}{zig}H{x + 130}V{y}Z"
    return shape(body, fill, 3.5) + face(x + 65, y - 58, mood) + text(x + 65, y - 12, t, 16, bold=True)


# legacy-sub-sync, 30 test pieces, below 100 hertz: stronger, about the same, weaker (0.1 dB), and the mean. comic/stories/24_handshake_check.py; the second row is also in the original report.
SHAKE = [("kick and", "low part", 18, 12, 0, "+0.22 dB"), ("the whole", "sum", 1, 6, 23, "\u22120.45 dB")]


def story_24():
    W, o = 960, []
    a = o.append
    # 1
    a(panel(4, 4, 470, 316, 1, ["Kick and bass share the lowest tones. If one", "pushes while the other pulls, both lose."]))
    a(text(30, 126, "kick", 16, anchor="start", bold=True) + hill_wave(110, 122, 330, 24, INK) + text(30, 192, "bass", 16, anchor="start", bold=True) + hill_wave(110, 188, 330, 24, RED, turn=math.pi) + shape("M30 232H440", w=2, color=GREY) + text(30, 274, "together", 16, anchor="start", bold=True) + hill_wave(130, 270, 310, 5, TEAL))
    # 2
    a(panel(486, 4, 470, 316, 2, ["Our idea: cut the bass in two. Move only the", "low part, until it fits the kick."]))
    a(half(520, 290, "low part", "ok", BLUE) + half(764, 290, "high part", "ok", GOLD, left=False) + scissors(708, 196, 0) + shape("M610 142H548M560 132L546 142L560 152", w=4.5) + text(620, 148, "move", 16, anchor="start", bold=True))
    # 3
    a(panel(4, 332, 470, 336, 3, ["The program matched the kick and the low", "part. They fitted. It asked nothing else."]))
    a(drum(84, 646, 1.05) + half(156, 646, "low part", "ok", BLUE) + robot(394, 646, "ok") + bubble(330, 450, ["A perfect handshake!"], (392, 512)) + shape("M128 606h22", w=6))
    # 4
    a(panel(486, 332, 470, 336, 4, ["Then it put the bass together again. It had", "forgotten to ask the other half."]))
    a(half(536, 646, "low part", "oh", BLUE) + half(700, 646, "high part", "sad", GOLD, left=False) + bubble(766, 470, ["That was our tone,", "yours and mine!"], (766, 556)) + text(682, 534, "seam", 15, bold=True) + shape("M682 542V640", w=2.5) + drum(896, 646, .8))
    # 5
    a(panel(4, 680, 952, 352, 5, ["30 test pieces, the strength of the lowest tones. Kick and low part alone: none lost", "0.1 dB or more. With the high part back in the sum: 23 of 30 did."]))
    for r, (t, u, p, q, m, v) in enumerate(SHAKE):
        y = 780 + r * 106
        a(text(150, y + 34, t, 16, anchor="end", bold=True) + text(150, y + 56, u, 16, anchor="end", bold=True) + text(866, y + 44, v, 21, bold=True) + text(866, y + 64, "on average", 13))
        for i in range(30):
            x, yy, s = 172 + i % 15 * 41, y + i // 15 * 43, "+" if i < p else "=" if i < p + q else "\u2212"
            a(box(x, yy, 36, 38, {"+": "#9cb27f", "=": WHITE, "\u2212": INK}[s], 4) + text(x + 18, yy + 27, s, 23, color=WHITE if s == "\u2212" else INK, bold=True))
    a("".join(box(x, 988, 26, 26, c, 3) + text(x + 13, 1008, s, 18, color=WHITE if c == INK else INK, bold=True) + text(x + 34, 1007, t, 15, anchor="start") for x, c, s, t in ((172, "#9cb27f", "+", "stronger"), (312, WHITE, "=", "about the same"), (494, INK, "\u2212", "weaker"))) + text(620, 1007, "(from 0.1 dB)", 14, anchor="start"))
    # 6
    a(panel(4, 1044, 952, 356, 6, ["A filter does not cut like a knife. At the seam, the same tone is in both halves.", "Move one half, and they can work against each other."]))
    a(box(28, 1130, 290, 250, WHITE, 8) + text(173, 1160, "At the seam", 17, bold=True) + text(173, 1200, "\u00bd + \u00bd = 1", 25, bold=True) + text(173, 1226, "put together unchanged", 15) + text(173, 1272, "\u2212\u00bd + \u00bd = 0", 25, bold=True) + text(173, 1298, "one half upside down", 15) + lines(173, 1332, ["The tone is gone.", "It is a tone of the bass."], 15, 23))
    pts = []
    for i in range(121):
        f = 40 * (250 / 40) ** (i / 120)
        lo = 1 / (1 + (f / 100) ** 4)
        g = abs(lo * complex(math.cos(2 * math.pi * f * .0042), -math.sin(2 * math.pi * f * .0042)) + 1 - lo)
        pts.append(f"{356 + i * 2.05:.1f} {1196 - 20 * math.log10(g) * 5.6:.1f}")
    x100 = 356 + 120 * math.log(100 / 40) / math.log(250 / 40) * 2.05
    a(box(334, 1130, 290, 250, WHITE, 8) + text(479, 1160, "The hole in the bass", 17, bold=True) + shape("M356 1196H602", w=2, color=GREY) + shape("M" + "L".join(pts), w=4.5, color=RED) + shape(f"M{x100:.1f} 1284v10", w=3) + text(round(x100, 1), 1310, "100 hertz", 14, bold=True) + text(560, 1262, "14 dB deep", 14, bold=True) + lines(479, 1342, ["Low part moved by", "4.2 thousandths of a second"], 15, 22))
    a(box(640, 1130, 292, 250, WHITE, 8) + text(786, 1160, "What helped", 17, bold=True) + lines(786, 1192, ["Move the whole bass by the", "same step: none of the 30", "loses 0.1 dB or more.", "", "And always: measure the whole", "at the end. If it is worse,", "put the old bass back."], 15, 25))
    a(closing(1412, 7, is_open=True))
    return W, 1708, "The Handshake", (
        "Seven panels. 1: the waves of kick and bass run against each other, and together almost nothing is left. 2: the idea: cut the bass in two with scissors and move only the low part. 3: a robot compares the kick and the low part. They fit, and it says: a perfect handshake! "
        "4: the bass is put together again, but at the seam the two halves work against each other. The high part says: that was our tone, yours and mine! "
        "5: measured on 30 test pieces, the strength of the lowest tones. Kick and low part alone: 18 stronger, 12 about the same, none weaker, +0.22 dB on average. In the whole sum: 1 stronger, 6 about the same, 23 weaker, \u22120.45 dB on average. "
        "6: why: at the seam each half holds one half of the same tone. Unchanged, a half and a half make one; with one half upside down they make nothing. A calculated curve shows a hole of 14 dB near 100 hertz when the low part is moved by 4.2 thousandths of a second. What helped: with the whole bass moved by the same step, none of the 30 loses 0.1 dB or more. And always measure the whole at the end, and put the old bass back if it is worse. "
        "7: the sheep carries a bag marked failed out of a workshop whose door is open."), o


def next_story():
    """To be continued: the two heads of story 25."""
    o = [f'<rect x="4" y="4" width="952" height="292" fill="#2b3338" stroke="{INK}" stroke-width="4"/>',
         shape("M480 4L250 294H710Z", "#f3dfae", 0), shape("M30 268H930", w=3, color=GREY)]
    o += [robot(396, 268, "ok"), robot(564, 268, "ok"), shape("M396 134Q480 60 564 134", w=4), text(480, 220, "?", 44, bold=True)]
    o += [text(140, 70, "NEXT", 30, color=GOLD, bold=True), text(140, 104, "Story 25", 20, color=WHITE), lines(828, 70, ["Two good heads.", "", "What happens", "if we take", "the middle?"], 20, 26, color=WHITE)]
    return 960, 300, "Next: Two Heads, One Average", "Two robots stand under a lamp, joined by a wire. Between them is a question mark: what lies in the middle of two good heads?", o


def hero():
    """The picture on top of the front page: the closing panel with a title."""
    o = [f'<rect x="4" y="4" width="952" height="92" fill="{TEAL}" stroke="{INK}" stroke-width="4"/>',
         text(480, 48, "GARAGE SALE OF FAILED EXPERIMENTS", 33, color=WHITE, bold=True), text(480, 80, "Everything must go. Nothing needs to be bought twice.", 18, color="#f3dfae"),
         closing(96, 1).replace(dot(30, 96 + 45 / 2, 15, TEAL) + text(30, 96 + 45 / 2 + 6, "1", 17, color=WHITE, bold=True), "")]
    return 960, 392, "Garage Sale of Failed Experiments", "A sheep with scissors carries a bag marked failed out of a laboratory nobody may enter, towards a garage sale.", o


def cut(story, y, h):
    """A piece of a strip, for the front page."""
    def piece():
        w, _, title, desc, parts = story()
        return w, h, f"From: {title}", desc, [f'<g transform="translate(0 {-y})">', *parts, "</g>"]
    return piece


STORIES = {"01_gate": story_01, "02_compass": story_02, "03_iron": story_03, "04_memory": story_04, "05_paintbrush": story_05, "06_hunter": story_06, "07_pitch": story_07, "08_wave": story_08, "09_seat": story_09, "10_witness": story_10, "11_sieves": story_11, "12_note": story_12,
           "13_chorus": story_13, "14_two": story_14, "15_costume": story_15, "16_beat": story_16, "17_suspects": story_17, "18_start": story_18, "19_rehearsal": story_19, "20_watchman": story_20,
           "21_meter": story_21, "22_foot": story_22, "23_ear": story_23, "24_handshake": story_24,
           "../art/hero": hero, "../art/next": next_story, "../art/peek_01": cut(story_01, 328, 708), "../art/peek_02": cut(story_02, 328, 708), "../art/peek_03": cut(story_03, 328, 708), "../art/peek_04": cut(story_04, 328, 708),
           "../art/peek_05": cut(story_05, 328, 708), "../art/peek_06": cut(story_06, 328, 708), "../art/peek_07": cut(story_07, 328, 708), "../art/peek_08": cut(story_08, 328, 708),
           "../art/peek_09": cut(story_09, 328, 708), "../art/peek_10": cut(story_10, 328, 708), "../art/peek_11": cut(story_11, 328, 708), "../art/peek_12": cut(story_12, 328, 708),
           "../art/peek_13": cut(story_13, 328, 708), "../art/peek_14": cut(story_14, 328, 708),
           "../art/peek_15": cut(story_15, 328, 708), "../art/peek_16": cut(story_16, 328, 708),
           "../art/peek_17": cut(story_17, 328, 708), "../art/peek_18": cut(story_18, 328, 708), "../art/peek_19": cut(story_19, 328, 708), "../art/peek_20": cut(story_20, 328, 708),
           "../art/peek_21": cut(story_21, 328, 708), "../art/peek_22": cut(story_22, 328, 708), "../art/peek_23": cut(story_23, 328, 708), "../art/peek_24": cut(story_24, 328, 708)}


def render(story):
    w, h, title, desc, parts = story()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Verdana, Geneva, DejaVu Sans, sans-serif" role="img" aria-labelledby="t d">\n'
            f'<title id="t">{title}</title>\n<desc id="d">{desc}</desc>\n<rect width="{w}" height="{h}" fill="{WHITE}"/>\n' + "\n".join(parts) + "\n</svg>\n")


if __name__ == "__main__":
    for name, story in STORIES.items():
        (ROOT / "comic" / "stories" / f"{name}.svg").write_text(render(story), encoding="utf-8", newline="\n")
        print(name)
