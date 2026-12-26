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
    classDef soft fill:#BCE5D9,stroke:#4F9F8B,color:#08352D
    classDef ext fill:#F0F2F5,stroke:#8A93A1,color:#2E3440,stroke-dasharray:4 3
```

## 细分环节

| 环节 | 做什么 | 代表公司（初步，持续补充） |
|---|---|---|
| 闭源大模型 | 训练并通过接口或产品提供模型，不开放权重 | OpenAI、Anthropic、谷歌 |
| 开源大模型 | 公开模型权重，供他人下载和部署 | DeepSeek、阿里通义千问 |
| 模型调用服务 | 按 Token 向开发者和企业收费 | 待补充 |

## 核心指标

以下指标的定义见 [指标清单](../tracker/kpi-list.md)，查找方法见 [数据源手册](../tracker/data-sources.md)。

- 主流模型 Token 价格
- Token 使用量
- 头部 AI 公司收入与算力

## 数据图表

（待补充：图表由 `tracker/data` 中的数据生成）

## 参考研报

- [摩根士丹利《Following AI's $1.6 trillion Money Trail》（2026-10-15）](../research-notes/2026-10-15-morgan-stanley-ai-money-trail.md)（仅涉及模型 API 的单位经济）

## 更新记录

- 2026-11-29：建立页面
