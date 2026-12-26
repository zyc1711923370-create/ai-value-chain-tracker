# 06 应用层

> **本层关注的问题**：谁在为 AI 付费？付费规模能否覆盖下面各层的投入？
>
> **属性**：软件与智能（轻资产）　｜　[返回全景图](../README.md)　｜　[产业链总览](00-overview.md)

## 结构图

```mermaid
flowchart LR
    MW[模型层与中间层]:::ext --> C[C端应用]:::soft
    MW --> B[B端应用]:::soft
    MW --> V[垂直行业]:::soft
    MW --> P[物理AI<br/>机器人、自动驾驶]:::soft
    C --> U[用户与企业付费]:::ext
    B --> U
    V --> U
    P --> U
    classDef soft fill:#AFCFE6,stroke:#5E9CC6,color:#14304A
    classDef ext fill:#F0F2F5,stroke:#8A93A1,color:#2E3440,stroke-dasharray:4 3
```

## 细分环节

| 环节 | 做什么 | 代表公司（初步，持续补充） |
|---|---|---|
| C端应用 | 面向个人用户的聊天助手、内容创作等产品 | 待补充 |
| B端应用 | 面向企业的办公、编程、客服等工具 | 待补充 |
| 垂直行业 | 金融、医疗、法律等行业专用应用 | 待补充 |
| 物理AI | 机器人、自动驾驶等把 AI 带入物理世界的应用 | 待补充 |

## 核心指标

以下指标的定义见 [指标清单](../tracker/kpi-list.md)，查找方法见 [数据源手册](../tracker/data-sources.md)。

- 头部 AI 应用用户与收入

## 数据图表

（待补充：图表由 `tracker/data` 中的数据生成）

## 参考研报

- 待补充

## 更新记录

- 2026-11-29：建立页面
