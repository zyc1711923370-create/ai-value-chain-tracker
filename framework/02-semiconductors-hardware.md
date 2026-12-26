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
    classDef infra fill:#2B3A80,stroke:#1B2552,color:#FFFFFF
    classDef ext fill:#F0F2F5,stroke:#8A93A1,color:#2E3440,stroke-dasharray:4 3
```

## 细分环节

| 环节 | 做什么 | 代表公司（初步，持续补充） |
|---|---|---|
| 芯片设计 | 设计 GPU 和定制 AI 芯片，委托代工厂生产 | 英伟达、AMD、博通（定制芯片）、华为昇腾、寒武纪 |
| 代工与封装 | 晶圆制造和先进封装，把芯片与 HBM 封装在一起 | 台积电 |
| 存储 | HBM 随加速器出售；服务器内存和硬盘由云厂商或 ODM 采购 | SK 海力士、三星、美光、希捷、西部数据 |
| 网络与光模块 | 交换机、光模块和光纤，连接成千上万块芯片 | Arista、思科、Lumentum、Coherent、康宁、中际旭创 |
| 服务器 | 把芯片、存储、网络、电源组装成服务器和机柜 | 鸿海、广达、纬创、纬颖、戴尔、慧与 |

## 核心指标

以下指标的定义见 [指标清单](../tracker/kpi-list.md)，查找方法见 [数据源手册](../tracker/data-sources.md)。

- 加速器收入（英伟达 / 博通 / 其他）
- 存储价格与周期
- 网络设备商的云厂商客户占比
- 台湾 ODM 月度营收

## 数据图表

（待补充：图表由 `tracker/data` 中的数据生成）

## 参考研报

- [摩根士丹利《Following AI's $1.6 trillion Money Trail》（2026-10-15）](../research-notes/2026-10-15-morgan-stanley-ai-money-trail.md)

## 更新记录

- 2026-11-29：建立页面
