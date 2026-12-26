"""生成四大科技巨头季度自由现金流图（亮色、暗色两个版本）。

依赖：pip install cairosvg；字体：思源宋体、思源黑体
运行：python scripts/make_fcf_chart.py
输入：tracker/data/hyperscaler-operating-cash-flow.csv、tracker/data/hyperscaler-capex.csv
输出：charts/hyperscaler-fcf-light.png、charts/hyperscaler-fcf-dark.png
"""
import csv
import os

import cairosvg

SANS, SERIF = "Noto Sans CJK SC", "Noto Serif CJK SC"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMPANIES = ["Amazon", "Alphabet", "Meta", "Microsoft"]
THEMES = {
    "light": dict(bg="#FFFFFF", ink="#11151C", muted="#6B7380", rule="#E1E5EB", pos="#5E9CC6", neg="#B4635A", negtext="#9C4F47"),
    "dark": dict(bg="#0D1117", ink="#E6EDF3", muted="#9AA4B2", rule="#262D37", pos="#5E9CC6", neg="#C77B72", negtext="#DE9C94"),
}


def read(name):
    with open(os.path.join(ROOT, "tracker/data", name), encoding="utf-8-sig") as f:
        return {(r["entity"], r["date"]): float(r["value"]) for r in csv.DictReader(f)}


def load():
    ocf, capex = read("hyperscaler-operating-cash-flow.csv"), read("hyperscaler-capex.csv")
    assert ocf.keys() == capex.keys(), "两份数据的公司或季度不一致"
    dates = sorted({d for _, d in ocf})
    return dates, {c: [(ocf[c, d] - capex[c, d]) / 100 for d in dates] for c in COMPANIES}


def num(v):
    s = f"{abs(v):,.0f}"
    return f"−{s}" if v < 0 and s != "0" else s


def build(t, dates, fcf):
    W, ymax, scale = 1200, 300, 0.33  # scale：每亿美元对应的像素，四张图一致
    assert all(v < ymax for vals in fcf.values() for v in vals), "数值超出坐标轴范围，需要调整 ymax"
    rows = [COMPANIES[i:i + 2] for i in range(0, len(COMPANIES), 2)]
    heights = [(ymax - min(min(fcf[c]) for c in row)) * scale + 24 for row in rows]
    tops = [200, 200 + heights[0] + 120]
    H = int(tops[1] + heights[1] + 110)
    negative = [c for c in COMPANIES if fcf[c][-1] < 0]
    positive = [c for c in COMPANIES if fcf[c][-1] >= 0]
    count = {1: "一", 2: "两", 3: "三"}.get(len(negative))
    if count:
        title = f"{'、'.join(positive)}的自由现金流仍为正，其余{count}家都已转负"
    else:
        title = "四大科技巨头季度自由现金流"
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>']

    def text(x, yy, s, size=14, color=None, font=SANS, weight=400, anchor="start"):
        o.append(f'<text x="{x:.1f}" y="{yy:.1f}" font-family="{font}" font-size="{size}" '
                 f'font-weight="{weight}" text-anchor="{anchor}" fill="{color or t["ink"]}">{s}</text>')

    text(60, 72, title, 30, font=SERIF, weight=900)
    text(60, 106, "季度自由现金流（经营现金流减现金资本开支），亿美元，四张图比例尺相同", 16, t["muted"])
    o.append(f'<line x1="60" y1="130" x2="1140" y2="130" stroke="{t["ink"]}" stroke-width="2"/>')
    pw = 510
    for k, c in enumerate(COMPANIES):
        x0, y0, ph = 60 + (k % 2) * 570, tops[k // 2], heights[k // 2]
        y = lambda v: y0 + (ymax - v) * scale
        text(x0, y0 - 24, c, 20, font=SERIF, weight=700)
        step = pw / len(dates)
        bw = step * 0.66
        for i, d in enumerate(dates):
            cx, v = x0 + step * (i + 0.5), fcf[c][i]
            color = t["pos"] if v >= 0 else t["neg"]
            o.append(f'<rect x="{cx - bw / 2:.1f}" y="{min(y(v), y(0)):.1f}" width="{bw:.1f}" height="{max(abs(y(v) - y(0)), 1.5):.1f}" fill="{color}"/>')
            last = i == len(dates) - 1
            text(cx, y(v) - 8 if v >= 0 else y(v) + 18, num(v), 15 if last else 13,
                 t["negtext"] if v < 0 else t["ink"], weight=700 if last else 400, anchor="middle")
            month = int(d[5:7])
            text(cx, y0 + ph + 20, f"{month // 3} 季度", 12, t["muted"], anchor="middle")
            if i == 0 or month == 3:
                text(cx, y0 + ph + 38, d[:4], 12, weight=700, anchor="middle")
        o.append(f'<line x1="{x0}" y1="{y(0):.1f}" x2="{x0 + pw}" y2="{y(0):.1f}" stroke="{t["ink"]}"/>')
    text(60, H - 28, "资料来源：各公司财报现金流量表，作者整理。四家统一口径，未扣除融资租赁本金、未加回资产处置收入，与部分公司自行披露的数字略有差异。", 12, t["muted"])
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    dates, fcf = load()
    for mode, theme in THEMES.items():
        out = os.path.join(ROOT, "charts", f"hyperscaler-fcf-{mode}.png")
        cairosvg.svg2png(bytestring=build(theme, dates, fcf).encode("utf-8"), write_to=out, scale=2)
        print("已生成", out)
