# 03 云与算力服务

> **本层关注的问题**：算力如何被采购、出租和定价？投入能否赚回来？
>
> **属性**：物理基础设施（重资产）　｜　[返回全景图](../README.md)　｜　[产业链总览](00-overview.md)

## 结构图

```mermaid
flowchart LR
    HW[半导体与硬件]:::ext --> H[科技巨头云]:::infra
    EN[能源与数据中心]:::ext --> H
    HW --> N[新兴云厂商]:::infra
    EN --> N
    H --> R[算力租赁与云服务]:::infra
    N --> R
    R --> MO[模型层与企业客户]:::ext
    classDef infra fill:#1E4566,stroke:#14304A,color:#FFFFFF
    classDef ext fill:#F0F2F5,stroke:#8A93A1,color:#2E3440,stroke-dasharray:4 3
```

## 细分环节

| 环节 | 做什么 | 代表公司（初步，持续补充） |
|---|---|---|
| 科技巨头云 | 自建数据中心，既自用又对外出租算力 | Amazon AWS、Microsoft Azure、Google Cloud、Oracle、Alibaba Cloud、Tencent Cloud、Huawei Cloud、Volcano Engine |
| 新兴云厂商 | 专门出租 GPU 算力的公司 | CoreWeave、Nebius |
| 算力租赁 | 按小时或长期合约出租 GPU | 待补充 |

## 核心指标

以下指标的定义见 [指标清单](../tracker/kpi-list.md)，查找方法见 [数据源手册](../tracker/data-sources.md)。

- 云厂商现金资本开支
- 云厂商自由现金流
- 已签约未开始的租赁承诺
- 资本开支结构（服务器 vs 基建）
- GPU 租赁价格

## 数据图表

> **范围**：四大科技巨头指 Microsoft、Alphabet、Amazon、Meta。其中 Meta 建设算力主要供自己使用。
>
> **时间**：全部按自然季度（calendar quarter）对齐。Microsoft 财年从 7 月开始，其 FY27 第一财季对应 2026 年三季度；另外三家财年与自然年一致。

### 四大科技巨头现金资本开支

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/hyperscaler-capex-dark.png">
  <img alt="四大科技巨头季度现金资本开支堆叠柱状图：2024年四季度723亿美元，2026年三季度2019亿美元" src="../charts/hyperscaler-capex-light.png">
</picture>

- 四家公司 2026 年三季度合计 2,019 亿美元，同比增长 108%；最近四个季度合计 6,154 亿美元。
- 同比增速连续四个季度加快：64%、80%、87%、108%。
- 三季度同比：Amazon +120%，Alphabet +114%，Microsoft +103%，Meta +80%。

**口径**：现金流量表中的购置固定资产，不含融资租赁，未扣除资产处置收入；Microsoft 按自然季度对齐。Amazon 为全公司口径，包含物流等非 AI 投入。金额上升可能部分来自零部件涨价，不等于算力容量同比例增加。

数据与逐条来源：[hyperscaler-capex.csv](../tracker/data/hyperscaler-capex.csv)

### 四大科技巨头自由现金流

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/hyperscaler-fcf-dark.png">
  <img alt="四大科技巨头各自的季度自由现金流柱状图：2026年三季度 Amazon 负348亿美元，Alphabet负91亿美元，Meta负12亿美元，Microsoft 正186亿美元" src="../charts/hyperscaler-fcf-light.png">
</picture>

- Amazon：连续三个季度为负，三季度缺口扩大到 348 亿美元，是四家里最大的。
- Alphabet：连续两个季度为负，三季度为 −91 亿美元。
- Meta：三季度转负，是这 8 个季度里的首次，为 −12 亿美元。
- Microsoft：仍为正，三季度为 186 亿美元，但低于去年同期的 257 亿美元。
- 缺口靠外部融资补上：2026 年前九个月，Amazon 发行长期债务 1,151 亿美元，去年同期为 7 亿美元（[财报](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000038/amzn-20260930xex991.htm)）；Alphabet 发债 852 亿美元，并发行普通股 429 亿美元、优先股 191 亿美元（[财报](https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000084/goog-20260930.htm)）。

**口径**：自由现金流 = 经营现金流 − 购置固定资产，四家统一计算。Amazon 自行披露的数字会加回资产处置收入，Meta 会再扣除融资租赁本金，因此与本页略有差异。单季数字受税款和付款时点影响，波动较大。

数据与逐条来源：[hyperscaler-operating-cash-flow.csv](../tracker/data/hyperscaler-operating-cash-flow.csv)

## 参考研报

- [Morgan Stanley《Following AI's $1.6 trillion Money Trail》（2026-10-15）](../research-notes/2026-10-15-morgan-stanley-ai-money-trail.md)

## 更新记录

- 2026-12-26：加入四大科技巨头自由现金流
- 2026-12-26：加入四大科技巨头现金资本开支（2024 年四季度至 2026 年三季度）
- 2026-11-29：建立页面
