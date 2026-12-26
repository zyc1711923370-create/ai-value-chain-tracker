"""生成 AI 芯片公司收入对比图（亮色、暗色两个版本）。

依赖：pip install cairosvg；字体：思源宋体、思源黑体
运行：python scripts/make_chip_revenue_chart.py
输入：tracker/data/ai-chip-revenue.csv
输出：charts/ai-chip-revenue-light.png、charts/ai-chip-revenue-dark.png
"""
import csv
import os

import cairosvg

SANS, SERIF = "Noto Sans CJK SC", "Noto Serif CJK SC"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTES = {"NVIDIA": "含 GPU、CPU、网络和整机", "Broadcom": "含定制芯片和 AI 网络芯片",
         "AMD": "含 GPU 和服务器 CPU", "Marvell": "含定制芯片、光电互联和存储等"}
THEMES = {
    "light": dict(bg="#FFFFFF", ink="#11151C", muted="#6B7380", rule="#E1E5EB", old="#AFCFE6", new="#1E4566"),
    "dark": dict(bg="#0D1117", ink="#E6EDF3", muted="#9AA4B2", rule="#262D37", old="#2B5F8A", new="#AFCFE6"),
}


def load():
    data, growth, metric = {}, {}, {}
    with open(os.path.join(ROOT, "tracker/data/ai-chip-revenue.csv"), encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["unit"] == "%":
                growth[r["entity"]] = int(r["value"])  # 公司公布的最新同比增速
                continue
            metric[r["entity"]] = r["metric"]
            data.setdefault(r["entity"], []).append((r["date"], float(r["value"]) / 100, r["source_level"]))
    rows = [(c, metric[c], sorted(v)[-5], sorted(v)[-1], growth[c]) for c, v in data.items()]
    return sorted(rows, key=lambda r: -r[3][1])


def day(d):
    return f"{d[:4]}年{int(d[5:7])}月{int(d[8:])}日"


def build(t, rows):
    W, H, left, full = 1200, 760, 400, 560
    vmax = max(r[3][1] for r in rows)
    fastest = max(rows, key=lambda r: r[4])[0]
    title = f"{rows[0][0]} 仍占大头，{fastest} 增长最快"
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>']

    def text(x, yy, s, size=14, color=None, font=SANS, weight=400, anchor="start"):
        o.append(f'<text x="{x:.1f}" y="{yy:.1f}" font-family="{font}" font-size="{size}" '
                 f'font-weight="{weight}" text-anchor="{anchor}" fill="{color or t["ink"]}">{s}</text>')

    text(60, 72, title, 30, font=SERIF, weight=900)
    text(60, 106, "单季 AI 芯片相关收入，亿美元，使用各公司自己公布的口径", 16, t["muted"])
    o.append(f'<line x1="60" y1="130" x2="1140" y2="130" stroke="{t["ink"]}" stroke-width="2"/>')
    for x, col, name in ((left, t["new"], "最新一季"), (left + 110, t["old"], "一年前同季")):
        o.append(f'<rect x="{x}" y="152" width="14" height="14" fill="{col}"/>')
        text(x + 22, 165, name, 14)
    text(1140, 165, "同比", 14, t["muted"], anchor="end")
    for i, (c, m, old, new, g) in enumerate(rows):
        y = 190 + i * 118
        if i:
            o.append(f'<line x1="60" y1="{y - 6}" x2="1140" y2="{y - 6}" stroke="{t["rule"]}"/>')
        text(60, y + 32, c, 21, font=SERIF, weight=700)
        text(60, y + 56, f"{m}，{NOTES[c]}", 13, t["muted"])
        text(60, y + 77, f"截至{day(new[0])}", 12, t["muted"])
        for (d, v, level), yy, h, col, size, wt in ((new, y + 16, 34, t["new"], 19, 700), (old, y + 56, 22, t["old"], 14, 400)):
            w = max(v / vmax * full, 2)
            o.append(f'<rect x="{left}" y="{yy}" width="{w:.1f}" height="{h}" fill="{col}"/>')
            text(left + w + 10, yy + h / 2 + size * 0.36, f"{v + 1e-6:,.0f}" + ("*" if level == "B" else ""), size, weight=wt)
        text(1140, y + 40, f"+{g}%", 21, weight=700, anchor="end")
    text(60, H - 48, "各家口径不同，只适合看量级和增速，不能相加。* 来自业绩电话会文字稿，新闻稿未直接写明。自研芯片（如 Google TPU）没有单独披露收入，未列入。", 12, t["muted"])
    text(60, H - 26, "资料来源：各公司财报与业绩新闻稿，作者整理。", 12, t["muted"])
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    rows = load()
    for mode, theme in THEMES.items():
        out = os.path.join(ROOT, "charts", f"ai-chip-revenue-{mode}.png")
        cairosvg.svg2png(bytestring=build(theme, rows).encode("utf-8"), write_to=out, scale=2)
        print("已生成", out)
