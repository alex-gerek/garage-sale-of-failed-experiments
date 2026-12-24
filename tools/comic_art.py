"""Draws the comic strips as SVG. Own drawing code, no outside software.

  python tools/comic_art.py        writes comic/stories/*.svg
"""
import math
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
    a(text(797, 610, "red: too much voice left", 15))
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


def next_story():
    """To be continued: the thing for story 7, still half in the dark."""
    x = 480
    o = [f'<rect x="4" y="4" width="952" height="292" fill="#2b3338" stroke="{INK}" stroke-width="4"/>',
         shape("M480 4L250 294H710Z", "#f3dfae", 0), shape("M30 268H930", w=3, color=GREY)]
    fork = f"M{x - 34} 52V136Q{x - 34} 168 {x} 168Q{x + 34} 168 {x + 34} 136V52M{x} 168V262"
    o += [shape(fork, w=24), shape(fork, w=16, color="#cfd6d8"), dot(x, 176, 30, "#cfd6d8", 3), face(x, 170, "ok", 11),
          shape(f"M{x - 66} 70q-14 20 0 40M{x - 86} 60q-20 30 0 60M{x + 66} 70q14 20 0 40M{x + 86} 60q20 30 0 60", w=4, color=GOLD)]
    o += [text(140, 70, "NEXT", 30, color=GOLD, bold=True), text(140, 104, "Story 7", 20, color=WHITE),
          lines(828, 70, ["It always knew", "the right note.", "", "That was not enough."], 20, 26, color=WHITE)]
    return 960, 300, "Next: The Perfect Pitch", "A smiling tuning fork in a cone of light in a dark garage. It always knew the right note. That was not enough.", o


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


STORIES = {"01_gate": story_01, "02_compass": story_02, "03_iron": story_03, "04_memory": story_04, "05_paintbrush": story_05, "06_hunter": story_06,
           "../art/hero": hero, "../art/next": next_story, "../art/peek_01": cut(story_01, 328, 708), "../art/peek_02": cut(story_02, 328, 708), "../art/peek_03": cut(story_03, 328, 708), "../art/peek_04": cut(story_04, 328, 708),
           "../art/peek_05": cut(story_05, 328, 708), "../art/peek_06": cut(story_06, 328, 708)}


def render(story):
    w, h, title, desc, parts = story()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Verdana, Geneva, DejaVu Sans, sans-serif" role="img" aria-labelledby="t d">\n'
            f'<title id="t">{title}</title>\n<desc id="d">{desc}</desc>\n<rect width="{w}" height="{h}" fill="{WHITE}"/>\n' + "\n".join(parts) + "\n</svg>\n")


if __name__ == "__main__":
    for name, story in STORIES.items():
        (ROOT / "comic" / "stories" / f"{name}.svg").write_text(render(story), encoding="utf-8", newline="\n")
        print(name)
