# 05 中间层

> **本层关注的问题**：如何把模型变成可用的产品？这一层能否留住价值？
>
> **属性**：软件与智能（轻资产）　｜　[返回全景图](../README.md)　｜　[产业链总览](00-overview.md)

## 结构图

```mermaid
flowchart LR
    MO[模型层]:::ext --> D[数据服务]:::soft
    MO --> T[开发工具链]:::soft
    MO --> AG[智能体平台]:::soft
    D --> AP[应用层]:::ext
    T --> AP
    AG --> AP
    classDef soft fill:#AFCFE6,stroke:#5E9CC6,color:#14304A
    classDef ext fill:#F0F2F5,stroke:#8A93A1,color:#2E3440,stroke-dasharray:4 3
```

## 细分环节

| 环节 | 做什么 | 代表公司（初步，持续补充） |
|---|---|---|
| 数据服务 | 数据标注、数据管理、检索与向量数据库 | 待补充 |
| 开发工具链 | 模型部署、评测、监控等开发工具 | 待补充 |
| 智能体平台 | 搭建和运行 AI 智能体的平台与框架 | 待补充 |

## 核心指标

以下指标的定义见 [指标清单](../tracker/kpi-list.md)，查找方法见 [数据源手册](../tracker/data-sources.md)。

- 待补充

## 数据图表

（待补充：图表由 `tracker/data` 中的数据生成）

## 参考研报

- 待补充

## 更新记录

- 2026-11-29：建立页面
