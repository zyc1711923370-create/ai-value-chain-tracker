"""生成 Anthropic 季度收入与算力支出图（亮色、暗色两个版本）。

依赖：pip install cairosvg；字体：思源宋体、思源黑体
运行：python scripts/make_compute_bill_chart.py
输入：tracker/data/ai-lab-compute.csv
输出：charts/ai-lab-compute-light.png、charts/ai-lab-compute-dark.png
"""
import csv
import os

import cairosvg

SANS, SERIF = "Noto Sans CJK SC", "Noto Serif CJK SC"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THEMES = {
    "light": dict(bg="#FFFFFF", ink="#11151C", muted="#6B7380", rule="#E1E5EB", rev="#AFCFE6", comp="#1E4566"),
    "dark": dict(bg="#0D1117", ink="#E6EDF3", muted="#9AA4B2", rule="#262D37", rev="#AFCFE6", comp="#3F7DB0"),
}


def load():
    data = {}
    with open(os.path.join(ROOT, "tracker/data/ai-lab-compute.csv"), encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["entity"] == "Anthropic" and r["metric"] in ("季度收入", "季度算力与基础设施支出"):
                data.setdefault(r["date"], {})[r["metric"]] = float(r["value"]) / 100  # 百万美元 → 亿美元
    return [(d, data[d]["季度收入"], data[d]["季度算力与基础设施支出"]) for d in sorted(data)]


def build(t, rows):
    W, H = 1200, 760
    left, right, top, base = 150, 1130, 220, 590
    ymax = (int(max(max(r, c) for _, r, c in rows) // 50) + 1) * 50
    y = lambda v: base - v / ymax * (base - top)
    ratio = [c / r for _, r, c in rows]
    title = f"Anthropic 的算力支出占收入比重先降后升，最新一季回升至 {ratio[-1]:.0%}"
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>']

    def text(x, yy, s, size=14, color=None, font=SANS, weight=400, anchor="start"):
        o.append(f'<text x="{x:.1f}" y="{yy:.1f}" font-family="{font}" font-size="{size}" '
                 f'font-weight="{weight}" text-anchor="{anchor}" fill="{color or t["ink"]}">{s}</text>')

    text(60, 72, title, 30, font=SERIF, weight=900)
    text(60, 106, "季度收入与算力及基础设施支出，亿美元", 16, t["muted"])
    o.append(f'<line x1="60" y1="130" x2="1140" y2="130" stroke="{t["ink"]}" stroke-width="2"/>')
    for x, col, name in ((60, t["rev"], "收入"), (140, t["comp"], "算力与基础设施支出")):
        o.append(f'<rect x="{x}" y="153" width="14" height="14" fill="{col}"/>')
        text(x + 22, 166, name, 15)
    for v in range(0, ymax + 1, 50):
        o.append(f'<line x1="{left}" y1="{y(v):.1f}" x2="{right}" y2="{y(v):.1f}" stroke="{t["rule"]}"/>')
        text(left - 14, y(v) + 5, v, 13, t["muted"], anchor="end")
    step = (right - left) / len(rows)
    bw = step * 0.32
    text(60, base + 78, "支出占收入", 14, weight=700)
    o.append(f'<line x1="60" y1="{base + 54}" x2="{right}" y2="{base + 54}" stroke="{t["rule"]}"/>')
    for i, (d, r, c) in enumerate(rows):
        cx = left + step * (i + 0.5)
        for x, v, col in ((cx - bw - 1, r, t["rev"]), (cx + 1, c, t["comp"])):
            o.append(f'<rect x="{x:.1f}" y="{y(v):.1f}" width="{bw:.1f}" height="{base - y(v):.1f}" fill="{col}"/>')
            text(x + bw / 2, y(v) - 8, f"{v + 1e-6:.1f}" if v < 100 else f"{v:.0f}", 13, anchor="middle")
        month = int(d[5:7])
        text(cx, base + 22, f"{month // 3} 季度", 13, t["muted"], anchor="middle")
        if i == 0 or month == 3:
            text(cx, base + 42, d[:4], 13, weight=700, anchor="middle")
        text(cx, base + 78, f"{c / r:.0%}", 17, weight=700, anchor="middle")
    text(60, H - 30, "资料来源：Anthropic 招股书（SEC Form 424B4），季度数据未经审计，作者整理。支出包含训练、研究和服务客户所用的全部算力。", 12, t["muted"])
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    rows = load()
    for mode, theme in THEMES.items():
        out = os.path.join(ROOT, "charts", f"ai-lab-compute-{mode}.png")
        cairosvg.svg2png(bytestring=build(theme, rows).encode("utf-8"), write_to=out, scale=2)
        print("已生成", out)
