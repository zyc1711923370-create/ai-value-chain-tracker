# 02 半导体与硬件

> **本层关注的问题**：算力由哪些部件构成？每个部件能分到多少钱？
>
> **属性**：物理基础设施（重资产）　｜　[返回全景图](../README.md)　｜　[产业链总览](00-overview.md)

## 结构图

```mermaid
flowchart LR
    D[芯片设计<br/>GPU、定制芯片]:::infra --> F[代工与先进封装]:::infra
    M[存储<br/>HBM]:::infra --> F
    F --> S[服务器与机柜<br/>ODM、OEM 组装]:::infra
    N[网络与光模块]:::infra --> S
    M2[存储<br/>服务器内存、SSD、HDD]:::infra --> S
    S --> CL[云与算力服务]:::ext
    classDef infra fill:#1E4566,stroke:#14304A,color:#FFFFFF
    classDef ext fill:#F0F2F5,stroke:#8A93A1,color:#2E3440,stroke-dasharray:4 3
```

## 细分环节

| 环节 | 做什么 | 代表公司（初步，持续补充） |
|---|---|---|
| 芯片设计 | 设计 GPU 和定制 AI 芯片，委托代工厂生产 | NVIDIA、AMD、Broadcom、Marvell、MediaTek、Huawei Ascend、Cambricon（详见下方分类表） |
| 代工与封装 | 晶圆制造和先进封装，把芯片与 HBM 封装在一起 | TSMC |
| 存储 | HBM 随加速器出售；服务器内存和硬盘由云厂商或 ODM 采购 | SK hynix、Samsung、Micron、Seagate、Western Digital |
| 网络与光模块 | 交换机、光模块和光纤，连接成千上万块芯片 | Arista、Cisco、Lumentum、Coherent、Corning、Innolight |
| 服务器 | 把芯片、存储、网络、电源组装成服务器和机柜 | Hon Hai (Foxconn)、Quanta、Wistron、Wiwynn、Dell、HPE |

## 核心指标

以下指标的定义见 [指标清单](../tracker/kpi-list.md)，查找方法见 [数据源手册](../tracker/data-sources.md)。

- 加速器收入（NVIDIA / Broadcom / 其他）
- 存储价格与周期
- 网络设备商的云厂商客户占比
- 台湾 ODM 月度营收

## 数据图表

> 各环节的完整数据与图表（制造、设备、封装、存储、网络、组装）见 [半导体产业链追踪](02a-semiconductor-chain.md)。

### AI 芯片公司收入

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/ai-chip-revenue-dark.png">
  <img alt="四家AI芯片公司最新一季收入对比：NVIDIA 1076亿美元，Broadcom 223亿美元，AMD 85亿美元，Marvell 27亿美元" src="../charts/ai-chip-revenue-light.png">
</picture>

- NVIDIA 单季数据中心收入 1,076 亿美元，同比增长 110%，占公司总收入 93%。
- Broadcom 的 AI 半导体收入 223 亿美元，同比增长 245%，四家中最快。一年前 NVIDIA 约为它的 7.9 倍，现在约为 4.8 倍。
- AMD 数据中心收入 85 亿美元，同比增长 97%，其中包含服务器 CPU，不能全部视为 AI 芯片。
- Marvell 数据中心收入 27 亿美元，同比增长 75%。

**口径**：四家公布的范围不同，只适合比较量级和增速，不能相加。日期是各公司自己的财季截止日，不做拆分或估算。Broadcom 一年前的 65 亿美元来自业绩电话会文字稿，为 B 级来源，图中以星号标出。

数据与逐条来源（含 8 个季度的完整序列）：[ai-chip-revenue.csv](../tracker/data/ai-chip-revenue.csv)

### 谁在做 AI 芯片

| 类型 | 代表公司 | 收入能否追踪 |
|---|---|---|
| 销售通用芯片 | NVIDIA、AMD | 能。NVIDIA 不再单独公布 GPU 收入，AMD 混有服务器 CPU |
| 为大客户定制芯片 | Broadcom、Marvell、MediaTek | Broadcom 单独公布 AI 收入；Marvell 公布数据中心收入；MediaTek 待查 |
| 自研自用 | Google（TPU）、Amazon（Trainium）、Microsoft（Maia）、Meta（MTIA） | 基本不能，公司不单独披露 |
| 中国厂商 | Huawei Ascend、Cambricon | 待查 |

**Google TPU 算在哪里**

- 定制开发和供货的部分，体现在 Broadcom 的 AI 收入里，但不单独列出。Morgan Stanley 估计 Google 占 Broadcom 2027 年 AI 收入不到 40%（[研报笔记](../research-notes/2026-11-30-morgan-stanley-ai-semis.md)）。
- MediaTek 也在为 Google 供货，Morgan Stanley 预计其 2027 年相关收入约 160 亿美元。
- Google 对外销售 TPU 系统的收入计入 Google Cloud，没有单独金额（[10-Q](https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000084/goog-20260930.htm)）。
- Google 自用 TPU 节省的成本和创造的价值，目前没有公开数据可以衡量。

### NVIDIA 为客户承担的风险

以下均来自 [2026 年 11 月 17 日 8-K](https://d18rn0p25nwr6d.cloudfront.net/CIK-0001045810/46a9c98c-87ae-40f5-acac-7d9264b18eb4.pdf)。

- 为合作伙伴提供的担保，最大敞口合计 1,180 亿美元，其中 1,050 亿美元用于支持一处将租给 OpenAI 的数据中心园区。担保分阶段生效，首个预计在 2029 财年；公司称至今没有为担保付过款。
- 应收账款 810 亿美元，回款天数从上季度的 60 天升至 64 天，公司解释为新品出货集中在季末，以及给部分客户延长了账期。

## 参考研报

- [Morgan Stanley《Following AI's $1.6 trillion Money Trail》（2026-10-15）](../research-notes/2026-10-15-morgan-stanley-ai-money-trail.md)
- [Morgan Stanley《State of AI semis after recent checks》（2026-11-30）](../research-notes/2026-11-30-morgan-stanley-ai-semis.md)

## 更新记录

- 2026-12-26：新增 [半导体产业链追踪](02a-semiconductor-chain.md) 子页面
- 2026-12-26：加入 NVIDIA、Broadcom、AMD、Marvell 收入对比，以及 AI 芯片公司分类表
- 2026-11-29：建立页面
