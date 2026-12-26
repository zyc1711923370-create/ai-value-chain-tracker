"""生成半导体产业链各环节的图表（每张都有亮色、暗色两个版本）。

依赖：pip install cairosvg；字体：思源宋体、思源黑体
运行：python scripts/make_semiconductor_charts.py
输入：tracker/data/semiconductor-chain.csv
"""
from chart_style import SERIF, Canvas, read, render

ROWS = read("semiconductor-chain.csv")


def series(entity, metric):
    return sorted((r["date"], float(r["value"]), r["source_level"]) for r in ROWS if r["entity"] == entity and r["metric"] == metric)


def quarter(d):
    return d[:4], f"{int(d[5:7])}月{int(d[8:])}日"


def columns(c, x0, width, top, base, rows, vmax, fmt, colors, labels, size=14):
    """画一组柱子。labels 为 (大标签, 小标签)，年份只在变化时显示。"""
    step = width / len(rows)
    bw = step * 0.64
    for i, v in enumerate(rows):
        cx, h = x0 + step * (i + 0.5), v / vmax * (base - top)
        c.rect(cx - bw / 2, base - h, bw, h, colors[i])
        c.text(cx, base - h - 8, fmt(v), size, weight=700 if i == len(rows) - 1 else 400, anchor="middle")
        c.text(cx, base + 22, labels[i][1], 12, c.t["muted"], anchor="middle")
        if i == 0 or labels[i][0] != labels[i - 1][0]:
            c.text(cx, base + 40, labels[i][0], 12, weight=700, anchor="middle")
    c.line(x0, base, x0 + width, base, c.t["ink"])


def margin(t):
    seg = {r["entity"]: r["segment"] for r in ROWS if r["metric"] == "营业利润率"}
    names = {r["entity"] for r in ROWS if r["metric"] == "营业利润率"}
    data = []
    for n in names:
        s = series(n, "营业利润率")
        old, new = (s[-5], s[-1]) if len(s) > 2 else (s[0], s[-1])
        data.append((n, seg[n], old, new))
    data.sort(key=lambda r: -r[3][1])
    c = Canvas(t, "存储环节营业利润率超过芯片设计，服务器组装仍处低位", "单季营业利润率，最新一季与一年前同季对比", 230 + 48 * len(data) + 80,
               ["营业利润率 = 营业利润 ÷ 收入。各公司财季截止日不同；Broadcom 含软件业务，Samsung DS 含存储和代工。* 含媒体转述的数字，其余来自公司公告。",
                "资料来源：各公司财报与公告，作者整理。"])
    left, width = 330, 720
    x = lambda v: left + v / 100 * width
    c.dot(left + 8, 160, 7, t["deep"]); c.text(left + 24, 165, "最新一季", 14)
    c.dot(left + 118, 160, 7, t["pale"]); c.text(left + 134, 165, "一年前同季", 14)
    c.text(1140, 165, "变化，百分点", 14, t["muted"], anchor="end")
    bottom = 200 + 48 * len(data)
    for v in (0, 20, 40, 60, 80, 100):
        c.line(x(v), 190, x(v), bottom, t["rule"]); c.text(x(v), bottom + 20, f"{v}%", 12, t["muted"], anchor="middle")
    for i, (n, s, old, new) in enumerate(data):
        y = 218 + 48 * i
        up = new[1] >= old[1]
        c.text(60, y + 6, n + ("*" if "B" in (old[2], new[2]) else ""), 18, font=SERIF, weight=700)
        c.text(300, y + 5, s, 13, t["muted"], anchor="end")
        c.line(x(old[1]), y, x(new[1]), y, t["blue"] if up else t["red"], 4)
        c.dot(x(old[1]), y, 7, t["pale"]); c.dot(x(new[1]), y, 8, t["deep"] if up else t["red"])
        right = max(old[1], new[1])
        c.text(x(right) + 16, y + 5, f"{new[1]:.0f}%" if new[1] >= 10 else f"{new[1]:.1f}%", 15, weight=700)
        diff = new[1] - old[1]
        c.text(1140, y + 6, f"{'+' if up else '−'}{abs(diff):.0f}" if abs(diff) >= 1 else f"{'+' if up else '−'}{abs(diff):.1f}", 16,
               None if up else t["redtext"], weight=700, anchor="end")
    return c


def tsmc_month(t):
    s = series("TSMC", "月营收")
    v = [r[1] / 100 for r in s]
    yoy = v[-1] / v[-13] - 1
    c = Canvas(t, f"TSMC 单月营收同比增长 {yoy:.0%}，8 月以来都在 5,000 亿新台币以上", "月营收，亿新台币", 620,
               ["月营收未经审计。每月 10 日左右公布，是整条产业链里更新最快的官方数据之一。", "资料来源：TSMC 投资者关系网站，作者整理。"])
    assert min(v[-4:]) > 5000 > max(v[:-4])
    columns(c, 60, 1080, 190, 500, v, max(v), lambda a: f"{a:,.0f}", [t["pale"] if r[0] < "2026" else t["deep"] for r in s],
            [(r[0][:4], f"{int(r[0][5:])}月") for r in s], 12)
    return c


def tsmc_node(t):
    dates = ["2025-09-30", "2026-06-30", "2026-09-30"]
    nodes = ["2nm", "3nm", "5nm", "7nm"]
    get = {(r["date"], r["metric"]): float(r["value"]) for r in ROWS if r["entity"] == "TSMC"}
    c = Canvas(t, "先进制程占 TSMC 晶圆收入近八成，2nm 开始放量", "各制程占晶圆收入的比重，%", 560,
               ["先进制程指 7nm 及以下。数字越小，制程越先进。其他成熟制程由 100% 减去先进制程合计得出。", "资料来源：TSMC 2026 年第三季度管理层报告，作者整理。"])
    cols = [t["deep"], t["mid"], t["blue"], t["pale"], t["faint"]]
    for i, d in enumerate(dates):
        y, x, vals = 190 + i * 100, 230.0, [get[d, n + " 占晶圆收入"] for n in nodes]
        c.text(60, y + 38, f"{d[:4]} 年 {int(d[5:7]) // 3} 季度", 17, font=SERIF, weight=700)
        for n, v, col in zip(nodes + ["其他"], vals + [100 - sum(vals)], cols):
            w = v / 100 * 910
            if v:
                c.rect(x, y, w - 2, 60, col)
                dark = col in ((t["deep"], t["mid"]) if t["bg"] == "#FFFFFF" else (t["blue"], t["pale"], t["faint"]))
                ink = "#FFFFFF" if dark else "#11151C"
                if v >= 6:
                    c.text(x + w / 2, y + 27, n, 13, ink, anchor="middle"); c.text(x + w / 2, y + 47, f"{v:.0f}", 16, ink, weight=700, anchor="middle")
                else:
                    c.text(x, y - 7, f"{n} {v:.0f}", 13)
            x += w
    return c


def asml(t):
    s, g = series("ASML", "净销售额"), series("ASML", "毛利率")
    lo, hi = series("ASML", "净销售额指引下限")[0][1] / 100, series("ASML", "净销售额指引上限")[0][1] / 100
    v = [r[1] / 100 for r in s]
    c = Canvas(t, f"ASML 销售额创新高，下一季指引升至 {lo:.0f} 亿至 {hi:.0f} 亿欧元", "季度净销售额，亿欧元；下方为毛利率", 660,
               ["虚线框为公司给出的四季度指引区间，不是实际值。ASML 2026 年起不再在季度新闻稿中列出新增订单额，因此改看销售额和指引。", "资料来源：ASML 季度财务报表与新闻稿，作者整理。"])
    base, top, step = 480, 190, 1080 / 6
    y = lambda a: base - a / hi * (base - top)
    for i, a in enumerate(v):
        cx = 60 + step * (i + .5)
        c.rect(cx - 55, y(a), 110, base - y(a), t["deep"] if i == 4 else t["blue"])
        c.text(cx, y(a) - 9, f"{a:.0f}", 16, weight=700 if i == 4 else 400, anchor="middle")
        c.text(cx, base + 78, f"{g[i][1]:.1f}%", 16, weight=700, anchor="middle")
        q = {"09": "3", "12": "4", "03": "1", "06": "2"}[s[i][0][5:7]]
        c.text(cx, base + 22, q + " 季度", 13, t["muted"], anchor="middle")
        if i in (0, 2): c.text(cx, base + 40, s[i][0][:4], 13, weight=700, anchor="middle")
    cx = 60 + step * 5.5
    c.rect(cx - 55, y(lo), 110, base - y(lo), t["faint"], t["blue"], "5 4"); c.rect(cx - 55, y(hi), 110, y(lo) - y(hi), "none", t["blue"], "5 4")
    c.text(cx, y(hi) - 9, f"{lo:.0f}–{hi:.0f}", 16, anchor="middle"); c.text(cx, base + 22, "4 季度指引", 13, t["muted"], anchor="middle")
    c.text(cx, base + 78, "约 57%", 16, t["muted"], anchor="middle")
    c.line(60, base, 1140, base, t["ink"]); c.line(60, base + 54, 1140, base + 54, t["rule"])
    return c


def memory(t):
    c = Canvas(t, "主要存储厂商营业利润率均已超过 70%", "季度营业利润率，%", 820,
               ["1Q26 指 2026 年第一季度。Micron 按财季列示，FQ1-27 截至 2026 年 12 月 3 日。Samsung DS 为半导体部门，含晶圆代工业务。",
                "资料来源：各公司财报与公告（Samsung DS 4Q25 引自媒体报道），作者整理。"])
    groups = (("综合存储厂商（DRAM、HBM、NAND）", ("SK hynix", "Samsung DS", "Micron")), ("NAND 专业厂商", ("Kioxia", "SanDisk")))
    for g, (label, names) in enumerate(groups):
        y0 = 170 + g * 295
        c.text(60, y0, label, 14, t["muted"])
        for k, n in enumerate(names):
            s, x0 = series(n, "营业利润率")[-6:], 60 + k * 370
            c.text(x0, y0 + 30, n, 19, font=SERIF, weight=700)
            fiscal = ["FQ4-25", "FQ1-26", "FQ2-26", "FQ3-26", "FQ4-26", "FQ1-27"]
            labels = [("", fiscal[i] if n == "Micron" else f"{d[5] if 'Q' in d else int(d[5:7]) // 3}Q{d[2:4]}") for i, (d, _, _) in enumerate(s)]
            columns(c, x0, 340, y0 + 60, y0 + 215, [r[1] for r in s], 90, lambda a: f"{a:.0f}", [t["blue"]] * (len(s) - 1) + [t["deep"]], labels, 14)
    return c


def share(t):
    c = Canvas(t, "Samsung 在 DRAM 和 NAND 居首，SK hynix 在 HBM 领先", "按收入计算的市场份额，%", 600,
               ["DRAM 份额包含 HBM。NAND 中 SK hynix 的份额由其收入换算得出。其他为 100% 减去所列公司。", "资料来源：TrendForce（机构估算，非官方统计），作者整理。"])
    light = t["bg"] == "#FFFFFF"
    colors = {"Samsung": t["deep"], "SK hynix": t["blue"], "Micron": t["pale"], "Kioxia": t["mid"], "SanDisk": t["faint"], "其他": t["rule"]}
    for i, (m, when) in enumerate((("DRAM", "3Q26"), ("HBM", "2026 年"), ("NAND", "3Q26"))):
        y, x = 175 + i * 115, 220.0
        c.text(60, y + 32, m, 22, font=SERIF, weight=700); c.text(60, y + 56, when, 13, t["muted"])
        rows = sorted(((r["entity"], float(r["value"])) for r in ROWS if r["metric"] == m + " 收入份额"), key=lambda r: list(colors).index(r[0]))
        rest = 100 - sum(v for _, v in rows)
        for n, v in rows + ([("其他", rest)] if rest > 0.5 else []):
            w = v / 100 * 920
            c.rect(x, y, w - 2, 72, colors[n])
            white = n in (("Samsung", "Kioxia") if light else ("SK hynix", "Micron", "SanDisk", "其他"))
            ink = "#FFFFFF" if white else "#11151C"
            c.text(x + w / 2, y + 31, n, 14, ink, anchor="middle"); c.text(x + w / 2, y + 55, f"{v:.3g}", 18, ink, weight=700, anchor="middle")
            x += w
    return c


def ranges(c, items, vmax, fmt, base=490, top=190, faded=()):
    step = 1080 / len(items)
    y = lambda a: base - a / vmax * (base - top)
    for i, (lab, lo, hi) in enumerate(items):
        cx, f = 60 + step * (i + .5), lab in faded
        c.rect(cx - 50, y(lo), 100, base - y(lo), c.t["pale"] if f else c.t["blue"])
        if hi > lo: c.rect(cx - 50, y(hi), 100, y(lo) - y(hi), c.t["blue"] if f else c.t["deep"])
        c.text(cx, y(hi) - 10, fmt(lo, hi), 17, weight=700, anchor="middle"); c.text(cx, base + 24, lab, 14, c.t["muted"], anchor="middle")
    c.line(60, base, 1140, base, c.t["ink"])


def dram(t):
    lo, hi = series("TrendForce", "普通 DRAM 合约价环比下限"), series("TrendForce", "普通 DRAM 合约价环比上限")
    items = [(f"{a[0][5]}Q{a[0][2:4]}", a[1], b[1]) for a, b in zip(lo, hi)]
    c = Canvas(t, "DRAM 合约价涨幅持续收窄，预计 1Q27 降至 3%–8%", "普通 DRAM 合约价季度环比涨幅，%", 610,
               ["柱顶色块表示估算区间。1Q26 为事后统计，其余为各季公布的预测。HBM 按年议价，不在其中。TrendForce 预计基准情形下 1Q28 开始下跌。",
                "资料来源：TrendForce 新闻稿（机构估算，非官方统计），作者整理。"])
    ranges(c, items, 98, lambda a, b: f"{a:.0f}–{b:.0f}%", 500)
    return c


def cowos(t):
    lo, hi = series("TSMC", "CoWoS 月产能估算下限"), series("TSMC", "CoWoS 月产能估算上限")
    items = [(a[0] + (" 年" if a[0] in ("2024", "2027") else " 年底"), a[1] / 1e4, b[1] / 1e4) for a, b in zip(lo, hi)]
    c = Canvas(t, "先进封装产能持续扩张，估算显示 2027 年还会明显增加", "TSMC CoWoS 月产能估算，万片", 620,
               ["柱顶色块表示不同机构估算的区间。TSMC 不公布 CoWoS 具体产能，以上均为机构估算，误差可能较大；2027 年为预测。",
                "TSMC 公开说过的是：2022 至 2027 年 CoWoS 产能年均复合增长率超过 80%。", "资料来源：TrendForce 汇总的机构估算，作者整理。"])
    ranges(c, items, 22.75, lambda a, b: f"{a:g}" if a == b else f"{a:g}–{b:g}")
    return c


def arista(t):
    s, g = series("Arista", "收入"), series("Arista", "收入同比")
    c = Canvas(t, f"网络需求加速，Arista 收入同比增速升至 {g[-1][1]:.1f}%", "季度收入，亿美元；下方为同比增速", 620,
               ["Arista 主营数据中心交换机，收入不全部来自 AI。", "资料来源：Arista 业绩新闻稿，作者整理。"])
    base, step = 460, 1080 / 5
    for i, r in enumerate(s):
        cx, h = 60 + step * (i + .5), r[1] / s[-1][1] * 260
        c.rect(cx - 60, base - h, 120, h, t["deep"] if i == 4 else t["blue"])
        c.text(cx, base - h - 9, f"{r[1] / 100:.1f}", 16, weight=700 if i == 4 else 400, anchor="middle")
        c.text(cx, base + 22, f"{int(r[0][5:7]) // 3} 季度", 13, t["muted"], anchor="middle")
        if i in (0, 2): c.text(cx, base + 40, r[0][:4], 13, weight=700, anchor="middle")
        c.text(cx, base + 78, f"+{g[i][1]:.1f}%", 17, weight=700, anchor="middle")
    c.line(60, base, 1140, base, t["ink"]); c.line(60, base + 54, 1140, base + 54, t["rule"])
    return c


def odm(t):
    names = ["Foxconn", "Wistron", "Quanta", "Wiwynn"]
    note = {r["entity"]: r["note"].split("；")[1] for r in ROWS if r["metric"] == "月营收" and r["segment"] == "组装"}
    c = Canvas(t, "服务器代工厂营收高速增长，营业利润率仍低于 4%", "2026 年 11 月营收，亿新台币", 620,
               ["营收为媒体转述的公司公告，尚未逐一核对原文。利润率为 Foxconn 与 Quanta 三季度营业利润率，分别为 3.8% 和 2.9%。", "资料来源：公司月营收公告（经媒体转述）、公司财报，作者整理。"])
    c.text(1140, 165, "同比", 14, t["muted"], anchor="end")
    for i, n in enumerate(names):
        y, v, g = 195 + 85 * i, series(n, "月营收")[0][1], series(n, "月营收同比")[0][1]
        if i: c.line(60, y - 14, 1140, y - 14, t["rule"])
        c.text(60, y + 24, n, 20, font=SERIF, weight=700); c.text(60, y + 47, note[n], 12, t["muted"])
        w = v / 12607.97 * 560
        c.rect(350, y + 6, w, 38, t["deep"]); c.text(350 + w + 12, y + 32, f"{v:,.0f}", 18, weight=700)
        c.text(1140, y + 32, f"+{g:.0f}%", 20, weight=700, anchor="end")
    return c


if __name__ == "__main__":
    for name, fn in (("semi-operating-margin", margin), ("tsmc-monthly-revenue", tsmc_month), ("tsmc-node-mix", tsmc_node), ("asml-net-sales", asml),
                     ("memory-margin", memory), ("memory-share", share), ("dram-contract-price", dram), ("cowos-capacity", cowos), ("arista-revenue", arista), ("odm-revenue", odm)):
        render(name, fn)
