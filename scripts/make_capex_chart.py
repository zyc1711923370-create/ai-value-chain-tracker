"""生成四大科技巨头季度现金资本开支图（亮色、暗色两个版本）。

依赖：pip install cairosvg；字体：思源宋体、思源黑体
运行：python scripts/make_capex_chart.py
输入：tracker/data/hyperscaler-capex.csv
输出：charts/hyperscaler-capex-light.png、charts/hyperscaler-capex-dark.png
"""
import csv
import os

import cairosvg

SANS, SERIF = "Noto Sans CJK SC", "Noto Serif CJK SC"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# 自下而上的堆叠顺序
COMPANIES = ["Amazon", "Alphabet", "Microsoft", "Meta"]
THEMES = {
    "light": dict(bg="#FFFFFF", ink="#11151C", muted="#6B7380", rule="#E1E5EB",
                  colors=["#1E4566", "#2B5F8A", "#5E9CC6", "#AFCFE6"]),
    "dark": dict(bg="#0D1117", ink="#E6EDF3", muted="#9AA4B2", rule="#262D37",
                 colors=["#2B5F8A", "#5E9CC6", "#AFCFE6", "#E3EFF7"]),
}


def load():
    data = {}
    with open(os.path.join(ROOT, "tracker/data/hyperscaler-capex.csv"), encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            data.setdefault(r["date"], {})[r["entity"]] = float(r["value"]) / 100  # 百万美元 → 亿美元
    dates = sorted(data)
    for d in dates:
        assert set(data[d]) == set(COMPANIES), f"{d} 数据不完整"
    return dates, data


def build(t, dates, data):
    W, H = 1200, 720
    left, right, top, base = 110, 1010, 190, 610
    totals = [sum(data[d].values()) for d in dates]
    ymax = (int(max(totals) // 500) + 1) * 500
    y = lambda v: base - v / ymax * (base - top)
    latest, year_ago = totals[-1], totals[-5]
    title = f"四大科技巨头单季资本开支升至 {latest:,.0f} 亿美元，是一年前的 {latest / year_ago:.1f} 倍"
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>']

    def text(x, yy, s, size=14, color=None, font=SANS, weight=400, anchor="start"):
        o.append(f'<text x="{x:.1f}" y="{yy:.1f}" font-family="{font}" font-size="{size}" '
                 f'font-weight="{weight}" text-anchor="{anchor}" fill="{color or t["ink"]}">{s}</text>')

    text(60, 72, title, 30, font=SERIF, weight=900)
    text(60, 106, "季度现金资本开支，亿美元，按自然季度", 16, t["muted"])
    o.append(f'<line x1="60" y1="130" x2="1140" y2="130" stroke="{t["ink"]}" stroke-width="2"/>')
    for v in range(0, ymax + 1, 500):
        o.append(f'<line x1="{left}" y1="{y(v):.1f}" x2="{right}" y2="{y(v):.1f}" stroke="{t["rule"]}"/>')
        text(left - 14, y(v) + 5, f"{v:,}", 13, t["muted"], anchor="end")
    step = (right - left) / len(dates)
    bw = step * 0.62
    for i, d in enumerate(dates):
        x, acc = left + step * i + (step - bw) / 2, 0
        for c, col in zip(COMPANIES, t["colors"]):
            v = data[d][c]
            o.append(f'<rect x="{x:.1f}" y="{y(acc + v):.1f}" width="{bw:.1f}" height="{y(acc) - y(acc + v) - 1:.1f}" fill="{col}"/>')
            if i == len(dates) - 1:
                mid = y(acc + v / 2)
                o.append(f'<rect x="{right + 6}" y="{mid - 6:.1f}" width="12" height="12" fill="{col}"/>')
                text(right + 26, mid + 5, f"{c} {v:,.0f}", 15)
            acc += v
        text(x + bw / 2, y(acc) - 10, f"{acc:,.0f}", 15, weight=700, anchor="middle")
        year, month = d[:4], int(d[5:7])
        text(x + bw / 2, base + 24, f"{month // 3} 季度", 13, t["muted"], anchor="middle")
        if i == 0 or month == 3:
            text(x + bw / 2, base + 44, year, 13, t["ink"], weight=700, anchor="middle")
    text(60, H - 30, "资料来源：各公司财报现金流量表，作者整理。不含融资租赁；Amazon 为全公司口径，包含物流等非 AI 投入。", 12, t["muted"])
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    dates, data = load()
    for mode, theme in THEMES.items():
        out = os.path.join(ROOT, "charts", f"hyperscaler-capex-{mode}.png")
        cairosvg.svg2png(bytestring=build(theme, dates, data).encode("utf-8"), write_to=out, scale=2)
        print("已生成", out)
