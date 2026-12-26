# 00 产业链总览

> [返回全景图](../README.md)

## 主线问题

AI 产业的钱最终流向哪里？利润池在哪一层，未来又会如何迁移？

## 六层结构

| 层级 | 本层关注的问题 | 属性 | 页面 |
|---|---|---|---|
| 应用层 | 谁在为 AI 付费 | 轻资产 | [查看](06-applications.md) |
| 中间层 | 如何把模型变成产品 | 轻资产 | [查看](05-middleware.md) |
| 模型层 | 智能由谁生产、怎么定价 | 轻资产 | [查看](04-models.md) |
| 云与算力服务 | 算力如何出租与融资 | 重资产 | [查看](03-cloud-compute.md) |
| 半导体与硬件 | 算力由哪些部件构成 | 重资产 | [查看](02-semiconductors-hardware.md) |
| 能源与数据中心 | 算力需要多少电和地 | 重资产 | [查看](01-energy-datacenter.md) |
| 横向主题 | 资本与融资、政策与地缘、人才与供给 | 贯穿各层 | [查看](07-cross-cutting.md) |

**分层原则**：每一层的主要玩家、赚钱方式和核心指标都明显不同。两个环节用同一套指标就合并，指标完全不同就拆开。

## 钱怎么流动

```mermaid
flowchart TB
    U[用户与企业付费]:::ext --> AP[应用层]:::soft
    AP --> MW[中间层]:::soft
    MW --> MO[模型层]:::soft
    MO --> CL[云与算力服务]:::infra
    CL -->|资本开支| HW[半导体与硬件]:::infra
    CL -->|资本开支与租赁| EN[能源与数据中心]:::infra
    classDef soft fill:#BCE5D9,stroke:#4F9F8B,color:#08352D
    classDef infra fill:#2B3A80,stroke:#1B2552,color:#FFFFFF
    classDef ext fill:#F0F2F5,stroke:#8A93A1,color:#2E3440,stroke-dasharray:4 3
```

终端付费自上而下传导；云厂商的资本开支则是下面两层收入的直接来源。

## 利润池对比

| 层级 | 收入规模 | 利润率水平 | 集中度 | 来源 |
|---|---|---|---|---|
| | | | | |

## 更新记录

- 2026-11-29：调整为六层结构，增加横向主题
