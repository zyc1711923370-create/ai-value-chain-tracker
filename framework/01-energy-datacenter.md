# 01 能源与数据中心

> **本层关注的问题**：算力需要多少电和地？电力和建设能否跟上芯片的节奏？
>
> **属性**：物理基础设施（重资产）　｜　[返回全景图](../README.md)　｜　[产业链总览](00-overview.md)

## 结构图

```mermaid
flowchart LR
    P[电力与电网<br/>发电、输变电]:::infra --> DC[数据中心园区]:::infra
    C[制冷与配电<br/>液冷、UPS、开关柜]:::infra --> DC
    B[数据中心建设与运营<br/>开发商、工程建设]:::infra --> DC
    DC --> CL[云与算力服务]:::ext
    classDef infra fill:#1E4566,stroke:#14304A,color:#FFFFFF
    classDef ext fill:#F0F2F5,stroke:#8A93A1,color:#2E3440,stroke-dasharray:4 3
```

## 细分环节

| 环节 | 做什么 | 代表公司（初步，持续补充） |
|---|---|---|
| 电力与电网 | 发电设备、燃气轮机、变压器与电网接入 | GE Vernova、Bloom Energy |
| 制冷与配电 | 液冷与风冷、不间断电源、配电设备 | Vertiv、Eaton、Schneider Electric |
| 数据中心建设与运营 | 选址、建设、出租数据中心空间 | 待补充 |

## 核心指标

以下指标的定义见 [指标清单](../tracker/kpi-list.md)，查找方法见 [数据源手册](../tracker/data-sources.md)。

- 新增算力容量（GW）
- 电力设备订单积压
- 设备商数据中心收入占比

## 数据图表

（待补充：图表由 `tracker/data` 中的数据生成）

## 参考研报

- [Morgan Stanley《Following AI's $1.6 trillion Money Trail》（2026-10-15）](../research-notes/2026-10-15-morgan-stanley-ai-money-trail.md)

## 更新记录

- 2026-11-29：建立页面
