"""全仓库图表的公共样式：颜色、字体、标题和页脚。新图都从这里取色，保持一致。"""
import csv
import os

import cairosvg

SANS, SERIF = "Noto Sans CJK SC", "Noto Serif CJK SC"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THEMES = {
    "light": dict(bg="#FFFFFF", ink="#11151C", muted="#6B7380", rule="#E1E5EB", deep="#1E4566", mid="#2B5F8A",
                  blue="#5E9CC6", pale="#AFCFE6", faint="#E3EFF7", red="#B4635A", redtext="#9C4F47"),
    "dark": dict(bg="#0D1117", ink="#E6EDF3", muted="#9AA4B2", rule="#262D37", deep="#AFCFE6", mid="#5E9CC6",
                 blue="#3F7DB0", pale="#2B5F8A", faint="#1B3A54", red="#C77B72", redtext="#DE9C94"),
}


def read(name):
    with open(os.path.join(ROOT, "tracker/data", name), encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


class Canvas:
    def __init__(self, t, title, subtitle, height, notes):
        self.t, self.W, self.H, self.o = t, 1200, height, []
        self.rect(0, 0, self.W, height, t["bg"])
        self.text(60, 72, title, 30, font=SERIF, weight=900)
        self.text(60, 106, subtitle, 16, t["muted"])
        self.line(60, 130, 1140, 130, t["ink"], 2)
        for i, n in enumerate(reversed(notes)):
            self.text(60, height - 26 - 22 * i, n, 12, t["muted"])

    def text(self, x, y, s, size=14, color=None, font=SANS, weight=400, anchor="start"):
        s = str(s).replace("&", "&amp;").replace("<", "&lt;")
        self.o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
                      f'text-anchor="{anchor}" fill="{color or self.t["ink"]}">{s}</text>')

    def rect(self, x, y, w, h, fill, stroke=None, dash=None):
        extra = f' stroke="{stroke}" stroke-width="1.5"' if stroke else ""
        extra += f' stroke-dasharray="{dash}"' if dash else ""
        self.o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}"{extra}/>')

    def line(self, x1, y1, x2, y2, color, width=1):
        self.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}"/>')

    def dot(self, x, y, r, fill):
        self.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"/>')

    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.W}" height="{self.H}" '
                f'viewBox="0 0 {self.W} {self.H}">' + "\n".join(self.o) + "</svg>")


def render(name, build):
    for mode, t in THEMES.items():
        out = os.path.join(ROOT, "charts", f"{name}-{mode}.png")
        cairosvg.svg2png(bytestring=build(t).svg().encode("utf-8"), write_to=out, scale=2)
    print("已生成", name)
