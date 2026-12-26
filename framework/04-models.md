# 04 模型层

> **本层关注的问题**：智能由谁生产？模型的价格和使用量如何变化？
>
> **属性**：软件与智能（轻资产）　｜　[返回全景图](../README.md)　｜　[产业链总览](00-overview.md)

## 结构图

```mermaid
flowchart LR
    CL[云与算力服务]:::ext --> T[模型训练]:::soft
    T --> C[闭源大模型]:::soft
    T --> O[开源大模型]:::soft
    C --> A[模型调用服务<br/>按 Token 收费]:::soft
    O --> A
    A --> MW[中间层与应用层]:::ext
    classDef soft fill:#AFCFE6,stroke:#5E9CC6,color:#14304A
    classDef ext fill:#F0F2F5,stroke:#8A93A1,color:#2E3440,stroke-dasharray:4 3
```

## 细分环节

| 环节 | 做什么 | 代表公司（初步，持续补充） |
|---|---|---|
| 闭源大模型 | 训练并通过接口或产品提供模型，不开放权重 | OpenAI、Anthropic、Google |
| 开源大模型 | 公开模型权重，供他人下载和部署 | DeepSeek、Alibaba Qwen |
| 模型调用服务 | 按 Token 向开发者和企业收费 | 待补充 |

## 核心指标

以下指标的定义见 [指标清单](../tracker/kpi-list.md)，查找方法见 [数据源手册](../tracker/data-sources.md)。

- 主流模型 Token 价格
- Token 使用量
- 头部 AI 公司收入与算力
- AI 公司算力支出占收入比重、已承诺算力支出

## 数据图表

### AI 公司的算力账单

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/ai-lab-compute-dark.png">
  <img alt="Anthropic季度收入与算力支出柱状图：算力支出占收入比重从2025年一季度的251%降至2026年二季度的48%，三季度回升至58%" src="../charts/ai-lab-compute-light.png">
</picture>

**已承诺的算力支出（Anthropic，截至 2026 年 9 月 30 日及之后签订）**

| 项目 | 金额 |
|---|---|
| 未来 12 个月到期 | 707 亿美元 |
| 2030 年底前（含上一行） | 4,516 亿美元 |
| 总额，其余主要在 2031 至 2045 年 | 9,009 亿美元 |
| 其中可终止或附带条件 | 1,862 亿美元 |

- 未来 12 个月到期的 707 亿美元，约为过去四个季度算力支出（218 亿美元）的 3.3 倍，略高于三季度收入的年化值（678 亿美元）。
- 三季度算力支出环比增长 77%，收入环比增长 47%，因此占比回升。招股书提到，当季有 50 亿美元算力来自短期承诺，价格明显高于长期合约。

**对照：OpenAI**（媒体估算，未经公司证实）：The Information 估计其算力付款 2027 年至少 900 亿美元，2028 年为 1,200 亿至 1,600 亿美元。两家公司口径不同，不宜直接相减或排名。

**口径**：算力支出包含训练、研究和服务客户的全部算力，不等于营业成本；季度数据未经审计。

数据与逐条来源：[ai-lab-compute.csv](../tracker/data/ai-lab-compute.csv)

> 说明：本页由作者与 Claude 协作整理，Claude 由 Anthropic 开发。Anthropic 的数据均来自其 SEC 文件，可逐条核对。

## 参考研报

- [Morgan Stanley《Following AI's $1.6 trillion Money Trail》（2026-10-15）](../research-notes/2026-10-15-morgan-stanley-ai-money-trail.md)（仅涉及模型 API 的单位经济）

## 更新记录

- 2026-12-26：加入 AI 公司算力账单（Anthropic 招股书、OpenAI 媒体估算）
- 2026-11-29：建立页面
