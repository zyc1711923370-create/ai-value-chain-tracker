# 半导体产业链追踪

按一颗 AI 芯片从设计到装进机柜的顺序，逐个环节看数据。行业格局和公司分类见 [半导体与硬件](02-semiconductors-hardware.md)。

所有数据与逐条来源：[semiconductor-chain.csv](../tracker/data/semiconductor-chain.csv)、[ai-chip-revenue.csv](../tracker/data/ai-chip-revenue.csv)。来源等级见 [数据源手册](../tracker/data-sources.md#来源等级)。

## 一、利润分布

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/semi-operating-margin-dark.png">
  <img alt="半导体各环节公司营业利润率对比：Micron 83%，SK hynix 80%，Samsung DS 72%，NVIDIA 67%，TSMC 59%，Foxconn 3.8%，Quanta 2.9%" src="../charts/semi-operating-margin-light.png">
</picture>

- **盈利能力最强的环节由芯片设计转向存储。** 五家存储厂商的营业利润率都超过 70%，高于 NVIDIA 的 67%。
- **服务器组装环节未能分享利润。** Foxconn 利润率略升到 3.8%，Quanta 反而从 3.7% 降到 2.9%。
- **设计软件是例外。** Cadence 收入增长 22%，但利润率下降 6 个百分点，原因待查。

要回答的问题：存储的高利润来自涨价，而价格有周期；NVIDIA、TSMC、ASML 的利润来自难以替代。哪一种更持久？

## 二、芯片设计

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/ai-chip-revenue-dark.png">
  <img alt="四家 AI 芯片公司最新一季收入对比：NVIDIA 1076亿美元，Broadcom 223亿美元，AMD 85亿美元，Marvell 27亿美元" src="../charts/ai-chip-revenue-light.png">
</picture>

- NVIDIA 仍占大头，Broadcom 增长最快。口径差异、TPU 的归属和 AI 芯片公司分类，见 [半导体与硬件主页面](02-semiconductors-hardware.md#ai-芯片公司收入)。

## 三、晶圆制造

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/tsmc-monthly-revenue-dark.png">
  <img alt="TSMC 2025年1月至2026年11月月营收柱状图，2026年11月为5619亿新台币，同比增长64%" src="../charts/tsmc-monthly-revenue-light.png">
</picture>

- 2026 年前 11 个月累计 5.05 万亿新台币，已超过 2025 年全年的 3.81 万亿。
- 主流先进 AI 芯片大多由 TSMC 代工，所以它的营收也能间接反映 Google TPU 等没有单独披露收入的自研芯片。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/tsmc-node-mix-dark.png">
  <img alt="TSMC 各制程占晶圆收入比重：2026年三季度2nm占8%，3nm占33%，5nm占28%，7nm占10%" src="../charts/tsmc-node-mix-light.png">
</picture>

- 2nm 从二季度的 3% 升到三季度的 8%。公司称新制程爬坡拉低了毛利率，三季度为 66.4%，低于二季度的 67.7%。
- 三季度资本开支 138 亿美元，前三季度合计 406 亿美元。

## 四、制造设备

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/asml-net-sales-dark.png">
  <img alt="ASML 季度净销售额：2026年三季度117亿欧元，四季度指引142亿至152亿欧元" src="../charts/asml-net-sales-light.png">
</picture>

- 晶圆厂扩产要先买设备，因此设备销售是产能的先行指标。
- 三季度净销售额 117 亿欧元，毛利率 57.5%；四季度指引的中点比三季度高约 26%。

## 五、先进封装

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/cowos-capacity-dark.png">
  <img alt="TSMC CoWoS 月产能估算：2024年3.5万片，2025年底7至8万片，2026年底11.5至14万片，2027年17至22.75万片" src="../charts/cowos-capacity-light.png">
</picture>

- 2026 年 6 月的报道引述机构估算，供需缺口将从约 20% 收窄到年底的约 10%，瓶颈在缓解但没有消失（[TrendForce](https://www.trendforce.com/news/2026/06/15/news-tsmc-cowos-supply-demand-gap-reportedly-seen-narrowing-from-20-to-10-by-end-2026-as-capacity-expands/)）。
- NVIDIA 等客户各分到多少产能，目前的转述互相冲突，暂不采用，见 [待核实清单](../tracker/to-verify.md)。

## 六、存储

存储分三种，用途不同，厂商也不完全相同。

| 种类 | 用在哪 | 主要厂商 |
|---|---|---|
| HBM | 与 AI 芯片封装在一起，带宽最高 | SK hynix、Samsung、Micron |
| DRAM | 服务器、电脑、手机的内存，断电数据丢失 | Samsung、SK hynix、Micron |
| NAND | 固态硬盘，断电数据保留 | Samsung、SK hynix、Kioxia、Micron、SanDisk |

HBM 由多层 DRAM 堆叠而成，两者争用同一批产能。

### 市场份额

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/memory-share-dark.png">
  <img alt="存储市场份额：DRAM Samsung 37.8%，SK hynix 28.7%，Micron 20.6%；HBM SK hynix 45%，Samsung 34%，Micron 21%；NAND Samsung 27.9%，SK hynix 17.6%，Kioxia 15%，Micron 14.5%，SanDisk 11%" src="../charts/memory-share-light.png">
</picture>

- Samsung 在 DRAM 和 NAND 都是第一，但 2026 年在 HBM 上落后于 SK hynix。
- TrendForce 预计 Samsung 会在 2027 年重回 HBM 第一。原因之一是 SK hynix 与 NVIDIA 长期绑定，HBM4 定价略低于同行（[原文](https://www.trendforce.com/presscenter/news/20261224-13372.html)）。

### 盈利能力

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/memory-margin-dark.png">
  <img alt="五家存储厂商季度营业利润率：最新一季 Micron 83%，SK hynix 80%，Kioxia 80%，SanDisk 80%，Samsung 半导体部门 72%" src="../charts/memory-margin-light.png">
</picture>

- 五家最新一季都在 72% 以上。Samsung 半导体部门在 2025 年 2 季度只有 1%，是反差最大的一家。
- SK hynix 起点最高，2025 年 2 季度已有 41%，当时它在 HBM 上领先。
- NAND 专业厂商 Kioxia 和 SanDisk 的盈利改善滞后，2026 年 1 季度才大幅跳升。
- Samsung 的数字含代工业务，会拉低整体利润率，不能直接说明它的存储业务不如同行。

### 价格走势

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/dram-contract-price-dark.png">
  <img alt="普通 DRAM 合约价季度环比涨幅：2026年一季度93至98%，二季度58至63%，三季度13至18%，四季度10至15%，2027年一季度3至8%" src="../charts/dram-contract-price-light.png">
</picture>

- 价格仍在上涨，但涨幅连续收窄。TrendForce 预计 2027 年下半年走平，基准情形下 2028 年 1 季度开始下跌，悲观情形提前到 2027 年 4 季度（[原文](https://www.trendforce.com/presscenter/news/20261127-13327.html)）。
- 缓冲因素：DRAM 近一半采购量受长期协议的价格上限约束；多数 NAND 厂商已用长期协议锁定 2027 年一半产能。
- 对下游的影响：存储涨价会推高 AI 服务器成本，科技巨头同样的资本开支能买到的算力变少。

### 待回答的问题

- 长期协议能让这轮周期变得更长，还是只是推迟下跌？
- 高利润会不会引来扩产，重演以往的过剩？

## 七、网络

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/arista-revenue-dark.png">
  <img alt="Arista 季度收入从23.1亿美元升至36.6亿美元，同比增速从27.5%升至58.5%" src="../charts/arista-revenue-light.png">
</picture>

- 算力集群越大，芯片之间的连接越重要。Arista 收入增速连续四个季度加快。
- 光模块（800G、1.6T）没有找到可靠的季度出货数据，暂时空缺。

## 八、服务器组装

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/odm-revenue-dark.png">
  <img alt="2026年11月营收：Foxconn 12608亿新台币，Wistron 5609亿，Quanta 3702亿，Wiwynn 1716亿" src="../charts/odm-revenue-light.png">
</picture>

- 月营收是观察服务器出货节奏的最快指标，但各家都含有非 AI 业务。
- 收入接近翻倍，利润率却停在 3% 左右，说明价值留在了上游部件。

## 数据质量

| 环节 | 来源等级 | 说明 |
|---|---|---|
| 设计、制造、设备、存储厂商、网络 | A | 公司财报与公告；Arista 2025 年三季度的同比增速、Samsung 2025 年四季度利润率为 B |
| DRAM 合约价、存储市场份额 | B | TrendForce 机构估算 |
| CoWoS 产能 | B | 多家机构估算的汇总，TSMC 不公布 |
| 组装厂月营收与 Quanta 利润率 | B | 媒体转述公司公告，待换成原文 |

## 更新记录

- 2026-12-26：存储部分重做，厂商扩到五家，统一为营业利润率，加入市场份额
- 2026-12-26：建立页面，覆盖八个环节
