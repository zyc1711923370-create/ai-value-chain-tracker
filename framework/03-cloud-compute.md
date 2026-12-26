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
    classDef infra fill:#2B3A80,stroke:#1B2552,color:#FFFFFF
    classDef ext fill:#F0F2F5,stroke:#8A93A1,color:#2E3440,stroke-dasharray:4 3
```

## 细分环节

| 环节 | 做什么 | 代表公司（初步，持续补充） |
|---|---|---|
| 科技巨头云 | 自建数据中心，既自用又对外出租算力 | 亚马逊 AWS、微软 Azure、谷歌云、甲骨文、阿里云、腾讯云、华为云、火山引擎 |
| 新兴云厂商 | 专门出租 GPU 算力的公司 | CoreWeave、Nebius |
| 算力租赁 | 按小时或长期合约出租 GPU | 待补充 |

## 核心指标

以下指标的定义见 [指标清单](../tracker/kpi-list.md)，查找方法见 [数据源手册](../tracker/data-sources.md)。

- 云厂商现金资本开支
- 已签约未开始的租赁承诺
- 资本开支结构（服务器 vs 基建）
- GPU 租赁价格

## 数据图表

（待补充：图表由 `tracker/data` 中的数据生成）

## 参考研报

- [摩根士丹利《Following AI's $1.6 trillion Money Trail》（2026-10-15）](../research-notes/2026-10-15-morgan-stanley-ai-money-trail.md)

## 更新记录

- 2026-11-29：建立页面
