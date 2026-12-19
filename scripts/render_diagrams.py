#!/usr/bin/env python3
"""Render Axiom's diagrams (dark + light) from code. Standard library only.

Every diagram ships as a dark/light pair with <title> and <desc>; the desc records
measured contrast ratios. No animation, no glow, no gradients behind text.
Colour is never the only signal: each node kind has its own shape and a text label.

Weekly update: edit status.json, run `python3 scripts/render_diagrams.py`, commit.
"""
import json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "diagrams")
FONT = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

THEMES = {
    "dark": dict(bg="#0D1117", panel="#161E27", panel2="#1E2833", rule="#33424F", text="#F3F7F9",
                 sub="#A7B6C2", cyan="#2DD4E8", green="#4ADE80", amber="#FBBF24", red="#F87171",
                 violet="#A78BFA"),
    "light": dict(bg="#FFFFFF", panel="#F6F8FA", panel2="#EAEEF2", rule="#D1D9E0", text="#1F2328",
                  sub="#59636E", cyan="#0B6F7D", green="#1A7F37", amber="#9A6700", red="#CF222E",
                  violet="#8250DF"),
}
KIND = {  # kind -> (colour key, shape, label)
    "pass": ("green", "circle", "PASS"),
    "hold": ("amber", "diamond", "HOLD"),
    "act": ("red", "square", "ACT"),
    "shadow": ("violet", "dashed", "SHADOW"),
    "core": ("cyan", "bar", ""),
}

def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)

def esc(s):
    return html.escape(s, quote=True)

class SVG:
    def __init__(self, w, h, t, title, desc):
        self.w, self.h, self.t, self.title, self.desc = w, h, t, title, desc
        self.parts = []

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=13, color="text", weight=None, anchor="start"):
        wt = f' font-weight="{weight}"' if weight else ""
        self.add(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{self.t[color]}"'
                 f'{wt} text-anchor="{anchor}">{esc(s)}</text>')

    def line(self, x1, y1, x2, y2, color="rule", dash=False, arrow=True, width=1.6):
        d = ' stroke-dasharray="6 5"' if dash else ""
        m = f' marker-end="url(#ah-{color})"' if arrow else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{self.t[color]}" stroke-width="{width}"{d}{m}/>')

    def path(self, d, color="rule", dash=False, arrow=True):
        da = ' stroke-dasharray="6 5"' if dash else ""
        m = f' marker-end="url(#ah-{color})"' if arrow else ""
        self.add(f'<path d="{d}" fill="none" stroke="{self.t[color]}" stroke-width="1.6"{da}{m}/>')

    def marker(self, kind, x, y, s=12):
        col, shape, _ = KIND[kind]
        c = self.t[col]
        if shape == "circle":
            self.add(f'<circle cx="{x}" cy="{y}" r="{s/2}" fill="{c}"/>')
        elif shape == "diamond":
            h = s * 0.62
            self.add(f'<path d="M{x} {y-h} L{x+h} {y} L{x} {y+h} L{x-h} {y} Z" fill="{c}"/>')
        elif shape == "square":
            self.add(f'<rect x="{x-s/2}" y="{y-s/2}" width="{s}" height="{s}" fill="{c}"/>')
        elif shape == "dashed":
            self.add(f'<rect x="{x-s/2}" y="{y-s/2}" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="3 2"/>')
        else:
            self.add(f'<rect x="{x-2}" y="{y-s/2}" width="4" height="{s}" fill="{c}"/>')

    def box(self, x, y, w, h, title, lines=(), kind="core"):
        col, shape, label = KIND[kind]
        stroke = self.t[col] if kind != "core" else self.t["rule"]
        dash = ' stroke-dasharray="7 5"' if shape == "dashed" else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{self.t["panel"]}" stroke="{stroke}" stroke-width="1.6"{dash}/>')
        self.marker(kind, x + 18, y + 22)
        self.text(x + 34, y + 27, title, 14, "text", 700)
        if label:
            self.text(x + w - 12, y + 27, label, 11, col, 700, "end")
        for i, ln in enumerate(lines):
            self.text(x + 16, y + 50 + i * 19, ln, 12.5, "sub")

    def header(self, title, subtitle):
        self.text(40, 46, title, 23, "text", 700)
        self.text(40, 72, subtitle, 13.5, "sub")
        self.line(40, 92, self.w - 40, 92, arrow=False, width=1)

    def legend(self, y, kinds=("pass", "hold", "act", "shadow")):
        words = {"pass": "PASS  nothing happens", "hold": "HOLD  a human decides",
                 "act": "ACT  Axiom takes an action", "shadow": "SHADOW  logs only, never acts"}
        x = 40
        for k in kinds:
            self.marker(k, x + 6, y - 4)
            self.text(x + 20, y, words[k], 12.5, "sub")
            x += 290

    def render(self):
        t = self.t
        defs = "".join(
            f'<marker id="ah-{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
            f'<path d="M0 0 L10 5 L0 10 Z" fill="{t[k]}"/></marker>' for k in ("rule", "sub", "cyan", "green", "amber", "red", "violet"))
        ratios = (f" Contrast computed from hex: text {contrast(t['text'], t['bg']):.2f} to 1, secondary text "
                  f"{contrast(t['sub'], t['bg']):.2f} to 1, lowest accent "
                  f"{min(contrast(t[k], t['bg']) for k in ('cyan','green','amber','red','violet')):.2f} to 1. No animation.")
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
                f'role="img" aria-labelledby="t d"><title id="t">{esc(self.title)}</title><desc id="d">{esc(self.desc + ratios)}</desc>'
                f'<defs>{defs}</defs><rect width="{self.w}" height="{self.h}" fill="{t["bg"]}"/>' + "".join(self.parts) + "</svg>\n")


def status_board(t, st):
    s = SVG(1240, 150, t, "Axiom status board",
            f"Status strip. Version {st['version']}. Mode {st['mode']}. AI role {st['ai']}. "
            f"Documentation covers deployments through {st['docs_through']}. Last synced {st['synced']}.")
    cells = [("VERSION", st["version"], "core"), ("MODE", st["mode"], "act"), ("AI ROLE", st["ai"], "shadow"),
             ("DOCS COVER DEPLOYS TO", st["docs_through"], "core"), ("LAST SYNCED", st["synced"], "core")]
    w = 232
    for i, (k, v, kind) in enumerate(cells):
        x = 20 + i * (w + 8)
        s.box(x, 22, w, 106, k, (), kind)
        s.text(x + 16, 92, v, 19, "text", 700)
    return s


def architecture(t):
    s = SVG(1240, 700, t, "Axiom v2 architecture",
            "Architecture diagram. The Discord gateway feeds one gateway object that holds the socket; a scheduled "
            "check re-opens the socket if it drops. Messages go to deterministic guards. Anything that would change "
            "the server passes through a single act choke point, which refuses while paused, in shadow mode, against "
            "a protected target, or when a case note is missing. Evidence is written to a private locker before any "
            "deletion. Notes go to the operator's private alert desk. The helper bot is reached through a keyed "
            "internal endpoint for Standby and Solved. Two inbound doors exist: signature-verified interactions for "
            "commands, and a keyed operator door for case tools. A shadow AI lane receives a copy of selected messages "
            "and writes only to a log; it has no path to the act choke point.")
    s.header("AXIOM v2 ARCHITECTURE", "One gateway object, deterministic guards, one choke point. The AI lane has no path to it.")
    s.box(40, 120, 250, 92, "Discord gateway", ("live events in",))
    s.box(340, 120, 300, 92, "Gateway object", ("holds the socket", "a scheduled check re-opens it"))
    s.box(690, 120, 250, 92, "Deterministic guards", ("rule families, no model",))
    s.box(990, 120, 210, 92, "PASS", ("no action",), "pass")
    s.line(290, 166, 336, 166, "cyan"); s.line(640, 166, 686, 166, "cyan"); s.line(940, 166, 986, 166, "green")
    s.box(40, 262, 250, 92, "Interactions door", ("signature-verified", "slash and app commands"))
    s.box(40, 384, 250, 92, "Operator door", ("keyed; no key = shut", "case tools"))
    s.box(470, 290, 300, 160, "act()  choke point", ("refuses when:", "  paused", "  in shadow mode", "  target is protected", "  no case note (case work)"), "act")
    s.line(815, 212, 700, 286, "red")
    s.line(290, 308, 466, 330, "sub"); s.line(290, 430, 466, 410, "sub")
    s.box(870, 262, 330, 70, "Evidence locker", ("written BEFORE any deletion",))
    s.box(870, 348, 330, 70, "Discord action", ("remove, timeout, ban, purge",), "act")
    s.box(870, 434, 330, 70, "Operator alert desk", ("private notes and cases",), "hold")
    s.box(870, 520, 330, 70, "Helper bot", ("Standby and Solved, keyed",))
    s.line(770, 330, 866, 297, "sub"); s.line(770, 370, 866, 383, "red"); s.line(770, 410, 866, 469, "amber")
    s.path("M770 440 C820 470 820 555 866 555", "sub")
    s.box(340, 520, 430, 110, "Shadow AI  (second opinion)", ("reads a copy of selected messages", "writes to a log only", "NO path to act()"), "shadow")
    s.path("M490 212 C490 300 380 420 420 516", "violet", dash=True)
    s.legend(676)
    return s


def timeline(t):
    s = SVG(1240, 420, t, "Axiom timeline",
            "Timeline, not to scale. 2026-08-26 v1 specification published. 2026-09-18 v1 retired and archived. "
            "2026-11-11 v2.0 rebuilt on the edge. 2026-11-27 case system and evidence locker. 2026-12-05 v2.2 "
            "repeat-post guard. 2026-12-06 v2.3 to v2.7: help-thread guard, Standby, Solved, alert desk. "
            "2026-12-11 v2.8 Translate and v2.9 shadow second opinion.")
    s.header("TIMELINE", "From the AI-first v1 to the deterministic v2. Not to scale.")
    ev = [("2026-08-26", "v1 published", "AI ensemble spec", "core"),
          ("2026-09-18", "v1 retired", "archived in full", "act"),
          ("2026-11-11", "v2.0", "rebuilt on the edge", "core"),
          ("2026-11-27", "Case system", "locker-first", "core"),
          ("2026-12-05", "v2.2", "repeat-post guard", "core"),
          ("2026-12-06", "v2.3 to v2.7", "help guard, Standby", "hold"),
          ("2026-12-11", "v2.8 and v2.9", "Translate, shadow AI", "shadow")]
    y = 230
    s.line(60, y, 1180, y, "rule", arrow=False, width=2)
    step = (1120 - 90) / (len(ev) - 1)
    for i, (d, a, b, k) in enumerate(ev):
        x = 90 + i * step
        s.marker(k, x, y, 16)
        up = i % 2 == 0
        ty = y - 92 if up else y + 50
        s.line(x, y - 12 if up else y + 12, x, ty + (32 if up else -16), "rule", arrow=False, width=1)
        s.text(x, ty, d, 12.5, "sub", anchor="middle")
        s.text(x, ty + 19, a, 14, "text", 700, "middle")
        s.text(x, ty + 37, b, 12.5, "sub", anchor="middle")
    s.legend(396, ("act", "hold", "shadow"))
    return s


def case_lifecycle(t):
    s = SVG(1240, 520, t, "Case lifecycle",
            "Case lifecycle. Step 1 the operator writes the case note. Step 2 evidence is written to the private "
            "locker under the case. Step 3 the action runs: post, ban or purge, and purge deletes only the messages "
            "listed in the case record. Step 4 the case record is completed. Step 5, only after a completed ban, the "
            "operator may present the case to the moderator channel. Refusal edges: an action with no case note is "
            "refused; a purge of a message not in the case record is refused; any action while paused or against a "
            "protected target is refused.")
    s.header("CASE LIFECYCLE", "Evidence first, action second. Every step can refuse; none can be skipped.")
    steps = [("1  Case note", ("operator writes it",), "core"), ("2  Evidence", ("to the locker, first",), "core"),
             ("3  Act", ("post, ban, purge",), "act"), ("4  Record", ("case completed",), "core"),
             ("5  Present", ("after a ban only,", "by operator command"), "hold")]
    w, gap = 206, 30
    for i, (a, b, k) in enumerate(steps):
        x = 40 + i * (w + gap)
        s.box(x, 130, w, 100, a, b, k)
        if i:
            s.line(x - gap, 180, x - 4, 180, "cyan")
    ref = [("REFUSED: no case note", 40), ("REFUSED: purge id not in record", 430), ("REFUSED: paused or protected", 820)]
    for r, x in ref:
        s.box(x, 330, 380, 70, r, ("nothing runs; the operator is told",), "hold")
    ax = 40 + 2 * (w + gap) + w / 2
    for r, x in ref:
        s.line(ax, 232, x + 190, 326, "amber", dash=True)
    s.legend(470, ("act", "hold"))
    return s


def help_guard(t):
    s = SVG(1240, 560, t, "Help-thread guard",
            "Help-thread guard. A reply in a help thread is checked against seven deterministic signal families. "
            "No hit: the reply stands. A hit is a HOLD: evidence is saved, the reply is removed, one neutral held-for-"
            "review line is posted, and a case goes to the operator. The operator decides. Declined: no strike. "
            "Confirmed: a strike on a ladder of pause, longer pause, then permanent, and the permanent rung needs a "
            "typed confirmation. The member can appeal, which returns the case to the operator.")
    s.header("HELP-THREAD GUARD", "Holds, never strikes on its own. A human confirms every strike, and members can appeal.")
    s.box(40, 130, 240, 80, "Reply in help", ("a member answers",))
    s.box(330, 130, 280, 80, "Seven signal families", ("deterministic checks",))
    s.box(660, 120, 250, 70, "No hit", ("the reply stands",), "pass")
    s.box(660, 210, 250, 110, "HOLD", ("evidence saved", "reply removed", "neutral notice"), "hold")
    s.box(960, 230, 240, 90, "Operator", ("reviews the case",), "hold")
    s.line(280, 170, 326, 170, "cyan"); s.line(610, 160, 656, 155, "green"); s.line(610, 180, 656, 250, "amber"); s.line(910, 270, 956, 275, "amber")
    s.box(960, 360, 240, 60, "Declined", ("no strike",), "pass")
    s.line(1080, 320, 1080, 356, "green")
    lad = [("Pause", ()), ("Longer pause", ()), ("Permanent", ("typed confirmation",))]
    for i, (a, b) in enumerate(lad):
        x = 40 + i * 260
        s.box(x, 400, 230, 80 if b else 60, a, b, "act")
        if i:
            s.line(x - 30, 430, x - 4, 430, "red")
    s.path("M960 305 C900 372 420 352 160 396", "red")
    s.text(640, 384, "confirmed", 12.5, "red", 700)
    s.path("M830 450 C900 450 980 330 1000 324", "sub", dash=True)
    s.text(840, 476, "member appeals", 12.5, "sub", 700)
    s.legend(536)
    return s


def shadow_vs_vote(t):
    s = SVG(1240, 520, t, "Shadow before vote",
            "Two by two disagreement table. Rows: the deterministic guards flagged, or passed. Columns: the shadow AI "
            "says scam, or clean. Cells: both flag, guards only, AI only, both clean. The AI only cell is the one that "
            "matters: each is either a real miss by the guards or a false positive by the AI, and it stays unknown "
            "until a human reviews it. Counts are withheld. The AI gets no vote until the disagreements are reviewed "
            "and the operator decides, on the record.")
    s.header("SHADOW BEFORE VOTE", "The AI runs beside the guards and is scored against them. It has no vote yet.")
    x0, y0, cw, ch = 330, 150, 360, 120
    s.text(x0 + cw / 2, y0 - 14, "AI says scam", 14, "violet", 700, "middle")
    s.text(x0 + cw * 1.5 + 10, y0 - 14, "AI says clean", 14, "violet", 700, "middle")
    s.text(x0 - 20, y0 + ch / 2 + 5, "Guards flagged", 14, "text", 700, "end")
    s.text(x0 - 20, y0 + ch * 1.5 + 15, "Guards passed", 14, "text", 700, "end")
    cells = [(0, 0, "Both flag", ("agreement",), "act"), (1, 0, "Guards only", ("AI missed it, or the", "guards over-flagged"), "core"),
             (0, 1, "AI only", ("real miss, or AI false", "positive: needs a human"), "hold"), (1, 1, "Both clean", ("agreement",), "pass")]
    for cx, cy, a, b, k in cells:
        s.box(x0 + cx * (cw + 10), y0 + cy * (ch + 10), cw, ch, a, b, k)
    s.text(40, 446, "Counts withheld. The method is public; the numbers wait for human review.", 13.5, "sub")
    s.text(40, 470, "No vote until the disagreements are reviewed and the operator decides, on the record.", 13.5, "text", 700)
    s.legend(504)
    return s


def social(t):
    s = SVG(1280, 640, t, "Axiom social preview",
            "Social preview card. AXIOM. Discord moderation that is deterministic by design, with its AI on probation.")
    s.add(f'<rect x="0" y="0" width="1280" height="10" fill="{t["cyan"]}"/>')
    s.text(80, 250, "AXIOM", 120, "text", 700)
    s.text(84, 320, "Deterministic by design. AI on probation.", 34, "sub")
    s.text(84, 380, "Discord security and moderation, published as a specification.", 22, "sub")
    for i, k in enumerate(("pass", "hold", "act", "shadow")):
        s.marker(k, 96 + i * 260, 520, 22)
        s.text(120 + i * 260, 528, KIND[k][2], 22, KIND[k][0], 700)
    return s


def main():
    st = json.load(open(os.path.join(ROOT, "status.json")))
    os.makedirs(OUT, exist_ok=True)
    jobs = {"status-board": lambda t: status_board(t, st), "architecture-v2": architecture, "timeline": timeline,
            "case-lifecycle": case_lifecycle, "help-guard": help_guard, "shadow-vs-vote": shadow_vs_vote,
            "social-preview": social}
    for name, fn in jobs.items():
        for theme in ("dark", "light"):
            if name == "social-preview" and theme == "light":
                continue
            with open(os.path.join(OUT, f"{name}-{theme}.svg"), "w") as f:
                f.write(fn(THEMES[theme]).render())
    print("rendered", len(jobs) * 2 - 1, "files to", OUT)

if __name__ == "__main__":
    main()
