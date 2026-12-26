"""生成首页的 AI 产业链全景图（亮色、暗色两个版本）。

依赖：pip install cairosvg
字体：思源宋体（Noto Serif CJK SC）、思源黑体（Noto Sans CJK SC），需在本机安装。
运行：python scripts/make_value_chain_map.py
输出：assets/value-chain-map-light.png、assets/value-chain-map-dark.png
"""
import os
import unicodedata

import cairosvg

SANS = "Noto Sans CJK SC"
SERIF = "Noto Serif CJK SC"

# 自上而下：层级名称、本层关注的问题、细分环节
LAYERS = [
    ("应用层", "谁在为 AI 付费", ["C端应用", "B端应用", "垂直行业", "物理AI"]),
    ("中间层", "如何把模型变成产品", ["数据服务", "开发工具链", "智能体平台"]),
    ("模型层", "智能由谁生产、怎么定价", ["闭源大模型", "开源大模型", "模型调用服务"]),
    ("云与算力服务", "算力如何出租与融资", ["科技巨头云", "新兴云厂商", "算力租赁"]),
    ("半导体与硬件", "算力由哪些部件构成", ["芯片设计", "代工与封装", "存储", "网络与光模块", "服务器"]),
    ("能源与数据中心", "算力需要多少电和地", ["电力与电网", "制冷与配电", "数据中心建设与运营"]),
]
CROSS = ["资本与融资", "政策与地缘", "人才与供给"]
FOOTNOTE = "资料来源：作者整理，分层参考 Morgan Stanley 等机构的研究框架　　更新于 2026 年 12 月"

THEMES = {
    "light": dict(bg="#FFFFFF", ink="#11151C", body="#2A2F38", muted="#6B7380", faint="#8A93A1",
                  rule="#E1E5EB", soft="#5E9CC6", soft_text="#2F7299", infra="#1E4566"),
    "dark": dict(bg="#0D1117", ink="#E6EDF3", body="#C9D1D9", muted="#9AA4B2", faint="#7D8796",
                 rule="#262D37", soft="#AFCFE6", soft_text="#AFCFE6", infra="#5E9CC6"),
}


def text_width(s, size):
    return sum(size if unicodedata.east_asian_width(c) in ("W", "F") else size * 0.6 for c in s)


def build(t):
    W, H = 1200, 820
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>',
         f'<text x="60" y="86" font-family="{SERIF}" font-weight="900" font-size="40" fill="{t["ink"]}">AI 产业链全景</text>',
         f'<text x="60" y="122" font-family="{SANS}" font-size="16" fill="{t["muted"]}">从晶圆到 Token：六层结构，以及钱如何自上而下流动</text>',
         f'<line x1="60" y1="148" x2="1140" y2="148" stroke="{t["ink"]}" stroke-width="2"/>']
    y, rh = 172, 80
    top = y
    for i, (name, question, segments) in enumerate(LAYERS):
        color = t["soft"] if i < 3 else t["infra"]
        o.append(f'<rect x="200" y="{y + 12}" width="5" height="{rh - 24}" fill="{color}"/>')
        o.append(f'<text x="226" y="{y + 38}" font-family="{SERIF}" font-weight="600" font-size="14" fill="{t["faint"]}">{6 - i:02d}</text>')
        o.append(f'<text x="260" y="{y + 38}" font-family="{SERIF}" font-weight="700" font-size="22" fill="{t["ink"]}">{name}</text>')
        o.append(f'<text x="260" y="{y + 62}" font-family="{SANS}" font-size="13" fill="{t["muted"]}">{question}</text>')
        cx = 520
        for seg in segments:
            o.append(f'<text x="{cx}" y="{y + 46}" font-family="{SANS}" font-size="15" fill="{t["body"]}">{seg}</text>')
            cx += text_width(seg, 15) + 34
        if i < len(LAYERS) - 1:
            o.append(f'<line x1="200" y1="{y + rh}" x2="1000" y2="{y + rh}" stroke="{t["rule"]}" stroke-width="1"/>')
        y += rh
    bot = y
    groups = ((top + 8, top + 3 * rh - 8, "软件与智能", "轻资产", t["soft"], t["soft_text"]),
              (top + 3 * rh + 8, bot - 8, "物理基础设施", "重资产", t["infra"], t["infra"]))
    for y0, y1, label, sub, color, label_color in groups:
        mid = (y0 + y1) / 2
        o.append(f'<path d="M1020 {y0} H1032 V{y1} H1020" fill="none" stroke="{color}" stroke-width="1.5"/>')
        o.append(f'<text x="1046" y="{mid - 4}" font-family="{SANS}" font-weight="700" font-size="15" fill="{label_color}">{label}</text>')
        o.append(f'<text x="1046" y="{mid + 18}" font-family="{SANS}" font-size="12" fill="{t["muted"]}">{sub}</text>')
    ax = 140
    o.append(f'<text x="{ax}" y="{top + 14}" font-family="{SANS}" font-size="12" text-anchor="middle" fill="{t["muted"]}">用户与企业付费</text>')
    o.append(f'<line x1="{ax}" y1="{top + 28}" x2="{ax}" y2="{bot - 30}" stroke="{t["ink"]}" stroke-width="1.2"/>')
    o.append(f'<path d="M{ax - 6} {bot - 38} L{ax} {bot - 28} L{ax + 6} {bot - 38}" fill="none" stroke="{t["ink"]}" stroke-width="1.2"/>')
    o.append(f'<text x="{ax}" y="{bot - 8}" font-family="{SANS}" font-size="12" text-anchor="middle" fill="{t["muted"]}">资本开支落地</text>')
    for k, ch in enumerate("资金流向"):
        o.append(f'<text x="{ax - 24}" y="{(top + bot) / 2 - 30 + k * 22}" font-family="{SERIF}" font-weight="700" font-size="15" text-anchor="middle" fill="{t["ink"]}">{ch}</text>')
    sy = bot + 22
    o.append(f'<rect x="200" y="{sy}" width="800" height="52" fill="none" stroke="{t["faint"]}" stroke-dasharray="5 4"/>')
    o.append(f'<text x="224" y="{sy + 32}" font-family="{SERIF}" font-weight="700" font-size="16" fill="{t["ink"]}">横向主题</text>')
    cx = 520
    for item in CROSS:
        o.append(f'<text x="{cx}" y="{sy + 32}" font-family="{SANS}" font-size="15" fill="{t["body"]}">{item}</text>')
        cx += text_width(item, 15) + 34
    o.append(f'<text x="1046" y="{sy + 32}" font-family="{SANS}" font-size="12" fill="{t["muted"]}">贯穿各层</text>')
    o.append(f'<line x1="60" y1="{H - 50}" x2="1140" y2="{H - 50}" stroke="{t["rule"]}"/>')
    o.append(f'<text x="60" y="{H - 24}" font-family="{SANS}" font-size="12" fill="{t["faint"]}">{FOOTNOTE}</text>')
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for mode, theme in THEMES.items():
        out = os.path.join(root, "assets", f"value-chain-map-{mode}.png")
        cairosvg.svg2png(bytestring=build(theme).encode("utf-8"), write_to=out, scale=2)
        print("已生成", out)
